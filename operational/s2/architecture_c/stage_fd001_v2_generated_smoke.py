"""Stage the reviewed generated runner without allocating output or starting a guest."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys

DEPLOY = Path("/opt/fd001-v2-generated-smoke")
ROOT = Path("/home/iot/fd001-v2-physical-generated-smoke")
MEDIA = ROOT.with_name(ROOT.name + "-media")
MASTER = Path("/var/lib/libvirt/images/fd001-v2-architecture-c/fd001-v2-worker-candidate.qcow2")
BASE = "dc1f6002cb6c0d97d52a99231cf9628f2def1429db1c5b3ae208cc34eae65d3c"
STAGING = Path("/tmp/fd001-v2-offline-runtime-gs778fr_")
PAYLOAD = "8e8daeb48c1d3e527aa8900f65963debb1e1e30b6caf505ec1dee16d7f9199b3"
TOOLS = dict(virsh="/usr/bin/virsh", qemu_img="/usr/bin/qemu-img",
             mkfs_ext4="/usr/sbin/mkfs.ext4", guestfish="/usr/bin/guestfish",
             xorriso="/usr/bin/xorriso", getfacl="/usr/bin/getfacl", setfacl="/usr/bin/setfacl")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def require(value):
    if not value:
        raise PermissionError("generated smoke staging prerequisite failed")


def write(path, data):
    path.write_text(json.dumps(data, sort_keys=True, separators=(",", ":")))
    path.chmod(0o444)


def build_guestfish_appliance(deploy, shim):
    version = "7.0.0-44-generic"
    kernel = Path(f"/boot/vmlinuz-{version}")
    modules = Path(f"/lib/modules/{version}")
    appliance = deploy / "guestfish-appliance"
    subprocess.run(
        ["/usr/bin/supermin", "--build", "--format", "ext2", "--copy-kernel",
         "/usr/lib/x86_64-linux-gnu/guestfs/supermin.d", "-o", appliance],
        env={"PATH": "/usr/sbin:/usr/bin", "LC_ALL": "C", "SUPERMIN_KERNEL": str(kernel),
             "SUPERMIN_KERNEL_VERSION": version, "SUPERMIN_MODULES": str(modules)},
        check=True,
    )
    appliance.chmod(0o755)
    marker = appliance / "README.fixed"
    marker.write_text("Fixed libguestfs appliance for generated-only FD001 V2.\n")
    marker.chmod(0o444)
    for name in ("kernel", "initrd", "root"):
        member = appliance / name
        require(member.is_file() and not member.is_symlink())
        member.chmod(0o444)
    require(digest(appliance / "kernel") == digest(kernel))
    target = deploy / "fd001_v2_generated_guestfish.sh"
    shutil.copyfile(shim, target).chmod(0o555)
    return target


def main():
    require(os.geteuid() == 0 and os.uname().nodename == "rancher-server")
    require(all(not os.path.lexists(p) for p in (DEPLOY, ROOT, MEDIA)))
    require(MASTER.resolve() == MASTER and stat.S_IMODE(MASTER.stat().st_mode) == 0o400
            and MASTER.stat().st_uid == 0 and digest(MASTER) == BASE)
    fs = os.statvfs("/")
    require(Path("/home/iot").stat().st_dev == MASTER.stat().st_dev == Path("/").stat().st_dev)
    require((fs.f_bavail * fs.f_frsize) - 42 * 2**30 >= (fs.f_blocks * fs.f_frsize + 4) // 5)
    subprocess.run(["runuser", "-u", "sentinelx", "--", "/usr/bin/python3", "-B",
                    STAGING / "source/operational/s2/guest-runtime/verify_payload.py",
                    STAGING / "payload", PAYLOAD], check=True)
    runner, launcher, shim = (Path(arg).resolve(strict=True) for arg in sys.argv[1:])
    DEPLOY.mkdir(mode=0o755)
    DEPLOY.chmod(0o755)
    guestfish = build_guestfish_appliance(DEPLOY, shim)
    payload = STAGING / "payload/opt/s1"
    for name in ("source", "venv"):
        shutil.copytree(payload / name, DEPLOY / name, symlinks=True)
    for source, name in ((runner, "run_fd001_v2_generated_lifecycle.py"),
                         (launcher, "run_fd001_v2_generated_watchdog.sh")):
        shutil.copyfile(source, DEPLOY / name).chmod(0o555)
    for path in (ROOT, MEDIA, *(p / f"fold{k}" for p in (ROOT, MEDIA) for k in range(5))):
        path.mkdir(mode=0o700)
        os.chown(path, 1000, 1000)
    for name in ("source.sha256", "runtime.json"):
        shutil.copy2(payload / name, ROOT / name)
    media_policy = ROOT / "media-policy.json"
    write(media_policy, dict(schema="s1-c-media-policy-v1", root=str(MEDIA),
                            operator_uid=1000, operator_gid=1000, qemu_uid=64055, qemu_gid=993))
    write(ROOT / "platform.json", dict(
        schema="s1-c-platform-v1",
        tools={name: dict(path=path, sha256=digest(Path(path))) for name, path in dict(TOOLS, guestfish=str(guestfish)).items()},
        versions=dict(media_policy_sha256=digest(media_policy),
                      qemu_emulator_sha256=digest(Path("/usr/bin/qemu-system-x86_64")))))
    base = MEDIA / "base.qcow2"
    shutil.copyfile(MASTER, base)
    require(digest(base) == BASE)
    base.chmod(0o400)
    os.chown(base, 1000, 1000)
    for path in ROOT.iterdir():
        os.chown(path, 1000, 1000)
    lock = Path("/run/lock/fd001-v2-protected-lane.lock")
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o660)
    try:
        os.fchown(fd, 0, 1000)
        os.fchmod(fd, 0o660)
    finally:
        os.close(fd)
    members = [DEPLOY / runner.name, DEPLOY / launcher.name, base,
               *(p for p in ROOT.iterdir() if p.is_file()),
               *(p for p in DEPLOY.rglob("*") if p.is_file() and not p.is_symlink())]
    members.append(Path(TOOLS["guestfish"]))
    manifest = DEPLOY / "reviewed.sha256"
    manifest.write_text("".join(f"{digest(p)}  {p}\n" for p in sorted(set(members))))
    manifest.chmod(0o444)
    print(json.dumps({"reviewed_manifest_sha256": digest(manifest), "master_sha256": BASE,
                      "platform": json.loads((ROOT / "platform.json").read_bytes())}, sort_keys=True))
    python = DEPLOY / "venv/bin/python3.13"
    subprocess.run(["runuser", "-u", "iot", "--", python, "-IB",
                    DEPLOY / runner.name, "--root", ROOT, "--code-root", DEPLOY / "source",
                    "--python", python, "--preflight-only"], check=True)


if __name__ == "__main__":
    main()
