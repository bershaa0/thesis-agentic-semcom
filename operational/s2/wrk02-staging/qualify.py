#!/usr/bin/env python3
"""Verify the installed generated-only FD001 staging lane on Linux."""

import argparse
import json
from pathlib import Path
import subprocess
import time


ROOT = Path("/var/lib/fd001-v2-wrk02-staging")
PROGRAM = "/opt/fd001-v2-wrk02-staging/staging.py"


def cli(*args):
    child = subprocess.run(
        ["/usr/bin/python3", "-B", PROGRAM, *args], capture_output=True, text=True, timeout=18
    )
    if child.returncode:
        raise RuntimeError(child.stderr.strip() or child.stdout.strip())
    return json.loads(child.stdout)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def emit(check, data):
    print(json.dumps({"check": check, "data": data}, sort_keys=True), flush=True)


def wait_status(job, condition, message):
    deadline = time.monotonic() + 19
    while True:
        state = cli("status", job)
        if condition(state):
            return state
        if time.monotonic() >= deadline:
            emit("unexpected_state", state)
            raise RuntimeError(message)
        time.sleep(.15)


def submit(workload):
    request = cli("submit", workload)
    require(request["status"] == "submitted", "job was not admitted")
    return request["job"]


def running(job):
    state = wait_status(job, lambda s: s["systemd"]["ActiveState"] == "active"
                        and (ROOT / job / "grandchild.json").is_file(), "fixture did not start")
    policy = state["systemd"]
    require(policy["RuntimeMaxUSec"] == "40min" and policy["NRestarts"] == "0"
            and policy["Restart"] == "no" and policy["KillMode"] == "control-group"
            and policy["SendSIGKILL"] == "yes" and not policy["TriggeredBy"],
            "unexpected active systemd policy")
    return state


def gone(process):
    path = Path("/proc") / str(process["pid"]) / "stat"
    try:
        current = int(path.read_text().rsplit(")", 1)[1].split()[19])
    except FileNotFoundError:
        return True
    return current != process["start_ticks"]


def terminal(job, status, count):
    result = wait_status(job, lambda s: s["receipt"] is not None
                         and s["systemd"]["ActiveState"] in ("inactive", "failed"),
                         "expected a terminal service and durable receipt")
    receipt = result["receipt"]
    require(receipt["status"] == status and receipt["verified"] is True,
            f"unexpected receipt status {receipt['status']}")
    require(len(receipt["before"]) == count and not receipt["remaining_cgroup_members"]
            and not receipt["survivors"] and all(gone(p) for p in receipt["before"]),
            "fixture process clean-up could not be verified")
    require(len(result["receipt_sha256"]) == 64 and result["systemd"]["NRestarts"] == "0",
            "terminal receipt or retry count was invalid")
    return result


def normal(label):
    emit(label, terminal(submit("normal"), "succeeded", 1))


def short():
    normal("normal")
    job = submit("long")
    try:
        state = running(job)
        emit("cancel_running", state)
        overlap = cli("submit", "normal")
        require(overlap == {"status": "busy", "active_job": job}, "overlapping submission was admitted")
        emit("overlap_rejected", overlap)
    finally:
        cancel = cli("cancel", job)
        require(cancel["status"] == "cancel_requested", "fixture cancellation was not accepted")
        emit("explicit_cancel", cancel)
    result = terminal(job, "cancelled", 3)
    require(result["receipt"]["invocation_id"] == state["systemd"]["InvocationID"],
            "cancellation receipt came from another invocation")
    emit("cancel_terminal", result)
    normal("recovery_after_cancel")


def finish(job, dispatch_usec, invocation_id):
    result = terminal(job, "timeout", 3)
    receipt = result["receipt"]
    systemd = result["systemd"]
    start = int(systemd["ActiveEnterTimestampMonotonic"])
    elapsed = (receipt["cleanup_started"]["monotonic_usec"] - start) / 1_000_000
    require(receipt["invocation_id"] == invocation_id and start == dispatch_usec,
            "deadline receipt was not bound to the captured dispatch")
    require(receipt["service_result"] == systemd["Result"] == "timeout" and receipt["cancel"] is None
            and receipt["main_exit_code"] in ("killed", "dumped")
            and 2400 <= elapsed <= 2415, "expiry missed the 2,400-second dispatch deadline")
    emit("deadline_terminal", {"dispatch_to_cleanup_seconds": elapsed, **result})
    normal("recovery_after_timeout")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("short")
    commands.add_parser("start-deadline")
    end = commands.add_parser("finish-deadline")
    end.add_argument("job")
    end.add_argument("dispatch_usec", type=int)
    end.add_argument("invocation_id")
    args = parser.parse_args()
    if args.command == "short":
        short()
    elif args.command == "start-deadline":
        emit("deadline_running", running(submit("long")))
    else:
        finish(args.job, args.dispatch_usec, args.invocation_id)


if __name__ == "__main__":
    main()
