"""Operate a single transient attempt02 watchdog under the shared lane."""
import hashlib
import json
import os
from pathlib import Path
import stat
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fd001_attempt02 import CLAIM, DEPLOY, MEDIA, ROOT, UNIT, claim_once, durable_new, shared_lane, verify_manifest

ENV = {"PATH": "/usr/sbin:/usr/bin", "LC_ALL": "C"}


def command(args, seconds):
    started = time.monotonic_ns()
    record = {"argv": list(map(str, args))}
    try:
        reply = subprocess.run(args, timeout=seconds, capture_output=True, env=ENV)
        record.update(exit_code=reply.returncode, stdout=reply.stdout[-65536:].decode(errors="replace"),
                      stderr=reply.stderr[-16384:].decode(errors="replace"))
    except subprocess.TimeoutExpired as error:
        record.update(exit_code=124, stdout=(error.stdout or b"")[-65536:].decode(errors="replace"),
                      stderr=(error.stderr or b"")[-16384:].decode(errors="replace"))
    except OSError as error:
        record.update(exit_code=125, stderr=str(error))
    record["elapsed_ns"] = time.monotonic_ns() - started
    return record


UNIT_PROPERTIES = ("Id", "LoadState", "ActiveState", "SubState", "Result",
                   "ExecMainCode", "ExecMainStatus", "ExecStopPost", "MainPID", "ControlGroup")
CGROUP = Path("/sys/fs/cgroup/system.slice") / UNIT


def unit_success(receipt, cleanup_argv):
    if receipt["exit_code"] or receipt.get("stderr", "").strip():
        return False
    properties = {}
    for line in receipt.get("stdout", "").splitlines():
        key, sep, value = line.partition("=")
        if not sep or key not in UNIT_PROPERTIES or key in properties:
            return False
        properties[key] = value
    expected = dict(Id=UNIT, LoadState="loaded", ActiveState="inactive", SubState="dead",
                    Result="success", ExecMainCode="1", ExecMainStatus="0",
                    MainPID="0", ControlGroup="")
    post = properties.pop("ExecStopPost", "")
    return properties == expected and re.fullmatch(
        r"\{ path=/usr/bin/timeout ; argv\[\]=" + re.escape(" ".join(cleanup_argv)) +
        r" ; ignore_errors=no ; start_time=\[[^\]\n]+\] ; stop_time=\[[^\]\n]+\]"
        r" ; pid=[1-9][0-9]* ; code=exited ; status=0 \}", post) is not None


def strict_json(raw):
    def pairs(items):
        result = dict(items)
        if len(result) != len(items):
            raise ValueError("duplicate receipt key")
        return result

    def reject_constant(value):
        raise ValueError(f"invalid JSON constant: {value}")

    return json.loads(raw, object_pairs_hook=pairs, parse_constant=reject_constant)


def cleanup_success(receipt):
    try:
        return (receipt["exit_code"] == 0 and not receipt.get("stderr", "").strip()
                and strict_json(receipt.get("stdout", "")) == {"cleanup": "PASS", "pending": []})
    except ValueError:
        return False


def evidence(path, uid, limit=32 * 2**20):
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as stream:
        info = os.fstat(stream.fileno())
        if (not stat.S_ISREG(info.st_mode) or info.st_uid != uid or info.st_nlink != 1
                or info.st_mode & 0o077 or info.st_size > limit):
            raise ValueError(f"unsafe terminal evidence {path.name}")
        raw = stream.read(limit + 1)
    if len(raw) != info.st_size:
        raise ValueError(f"changed terminal evidence {path.name}")
    return raw, strict_json(raw)


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     allow_nan=False, separators=(",", ":")).encode()).hexdigest()


def lifecycle_receipt(expected):
    folder = ROOT / "fold0"
    if os.path.lexists(folder / "runner-failure.json"):
        raise ValueError("runner failure receipt exists")
    raw, result = evidence(folder / "generated-lifecycle-result.json", 1000)
    _, launch = evidence(folder / "smoke-launch.json", 1000, 65536)
    _, intent = evidence(folder / "media-acl-intent.json", 1000, 65536)
    _, restored = evidence(folder / "media-acl-restored.json", 1000, 65536)
    _, claim = evidence(DEPLOY / CLAIM, 0, 4096)
    binding = strict_json((DEPLOY / "candidate-binding.json").read_bytes())
    common = dict(candidate="attempt02", unit=UNIT)
    if (any(claim.get(k) != v or result.get(k) != v for k, v in common.items())
            or claim["manifest_sha256"] != expected or result["reviewed_manifest_sha256"] != expected
            or result["schema"] != "fd001-v2-generated-full-lifecycle-v1" or result["status"] != "PASS"
            or result["host"] != "rancher-server" or (result["uid"], result["gid"]) != (1000, 1000)):
        raise ValueError("wrong lifecycle result or claim identity")
    descriptor = launch["descriptor"]
    scope = fingerprint(descriptor)
    identities = {"base_hash": ("base_sha256", "master"),
                  "code": ("source_code_sha256", "source"),
                  "runtime": ("runtime_sha256", "runtime"),
                  "platform": ("platform_sha256", "platform")}
    for d, (r, b) in identities.items():
        if descriptor[d] != binding[b] or result[r] != binding[b] or not re.fullmatch(r"[a-f0-9]{64}", binding[b]):
            raise ValueError(f"lifecycle identity mismatch: {d}")
    if (result["source_manifest_sha256"] != binding["source"]
            or result["descriptor_scope"] != scope or launch["scope"] != scope
            or descriptor["fold"] != 0 or descriptor["name"] != "s1c-fd001-v2-generated-attempt02"
            or (descriptor["vcpus"], descriptor["memory"], descriptor["output_bytes"]) != (4, 12288, 32 * 2**30)
            or not re.fullmatch(r"[a-f0-9]{64}", launch["iso"])
            or intent["sha256"] != fingerprint(intent["payload"])
            or intent["payload"]["descriptor"] != scope or intent["payload"]["scope"] != scope
            or intent["payload"]["immutable"] != {"base": binding["master"], "input": launch["iso"]}
            or restored != {"intent": fingerprint(intent)}
            or result["cleanup"] != {"active_thesis_guest": [], "pending_media": [],
                                     "acl_restored": restored}
            or result["boundaries"]["generated_only"] is not True
            or result["boundaries"]["protected_data"] is not False
            or result["boundaries"]["shift_or_test_executed"] is not False
            or set(result["worker"]["output_index"]) != {"probe.bin"}):
        raise ValueError("lifecycle launch, workload, or restoration evidence mismatch")
    return {"sha256": hashlib.sha256(raw).hexdigest(), "scope": scope}


def absent(path):
    try:
        path.lstat()
    except FileNotFoundError:
        return True
    return False


def terminal_success(terminal):
    return (terminal["unit_wait"]["exit_code"] == 0 and terminal["initial_unit_success"]
            and terminal["initial_cgroup_absent"] and "stop" not in terminal
            and terminal["final_unit_success"] and cleanup_success(terminal["cleanup"])
            and terminal["cgroup_absent"] and terminal["media_handles_absent"]
            and terminal["media_inventory_complete"]
            and terminal["journal"]["exit_code"] == 0 and "lifecycle" in terminal)


def dispatch(expected):
    if (os.geteuid() != 0 or os.uname().nodename != "rancher-server"
            or DEPLOY.resolve() != DEPLOY or not re.fullmatch(r"[a-f0-9]{64}", expected)):
        raise PermissionError("wrong attempt02 deployment or manifest argument")
    with shared_lane() as lane:
        if os.path.lexists(DEPLOY / CLAIM) or os.path.lexists(DEPLOY / "terminal-status.json"):
            raise PermissionError("attempt02 already used")
        verify_manifest(DEPLOY, expected, lane)
        state = command(["systemctl", "show", UNIT, "-p", "LoadState", "--value"], 15)
        if state["exit_code"] or state.get("stdout", "").strip() != "not-found":
            raise PermissionError("attempt02 unit already exists or could not be checked")
        python = DEPLOY / "venv/bin/python3.13"
        runner = DEPLOY / "run_fd001_v2_generated_lifecycle.py"
        args = [str(x) for x in (python, "-IB", runner, "--root", ROOT, "--code-root",
                                 DEPLOY / "source", "--python", python)]
        preflight = command(["runuser", "-u", "iot", "--", *args, "--preflight-only"], 180)
        if preflight["exit_code"]:
            print(preflight, file=sys.stderr)
            return 1
        claim_once(DEPLOY, expected)
        terminal = {"candidate": "attempt02", "manifest_sha256": expected, "preflight": preflight}
        cleanup_argv = ["/usr/bin/timeout", "--kill-after=2s", "12s", *args, "--cleanup-only"]
        unit_query = ["systemctl", "show", UNIT]
        for prop in UNIT_PROPERTIES:
            unit_query.extend(("-p", prop))
        try:
            terminal["unit_wait"] = command([
                "systemd-run", "--quiet", "--wait", f"--unit={UNIT}",
                "-p", "User=iot", "-p", "Group=iot", "-p", "Slice=system.slice",
                "-p", "Type=exec", "-p", "Restart=no", "-p", "RuntimeMaxSec=2400s",
                "-p", "TimeoutStartSec=15s", "-p", "TimeoutStopSec=15s",
                "-p", "KillMode=control-group", "-p", "MemoryMax=5G", "-p", "CPUQuota=400%",
                "-p", "OOMPolicy=kill",
                "-p", "ExecStopPost=" + " ".join(cleanup_argv),
                f"--setenv=FD001_ATTEMPT02_MANIFEST={expected}", *args, "--run-once",
            ], 2450)
        finally:
            terminal["exit_code"] = 1
            try:
                terminal["initial_unit"] = command(unit_query, 15)
                terminal["initial_unit_success"] = unit_success(terminal["initial_unit"], cleanup_argv)
                terminal["initial_cgroup_absent"] = absent(CGROUP)
                if (terminal.get("unit_wait", {}).get("exit_code", 125) != 0
                        or not terminal["initial_unit_success"] or not terminal["initial_cgroup_absent"]):
                    terminal["stop"] = command(["systemctl", "stop", UNIT], 20)
                terminal["cleanup"] = command(["timeout", "--kill-after=2s", "12s", "runuser",
                                               "-u", "iot", "--", *args, "--cleanup-only"], 16)
                terminal["unit"] = command(unit_query, 15)
                terminal["final_unit_success"] = unit_success(terminal["unit"], cleanup_argv)
                terminal["journal"] = command(["journalctl", "--no-pager", "-u", UNIT,
                                               "-n", "200", "-o", "short-iso-precise"], 15)
                paths = [MEDIA / "base.qcow2"]
                paths.extend(p for p in (MEDIA / "fold0").iterdir()
                             if p.name in ("overlay.qcow2", "input.iso", "output.raw"))
                handles = command(["lsof", "-t", "--", *paths], 10)
                terminal["media_handles"] = handles
                terminal["media_inventory_complete"] = {p.name for p in paths} == {
                    "base.qcow2", "overlay.qcow2", "input.iso", "output.raw"}
                terminal["media_handles_absent"] = (
                    handles["exit_code"] == 1 and not handles.get("stdout", "").strip()
                    and not handles.get("stderr", "").strip())
                terminal["cgroup_absent"] = absent(CGROUP)
                if terminal["initial_unit_success"] and terminal["final_unit_success"]:
                    terminal["lifecycle"] = lifecycle_receipt(expected)
                terminal["exit_code"] = int(not terminal_success(terminal))
            except (OSError, ValueError, KeyError, TypeError) as error:
                terminal["reconciliation_error"] = f"{type(error).__name__}: {error}"
            finally:
                durable_new(DEPLOY / "terminal-status.json", terminal)
        return terminal["exit_code"]


if __name__ == "__main__":
    raise SystemExit(dispatch(sys.argv[1]))
