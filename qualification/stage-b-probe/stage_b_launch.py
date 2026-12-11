"""Reviewed launch identities and kernel-authenticated channel helpers."""

import hashlib
import json
import os
from pathlib import Path
import re
import socket
import stat
import struct

CREDENTIALS = struct.Struct("=3i")
CAP_NET_ADMIN = 1 << 12
MEMBERS = {
    "stage_b_probe.py", "stage_b_collector.py", "stage_b_supervisor.py", "stage_b_launch.py",
    "stage_b_fixture", "stage_b_fixture.c", "README.md", "review.example.json",
}


def require(condition, reason):
    if not condition:
        raise RuntimeError(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def digest(value):
    return type(value) is str and re.fullmatch(r"[a-f0-9]{64}", value) is not None


def protected_path(path):
    """Require an exact root-owned path protected from the probe account."""
    require(path.is_absolute() and path.resolve(strict=True) == path, f"noncanonical path: {path}")
    for directory in path.parents:
        item = directory.lstat()
        require(stat.S_ISDIR(item.st_mode) and item.st_uid == 0 and not item.st_mode & 0o022
                and not os.access(directory, os.W_OK), f"mutable launch directory: {directory}")
    meta = path.lstat()
    require(stat.S_ISREG(meta.st_mode) and meta.st_uid == 0 and not meta.st_mode & 0o022
            and not os.access(path, os.W_OK), f"mutable or foreign launch file: {path}")
    return meta


def pinned_file(path, expected, *, executable=False):
    meta = protected_path(path)
    require(not executable or os.access(path, os.X_OK), f"not executable: {path}")
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    try:
        actual = os.fstat(fd)
        require((actual.st_dev, actual.st_ino) == (meta.st_dev, meta.st_ino)
                and digest(expected) and sha(os.pread(fd, actual.st_size, 0)) == expected,
                f"file identity or SHA-256 differs: {path}")
        return fd
    except BaseException:
        os.close(fd)
        raise


def manifest(scope, expected, *, immutable=True):
    path = scope / "SHA256SUMS"
    if immutable:
        protected_path(path)
    raw = path.read_bytes()
    require(digest(expected) and sha(raw) == expected, "bundle manifest differs from approved digest")
    checks = {}
    for line in raw.decode("ascii").splitlines():
        value, name = line.split("  ", 1)
        require(name in MEMBERS and name not in checks and digest(value), "unexpected manifest member")
        file = scope / name
        info = protected_path(file) if immutable else file.lstat()
        require(stat.S_ISREG(info.st_mode) and not info.st_mode & (stat.S_ISUID | stat.S_ISGID)
                and sha(file.read_bytes()) == value, f"foreign or changed bundle member: {name}")
        checks[name] = value
    require(set(checks) == MEMBERS, "missing bundle member")
    return checks


def launcher_argv(review, scope, review_sha):
    launch = review["collector_launcher"]
    require(set(launch) == {"path", "sha256", "policy_path", "policy_sha256"}
            and digest(launch["sha256"]) and digest(launch["policy_sha256"]), "missing exact operator launch policy")
    return [launch["path"], review["python_path"], "-I", "-S", str(scope/"stage_b_collector.py"), "0", review_sha]


def packet(peer, pid=None):
    raw, ancillary, flags, _ = peer.recvmsg(65536, socket.CMSG_SPACE(CREDENTIALS.size))
    require(raw and not flags & (socket.MSG_TRUNC | socket.MSG_CTRUNC), "peer lost or packet truncated")
    require(len(ancillary) == 1 and ancillary[0][:2] == (socket.SOL_SOCKET, socket.SCM_CREDENTIALS)
            and len(ancillary[0][2]) == CREDENTIALS.size, "missing kernel peer credentials")
    sender, uid, gid = CREDENTIALS.unpack(ancillary[0][2])
    require(uid == os.getuid() and gid == os.getgid() and sender > 1
            and (pid is None or sender == pid), "foreign channel sender")
    value = json.loads(raw)
    require(type(value) is dict, "malformed control packet")
    return value, sender


def collector_caps(status):
    require(all(int(status[field], 16) == CAP_NET_ADMIN for field in ("CapEff", "CapPrm", "CapBnd"))
            and all(int(status[field], 16) & ~CAP_NET_ADMIN == 0 for field in ("CapInh", "CapAmb"))
            and status["NoNewPrivs"].strip() == "1", "collector lacks exact single-capability context")
