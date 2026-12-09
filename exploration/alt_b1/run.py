"""Future authorized host entrypoint. Importing this module performs no input reads."""

import argparse
from contextlib import ExitStack, contextmanager
from hashlib import sha256
import json
import os
import platform
from pathlib import Path
import resource
import runpy
import shutil
import stat
import sys
from unittest.mock import patch

from thesis_lab import b1, predictor, s2_policy, s2_predictor, s2_workflow
from thesis_lab.s1_pilot import reference_configuration
from thesis_lab.s1_scope import canonical, identity, parse, require_hash
from thesis_lab.s2_scope import Settings, artifact_index

from .evidence import FILES, load_fold
from .reporting import replay_group

CODE = Path(__file__).resolve().parent
WORK = Path("/home/iot/alt-b1-exploration")
OUTPUT_NAMES = ("engines.jsonl", "traces.jsonl", "summaries.jsonl")
CEILINGS = {"cpus": 1, "cpu_seconds": 1200, "memory_bytes": 3 * 2**30,
            "output_bytes": 2 * 2**30, "elapsed_seconds": 1500}
INVENTORY = 4200


def read_exact(path, *, size=None, digest=None, limit=16 * 2**20):
    if not path.is_absolute() or path.resolve(strict=True) != path:
        raise PermissionError("input must be an exact nonsymlink path")
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(stream.fileno())
        if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or not 0 < info.st_size <= limit
                or (size is not None and size != info.st_size)):
            raise PermissionError("input must be a single-link regular file of the pinned size")
        raw = stream.read(info.st_size + 1)
    if len(raw) != info.st_size or (digest is not None and sha256(raw).hexdigest() != digest):
        raise PermissionError("input size or SHA-256 mismatch")
    return raw


def fold_inputs(root, pin):
    if set(pin["files"]) != set(FILES) or type(pin["fold"]) is not int or pin["fold"] not in range(5):
        raise ValueError("invalid fold input allowlist")
    base = root / f'fold{pin["fold"]}' / "sealed"
    return {name: base / name for name in FILES}


def read_fold(root, pin):
    return {name: read_exact(path, size=pin["files"][name]["size"], digest=pin["files"][name]["sha256"])
            for name, path in fold_inputs(root, pin).items()}


def output_path(path, root):
    if (not root.is_absolute() or root.resolve(strict=True) != root or not root.is_dir()
            or path.parent != root or not path.name.startswith("run-") or path.name == "run-"
            or path.exists() or path.is_symlink()):
        raise PermissionError("output must be a fresh run-* directory directly below the isolated root")
    return path


@contextmanager
def no_fit():
    """Fail on entry to accepted fit, model-use or estimator-family construction APIs."""
    from sklearn.dummy import DummyClassifier
    from sklearn.ensemble import GradientBoostingClassifier
    from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

    attempts = []

    def deny(*args, **kwargs):
        attempts.append("blocked")
        raise PermissionError("exploration forbids fitting, model use and estimator construction")

    names = (
        (predictor, ("_fit", "fit_frozen_predictor", "oof_risks")),
        (s2_predictor, ("_fit", "fit_predictors", "predict", "verify_models", "verify_oof")),
        (b1, ("summarize_branch_rows", "build_family")),
        (s2_policy, ("summarize_branch_rows", "final_families")),
        (s2_workflow, ("build_tune_outputs", "verify_tune_outputs", "_selection", "candidate_measurements",
                       "predict", "verify_oof", "final_families")),
        *((cls, ("fit", "partial_fit")) for cls in
          (GradientBoostingClassifier, DummyClassifier, DecisionTreeClassifier, DecisionTreeRegressor)),
    )
    with ExitStack() as stack:
        for target, functions in names:
            for name in functions:
                if hasattr(target, name):
                    stack.enter_context(patch.object(target, name, deny))
        yield attempts
        if attempts:
            raise PermissionError("a prohibited scientific entrypoint was attempted")


def guard_paths(reads, output):
    reads = {str(path) for path in reads}
    writes = {str(output / name) for name in (*OUTPUT_NAMES, "manifest.json.pending")}
    if reads & writes:
        raise PermissionError("overlapping input and output allowlists")
    violations = []

    def audit(event, args):
        if event == "open":
            path, _, flags = args
            if isinstance(path, int):
                return  # fdopen of an already checked descriptor
            name = os.fsdecode(path)
            writing = flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)
            if name in (writes if writing else reads | writes):
                return
        elif event == "os.mkdir" and os.fsdecode(args[0]) == str(output):
            return
        elif event == "os.rename" and args[:2] == (
            str(output / "manifest.json.pending"), str(output / "manifest.json"),
        ):
            return
        elif event not in {"os.mkdir", "os.remove", "os.rename", "os.rmdir", "os.link",
                           "os.symlink", "os.chmod", "os.chown", "os.truncate", "os.exec",
                           "os.system", "subprocess.Popen", "socket.connect", "socket.bind"}:
            return
        violations.append(event)
        raise PermissionError("operation outside the exploration allowlist")

    sys.addaudithook(audit)
    return violations


class Results:
    def __init__(self, stack, directory, limit):
        self.rows = {}
        self.total = 0
        self.limit = limit
        for name in OUTPUT_NAMES:
            self.rows[name] = (stack.enter_context((directory / name).open("xb")), sha256(), 0, 0)

    def write(self, name, row):
        encoded = canonical(row) + b"\n"
        if self.total + len(encoded) > self.limit:
            raise OSError("exploration output ceiling exceeded")
        stream, digest, size, rows = self.rows[name]
        stream.write(encoded)
        digest.update(encoded)
        self.rows[name] = stream, digest, size + len(encoded), rows + 1
        self.total += len(encoded)

    def index(self):
        return {name: {"sha256": digest.hexdigest(), "size": size, "rows": rows}
                for name, (_, digest, size, rows) in self.rows.items()}


def runtime_preflight(pins):
    source = Path(pins["source_root"])
    if sys.executable != pins["interpreter"] or platform.python_version() != "3.13.5":
        raise PermissionError("wrong controller interpreter")
    manifest = read_exact(CODE / "source.sha256", digest=pins["source_manifest"])
    for line in manifest.decode("ascii").splitlines():
        digest, name = line.split("  ", 1)
        read_exact(source / name, digest=digest)
    # Reproduce the accepted offline runtime projection without opening host control metadata.
    shared = runpy.run_path(str(source / "tools/run_s1_trusted.py"))
    settings = Settings(read_exact(source / "configs/s2_prospective_settings.json"),
                        read_exact(source / "configs/s1_prospective_settings.json"))
    runtime = {"schema": "s2-c-runtime-v1", "settings": settings.fingerprint,
               "code": pins["source_manifest"], "python": platform.python_version(),
               "dependencies": sha256(shared["dependency_inventory"]()).hexdigest(),
               "wheels": shared["WHEEL_BUNDLE"], "uid": 2111, "gid": 2111,
               "os": "ubuntu-24.04-amd64", "mounts": "fixed-iso9660-ro-ext4-rw"}
    if identity(runtime) != pins["runtime"]:
        raise PermissionError("live dependencies differ from the accepted runtime projection")
    shared["verify_runtime"](runtime, source, manifest)
    return settings


def approval_check(raw, *, pin_bytes, code_hashes, output):
    decision = parse(raw)
    fields = {"schema", "approval", "independent_eng_review", "publication_commit", "host", "role",
              "input_pins", "code", "output", "ceilings", "expected_replays"}
    if (set(decision) != fields or decision["schema"] != "alt-b1-execution-approval-v1"
            or not isinstance(decision["approval"], str) or not decision["approval"].strip()
            or decision["host"] != "host_1681c0106c31b35e" or decision["role"] != "tune"
            or decision["input_pins"] != sha256(pin_bytes).hexdigest()
            or decision["code"] != code_hashes or decision["output"] != str(output)
            or decision["ceilings"] != CEILINGS or decision["expected_replays"] != INVENTORY):
        raise PermissionError("no exact separate researcher execution approval")
    for key in ("publication_commit", "independent_eng_review"):
        value = decision[key]
        if not isinstance(value, str) or len(value) != 40 or any(c not in "0123456789abcdef" for c in value):
            raise PermissionError("invalid committed review or publication identity")
    return decision


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--approval-sha256", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if CODE != WORK / "code/exploration/alt_b1" or os.getuid() == 0:
        raise PermissionError("requires isolated host staging as the unprivileged operator")
    output = output_path(args.output, WORK)
    pin_bytes = read_exact(CODE / "inputs.json")
    code_hashes = {name: sha256(read_exact(CODE / name)).hexdigest()
                   for name in ("adapter.py", "evidence.py", "reporting.py", "run.py", "source.sha256")}
    approval_id = require_hash(args.approval_sha256)
    decision = approval_check(read_exact(WORK / "approval.json", digest=approval_id),
                              pin_bytes=pin_bytes, code_hashes=code_hashes, output=output)
    pins = json.loads(pin_bytes)
    if (pins["schema"] != "alt-b1-inputs-v1" or pins["host"] != decision["host"]
            or pins["role"] != decision["role"] or [pin["fold"] for pin in pins["folds"]] != list(range(5))):
        raise PermissionError("wrong input inventory")
    os.umask(0o077)
    os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})
    for kind, key in ((resource.RLIMIT_CPU, "cpu_seconds"), (resource.RLIMIT_AS, "memory_bytes")):
        resource.setrlimit(kind, (CEILINGS[key], CEILINGS[key]))
    settings = runtime_preflight(pins)
    configuration = reference_configuration(settings.s1)
    if shutil.disk_usage(WORK).free < CEILINGS["output_bytes"]:
        raise OSError("insufficient isolated output storage")
    root = Path(pins["evidence_root"])
    reads = [path for pin in pins["folds"] for path in fold_inputs(root, pin).values()]
    manifest = {"schema": "alt-b1-results-v1", "status": "PASS", "approval_sha256": approval_id,
                "input_pins": decision["input_pins"], "source": pins["source_manifest"],
                "runtime": pins["runtime"], "publication_commit": decision["publication_commit"],
                "role": pins["role"], "host": pins["host"], "study": pins["study"],
                "ceilings": CEILINGS, "code": code_hashes, "folds": [], "candidate_selected": False}
    with no_fit() as attempts:
        violations = guard_paths(reads, output)
        output.mkdir(mode=0o700)
        with ExitStack() as stack:
            results = Results(stack, output, CEILINGS["output_bytes"] - 2**20)
            instances = 0
            for pin in pins["folds"]:
                files = read_fold(root, pin)
                risks, scopes, binding = load_fold(files, pin, settings, configuration,
                                                  runtime=pins["runtime"], source=pins["source_manifest"])
                del files
                scopes_record = []
                for scope in scopes:
                    instances += replay_group(settings, scope, configuration[0], risks, results.write)
                    scopes_record.append({
                        "profile": scope.profile, "rate": scope.rate, "threshold": scope.threshold,
                        "reference": scope.reference_id, "deployment": scope.deployment.fingerprint,
                        "diagnostics": scope.diagnostics.fingerprint,
                        "deployment_records": len(scope.deployment.comparisons),
                    })
                manifest["folds"].append({"fold": pin["fold"], **binding, "inputs": pin["files"],
                                          "scopes": scopes_record})
            index = results.index()
        if (instances != INVENTORY or index["engines.jsonl"]["rows"] != INVENTORY
                or index["traces.jsonl"]["rows"] != INVENTORY or index["summaries.jsonl"]["rows"] != 210):
            raise ValueError("incomplete 4,200-instance paired replay inventory")
        # Check every allowlisted file again before publishing the success marker.
        for pin in pins["folds"]:
            if artifact_index(read_fold(root, pin)) != pin["files"]:
                raise PermissionError("input preservation failed")
        if violations or attempts:
            raise PermissionError("guard violation")
    manifest.update(outputs=index, instances=instances, fit_attempts=0, path_violations=0,
                    input_preservation="SHA-256 and size matched before and after")
    pending = output / "manifest.json.pending"
    with pending.open("xb") as stream:
        stream.write(canonical(manifest) + b"\n")
    pending.rename(output / "manifest.json")


if __name__ == "__main__":
    main()
