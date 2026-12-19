"""Stage the reviewed generated runner without allocating output or starting a guest."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys

from fd001_attempt02 import DEPLOY, MEDIA, ROOT, shared_lane

OLD = Path("/opt/fd001-v2-generated-smoke")
OLD_CLAIM = "297e518360826c39d7688ea09482c64f8e6ba76903ba23fb6d7fb62801a415ec"
GUESTFISH_SHA = "65739abd86dbf919cbdff5ef9bb144079bd0e97dc4c9023c9455d6b8538add8c"
SUPERMIN_SHA = "a683ea949d30fce4d509ead38491ed8bcb831d7684f7d65adb007cd889770029"
KERNEL_SHA = "b9bf9d1463a63a53512e473f3589e66097eb6d40981d6059af231b6ef251a3b9"
MASTER = Path("/var/lib/libvirt/images/fd001-v2-architecture-c/fd001-v2-worker-candidate.qcow2")
BASE = "dc1f6002cb6c0d97d52a99231cf9628f2def1429db1c5b3ae208cc34eae65d3c"
STAGING = Path("/var/lib/fd001-v2-runtime-preparation/verified-37d4c15")
VERIFIER_SHA = "ae16741e48b44db8599bd81befb0fba52b6a51d7d1203303d4c6a18c569dba9d"
RUNTIME_PINS = {
    "runtime.json": "dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b",
    "source.sha256": "2e786fbd409fdd759e2d03cfda55c645d9f4f61d35d4926d7aa880c5bd6e3deb",
    "dependencies.json": "30868dbb9b137f3b7e4654406799789415a0f8c50d79eceeaecfb36a5447180c",
    "requirements.lock": "988aa2dab080afe68de76a0c79f063c9b3059717e2d3e7c423af9321ecfc94ba",
    "venv/bin/python3.13": "c243a3ad6dc86fcde244245aca621adee9766759c7524ca89f1b3a44ff4fdc24",
}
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
    require(digest(kernel) == KERNEL_SHA and digest(Path("/usr/bin/supermin")) == SUPERMIN_SHA
            and digest(Path(TOOLS["guestfish"])) == GUESTFISH_SHA)
    build_inputs = {}
    for tree in (modules, Path("/usr/lib/x86_64-linux-gnu/guestfs/supermin.d")):
        for path in sorted(tree.rglob("*")):
            if path.is_symlink():
                build_inputs[str(path)] = {"link": os.readlink(path)}
            elif path.is_file():
                build_inputs[str(path)] = {"sha256": digest(path)}
    require(bool(build_inputs))
    package_inventory = subprocess.check_output(
        ["/usr/bin/dpkg-query", "-W", "-f=${binary:Package}\t${Version}\n"],
        env={"PATH": "/usr/sbin:/usr/bin", "LC_ALL": "C"}, timeout=30,
    )
    installed = deploy / "appliance-host-packages.txt"
    installed.write_bytes(package_inventory)
    installed.chmod(0o444)
    write(deploy / "appliance-build-inputs.json", dict(kernel=KERNEL_SHA, supermin=SUPERMIN_SHA,
                                                      guestfish=GUESTFISH_SHA, files=build_inputs))
    subprocess.run(
        ["/usr/bin/supermin", "--build", "--format", "ext2", "--copy-kernel",
         "/usr/lib/x86_64-linux-gnu/guestfs/supermin.d", "-o", appliance],
        env={"PATH": "/usr/sbin:/usr/bin", "LC_ALL": "C", "SUPERMIN_KERNEL": str(kernel),
             "SUPERMIN_KERNEL_VERSION": version, "SUPERMIN_MODULES": str(modules)},
        check=True, timeout=180,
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


def stage(lane):
    require((lane.st_ino, lane.st_dev) == (11, 29))
    require(digest(OLD / "smoke-attempt.claim") == OLD_CLAIM)
    require(digest(OLD / "terminal-status.json") ==
            "8d4a0b135f6c17fe6159a2e46456ee8fe34a97f1a9b92990685fc17185d76ac6")
    require(all(not os.path.lexists(p) for p in (DEPLOY, ROOT, MEDIA)))
    require(MASTER.resolve() == MASTER and stat.S_IMODE(MASTER.stat().st_mode) == 0o400
            and MASTER.stat().st_uid == 0 and digest(MASTER) == BASE)
    fs = os.statvfs("/")
    require(Path("/home/iot").stat().st_dev == MASTER.stat().st_dev == Path("/").stat().st_dev)
    require((fs.f_bavail * fs.f_frsize) - 42 * 2**30 >= (fs.f_blocks * fs.f_frsize + 4) // 5)
    for directory in (STAGING.parent, STAGING):
        info = directory.lstat()
        require(directory.resolve() == directory and stat.S_ISDIR(info.st_mode) and
                (info.st_uid, info.st_gid, stat.S_IMODE(info.st_mode)) == (0, 0, 0o700))
    verifier = STAGING / "source/operational/s2/guest-runtime/verify_payload.py"
    require(digest(verifier) == VERIFIER_SHA)
    verification = json.loads(subprocess.check_output(
        ["/usr/bin/python3", "-BI", "-c",
         "import runpy,sys; from pathlib import Path; "
         "sys.path.insert(0,str(Path(sys.argv[1]).parent)); "
         "sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name='__main__')",
         verifier, STAGING / "payload", PAYLOAD], timeout=120))
    require(verification == {"payload_entries_verified": 12991, "payload_sha256": PAYLOAD})
    payload = STAGING / "payload/opt/s1"
    require(all(digest(payload / name) == expected for name, expected in RUNTIME_PINS.items()))
    source_dir = Path(__file__).resolve().parent
    runner = source_dir / "run_fd001_v2_generated_lifecycle.py"
    launcher = source_dir / "run_fd001_v2_generated_watchdog.sh"
    shim = source_dir / "fd001_v2_generated_guestfish.sh"
    DEPLOY.mkdir(mode=0o755)
    DEPLOY.chmod(0o755)
    guestfish = build_guestfish_appliance(DEPLOY, shim)
    for name in ("source", "venv"):
        shutil.copytree(payload / name, DEPLOY / name, symlinks=True)
    for source, name in ((runner, "run_fd001_v2_generated_lifecycle.py"),
                         (launcher, "run_fd001_v2_generated_watchdog.sh")):
        shutil.copyfile(source, DEPLOY / name).chmod(0o555)
    for name in ("fd001_attempt02.py", "dispatch_fd001_attempt02.py"):
        shutil.copyfile(source_dir / name, DEPLOY / name).chmod(0o444)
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
    links = {path.relative_to(DEPLOY).as_posix(): os.readlink(path)
             for path in DEPLOY.rglob("*") if path.is_symlink()}
    require(all((DEPLOY / name).resolve().is_relative_to(DEPLOY) for name in links))
    write(DEPLOY / "candidate-binding.json", dict(
        attempt="attempt02", lock_device=lane.st_dev, lock_inode=lane.st_ino,
        links=links, master=BASE, staged_payload=PAYLOAD,
        recovered_preparation=str(STAGING), requirements=RUNTIME_PINS["requirements.lock"],
        appliance={name: digest(DEPLOY / "guestfish-appliance" / name)
                   for name in ("README.fixed", "kernel", "initrd", "root")},
        runtime=digest(ROOT / "runtime.json"), source=digest(ROOT / "source.sha256"),
        dependencies=digest(payload / "dependencies.json"),
        python=digest(DEPLOY / "venv/bin/python3.13"),
        platform=digest(ROOT / "platform.json")))
    members = [DEPLOY / runner.name, DEPLOY / launcher.name, base,
               *(p for p in ROOT.iterdir() if p.is_file()),
               *(p for p in DEPLOY.rglob("*") if p.is_file() and not p.is_symlink())]
    members.extend(Path(path) for path in TOOLS.values())
    members.extend(Path(path) for path in ("/usr/bin/supermin", "/usr/bin/qemu-system-x86_64",
                                           "/usr/bin/python3", "/usr/bin/systemd-run",
                                           "/usr/bin/timeout", "/usr/bin/lsof"))
    manifest = DEPLOY / "reviewed.sha256"
    manifest.write_text("".join(f"{digest(p)}  {p}\n" for p in sorted(set(members))))
    manifest.chmod(0o444)
    print(json.dumps({"reviewed_manifest_sha256": digest(manifest), "master_sha256": BASE,
                      "platform": json.loads((ROOT / "platform.json").read_bytes())}, sort_keys=True))
    python = DEPLOY / "venv/bin/python3.13"
    subprocess.run(["runuser", "-u", "iot", "--", python, "-IB",
                    DEPLOY / runner.name, "--root", ROOT, "--code-root", DEPLOY / "source",
                    "--python", python, "--preflight-only"], check=True, timeout=180)


def main():
    require(os.geteuid() == 0 and os.uname().nodename == "rancher-server")
    with shared_lane() as lane:
        stage(lane)


if __name__ == "__main__":
    main()
