#!/usr/bin/env python3
"""Measure generated V2-shaped JSON and its local controller copies. No stage dispatch."""

import hashlib
import json
import os
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import resource
import shutil
import stat
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Event, Thread
from time import monotonic_ns
from types import SimpleNamespace
from unittest.mock import patch

import s2_trusted_controller as controller
from thesis_lab import s2_trusted as trusted
from thesis_lab.agent import Action
from thesis_lab.b1 import Forecast
from thesis_lab.replay import replay_engine
from thesis_lab.s0_diagnostics import SupportedValue, ValueScoreRow, request_values
from thesis_lab.s1_pilot import reference_configuration
from thesis_lab.s1_scope import canonical, identity, regular_file
from thesis_lab.s1_trusted import sync_directory, write_private
from thesis_lab.s2_policy import loss_map
from thesis_lab.s2_protected import PROTECTED_FILES
from thesis_lab.s2_protected_workflow import group_value, replay_metrics
from thesis_lab.s2_scope import GENERATED_PROTECTED, ProtectedPlan, Settings, artifact_index, request_cohort
from thesis_lab.scoring import Outcome

ROOT = Path(__file__).resolve().parents[3]
BASE = "0cca5934453f5afdd38e5303e66386128f349e77"
STAGE = "generated-storage-only"
NAMES = (*PROTECTED_FILES, trusted.SIDECAR)
CYCLES, SLOTS = 362, 48
CAPACITY = 32 * 2**30
RESERVE = (CAPACITY + 4) // 5
PINS = (
    "tools/s1_trusted_controller.py", "tools/s2_trusted_controller.py", "tools/run_s2_trusted.py",
    "src/thesis_lab/s1_scope.py", "src/thesis_lab/s1_trusted.py", "src/thesis_lab/s2_scope.py",
    "src/thesis_lab/s2_trusted.py", "src/thesis_lab/s2_protected_workflow.py",
    "src/thesis_lab/s0_diagnostics.py", "src/thesis_lab/b1.py", "src/thesis_lab/replay.py",
    "configs/s1_prospective_settings.json", "configs/s2_prospective_settings.json",
)


def require(condition, reason):
    if not condition:
        raise RuntimeError(reason)


def check_pins():
    pins = {}
    for rel in PINS:
        path = ROOT/rel
        pin = subprocess.check_output(("git", "-C", ROOT, "rev-parse", f"{BASE}:{rel}"), text=True).strip()
        require(subprocess.check_output(("git", "hash-object", path), text=True).strip() == pin, rel)
        pins[rel] = dict(git_blob=pin, sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    require(Path(controller.__file__).resolve() == ROOT/"tools/s2_trusted_controller.py"
            and Path(trusted.__file__).resolve() == ROOT/"src/thesis_lab/s2_trusted.py",
            "wrong controller modules")
    return pins


def fixture(slots):
    # Reuse the published synthetic Q32 key widths. Nothing is read from datasets.
    population = tuple((engine, cycle) for engine in range(1001, 1041) for cycle in range(1, CYCLES+1))
    engines = (1041,)
    plan = ProtectedPlan(0, "shift", engines, "a"*64, "b"*64, (0,), 64)
    request = SimpleNamespace(mode=GENERATED_PROTECTED, stage=STAGE, role=plan.role, fold=0,
                              scope="c"*64, code="d"*64, runtime="e"*64, descriptor="f"*64,
                              freeze="0"*64, prereg="1"*64, plan=identity(plan), a1b_manifest=plan.a1b_manifest)
    cohort = request_cohort(plan, request)
    ref = Action.WAIT
    probs = (Fraction(0), Fraction(0), Fraction(0), Fraction(1))
    forecast = Forecast(probs, tuple((e, CYCLES) for e in range(1001, 1041)), (210,), ref, (ref,), population)
    prior = {ref: SupportedValue(Fraction(4), population, (0, "A", forecast.parent, ref, (ref,)))}
    reduced = request_values((ref,), prior)
    request_rows = [{"cycle": t, "feasible": (ref,), "no_request": prior, "paid": None, "free": None,
                     "values": reduced} for t in range(1, slots+1)]
    scored = [ValueScoreRow(t, Outcome.MISSED, probs, probs) for t in range(1, slots+1)]
    branches = [{"cycle": t, "support": forecast, "warning": None, "outcome": Outcome.MISSED}
                for t in range(1, slots+1)]
    key = dict(role=plan.role, stream="p_full", profile="A", rate=80, policy="decision_aware",
               action="REQUEST", metric="V0")
    group = tuple(key[k] for k in ("stream", "profile", "rate", "policy"))
    report_value = group_value(key, {group: {"lookup_reductions": {}, "request": ({1041: request_rows}, {}, {}, {})}},
                               {}, None, {group: {1041: {}}}, None, {})
    settings = Settings(*((ROOT/"configs"/f"{stage}_prospective_settings.json").read_bytes()
                          for stage in ("s2", "s1")))
    reference, _, _ = reference_configuration(settings.s1)
    replay_settings = reference[0].settings
    run = replay_engine(1041, (0.07,)*CYCLES, replay_settings)
    files = {
        "protected-plan.json": canonical({"schema": "s2-c-protected-plan-evidence-v1", "scope": request.scope,
                "plan": plan, "cohort": cohort, "freeze": request.freeze, "prereg": request.prereg,
                "upstream": {}, "report_keys": [key]}),
        "probability-streams.json": canonical({"schema": "s2-c-protected-streams-v1", "lineage": {},
                "streams": {"p_full": [(1041, t, 0.07) for t in range(1, CYCLES+1)]}}),
        "replay-evidence.json": canonical({"schema": "s2-c-protected-replay-v1", "groups": [
                {"key": ("p_full", replay_settings.profile, replay_settings.rate, "fixed_age"), "runs": {1041: run},
                 "metrics": {1041: replay_metrics(run, loss_map(settings, "A"))}}]}),
        "diagnostic-evidence.json": canonical({"schema": "s2-c-protected-diagnostics-v1",
                "groups": [(group, {"lookup": {}, "request_values": {1041: request_rows},
                            "request_effect": (), "four_outcome": {ref: ({1041: scored}, {1041: branches}, {})}})],
                "paired_states": [], "a1c": None, "distribution": None}),
        "reporting-results.json": canonical({"schema": "s2-c-protected-report-v1", "cohort": cohort,
                                             "records": [{"key": key, "value": report_value}]}),
    }
    files["protected-result.json"] = canonical({
        "schema": "s2-c-protected-result-v1", "stage": STAGE, "role": plan.role, "fold": plan.fold,
        "scope": request.scope, "code": request.code, "runtime": request.runtime, "a1c": None,
        "structural": "SMOKE-PASS", "reporting": "SMOKE-COMPLETE", "fit_count": 0,
        "inventory": plan.inventory, "artifacts": artifact_index(files), "cohort": cohort,
    })
    return request, files, canonical(population)


def rss():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024


def space(path):
    fs = os.statvfs(path)
    return fs.f_bavail * fs.f_frsize


def sizes(folder):
    result = {"logical_bytes": 0, "allocated_bytes": 0}
    for path in (folder, *folder.rglob("*")):
        info = path.lstat()
        if stat.S_ISREG(info.st_mode):
            require(info.st_nlink == 1, "unexpected link in fixture")
            result["logical_bytes"] += info.st_size
        result["allocated_bytes"] += info.st_blocks * 512
    return result


def disk_index(folder, names):
    result = {}
    for name in sorted(names):
        path = folder/name
        with path.open("rb") as stream:
            result[name] = dict(size=os.fstat(stream.fileno()).st_size,
                                sha256=hashlib.file_digest(stream, "sha256").hexdigest())
    return result


class Measurements:
    def __init__(self, base):
        self.base = base
        self.stop = Event()
        self.samples = []
        self.phases = {}
        self.thread = Thread(target=self.observe)

    def sample(self):
        memory = Path("/proc/meminfo").read_text()
        cgroup = Path("/sys/fs/cgroup/memory.current").read_text().strip()
        return dict(available_bytes=space(self.base), memavailable_bytes=controller.kib(memory, "MemAvailable"),
                    workspace_cgroup_current_bytes=int(cgroup))

    def observe(self):
        while not self.stop.wait(0.02):
            self.samples.append(self.sample())

    def phase(self, name, root, folder=None):
        self.phases[name] = dict(monotonic_ns=monotonic_ns(), scratch=sizes(root),
                                 copy=sizes(folder) if folder is not None else None, controller_rss_hwm_bytes=rss(),
                                 **self.sample())


class DirectoryDownload:
    """Only the guestfish transport is substituted. Controller checks and buffering are real."""

    def __init__(self, source, paths):
        self.source = source
        self.prefix = ("--ro", "--format=raw", "-a", str(source), "-m", "/dev/sda")
        self.paths = frozenset(paths)

    def call(self, kind, *args):
        require(kind == "guestfish" and args[:len(self.prefix)] == self.prefix, "foreign media request")
        operation, name, *rest = args[len(self.prefix):]
        if operation == "ls":
            return b"\n".join(p.name.encode() for p in (self.source/name.lstrip("/")).iterdir())
        require(name.startswith("/") and name[1:] in self.paths, "foreign output basename")
        path = self.source/name[1:]
        meta = path.lstat()
        if operation == "is-symlink":
            return b"true" if stat.S_ISLNK(meta.st_mode) else b"false"
        if operation == "is-file":
            return b"true" if stat.S_ISREG(meta.st_mode) else b"false"
        if operation == "filesize":
            return f"{meta.st_size}\n".encode()
        if operation == "stat":
            return f"nlink: {meta.st_nlink}\n".encode()
        require(operation == "download" and len(rest) == 1, "unexpected media command")
        with path.open("rb") as stream, Path(rest[0]).open("xb") as target:
            shutil.copyfileobj(stream, target, 1024**2)
            target.flush()
            os.fsync(target.fileno())
        return b""


class StopBeforeCommit(Exception):
    pass


def input_staging(root, controls, measurements, *, payloads=None, stage_caps=None):
    @dataclass(frozen=True)
    class InputRequest:
        upstream_manifest: str
        stage: str = STAGE
        mode: str = GENERATED_PROTECTED
        role: str = "synthetic"

    @dataclass(frozen=True)
    class InputToken:
        request: InputRequest

    package = {"header.json": canonical({"fixture": STAGE}),
               "rows.csv": b"engine,cycle\n1041,1\n", "endpoints.json": canonical([(1041, 1)])}
    upstream = {"generated-input.json": canonical([(e, t) for e in range(1001, 1041)
                                                   for t in range(1, CYCLES+1)])}
    if payloads is not None:
        package, upstream = payloads
    for subdir, files in (("package", package), ("upstream", upstream)):
        (controls/subdir).mkdir()
        for name, raw in files.items():
            write_private(controls/subdir/name, raw)
    token = InputToken(InputRequest(identity(artifact_index(upstream))))
    ledger = SimpleNamespace(require_live=lambda observed, *, phase: require(
        observed is token and phase == "consume", "unexpected fixture input phase"))
    image = controls/"uncreated.iso"
    staging = None

    def stop_before_iso(kind, *args):
        nonlocal staging
        require(kind == "xorriso" and args[-2] == image, "unexpected input-media call")
        staging = args[-1]
        for directory, files in (("package", package), ("upstream", upstream)):
            require(all(regular_file(staging/directory, name) == raw for name, raw in files.items()),
                    "input staging changed source bytes")
        if stage_caps is not None:
            require({name: (staging/name).stat().st_size for name in stage_caps} == stage_caps,
                    "staged metadata differs from cap")
        measurements.phase("input_staging_before_iso", root, staging)
        raise StopBeforeCommit

    plan = {"fixture": STAGE}

    def staged_json(value):
        raw = canonical(value)
        if stage_caps is None:
            return raw
        names = {id(plan): "plan.json", id(token): "release.json", id(consumed): "consumed.json"}
        room = stage_caps[names[id(value)]] - len(raw)
        return raw + b" " * room

    consumed = InputToken(token.request)
    ledger.require_live = lambda observed, *, phase: require(
        observed is consumed and phase == "consume", "unexpected fixture input phase")
    with patch.object(controller, "canonical", side_effect=staged_json), \
         patch.dict(controller.PROTECTED_STAGES, {STAGE: None}), \
         patch.object(controller, "UPSTREAM_FILES", tuple(upstream)), \
         patch.object(controller, "protected_payload", return_value=(None, None)), \
         patch.object(controller.media, "safe_media_path", return_value=None):
        try:
            controller.attach(ledger, token, consumed, {"input": str(image)}, controls, None,
                              plan, SimpleNamespace(call=stop_before_iso), None)
        except StopBeforeCommit:
            require(staging is not None and not staging.exists() and not image.exists(), "input staging remained")
        else:
            raise RuntimeError("did not stop at the isolated input-media boundary")
    for dirname in ("package", "upstream"):
        shutil.rmtree(controls/dirname)
    require(not any(controls.iterdir()), "input fixture cleanup failed")


def output_copies(root, output, controls, measurements, worker_index, *, make_files=None, caps=None, sidecar_caps=None):
    descriptor = dict(output=str(output), sealed=str(controls/"sealed"), memory=12288,
                      output_bytes=CAPACITY, vcpus=4)
    adapter = DirectoryDownload(output, NAMES)

    class MeasuredExtract(TemporaryDirectory):
        def __exit__(self, *exc):
            measurements.phase("detached_extraction_resident", root, Path(self.name))
            return super().__exit__(*exc)

    with patch.object(controller, "TemporaryDirectory", MeasuredExtract):
        files = controller.read_outputs(descriptor, controls, adapter, NAMES, True, caps=caps)
    require(artifact_index(files) == worker_index and not any(controls.iterdir()), "extraction or cleanup mismatch")
    measurements.phase("extraction_removed", root)
    worker = files.pop(trusted.SIDECAR)
    request, small_files, population = fixture(1)
    if make_files is None:
        _, larger_files, _ = fixture(2)
    consumed = SimpleNamespace(request=request, scope=request.scope, fingerprint="2"*64)

    def rebuild(original):
        require(original is files, "wrong reconstruction input")
        if make_files is None:
            _, fresh, _ = fixture(SLOTS)
        else:
            fresh = make_files()
        measurements.phase("second_serialized_dictionary_live", root)
        return fresh

    def stop(event, _check):
        stage = controls/".s2-seal-staging"
        require(event["event"] == "protected-commit" and not (stage/"completion.json").exists(), "unexpected commit")
        require(disk_index(stage, files) == {n: worker_index[n] for n in files}, "staged copy mismatch")
        require(regular_file(controls, trusted.SIDECAR) == worker, "staged sidecar mismatch")
        measurements.phase("seal_staging_verified", root, stage)
        if make_files is None:
            raise StopBeforeCommit

    # Exercise the protected staging branch with a scratch-only label. No ledger,
    # registry, precommit, authority checks, worker dispatch or physical evidence.
    ledger = SimpleNamespace(
        require_live=lambda token, *, phase: require(token is consumed and phase == "launch", "foreign phase"),
        _read=lambda: [{"protected_seal": trusted.V2}],
        _local=lambda *_: [{"descriptor": descriptor}],
        _registry=lambda _: SimpleNamespace(fingerprint="3"*64), _append=stop,
    )
    operational = {trusted.SIDECAR: worker, trusted.RESOURCE: canonical({"fixture": "storage-only"})}
    if sidecar_caps is not None:
        raw = operational[trusted.RESOURCE]
        operational[trusted.RESOURCE] = raw + b" " * (sidecar_caps[trusted.RESOURCE] - len(raw))

    def seal_bytes(value):
        raw = canonical(value)
        if sidecar_caps is None or type(value) is not dict:
            return raw
        if value.get("schema") == trusted.V2:
            name = "sealed.json"
        elif set(value) == {"commit", "committed_ns"}:
            name = "completion.json"
        else:
            return raw
        return raw + b" " * (sidecar_caps[name] - len(raw))

    start = monotonic_ns()
    with patch.object(trusted, "canonical", side_effect=seal_bytes), \
         patch.dict(trusted.INVENTORIES, {STAGE: PROTECTED_FILES}), \
         patch.dict(trusted.PROTECTED_STAGES, {STAGE: None}), \
         patch.object(trusted, "telemetry_index", return_value=operational):
        try:
            trusted.StageLedger.seal_rebuilt(ledger, consumed, files, lambda _: {},
                                              start=start, metrics={}, worker=worker)
        except ValueError as exc:
            require(str(exc) == "multi-file worker output differs from authoritative reconstruction",
                    "unexpected mismatch failure")
        else:
            raise RuntimeError("mismatched reconstruction accepted")
        require(not any(controls.iterdir()), "mismatch wrote seal files")
        try:
            trusted.StageLedger.seal_rebuilt(ledger, consumed, files, rebuild,
                                              start=start, metrics={}, worker=worker)
        except StopBeforeCommit:
            require(not (controls/"sealed").exists(), "unexpected result publication")
        else:
            if make_files is None:
                raise RuntimeError("did not stop before commit")
    stage = controls/".s2-seal-staging"
    if make_files is None:
        require(set(p.name for p in stage.iterdir()) == {*files, "sealed.json"}, "unexpected staging inventory")
    else:
        require(not stage.exists(), "seal staging remained after rename")
        stage = controls/"sealed"
        require(set(p.name for p in stage.iterdir()) == {*files, "sealed.json", "completion.json"},
                "unexpected renamed seal inventory")
        require(all(((controls if name == trusted.RESOURCE else stage)/name).stat().st_size == size
                    for name, size in sidecar_caps.items()), "seal sidecar cap not attained")
        measurements.phase("seal_renamed_verified", root, stage)
    shutil.rmtree(stage)
    for name in operational:
        (controls/name).unlink()
    require(not any(controls.iterdir()), "seal staging remained")
    require(disk_index(output, NAMES) == worker_index, "source changed")

    if make_files is not None:
        return
    for name, copies in (("diagnostic-evidence.json", 3), ("reporting-results.json", 1)):
        require(files[name].count(population) == copies*SLOTS
                and small_files[name].count(population) == copies
                and larger_files[name].count(population) == 2*copies, "wrong population multiplicity")
    return dict(population_array_bytes=len(population), population_rows=40*CYCLES, dense_slots=SLOTS,
                dense_slot_increments_bytes={name: len(larger_files[name])-len(small_files[name])
                    for name in ("diagnostic-evidence.json", "reporting-results.json")})


def negative_extraction(root):
    source, control = root/"bad-source", root/"bad-control"
    source.mkdir()
    control.mkdir()
    (source/"lost+found").mkdir()
    file = source/"first.json"
    write_private(file, canonical({"fixture": 1}))
    link = source/"second.json"
    link.symlink_to(file)
    names = ("first.json", "second.json")
    for error in ("unsafe stage result member", "linked stage member", "missing or extra stage output"):
        try:
            controller.read_outputs({"output": str(source)}, control, DirectoryDownload(source, names), names, True)
        except PermissionError as exc:
            require(str(exc) == error and not any(control.iterdir()), "negative extraction or cleanup")
        else:
            raise RuntimeError("invalid extraction accepted")
        if error == "unsafe stage result member":
            link.unlink()
            os.link(file, link)
        elif error == "linked stage member":
            link.unlink()
    shutil.rmtree(source)
    control.rmdir()


def worker(output):
    output.mkdir()
    (output/"lost+found").mkdir()
    start = monotonic_ns()
    _, files, _ = fixture(SLOTS)
    for name, raw in files.items():
        write_private(output/name, raw)
    # This sidecar is generated measurement data, not a physical worker receipt.
    measurement = dict(kind="generated-serializer-child", elapsed_ns=monotonic_ns()-start,
                       rss_hwm_bytes=rss(), science=artifact_index(files))
    files[trusted.SIDECAR] = canonical(measurement)
    write_private(output/trusted.SIDECAR, files[trusted.SIDECAR])
    sync_directory(output)
    print(canonical(dict(measurement, artifacts=artifact_index(files))).decode())


def main():
    pins = check_pins()
    start = monotonic_ns()
    base = Path("/tmp").resolve()
    recorder = Measurements(base)
    before = recorder.sample()
    recorder.thread.start()
    try:
        with TemporaryDirectory(prefix="fd001-v2-serialized-", dir=base) as temp:
            root = Path(temp)
            controls, output = root/"controller", root/"output"
            controls.mkdir()
            input_staging(root, controls, recorder)
            receipt = json.loads(subprocess.check_output(
                (sys.executable, "-B", __file__, "--serializer-child", output), timeout=120))
            recorder.phase("serialized_output", root, output)
            sizes_model = output_copies(root, output, controls, recorder, receipt["artifacts"])
            recorder.phase("staging_removed_source_verified", root)
            negative_extraction(root)
            recorder.phase("before_scratch_removal", root)
    finally:
        recorder.stop.set()
        recorder.thread.join()
    after = recorder.sample()
    require(not root.exists(), "scratch removal failed")
    samples = [before, *recorder.samples, *recorder.phases.values(), after]
    disk_min = min(p["available_bytes"] for p in samples)
    # Exact repeated JSON-array contribution, excluding field names and all other bytes.
    sizes_model["q32_7200_slots_array_bytes"] = 7200 * 4 * sizes_model["population_array_bytes"]
    sizes_model["dense_86880_slots_array_bytes"] = 86880 * 4 * sizes_model["population_array_bytes"]
    result = dict(schema="fd001-v2-generated-serialization-envelope-v1", source=BASE, source_pins=pins,
                  harness_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  python=sys.version.split()[0], elapsed_ns=monotonic_ns()-start, phases=recorder.phases,
                  serialized=receipt, dense_support=sizes_model, controller_rss_hwm_bytes=rss(),
                  max_scratch_allocated_bytes=max(p["scratch"]["allocated_bytes"] for p in recorder.phases.values()),
                  max_copy_allocated_bytes=max(recorder.phases[p]["copy"]["allocated_bytes"]
                      for p in ("detached_extraction_resident", "seal_staging_verified")),
                  local_host=dict(before=before, after=after, sample_count=len(samples),
                      min_available_bytes=disk_min, max_free_delta_bytes=before["available_bytes"]-disk_min,
                      min_memavailable_bytes=min(p["memavailable_bytes"] for p in samples),
                      max_workspace_cgroup_current_bytes=max(p["workspace_cgroup_current_bytes"] for p in samples),
                      cgroup_memory_max=Path("/sys/fs/cgroup/memory.max").read_text().strip(),
                      cgroup_cpu_max=Path("/sys/fs/cgroup/cpu.max").read_text().strip(),
                      affinity_cpus=sorted(os.sched_getaffinity(0)), fs_device=base.stat().st_dev),
                  target=dict(vcpus=4, memory_bytes=12*2**30, output_bytes=CAPACITY,
                              minimum_usable_reserve_bytes=RESERVE,
                              shared_filesystem_admission_bytes=3 * CAPACITY),
                  verified=["input staging copy and cleanup", "source bytes unchanged",
                            "extraction hashes and sizes equal", "rebuild byte equality",
                            "seal staging readback equal", "mismatched rebuild rejected before staging",
                            "symlink, hardlink and missing inventory rejected", "scratch removed"],
                  scope="local generated serializer and controller copies only; no guest, stage or external job")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--serializer-child":
        worker(Path(sys.argv[2]))
    else:
        require(len(sys.argv) == 1, "unexpected argument")
        main()
