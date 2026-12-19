"""Private identity, lane, and one-use records for the attempt02 candidate."""
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import time

DEPLOY = Path("/opt/fd001-v2-generated-smoke-attempt02")
ROOT = Path("/home/iot/fd001-v2-physical-generated-smoke-attempt02")
MEDIA = ROOT.with_name(ROOT.name + "-media")
UNIT = "fd001-v2-generated-smoke-attempt02.service"
LOCK = Path("/run/lock/fd001-v2-protected-lane.lock")
CLAIM = "smoke-attempt02.claim"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


@contextmanager
def shared_lane(path=LOCK):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    try:
        info = os.fstat(fd)
        current = path.lstat()
        if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size != 0
                or (info.st_uid, info.st_gid, stat.S_IMODE(info.st_mode)) != (0, 1000, 0o660)
                or (info.st_dev, info.st_ino) != (current.st_dev, current.st_ino)):
            raise PermissionError("wrong pre-existing shared lane")
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        current = path.lstat()
        if (info.st_dev, info.st_ino) != (current.st_dev, current.st_ino):
            raise PermissionError("shared lane moved during acquisition")
        yield info
    finally:
        os.close(fd)


def durable_new(path, value):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "w") as stream:
        json.dump(value, stream, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def verify_manifest(deployment, expected, lane):
    manifest = deployment / "reviewed.sha256"
    info = manifest.lstat()
    if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1
            or (info.st_uid, info.st_gid, stat.S_IMODE(info.st_mode)) != (0, 0, 0o444)
            or digest(manifest) != expected):
        raise PermissionError("attempt02 manifest differs from release")
    subprocess.run(["/usr/bin/sha256sum", "--strict", "--quiet", "--check", manifest],
                   check=True, timeout=180)
    binding = json.loads((deployment / "candidate-binding.json").read_bytes())
    if (binding["attempt"], binding["lock_device"], binding["lock_inode"]) != (
            "attempt02", lane.st_dev, lane.st_ino):
        raise PermissionError("shared lock identity differs from staging")
    for name, target in binding["links"].items():
        link = deployment / name
        if not link.is_symlink() or os.readlink(link) != target or not link.resolve().is_relative_to(deployment):
            raise PermissionError("attempt02 runtime link changed")


def claim_once(deployment, expected):
    durable_new(deployment / CLAIM, {"candidate": "attempt02", "unit": UNIT,
                                     "manifest_sha256": expected, "wall_time_ns": time.time_ns()})
