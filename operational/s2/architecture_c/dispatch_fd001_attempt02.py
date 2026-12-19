"""Operate a single transient attempt02 watchdog under the shared lane."""
import os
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
        try:
            terminal["unit_wait"] = command([
                "systemd-run", "--quiet", "--wait", f"--unit={UNIT}",
                "-p", "User=iot", "-p", "Group=iot", "-p", "Slice=system.slice",
                "-p", "Type=exec", "-p", "Restart=no", "-p", "RuntimeMaxSec=2400s",
                "-p", "TimeoutStartSec=15s", "-p", "TimeoutStopSec=15s",
                "-p", "KillMode=control-group", "-p", "MemoryMax=5G", "-p", "CPUQuota=400%",
                "-p", "OOMPolicy=kill",
                "-p", "ExecStopPost=/usr/bin/timeout --kill-after=2s 12s " +
                " ".join(args) + " --cleanup-only", *args, "--run-once",
            ], 2450)
        finally:
            if terminal.get("unit_wait", {}).get("exit_code", 125) in (124, 125):
                terminal["stop"] = command(["systemctl", "stop", UNIT], 20)
            terminal["cleanup"] = command(["timeout", "--kill-after=2s", "12s", "runuser",
                                            "-u", "iot", "--", *args, "--cleanup-only"], 16)
            terminal["unit"] = command(["systemctl", "show", UNIT, "-p", "Result",
                                        "-p", "ActiveState", "-p", "ExecMainStatus",
                                        "-p", "ExecStopPost", "-p", "MainPID", "-p", "ControlGroup",
                                        "-p", "CPUUsageNSec", "-p", "MemoryPeak"], 15)
            terminal["journal"] = command(["journalctl", "--no-pager", "-u", UNIT,
                                           "-n", "200", "-o", "short-iso-precise"], 15)
            paths = [MEDIA / "base.qcow2"]
            paths.extend(p for p in (MEDIA / "fold0").iterdir()
                         if p.name in ("overlay.qcow2", "input.iso", "output.raw"))
            terminal["media_handles"] = command(["lsof", "-t", "--", *paths], 10)
            handles = terminal["media_handles"]
            no_handles = (handles["exit_code"] == 1 and not handles.get("stdout", "").strip()
                          and not handles.get("stderr", "").strip())
            unit = terminal["unit"]
            lines = unit.get("stdout", "").splitlines()
            terminal["exit_code"] = int(any(terminal.get(name, {}).get("exit_code", 1)
                                            for name in ("unit_wait", "cleanup", "unit", "journal"))
                                        or terminal.get("stop", {}).get("exit_code", 0) != 0
                                        or not no_handles or "MainPID=0" not in lines or "ControlGroup=" not in lines)
            durable_new(DEPLOY / "terminal-status.json", terminal)
        return terminal["exit_code"]


if __name__ == "__main__":
    raise SystemExit(dispatch(sys.argv[1]))
