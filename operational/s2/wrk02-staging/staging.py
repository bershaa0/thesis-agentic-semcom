#!/usr/bin/env python3
"""Root-operated FD001 V2 scheduler for generated staging jobs."""

import argparse
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import tempfile
import time
import uuid


ROOT = Path("/var/lib/fd001-v2-wrk02-staging")
PREFIX = "fd001-v2-wrk02-staging"
UNIT_FILE = Path(f"/etc/systemd/system/{PREFIX}@.service")
SLOT = ROOT / "active.json"
PROCESS_ROLES = ("main", "child", "grandchild")
DEADLINE_SECONDS = 2400


def save(path, value):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as handle:
        temp = Path(handle.name)
        try:
            json.dump(value, handle, sort_keys=True)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
            os.replace(temp, path)
            sync_directory(path.parent)
        finally:
            temp.unlink(missing_ok=True)


def sync_directory(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def load(path):
    return json.loads(path.read_text())


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def now():
    return {"monotonic_usec": time.monotonic_ns() // 1000, "wall_ns": time.time_ns()}


@contextmanager
def locked():
    with (ROOT / "lane.lock").open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def unit_name(job):
    return f"{PREFIX}@{job}.service"


def control(*args):
    return subprocess.run(
        ["/usr/bin/systemctl", *args], check=True, capture_output=True, text=True, timeout=15
    ).stdout


def show(job):
    properties = (
        "ActiveState", "SubState", "MainPID", "ControlGroup", "InvocationID",
        "RuntimeMaxUSec", "Restart", "NRestarts", "KillMode", "SendSIGKILL",
        "Result", "ActiveEnterTimestampMonotonic", "ExecMainStartTimestampMonotonic",
        "InactiveEnterTimestampMonotonic", "TriggeredBy", "Slice",
    )
    return dict(line.split("=", 1) for line in control(
        "show", unit_name(job), *(item for key in properties for item in ("-p", key))
    ).splitlines())


def submit(workload):
    with locked():
        if SLOT.exists():
            return {"status": "busy", "active_job": load(SLOT)["job"]}
        job = uuid.uuid4().hex
        directory = ROOT / job
        directory.mkdir(mode=0o700)
        sync_directory(ROOT)
        request = {
            "job": job, "unit": unit_name(job), "workload": workload,
            "deadline_seconds": DEADLINE_SECONDS, "submitted": now(),
            "revision": {"program_sha256": sha256(Path(__file__)), "unit_sha256": sha256(UNIT_FILE)},
        }
        save(directory / "request.json", request)
        save(SLOT, {"job": job})
        # A dispatch error leaves the reservation intact for operator inspection.
        control("start", unit_name(job))
        return {**request, "status": "submitted"}


def cancel(job, directory):
    with locked():
        if not SLOT.exists() or load(SLOT)["job"] != job:
            return {"status": "not_active", "job": job}
        if (directory / "cancel.json").exists():
            return {"status": "cancel_already_requested", "job": job}
        props = show(job)
        if props["ActiveState"] != "active":
            return {"status": "terminalizing", "job": job}
        save(directory / "cancel.json", {"requested": now(), "invocation_id": props["InvocationID"]})
        try:
            control("stop", "--no-block", unit_name(job))
        except subprocess.CalledProcessError:
            (directory / "cancel.json").unlink()
            sync_directory(directory)
            raise
        return {"status": "cancel_requested", "job": job}


def identity(pid):
    try:
        stat = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
    except FileNotFoundError:
        return None
    return {"pid": pid, "start_ticks": int(stat[19]), "state": stat[0]}


def cgroup_for(job):
    relative = f"/system.slice/{unit_name(job)}"
    if Path("/proc/self/cgroup").read_text().strip() != f"0::{relative}":
        raise RuntimeError("unexpected execution cgroup")
    return relative


def worker(job, directory, role):
    cgroup = cgroup_for(job)
    invocation = os.environ["INVOCATION_ID"]
    record = {
        **identity(os.getpid()), "ppid": os.getppid(), "pgid": os.getpgrp(),
        "role": role, "cgroup": cgroup, "invocation_id": invocation, "observed": now(),
    }
    if role == "main":
        request = load(directory / "request.json")
        if request["revision"] != {"program_sha256": sha256(Path(__file__)),
                                   "unit_sha256": sha256(UNIT_FILE)}:
            raise RuntimeError("staging revision mismatch")
        if request["workload"] == "normal":
            save(directory / "main.json", record)
            save(directory / "completed.json", now())
            return
    else:
        # Force systemd to exercise group-wide SIGKILL after its stop grace.
        signal.signal(signal.SIGTERM, signal.SIG_IGN)

    save(directory / f"{role}.json", record)
    if role == "grandchild":
        time.sleep(DEADLINE_SECONDS + 30)
        return
    child = {"main": "child", "child": "grandchild"}[role]
    subprocess.run([sys.executable, __file__, "worker", job, child], check=True,
                   timeout=DEADLINE_SECONDS + 40)


def remaining(cgroup, recorded):
    own_pid = os.getpid()
    path = Path("/sys/fs/cgroup") / cgroup.lstrip("/") / "cgroup.procs"
    members = sorted(int(pid) for pid in path.read_text().split() if int(pid) != own_pid)
    survivors = []
    for before in recorded:
        after = identity(before["pid"])
        if after and after["start_ticks"] == before["start_ticks"]:
            survivors.append(after)
    return members, survivors


def kill_members(cgroup, members):
    signalled = []
    for pid in members:
        try:
            pidfd = os.pidfd_open(pid)
        except ProcessLookupError:
            continue
        try:
            if Path(f"/proc/{pid}/cgroup").read_text().strip() == f"0::{cgroup}":
                signal.pidfd_send_signal(pidfd, signal.SIGKILL)
                signalled.append(pid)
        except (FileNotFoundError, ProcessLookupError):
            pass
        finally:
            os.close(pidfd)
    return signalled


def cleanup(job, directory):
    observed = now()
    cgroup = cgroup_for(job)
    invocation = os.environ["INVOCATION_ID"]
    with locked():
        if load(SLOT)["job"] != job:
            raise RuntimeError("cleanup does not own the active reservation")
        request = load(directory / "request.json")
        before = [load(directory / f"{role}.json") for role in PROCESS_ROLES
                  if (directory / f"{role}.json").exists()]
        if any(record["invocation_id"] != invocation or record["cgroup"] != cgroup
               for record in before):
            raise RuntimeError("process identity does not match the service invocation")
        signalled = set()
        for _ in range(50):
            members, survivors = remaining(cgroup, before)
            if not (members or survivors):
                break
            signalled.update(kill_members(cgroup, members))
            time.sleep(.1)
        members, survivors = remaining(cgroup, before)
        cancellation = directory / "cancel.json"
        requested = load(cancellation) if cancellation.exists() else None
        if requested and requested["invocation_id"] != invocation:
            raise RuntimeError("cancel request belongs to a different invocation")
        result = os.environ["SERVICE_RESULT"]
        if result == "timeout":
            status = "timeout"
        elif (directory / "completed.json").exists() and result == "success":
            status = "succeeded"
        elif requested:
            status = "cancelled"
        else:
            status = "failed"
        verified = not (members or survivors)
        receipt = {
            "schema": "fd001-v2-wrk02-staging-receipt-v1", "request": request,
            "request_sha256": sha256(directory / "request.json"),
            "invocation_id": invocation, "cgroup": cgroup, "status": status,
            "service_result": result, "main_exit_code": os.environ.get("EXIT_CODE"),
            "main_exit_status": os.environ.get("EXIT_STATUS"), "cancel": requested,
            "cleanup_started": observed, "cleanup_finished": now(), "before": before,
            "signalled_cgroup_members": sorted(signalled),
            "remaining_cgroup_members": members, "survivors": survivors, "verified": verified,
        }
        save(directory / "receipt.json", receipt)
        if not verified:
            raise RuntimeError("cleanup incomplete; admission remains blocked")
        SLOT.unlink()
        sync_directory(ROOT)
        print(json.dumps({"job": job, "status": status,
                          "receipt_sha256": sha256(directory / "receipt.json")}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("submit").add_argument("workload", choices=("normal", "long"))
    for name in ("cancel", "status", "worker", "cleanup"):
        command = commands.add_parser(name)
        command.add_argument("job")
        if name == "worker":
            command.add_argument("role", choices=PROCESS_ROLES)
    args = parser.parse_args()
    if os.geteuid() != 0:
        parser.error("this staging lane requires the authorized root operator")
    if args.command == "submit":
        result = submit(args.workload)
    else:
        if not re.fullmatch(r"[a-f0-9]{32}", args.job):
            parser.error("invalid staging job ID")
        directory = ROOT / args.job
        if args.command == "cancel":
            result = cancel(args.job, directory)
        elif args.command == "status":
            path = directory / "receipt.json"
            result = {"systemd": show(args.job), "request": load(directory / "request.json"),
                      "receipt": load(path) if path.exists() else None,
                      "receipt_sha256": sha256(path) if path.exists() else None}
        elif args.command == "worker":
            return worker(args.job, directory, args.role)
        else:
            return cleanup(args.job, directory)
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
