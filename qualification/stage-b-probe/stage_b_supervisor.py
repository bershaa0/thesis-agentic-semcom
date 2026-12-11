#!/usr/bin/env python3
"""Independent 120-second supervisor for the two fixed Stage B invocations."""

import time

# Include the remaining standard-library imports in the supervisor's budget.
START_NS = time.monotonic_ns()

import contextlib
import hashlib
import json
import os
from pathlib import Path
import platform
import runpy
import signal
import socket
import subprocess
import sys

SCOPE = Path(__file__).resolve().parent
CASES = ("normal", "leader-first")
COMMANDS = ("coordinator", "collector")
LIMIT_NS = 120_000_000_000


def now_ns():
    return time.monotonic_ns()


def require(condition, reason):
    if not condition:
        raise RuntimeError(reason)


def interrupt(signum, _frame):
    raise TimeoutError(f"supervisor interrupted by signal {signum}")


def sync_dir(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def store(path, content):
    with path.open("xb") as stream:
        stream.write((json.dumps(content, sort_keys=True, separators=(",", ":"))+"\n").encode())
        stream.flush()
        os.fsync(stream.fileno())
    sync_dir(path.parent)


def identity(path):
    info = path.stat()
    return {"path": str(path), "device": info.st_dev, "inode": info.st_ino}


def empty(path):
    return not any(p.is_dir() for p in path.iterdir()) and unpopulated(path)


def unpopulated(path):
    events = dict(line.split() for line in (path/"cgroup.events").read_text().splitlines())
    return (events.get("populated") == "0"
            and not (path/"cgroup.procs").read_text().strip()
            and not (path/"cgroup.threads").read_text().strip())


def cleanup_delegation(delegation, expected, nonce, run, *, recover):
    require(identity(delegation) == expected, "delegated root identity changed")
    journal = run/"evidence.jsonl"
    observed = {}
    if recover and journal.is_file():
        for line in journal.read_bytes().splitlines(keepends=True):
            if line.endswith(b"\n"):
                record = json.loads(line)
                if record.get("event") == "cgroup_created":
                    key = record["case"], record["role"]
                    require(key not in observed, "ambiguous disposable cgroup identity")
                    observed[key] = record["identity"]
    removed = []
    for case in CASES:
        parent = delegation/f"stageb-{nonce}-{case}"
        for role, path in (("child", parent/"work"), ("parent", parent)):
            if not os.path.lexists(path):
                continue
            require(recover and path.resolve(strict=True) == path
                    and observed.get((case, role)) == identity(path) and empty(path),
                    f"unverified or populated disposable cgroup: {path}")
            path.rmdir()
            removed.append(str(path))
    require(identity(delegation) == expected and empty(delegation), "delegation cleanup unverified")
    return {"verified_empty": True, "recovered_empty_groups": removed, "identity": expected}


def poll_all(children, until):
    while True:
        states = {name: proc.poll() for name, proc in children.items()}
        if all(code is not None for code in states.values()) or now_ns() >= until:
            return states
        time.sleep(0.01)


def stop_children(children, start):
    for name, child in children.items():
        if child.poll() is None:
            try:
                # The coordinator's session contains only its fixed ABI helper or
                # fixture. The approved collector launcher must exec in place.
                os.killpg(child.pid, signal.SIGTERM) if name == "coordinator" else child.terminate()
            except ProcessLookupError:
                pass
    poll_all(children, start + 113_000_000_000)
    for name, child in children.items():
        if child.poll() is None:
            try:
                os.killpg(child.pid, signal.SIGKILL) if name == "coordinator" else child.kill()
            except ProcessLookupError:
                pass
    return poll_all(children, start + 116_000_000_000)


def evidence_checks(run, exits, collector_pid, sha):
    require(exits == {"coordinator": 0, "collector": 0}, "both invocations must exit zero")
    report = json.loads((run/"result.json").read_bytes())
    raw = (run/"evidence.jsonl").read_bytes()
    require(report["schema"] == "stage-b-result-v2" and report["verdict"] == "PASS"
            and report["evidence_sha256"] == sha(raw)
            and [case["case"] for case in report["cases"]] == list(CASES), "missing or corrupt coordinator evidence")
    journal = [json.loads(line) for line in raw.splitlines()]
    cleanup = [row for row in journal if row["event"] == "cgroup_cleanup"]
    require([row["case"] for row in cleanup] == list(CASES)
            and all(row["parent_absent"] and row["child_absent"] and row["fixture_reaped"] for row in cleanup),
            "missing verified workload termination or cgroup cleanup")
    collector = [row for row in journal if row["event"] == "collector_cleanup"]
    require(len(collector) == 1 and collector[0]["pid"] == collector_pid
            and collector[0]["exit_observed_by_pidfd"], "missing collector termination evidence")
    records = [row["record"] for row in journal if row["event"] == "collector_record"]
    ack = [(row["sequence"], row["errno"]) for row in records if row["event"] == "netlink_ack"]
    require(ack == [(1, 0), (2, 0), (3, 0)] and any(r["event"] == "socket_removed" for r in records),
            "missing registration or socket removal evidence")
    peaks = [row for row in journal if row["event"] == "terminal_memory_acceptance"]
    require([row["case"] for row in peaks] == list(CASES)
            and all(row["parent_peak_bytes"] >= row["child_terminal_peak_bytes"] > 0 for row in peaks),
            "missing terminal memory acceptance")
    keys = ("case", "parent_peak_bytes", "child_terminal_peak_bytes")
    require(all(all(row[key] == case[key] for key in keys) for row, case in zip(peaks, report["cases"])),
            "terminal memory summary differs from journal")
    require(set(report["fixture_stderr"]) == {case + ".stderr" for case in CASES},
            "missing native stderr evidence")
    for name, pin in report["fixture_stderr"].items():
        data = (run/name).read_bytes()
        require(pin == {"sha256": sha(data), "size": len(data)}, "fixture stderr digest differs")
    return report


def persist_logs(output, sha):
    paths = [path for cmd in COMMANDS for suffix in ("stdout", "stderr")
             if (path := output/f"{cmd}.{suffix}").is_file()]
    if (output/"launch-binding.json").is_file():
        paths.append(output/"launch-binding.json")
    run = output/"run"
    paths.extend(run/name for name in ("result.json", "evidence.jsonl", *(c+".stderr" for c in CASES))
                 if (run/name).is_file())
    index = {}
    for path in paths:
        require(path.resolve(strict=True) == path, "foreign evidence path")
        with path.open("rb") as stream:
            raw = stream.read()
            os.fsync(stream.fileno())
        index[str(path.relative_to(output))] = {"size": len(raw), "sha256": sha(raw)}
    if run.is_dir():
        sync_dir(run)
    sync_dir(output)
    return index


def publish(output, result, finish, *, clock=now_ns, write=store):
    require(clock() < finish, "whole-probe deadline expired before persistence")
    path = output/"supervisor-result.json"
    require(not os.path.lexists(path), "supervisor result already exists")
    try:
        write(path, result)
        require(clock() < finish, "whole-probe deadline expired during final persistence")
    except BaseException:
        # An interrupted or late candidate is invalid, even if its fsync returned.
        if os.path.lexists(path):
            path.unlink()
            sync_dir(output)
        raise
    return 0 if result["verdict"] == "PASS" else 1


def main():
    start = START_NS
    finish = start + LIMIT_NS
    require(len(sys.argv) == 5 and sys.flags.isolated and sys.flags.no_site
            and sys.platform == "linux" and platform.machine() == "x86_64",
            "usage: pinned-python -I -S stage_b_supervisor.py MANIFEST_SHA256 REVIEW_SHA256 REVIEW_JSON NEW_OUTPUT_DIR")
    signal.signal(signal.SIGALRM, interrupt)
    signal.signal(signal.SIGTERM, interrupt)
    signal.setitimer(signal.ITIMER_REAL, max(0.001, (finish-now_ns())/1e9))
    os.umask(0o077)
    expected_manifest, review_sha, review_path, path = sys.argv[1:]
    output = Path(path)
    require(output.is_absolute() and output.parent.resolve(strict=True) == output.parent,
            "evidence directory must have an exact existing parent")
    output.mkdir(mode=0o700)
    sync_dir(output.parent)
    run = output/"run"
    children = {}
    errors = []
    def sha_bytes(raw):
        return hashlib.sha256(raw).hexdigest()
    result = {"schema": "stage-b-supervisor-result-v1", "start_monotonic_ns": start,
              "deadline_monotonic_ns": finish, "manifest_sha256": expected_manifest, "review_sha256": review_sha}
    delegation = expected = None
    nonce = os.urandom(6).hex()
    exits = {}
    output_index = {}
    with contextlib.ExitStack() as stack:
        try:
            # Bootstrap verification must use the exact SHA256SUMS already verified
            # by the operator. Load the helper only after its individual hash check.
            raw = (SCOPE/"SHA256SUMS").read_bytes()
            require(sha_bytes(raw) == expected_manifest, "unapproved manifest")
            candidates = [line.split("  ", 1)[0] for line in raw.decode().splitlines()
                          if line.endswith("  stage_b_launch.py")]
            require(candidates == [sha_bytes((SCOPE/"stage_b_launch.py").read_bytes())], "unapproved launch code")
            helpers = runpy.run_path(str(SCOPE/"stage_b_launch.py"))
            helpers["manifest"](SCOPE, expected_manifest)
            review_fd = helpers["pinned_file"](Path(review_path), review_sha)
            stack.callback(os.close, review_fd)
            review = json.loads(os.pread(review_fd, os.fstat(review_fd).st_size, 0))
            require(review.get("schema") == "stage-b-operator-review-v2", "wrong operator review schema")
            status = dict(line.split(":", 1) for line in Path("/proc/self/status").read_text().splitlines()
                          if ":" in line)
            require(os.getuid() == os.geteuid() == review["uid"] != 0
                    and os.getgid() == os.getegid() == review["gid"]
                    and not any(int(status[k], 16) for k in ("CapEff", "CapPrm", "CapInh", "CapAmb")),
                    "supervisor requires an ordinary unprivileged user")
            require(review["python_path"] == os.readlink("/proc/self/exe")
                    and sha_bytes(Path("/proc/self/exe").read_bytes()) == review["python_sha256"],
                    "supervisor did not use the fixed approved interpreter")
            namespaces = {key: os.readlink(f"/proc/self/ns/{key}")
                          for key in ("user", "pid", "pid_for_children", "net", "cgroup")}
            require(namespaces == review["namespaces"]
                    and Path("/proc/self/uid_map").read_text().split() == ["0", "0", "4294967295"]
                    and Path("/proc/sys/kernel/random/boot_id").read_text().strip() == review["boot_id"],
                    "supervisor boot or initial-host namespace binding differs")
            python_fd = helpers["pinned_file"](Path(review["python_path"]), review["python_sha256"], executable=True)
            stack.callback(os.close, python_fd)
            argv = helpers["launcher_argv"](review, SCOPE, review_sha)
            launch = review["collector_launcher"]
            launcher_fd = helpers["pinned_file"](Path(argv[0]), launch["sha256"], executable=True)
            stack.callback(os.close, launcher_fd)
            policy_fd = helpers["pinned_file"](Path(launch["policy_path"]), launch["policy_sha256"])
            stack.callback(os.close, policy_fd)
            candidate = Path(review["delegated_cgroup"])
            require(candidate.is_absolute() and candidate.resolve(strict=True) == candidate and empty(candidate),
                    "preapproved delegation must be exact and initially empty")
            delegation, expected = candidate, identity(candidate)
            result.update(launcher_argv=argv, launcher=launch, python_sha256=review["python_sha256"],
                          namespace_ids=review["namespaces"], boot_id=review["boot_id"], nonce=nonce)
            store(output/"launch-binding.json", result)
            streams = {cmd: [stack.enter_context((output/f"{cmd}.{suffix}").open("xb"))
                             for suffix in ("stdout", "stderr")] for cmd in COMMANDS}
            a, b = socket.socketpair(socket.AF_UNIX, socket.SOCK_SEQPACKET)
            with a, b:
                for peer in (a, b):
                    peer.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
                require(now_ns() < start + 100_000_000_000, "launch work window expired")
                env = {"LANG": "C", "LC_ALL": "C"}
                children["collector"] = subprocess.Popen(
                    argv, executable=f"/proc/self/fd/{launcher_fd}", pass_fds=(launcher_fd,),
                    stdin=b, stdout=streams["collector"][0], stderr=streams["collector"][1],
                    env=env, start_new_session=True,
                )
                pid = children["collector"].pid
                children["coordinator"] = subprocess.Popen(
                    [review["python_path"], "-I", "-S", str(SCOPE/"stage_b_probe.py"), expected_manifest,
                     review_sha, review_path, str(run), str(start), str(pid), nonce],
                    executable=f"/proc/self/fd/{python_fd}", pass_fds=(python_fd,), stdin=a,
                    stdout=streams["coordinator"][0], stderr=streams["coordinator"][1],
                    env=env, start_new_session=True,
                )
            exits = poll_all(children, start + 110_000_000_000)
            require(None not in exits.values(), "cooperative cleanup deadline expired")
            result["cleanup"] = cleanup_delegation(delegation, expected, nonce, run, recover=False)
            result["cases"] = evidence_checks(run, exits, pid, sha_bytes)["cases"]
        except BaseException as exc:
            errors.append(str(exc))
            try:
                exits = stop_children(children, start)
                require(None not in exits.values(), "supervised termination was not verified")
                if delegation is not None:
                    result["cleanup"] = cleanup_delegation(delegation, expected, nonce, run, recover=True)
            except BaseException as cleanup:
                errors.append(f"cleanup: {cleanup}")
        try:
            output_index = persist_logs(output, sha_bytes)
            if not errors:
                required = {f"{name}.{suffix}" for name in COMMANDS for suffix in ("stdout", "stderr")}
                required.update({"launch-binding.json", "run/result.json", "run/evidence.jsonl"})
                required.update(f"run/{case}.stderr" for case in CASES)
                require(set(output_index) == required, "missing durable evidence files")
        except BaseException as exc:
            errors.append(f"evidence persistence: {exc}")
    result.update(exits=exits, process_ids={name: process.pid for name, process in children.items()},
                  evidence=output_index, blockers=errors, persisted_inputs_monotonic_ns=now_ns(),
                  verdict="HOLD" if errors else "PASS")
    # Exit 0 is the completion witness after the final file and directory fsync.
    return publish(output, result, finish)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        sys.exit(f"supervisor HOLD: {exc}")
