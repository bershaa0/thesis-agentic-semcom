#!/usr/bin/env python3
"""Unprivileged Stage B coordinator and direct wait4 parent for both fixtures."""

from collections import Counter
import ctypes
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import select
import signal
import socket
import stat
import struct
import subprocess
import sys
import time

BLOCK = 32 * 1024**2
CLONE_INTO_CGROUP = 1 << 33
CLONE3_X86_64 = 435
CAP_NET_ADMIN = 1 << 12
LIBC = ctypes.CDLL(None, use_errno=True)
LIBC.syscall.restype = ctypes.c_long
FILES = ("cgroup.events", "cgroup.procs", "cgroup.threads", "cgroup.stat", "cpu.stat",
         "cpu.max", "memory.current", "memory.peak", "memory.stat", "memory.events",
         "memory.max", "memory.swap.current", "memory.swap.max")
SCOPE = Path(__file__).resolve().parent
ABI_FIELDS = {
    "ac_flag": (1, "B"), "ac_exitcode": (4, "I"), "ac_pid": (4, "I"), "ac_ppid": (4, "I"),
    "ac_uid": (4, "I"), "ac_gid": (4, "I"), "ac_btime64": (8, "Q"), "ac_tgid": (4, "I"),
    "ac_comm": (32, "32s"), "ac_exe_dev": (8, "Q"), "ac_exe_inode": (8, "Q"),
    "ac_utime": (8, "Q"), "ac_stime": (8, "Q"), "hiwater_rss": (8, "Q"),
}


def require(condition, reason):
    if not condition:
        raise RuntimeError(reason)


def json_bytes(record):
    return json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def fields(raw):
    return {key: value.strip() for key, value in (x.split(":", 1) for x in raw.splitlines() if ":" in x)}


def counters(raw):
    return {key: int(value) for key, value in (line.split() for line in raw.splitlines())}


def rss_kib(status, name):
    value, unit = status[name].split()
    require(unit == "kB", "unknown proc RSS unit")
    return int(value)


def ns_ids(pid="self"):
    return {name: os.readlink(f"/proc/{pid}/ns/{name}") for name in ("user", "pid", "pid_for_children", "net", "cgroup")}


def syncdir(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def write_private(path, raw):
    with path.open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    syncdir(path.parent)


class Journal:
    def __init__(self, path):
        self.path = path
        self.stream = (path/"evidence.jsonl").open("xb")
        syncdir(path)

    def put(self, event, **item):
        self.stream.write(json_bytes({"event": event, "monotonic_ns": time.monotonic_ns(),
                                      "realtime_ns": time.time_ns(), **item}) + b"\n")
        self.stream.flush()
        os.fsync(self.stream.fileno())

    def close(self):
        self.stream.close()
        syncdir(self.path)


class Deadline:
    def __init__(self):
        now = time.monotonic()
        self.finish, self.work = now + 120, now + 105

    def left(self, *, cleanup=False):
        result = (self.finish if cleanup else self.work) - time.monotonic()
        require(result > 0, "deadline expired")
        return result

    def read(self, source, *, cleanup=False, limit=None):
        delay = self.left(cleanup=cleanup)
        if limit is not None:
            delay = min(delay, limit)
        return bool(select.select([source], [], [], delay)[0])


def exact_dir(path, uid=None, mode=None):
    info = path.lstat()
    require(path.is_absolute() and path.resolve(strict=True) == path and stat.S_ISDIR(info.st_mode)
            and (uid is None or uid == info.st_uid)
            and (mode is None or stat.S_IMODE(info.st_mode) == mode), f"unsafe directory {path}")


def parse_review(path, review_sha256, journal):
    raw = path.read_bytes()
    require(re.fullmatch(r"[a-f0-9]{64}", review_sha256) and sha(raw) == review_sha256,
            "operator review digest differs from approved bytes")
    record = json.loads(raw)
    keys = {"schema", "kernel_release", "kernel_notes_sha256", "kernel_source_review_sha256",
            "rss_semantics", "boot_id", "namespaces", "python_sha256", "delegated_cgroup", "taskstats_version"}
    require(set(record) == keys and record["schema"] == "stage-b-operator-review-v1", "invalid review schema")
    require(record["rss_semantics"] in ("reviewed-terminal-group-rss", "unresolved")
            and all(isinstance(record[k], str) and re.fullmatch(r"[a-f0-9]{64}", record[k])
                    for k in ("kernel_source_review_sha256", "kernel_notes_sha256", "python_sha256")),
            "missing reviewed kernel or executable identity")
    kernel_notes = Path("/sys/kernel/notes").read_bytes()
    require(record["kernel_release"] == platform.release() and record["kernel_notes_sha256"] == sha(kernel_notes),
            "different running kernel from the reviewed build")
    boot_id = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
    require(record["boot_id"] == boot_id and record["namespaces"] == ns_ids(), "wrong boot/host namespaces")
    require(Path("/proc/self/uid_map").read_text().split() == ["0", "0", "4294967295"],
            "requires initial host user namespace mapping")
    interpreter = Path("/proc/self/exe")
    require(record["python_sha256"] == sha(interpreter.read_bytes()), "unapproved Python executable")
    status = Path("/proc/self/status").read_text()
    parsed = fields(status)
    require(os.getuid() == os.geteuid() != 0 and
            not any(int(parsed[key], 16) for key in ("CapEff", "CapPrm", "CapInh", "CapAmb")),
            "coordinator and workload must be unprivileged")
    journal.put("review", record=record, review_sha256=sha(raw), coordinator_status=status,
                uid_map=Path("/proc/self/uid_map").read_text(), machine=platform.machine())
    return record


def check_bundle(expected_manifest):
    built = {
        "stage_b_probe.py", "stage_b_collector.py", "stage_b_fixture", "stage_b_fixture.c",
        "README.md", "review.example.json",
    }
    raw = (SCOPE/"SHA256SUMS").read_bytes()
    require(re.fullmatch(r"[a-f0-9]{64}", expected_manifest) and sha(raw) == expected_manifest,
            "bundle manifest differs from the approved digest")
    checks = {}
    for line in raw.decode("ascii").splitlines():
        digest, name = line.split("  ", 1)
        require(name in built and name not in checks, "unexpected manifest member")
        file = SCOPE/name
        info = file.lstat()
        require(stat.S_ISREG(info.st_mode) and not info.st_mode & (stat.S_ISUID | stat.S_ISGID)
                and sha(file.read_bytes()) == digest, f"foreign or changed bundle member: {name}")
        checks[name] = digest
    require(set(checks) == built, "missing bundle member")
    return checks


def mount_binding(delegation):
    matches = []
    for line in Path("/proc/self/mountinfo").read_text().splitlines():
        left, right = line.split(" - ", 1)
        fields_ = left.split()
        where = Path(fields_[4])
        if delegation.is_relative_to(where):
            matches.append((len(where.parts), fields_, right, where))
    _, info, right, mount = max(matches, key=lambda row: row[0])
    require(right.split()[0] == "cgroup2" and info[3] == "/" and delegation != mount,
            "requires direct cgroup v2 mount and a predelegated subtree below it")
    return {"mount_id": int(info[0]), "filesystem": info[2], "path": str(mount)}


def identity_of(path):
    meta = path.stat()
    return {"device": meta.st_dev, "inode": meta.st_ino, "path": str(path)}


def proc_identity(pid, cgroup, mount, *, require_mm=True):
    path = Path(f"/proc/{pid}")
    raw_stat = (path/"stat").read_text()
    tail = raw_stat.rsplit(")", 1)[1].split()
    status = (path/"status").read_text()
    membership = (path/"cgroup").read_text()
    wanted = "/" + str(cgroup.relative_to(mount))
    require(membership.strip() == f"0::{wanted}", f"PID {pid} is outside the exact measured cgroup")
    output = {"pid": pid, "start_ticks": int(tail[19]), "state": tail[0],
              "stat_raw": raw_stat, "status_raw": status, "cgroup_raw": membership}
    if require_mm:
        require(tail[0] not in ("Z", "X"), "unexpected zombie while acquiring process identity")
        binary = (path/"exe").stat()
        output["exe"] = {"device": binary.st_dev, "inode": binary.st_ino}
    return output


def cgroup_tree(journal, case, point, parent, child, expected):
    observation = {}
    for name, grp in (("parent", parent), ("child", child)):
        if grp is not None:
            current = identity_of(grp)
            require(current == expected[name], "cgroup path or inode changed")
            observation[name] = {file: (grp/file).read_text() for file in FILES}
            for file in ("cpuset.cpus.effective", "cgroup.type", "cgroup.subtree_control"):
                item = grp/file
                if item.is_file():
                    observation[name][file] = item.read_text()
    journal.put("cgroup", case=case, point=point, raw=observation, identities=expected)
    return observation


def ids(raw, key):
    return {int(x) for x in raw[key].split()}


def in_group(snapshot, want):
    require(ids(snapshot["child"], "cgroup.threads") == want
            and not ids(snapshot["parent"], "cgroup.threads")
            and counters(snapshot["child"]["cgroup.events"])["populated"] == 1,
            "unexpected cgroup membership or foreign charge")


def live_mappings(pid, ranges, journal, case, point):
    raw = Path(f"/proc/{pid}/smaps").read_text()
    header = re.compile(r"^([0-9a-f]+)-([0-9a-f]+)\s+.*$", re.M)
    matches = list(header.finditer(raw))
    result = []
    for start, nbytes in ranges:
        group = [(index, item) for index, item in enumerate(matches)
                 if (int(item[1], 16), int(item[2], 16)) == (start, start + nbytes)]
        require(len(group) == 1, "touched mapping has no exact live VMA")
        index, item = group[0]
        section = raw[item.start():matches[index+1].start() if index+1 < len(matches) else len(raw)]
        # First line is a map header, and may contain a device-number colon.
        stats = fields("\n".join(section.splitlines()[1:]))
        pages = {name: rss_kib(stats, name) * 1024 for name in ("Rss", "Anonymous", "Private_Dirty", "Swap")}
        require(all(pages[key] >= nbytes for key in ("Rss", "Anonymous", "Private_Dirty"))
                and pages["Swap"] == 0, "independent proc smaps did not show all touched pages resident and dirty")
        result.append({"address": start, "bytes": nbytes, "verified_bytes": pages, "smaps_raw": section})
    rollup = Path(f"/proc/{pid}/smaps_rollup").read_text()
    total = rss_kib(fields("\n".join(rollup.splitlines()[1:])), "Rss")
    journal.put("resident_memory", case=case, point=point, tid=pid, mappings=result,
                rollup_raw=rollup, measured_rss_kib=total)
    return total


def limits(journal, delegation, mount):
    path = delegation
    values = {}
    while True:
        values[str(path)] = {name: (path/name).read_text() for name in (
            "cpu.max", "memory.max", "memory.high", "memory.swap.max", "cpuset.cpus.effective",
        ) if (path/name).is_file()}
        if path == mount:
            break
        path = path.parent
    journal.put("ancestor_limits", raw=values, unlimited_encoding="max; absent root values are absent")
    for row in values.values():
        for name in ("memory.max", "memory.high"):
            if name in row and row[name].strip() != "max":
                require(int(row[name]) >= 2 * BLOCK, f"effective ancestor {name} is below the explicit allocation")


class Peer:
    def __init__(self, listener, deadline, journal, review, abi, fixture, checks):
        self.deadline, self.journal = deadline, journal
        require(deadline.read(listener, limit=25), "approved collector did not connect")
        self.sock, _ = listener.accept()
        try:
            self.sock.settimeout(3)
            self.pid, uid, _ = struct.unpack("=3i", self.sock.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12))
            require(uid == os.getuid() and self.pid != os.getpid(), "foreign collector credentials")
            self.pidfd = os.pidfd_open(self.pid)
            self.records = []
            hello = {"deadline": deadline.finish, "namespaces": review["namespaces"], "boot_id": review["boot_id"],
                     "abi": abi, "coordinator": os.getpid(), "fixture": fixture}
            self.send(**hello)
            self.wait("registered")
            records = [r for r in self.records if r["event"] == "netlink_ack"]
            require([(r["sequence"], r["errno"]) for r in records] == [(1, 0), (2, 0)],
                    "missing discovery and registration ACKs")
            identity, = [r for r in self.records if r["event"] == "collector_identity"]
            require(identity["pid"] == self.pid and identity["boot_id"] == review["boot_id"]
                    and identity["namespaces"] == review["namespaces"]
                    and identity["uid_map"].split() == ["0", "0", "4294967295"]
                    and identity["python_sha256"] == review["python_sha256"]
                    and identity["script_sha256"] == checks["stage_b_collector.py"]
                    and identity["argv"] == [str(SCOPE/"stage_b_collector.py"), str(journal.path/"collector.sock")],
                    "wrong collector host or fixed program identity")
            caps = fields(identity["status"])
            require(all(int(caps[field], 16) == CAP_NET_ADMIN for field in ("CapEff", "CapPrm", "CapBnd"))
                    and caps["NoNewPrivs"] == "1", "collector lacks pinned single-capability context")
        except BaseException:
            self.sock.close()
            if hasattr(self, "pidfd"):
                try:
                    exited = self.deadline.read(self.pidfd, cleanup=True)
                    self.journal.put("preflight_collector_cleanup", pid=self.pid, exit_observed_by_pidfd=exited)
                    require(exited, "preflight collector exit unverified")
                finally:
                    os.close(self.pidfd)
            raise

    def send(self, **record):
        raw = json_bytes(record)
        require(self.sock.send(raw) == len(raw), "collector command truncated")

    def get(self):
        require(self.deadline.read(self.sock), "missing collector event")
        raw, _, flags, _ = self.sock.recvmsg(65536)
        require(raw and not flags & (socket.MSG_TRUNC | socket.MSG_CTRUNC), "collector died or evidence truncated")
        record = json.loads(raw)
        self.records.append(record)
        self.journal.put("collector_record", record=record)
        require(record["event"] != "collector_failed", f"collector failure: {record.get('error')}")
        return record

    def wait(self, name):
        while True:
            record = self.get()
            if record["event"] == name:
                return record

    def cleanup(self, orderly):
        try:
            if orderly:
                self.send(operation="stop")
                closed = self.wait("closed")
                require(closed["loss"] == 0 and any(r["event"] == "socket_removed" for r in self.records) and
                        [(r["sequence"], r["errno"]) for r in self.records if r["event"] == "netlink_ack"]
                        == [(1, 0), (2, 0), (3, 0)], "invalid deregistration or collector loss")
        finally:
            self.sock.close()
            try:
                require(self.deadline.read(self.pidfd, cleanup=True), "collector did not exit after socket close")
                self.journal.put("collector_cleanup", pid=self.pid, exit_observed_by_pidfd=True)
            finally:
                os.close(self.pidfd)


class DirectChild:
    def __init__(self, executable_fd, cgroup, case, deadline, journal):
        self.case, self.deadline, self.journal = case, deadline, journal
        self.pid = None
        self.pidfd = None
        self.buffer = b""
        stdin_r, self.stdin = os.pipe2(os.O_CLOEXEC)
        self.stdout, stdout_w = os.pipe2(os.O_CLOEXEC)
        cg_fd = os.open(cgroup, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC)
        stderr = os.open(journal.path/f"{case}.stderr", os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_CLOEXEC, 0o600)
        # struct clone_args, eleven u64 fields from the x86-64 Linux UAPI.
        args = (ctypes.c_uint64 * 11)(CLONE_INTO_CGROUP, 0, 0, 0, signal.SIGCHLD, 0, 0, 0, 0, 0, cg_fd)
        coordinator_pid = os.getpid()
        pid = LIBC.syscall(ctypes.c_long(CLONE3_X86_64), ctypes.byref(args), ctypes.sizeof(args))
        error = ctypes.get_errno()
        if pid == 0:
            try:
                os.dup2(stdin_r, 0)
                os.dup2(stdout_w, 1)
                os.dup2(stderr, 2)
                # PR_SET_PDEATHSIG and PR_SET_NO_NEW_PRIVS, with parent-race check.
                if (LIBC.prctl(1, signal.SIGKILL, 0, 0, 0) or os.getppid() != coordinator_pid
                        or LIBC.prctl(38, 1, 0, 0, 0)):
                    os._exit(125)
                os.execve(executable_fd, ("stage_b_fixture", case), {"LANG": "C", "LC_ALL": "C"})
            finally:
                os._exit(126)
        for fd in (stdin_r, stdout_w, cg_fd, stderr):
            os.close(fd)
        if pid < 0:
            self.close()
            raise OSError(error, "clone3(CLONE_INTO_CGROUP) unavailable or denied; no fallback")
        self.pid = pid
        try:
            self.pidfd = os.pidfd_open(pid)
        except BaseException:
            self.abort()
            self.close()
            raise

    def command(self, letter):
        self.deadline.left()
        os.write(self.stdin, letter.encode() + b"\n")
        self.journal.put("fixture_command", case=self.case, command=letter)

    def next(self, event):
        while b"\n" not in self.buffer:
            require(self.deadline.read(self.stdout, limit=10), "fixture handshake timed out")
            raw = os.read(self.stdout, 4096)
            require(raw and len(self.buffer) + len(raw) <= 8192, "fixture exited or sent malformed output")
            self.buffer += raw
        raw, self.buffer = self.buffer.split(b"\n", 1)
        self.journal.put("fixture_stdout", case=self.case, raw=raw.decode("ascii"))
        record = json.loads(raw)
        require(record["event"] == event, f"unexpected fixture handoff {record}")
        return record

    def reap(self, *, cleanup=False):
        while True:
            self.deadline.left(cleanup=cleanup)
            pid, status, usage = os.wait4(self.pid, os.WNOHANG)
            if pid:
                require(pid == self.pid, "foreign wait4 PID")
                self.pid = None
                record = {"pid": pid, "raw_status": status, "exit": os.waitstatus_to_exitcode(status),
                          "rusage": {key: getattr(usage, key) for key in dir(usage) if key.startswith("ru_")},
                          "user_usec": round(usage.ru_utime * 10**6), "system_usec": round(usage.ru_stime * 10**6),
                          "maxrss_kib": usage.ru_maxrss}
                self.journal.put("wait4", case=self.case, **record)
                return record
            time.sleep(0.01)

    def abort(self):
        if self.pid is not None:
            try:
                if self.pidfd is not None:
                    signal.pidfd_send_signal(self.pidfd, signal.SIGKILL)
                else:
                    # An unreaped direct child PID cannot have been reused.
                    os.kill(self.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            self.reap(cleanup=True)

    def close(self):
        for fd in (self.stdin, self.stdout, self.pidfd):
            if fd is not None:
                os.close(fd)


def decode_exit(record, abi, version):
    raw = bytes.fromhex(record["attribute_hex"])
    require(len(raw) >= 4, "short retained TASKSTATS attribute")
    size, kind = struct.unpack_from("=HH", raw)
    process = record["kind"]
    require(size == len(raw) and (kind & 0x3fff) == (4 if process == "pid" else 5),
            "mismatched retained TASKSTATS attribute")
    attrs = {}
    i = 4
    while i < len(raw):
        require(len(raw) - i >= 4, "short nested attribute")
        size, kind = struct.unpack_from("=HH", raw, i)
        kind &= 0x3fff
        require(4 <= size <= len(raw) - i and kind not in attrs, "bad nested TASKSTATS attribute")
        attrs[kind] = raw[i+4:i+size]
        i += (size + 3) & ~3
    which = 1 if process == "pid" else 2
    require(len(attrs.get(which, b"")) == 4 and struct.unpack("=I", attrs[which])[0] == record["id"]
            and 3 in attrs, "foreign retained TASKSTATS identity")
    stats = attrs[3]
    require(len(stats) == {12: 400, 13: 416, 14: 432}[version]
            and struct.unpack_from("=H", stats)[0] == version, "unreviewed installed TASKSTATS ABI")
    decoded = {key: struct.unpack_from("=" + fmt, stats, abi[key])[0] for key, (_, fmt) in ABI_FIELDS.items()}
    decoded["ac_comm"] = decoded["ac_comm"].split(b"\0", 1)[0].decode("ascii", "backslashreplace")
    return decoded


def expect_terminal(peer, case, case_ids, abi, review, wait, identities, journal, rss_floor, tolerance, page):
    peer.send(operation="drain")
    require(peer.wait("drained")["case"] == case, "collector drained the wrong case")
    exits = [r for r in peer.records if r["event"] == "exit" and r["case"] == case]
    decoded = [(item, decode_exit(item, abi, review["taskstats_version"])) for item in exits]
    journal.put("decoded_exits", case=case, observations=[{"kind": r["kind"], "id": r["id"], "received_ns":
                                                           r["received_ns"], "fields": d} for r, d in decoded])
    required = Counter({("pid", case_ids[0]): 1, ("pid", case_ids[1]): 1, ("tgid", case_ids[0]): 1})
    require(Counter((r["kind"], r["id"]) for r, _ in decoded) == required, "missing or ambiguous terminal TASKSTATS")
    boottime, = [int(x.split()[1]) for x in Path("/proc/stat").read_text().splitlines() if x.startswith("btime ")]
    hz = os.sysconf("SC_CLK_TCK")
    blockers = []
    per_thread = {}
    for wire, item in decoded:
        ident = wire["id"]
        if wire["kind"] == "pid":
            start = identities[ident]["start_ticks"]
            binary = identities[ident]["exe"]
            dev = item["ac_exe_dev"]  # Linux new_encode_dev, not userspace dev_t
            device = (os.major(binary["device"]), os.minor(binary["device"]))
            reported_device = ((dev >> 8) & 0xfff, (dev & 0xff) | ((dev >> 12) & 0xfff00))
            expected_name = "stageb-leader" if ident == case_ids[0] else "stageb-worker"
            require((item["ac_pid"], item["ac_tgid"], item["ac_ppid"], item["ac_uid"], item["ac_comm"])
                    == (ident, case_ids[0], os.getpid(), os.getuid(), expected_name)
                    and item["ac_exe_inode"] == binary["inode"] and reported_device == device
                    and abs(item["ac_btime64"] - (boottime + start//hz)) <= 2
                    and item["ac_exitcode"] == 0,
                    "stale or foreign TASKSTATS per-thread identity or unsuccessful task exit")
            per_thread[ident] = (wire, item)
        else:
            group_wire, group = wire, item
    last = case_ids[0] if case == "normal" else case_ids[1]
    require([pid for pid, (_, t) in per_thread.items() if t["ac_flag"] & 0x20] == [last],
            "TASKSTATS did not identify the expected last thread")
    require(group_wire["sequence"] == per_thread[last][0]["sequence"]
            and group_wire["header_hex"] == per_thread[last][0]["header_hex"]
            and (case == "normal" or (decoded[0][0]["kind"] == "pid" and decoded[0][0]["id"] != last)),
            "TGID aggregate does not bind to the terminal thread event")
    wait_cpu = wait["user_usec"] + wait["system_usec"]
    group_cpu = group["ac_utime"] + group["ac_stime"]
    thread_cpu = sum(item["ac_utime"] + item["ac_stime"] for _, item in per_thread.values())
    if not (wait_cpu >= 150000 and group_cpu > 0 and
            abs(group_cpu - wait_cpu) <= tolerance and abs(thread_cpu - wait_cpu) <= tolerance):
        blockers.append("terminal TGID CPU or independent thread CPU reduction did not reconcile with wait4")
    if group["hiwater_rss"] <= 0 or wait["maxrss_kib"] <= 0:
        blockers.append("missing or zero terminal group high-water RSS")
    elif (abs(group["hiwater_rss"] - wait["maxrss_kib"]) > page//1024
          or min(group["hiwater_rss"], wait["maxrss_kib"]) + page//1024 < rss_floor):
        blockers.append("terminal group high-water RSS did not reconcile with wait4 and verified resident floor")
    if review["rss_semantics"] != "reviewed-terminal-group-rss":
        blockers.append("installed kernel terminal TGID RSS semantics remain unauthenticated")
    journal.put("terminal_reconciliation", case=case, wait4_cpu_usec=wait_cpu, tgid_cpu_usec=group_cpu,
                thread_cpu_usec_separate_check=thread_cpu, tgid_maxrss_kib=group["hiwater_rss"],
                wait4_maxrss_kib=wait["maxrss_kib"], resident_floor_kib=rss_floor,
                cpu_granularity_usec=tolerance, rss_granularity_bytes=page, blockers=blockers)
    return blockers


def run_case(name, delegation, mount, nonce, binary, binary_meta, peer, abi, review, deadline, journal):
    parent = delegation/f"stageb-{nonce}-{name}"
    leaf = parent/"work"
    process = None
    own_parent = own_leaf = False
    expected = {}
    try:
        deadline.left()
        parent.mkdir()
        own_parent = True
        require((parent/"cgroup.procs").read_text().strip() == ""
                and {"cpu", "memory"} <= set((parent/"cgroup.controllers").read_text().split()),
                "fresh delegated parent lacks cpu and memory controllers")
        (parent/"cgroup.subtree_control").write_text("+cpu +memory\n")
        leaf.mkdir()
        own_leaf = True
        expected = {"parent": identity_of(parent), "child": identity_of(leaf)}
        baseline = cgroup_tree(journal, name, "empty-before-launch", parent, leaf, expected)
        for group in baseline.values():
            require(not ids(group, "cgroup.threads") and int(group["memory.peak"]) == 0
                    and int(group["memory.current"]) == 0 and counters(group["cpu.stat"])["usage_usec"] == 0
                    and not any(counters(group["memory.events"]).values())
                    and counters(group["cgroup.events"])["populated"] == 0,
                    "cgroup counter baseline was not fresh and empty")
        process = DirectChild(binary, leaf, name, deadline, journal)
        pid = process.pid
        ready = process.next("ready")
        tid, page = ready["tid"], ready["page"]
        require(ready["tgid"] == pid and tid != pid and page == os.sysconf("SC_PAGESIZE"),
                "unexpected native task identities or page size")
        initial = {p: proc_identity(p, leaf, mount) for p in (pid, tid)}
        for p, item in initial.items():
            status = fields(item["status_raw"])
            require(int(status["Tgid"]) == pid and int(status["PPid"]) == os.getpid()
                    and item["exe"] == binary_meta and int(status["CapEff"], 16) == 0,
                    "fixture is not the exact unprivileged child executable")
        journal.put("fixture_identities", case=name, process=initial, pidfd=True,
                    declared_allocation_max_bytes=2*BLOCK, page_bytes=page)
        peer.send(operation="track", case=name, ids=[pid])
        require(peer.wait("tracked")["ids"] == [pid], "collector did not bind fixture leader")
        peer.send(operation="track", case=name, ids=[pid, tid])
        require(peer.wait("tracked")["ids"] == [pid, tid], "collector did not bind fixture thread")
        # No fixture allocation or deliberate CPU work can start before both ACKs.
        before = cgroup_tree(journal, name, "alive-before-allocation", parent, leaf, expected)
        in_group(before, {pid, tid})
        rss_before = live_mappings(tid, [], journal, name, "alive-before-allocation")
        process.command("A")
        plateau = process.next("first")
        require(plateau["bytes"] == BLOCK and plateau["address"] > 0 and plateau["address"] % page == 0,
                "unexpected first allocation")
        ranges = [(plateau["address"], BLOCK)]
        first = cgroup_tree(journal, name, "first-plateau", parent, leaf, expected)
        in_group(first, {pid, tid})
        first_rss = live_mappings(tid, ranges, journal, name, "first-plateau")
        floor, final_live = first_rss, first

        if name == "leader-first":
            process.command("L")
            leader = peer.wait("exit")
            require((leader["case"], leader["kind"], leader["id"]) == (name, "pid", pid),
                    "leader did not exit ahead of the live worker")
            first_exit = decode_exit(leader, abi, review["taskstats_version"])
            require(not first_exit["ac_flag"] & 0x20, "leader exit was already terminal")
            end = time.monotonic() + 2
            while True:
                zombie = proc_identity(pid, leaf, mount, require_mm=False)
                require(zombie["start_ticks"] == initial[pid]["start_ticks"], "leader PID reused")
                if zombie["state"] == "Z":
                    break
                require(time.monotonic() < end, "leader never reached quiescent zombie state")
                deadline.left()
                time.sleep(0.01)
            live = proc_identity(tid, leaf, mount)
            require(live["start_ticks"] == initial[tid]["start_ticks"], "worker TID reused")
            journal.put("confirmed_leader_first", case=name, leader=zombie, worker=live)
            process.command("B")
            plateau = process.next("second")
            require(plateau["bytes"] == BLOCK and plateau["address"] > 0 and plateau["address"] % page == 0
                    and all(not (start <= plateau["address"] < start+n or
                                 plateau["address"] <= start < plateau["address"]+BLOCK) for start, n in ranges),
                    "overlapping or invalid second allocation")
            ranges.append((plateau["address"], BLOCK))
            floor = live_mappings(tid, ranges, journal, name, "after-leader-second-plateau")
            final_live = cgroup_tree(journal, name, "after-leader-second-plateau", parent, leaf, expected)
            threads = ids(final_live["child"], "cgroup.threads")
            require(threads in ({tid}, {pid, tid}), "wrong worker membership after leader exit")
            in_group(final_live, threads)
            require(floor - first_rss >= BLOCK//1024 - page//1024
                    and counters(final_live["child"]["cpu.stat"])["usage_usec"]
                    - counters(first["child"]["cpu.stat"])["usage_usec"] >= 100000,
                    "no verified RSS or CPU growth after leader exit")

        for observation, measured, touched in ((first, first_rss, BLOCK),
                                               (final_live, floor, len(ranges)*BLOCK)):
            require(measured >= touched//1024 and measured - rss_before >= (touched-page)//1024,
                    "process resident allocation delta not demonstrated")
            for side in ("parent", "child"):
                charge = int(observation[side]["memory.current"]) - int(before[side]["memory.current"])
                require(charge >= touched and int(observation[side]["memory.swap.current"]) == 0
                        and int(observation[side]["memory.peak"]) >= int(observation[side]["memory.current"]),
                        "cgroup charge or unswapped peak not demonstrated")
            journal.put("resident_charge_delta", case=name, touched_bytes=touched,
                        independent_rss_delta_kib=measured-rss_before,
                        parent_charge_delta_bytes=int(observation["parent"]["memory.current"])-int(before["parent"]["memory.current"]),
                        child_charge_delta_bytes=int(observation["child"]["memory.current"])-int(before["child"]["memory.current"]))

        process.command("R")
        process.next("released")
        for p in ({pid, tid} if name == "normal" else {tid}):
            alive = proc_identity(p, leaf, mount)
            require(alive["start_ticks"] == initial[p]["start_ticks"], "target identity changed")
            journal.put("live_highwater", case=name, identity=alive, status_kib_units=True)
        after_rss = live_mappings(tid, [], journal, name, "after-unmap")
        require(floor - after_rss >= (len(ranges)*BLOCK-page)//1024, "released resident allocation was not observed")
        released = cgroup_tree(journal, name, "after-unmap", parent, leaf, expected)
        for side in ("parent", "child"):
            require(int(released[side]["memory.current"]) < int(final_live[side]["memory.current"])
                    and int(released[side]["memory.peak"]) >= int(final_live[side]["memory.peak"]),
                    "peak did not persist across unmap")
        process.command("F")
        waited = process.reap()
        require(waited["exit"] == 0, "native fixture failed")
        require(deadline.read(process.pidfd, limit=1), "fixture exit was not observable by pidfd")
        terminal = cgroup_tree(journal, name, "terminal-before-child-removal", parent, leaf, expected)
        for side, group in terminal.items():
            require(not ids(group, "cgroup.threads") and counters(group["cgroup.events"])["populated"] == 0
                    and int(group["memory.peak"]) >= int(released[side]["memory.peak"])
                    and all(counters(group["memory.events"]).get(k, -1) == 0
                            for k in ("oom", "oom_kill", "max", "high")), "invalid terminal cgroup peak or OOM/limit event")
        tolerance = 2 * ((1_000_000 + os.sysconf("SC_CLK_TCK") - 1) // os.sysconf("SC_CLK_TCK")) + 2
        blockers = expect_terminal(peer, name, (pid, tid), abi, review, waited, initial, journal, floor, tolerance, page)
        require(identity_of(leaf) == expected["child"], "child cgroup inode changed before removal")
        leaf.rmdir()
        own_leaf = False
        retained = cgroup_tree(journal, name, "retained-after-child-removal", parent, None, expected)["parent"]
        time.sleep(0.05)
        again = cgroup_tree(journal, name, "retained-stable-readback", parent, None, expected)["parent"]
        require(not leaf.exists() and not ids(again, "cgroup.threads")
                and counters(again["cgroup.events"])["populated"] == 0
                and all(terminal["parent"][k] == retained[k] == again[k] for k in ("cpu.stat", "memory.peak")),
                "terminal CPU or memory peak was not stably retained after child removal")
        measured = counters(again["cpu.stat"])
        child_cpu = counters(terminal["child"]["cpu.stat"])["usage_usec"]
        wait_cpu = waited["user_usec"] + waited["system_usec"]
        require(abs(measured["usage_usec"] - child_cpu) <= tolerance
                and abs(measured["usage_usec"] - wait_cpu) <= tolerance
                and abs(measured["usage_usec"] - measured["user_usec"] - measured["system_usec"]) <= 2,
                "exclusive cgroup CPU counters do not reconcile")
        return {"case": name, "blockers": blockers, "wait4_maxrss_kib": waited["maxrss_kib"],
                "parent_peak_bytes": int(again["memory.peak"]), "parent_cpu_usec": measured["usage_usec"]}
    finally:
        if process is not None:
            try:
                process.abort()
            finally:
                process.close()
        if own_leaf:
            if "child" in expected:
                require(identity_of(leaf) == expected["child"], "child cleanup identity changed")
            require(counters((leaf/"cgroup.events").read_text())["populated"] == 0, "child cleanup still populated")
            leaf.rmdir()
        if own_parent:
            if "parent" in expected:
                require(identity_of(parent) == expected["parent"], "parent cleanup identity changed")
            parent.rmdir()
        require(not parent.exists() and not leaf.exists(), "cgroup cleanup unverified")
        journal.put("cgroup_cleanup", case=name, parent_absent=True, child_absent=True, fixture_reaped=True)


def bounded_interrupt(signum, frame):
    raise TimeoutError(f"probe interrupted by signal {signum}")


def main():
    deadline = Deadline()
    require(len(sys.argv) == 5 and platform.machine() == "x86_64" and sys.platform == "linux"
            and sys.flags.isolated and sys.flags.no_site,
            "usage: pinned-python -I -S stage_b_probe.py MANIFEST_SHA256 REVIEW_SHA256 REVIEW_JSON ABSOLUTE_NEW_EVIDENCE_DIR")
    os.umask(0o077)
    signal.signal(signal.SIGTERM, bounded_interrupt)
    signal.signal(signal.SIGALRM, bounded_interrupt)
    signal.setitimer(signal.ITIMER_REAL, 120)
    output = Path(sys.argv[4])
    exact_dir(output.parent)
    require(output.is_absolute() and output.name not in ("", ".", "..")
            and len(os.fsencode(output/"collector.sock")) < 108, "invalid private output path")
    output.mkdir(mode=0o700)
    exact_dir(output, os.getuid(), 0o700)
    syncdir(output.parent)
    journal = Journal(output)
    cases, problems = [], []
    binary = listener = peer = None
    rendezvous = output/"collector.sock"
    try:
        checks = check_bundle(sys.argv[1])
        journal.put("bundle", manifest_sha256=sys.argv[1], components=checks)
        review = parse_review(Path(sys.argv[3]), sys.argv[2], journal)
        require(type(review["taskstats_version"]) is int and review["taskstats_version"] in (12, 13, 14),
                "reviewed ABI version must be 12, 13, or 14")
        delegation = Path(review["delegated_cgroup"])
        exact_dir(delegation)
        mount_info = mount_binding(delegation)
        mount = Path(mount_info["path"])
        start_path = Path("/proc/self/cgroup").read_text().strip()
        require(start_path.startswith("0::/"), "coordinator lacks unified cgroup membership")
        coordinator_cgroup = mount / start_path.removeprefix("0::/")
        require(not coordinator_cgroup.is_relative_to(delegation), "coordinator is inside measured delegation")
        common = Path(os.path.commonpath((coordinator_cgroup, delegation)))
        require(common.is_relative_to(mount) and os.access(common/"cgroup.procs", os.W_OK)
                and {"cpu", "memory"} <= set((delegation/"cgroup.subtree_control").read_text().split())
                and os.access(delegation, os.W_OK | os.X_OK),
                "preexisting delegation or common-ancestor cgroup.procs write access unavailable")
        require(not (delegation/"cgroup.procs").read_text().strip()
                and counters((delegation/"cgroup.events").read_text())["populated"] == 0
                and not any(path.is_dir() for path in delegation.iterdir()),
                "delegation baseline has existing workloads or subgroups")
        journal.put("delegation", mount=mount_info, identity=identity_of(delegation),
                    coordinator_cgroup=start_path, common_ancestor=str(common))
        limits(journal, delegation, mount)
        require(os.statvfs(output).f_bavail * os.statvfs(output).f_frsize >= 8 * 1024**2, "insufficient private evidence space")
        binary = os.open(SCOPE/"stage_b_fixture", os.O_RDONLY|os.O_NOFOLLOW)
        meta = os.fstat(binary)
        binary_meta = {"device": meta.st_dev, "inode": meta.st_ino}
        require(sha(os.pread(binary, meta.st_size, 0)) == checks["stage_b_fixture"], "fixture changed after bundle check")
        # The --abi mode runs before any measured workload and does not create threads or allocations.
        abi_raw = subprocess.check_output([f"/proc/self/fd/{binary}", "--abi"], pass_fds=(binary,),
                                          env={"LC_ALL": "C"}, timeout=min(3, deadline.left()))
        abi = json.loads(abi_raw)
        require(abi["version"] == 14 and abi["size"] == 432
                and all(abi[key]+size <= 400 for key, (size, _) in ABI_FIELDS.items()), "bad reviewed ABI prefix")
        journal.put("abi", native_abi_raw=abi_raw.decode("ascii"), reviewed_version=review["taskstats_version"],
                    clk_tck=os.sysconf("SC_CLK_TCK"), explicit_touched_ceiling_bytes=2*BLOCK)
        listener = socket.socket(socket.AF_UNIX, socket.SOCK_SEQPACKET)
        listener.bind(str(rendezvous))
        listener.listen(1)
        print(f"READY {rendezvous}", flush=True)
        peer = Peer(listener, deadline, journal, review, abi, binary_meta, checks)
        nonce = os.urandom(6).hex()
        for case in ("normal", "leader-first"):
            result = run_case(case, delegation, mount, nonce, binary, binary_meta, peer, abi, review, deadline, journal)
            cases.append(result)
            problems.extend(f"{case}: {item}" for item in result["blockers"])
        observed = counters((delegation/"cgroup.events").read_text())
        require(observed["populated"] == 0 and not any(path.is_dir() for path in delegation.iterdir()),
                "delegated subtree not empty after both cases")
        journal.put("delegation_cleanup", identity=identity_of(delegation), unmodified_authority_root=True,
                    observed=observed)
    except BaseException as exc:
        problems.append(str(exc))
        journal.put("probe_error", error=repr(exc))
    finally:
        if peer is not None:
            try:
                peer.cleanup(orderly=len(cases) == 2)
            except BaseException as exc:
                problems.append(f"collector cleanup: {exc}")
                journal.put("cleanup_error", error=repr(exc))
        if listener is not None:
            listener.close()
            try:
                require(stat.S_ISSOCK(rendezvous.lstat().st_mode), "foreign rendezvous path during cleanup")
                rendezvous.unlink()
                syncdir(output)
                journal.put("socket_cleanup", socket_absent=not rendezvous.exists())
            except BaseException as exc:
                problems.append(f"socket cleanup: {exc}")
        if binary is not None:
            os.close(binary)
    if time.monotonic() >= deadline.finish:
        problems.append("whole-probe deadline expired")
    verdict = "PASS" if len(cases) == 2 and not problems else "HOLD"
    result = {"schema": "stage-b-result-v1", "verdict": verdict, "cases": cases, "blockers": problems,
              "elapsed_ns": round((time.monotonic() - (deadline.finish - 120)) * 1e9)}
    journal.put("verdict", **result)
    journal.close()
    result["evidence_sha256"] = sha((output/"evidence.jsonl").read_bytes())
    result["fixture_stderr"] = {p.name: {"sha256": sha(p.read_bytes()), "size": p.stat().st_size}
                                for p in sorted(output.glob("*.stderr"))}
    write_private(output/"result.json", json_bytes(result) + b"\n")
    print(json.dumps(result, sort_keys=True), flush=True)
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        sys.exit(f"preflight HOLD: {exc}")
