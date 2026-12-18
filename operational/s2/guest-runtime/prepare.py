#!/usr/bin/env python3
"""Stage a verified FD001 V2 runtime and root-filesystem payload offline."""
import argparse
from base64 import urlsafe_b64encode
import csv
from hashlib import file_digest, sha256
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import tarfile
import tempfile

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
WATCHDOG = HERE.parent / "host-watchdog"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def execute(*args, environment=None):
    return subprocess.check_output(args, env={
        "PATH": "/usr/bin:/bin", "LC_ALL": "C.UTF-8", "PIP_CONFIG_FILE": "/dev/null",
        "PIP_NO_INDEX": "1", "PYTHONDONTWRITEBYTECODE": "1", "OMP_NUM_THREADS": "1",
        "OPENBLAS_NUM_THREADS": "1", **(environment or {}),
    })


def pinned(path, expected):
    require(path.is_file() and not path.is_symlink() and digest(path) == expected, f"invalid artifact: {path.name}")


def inputs(archive, wheels):
    plan = read(HERE / "build-inputs.json")
    lock_path = HERE / "requirements.lock"
    wheel_index = HERE / "wheels.json"
    pinned(archive, plan["cpython"]["archive_sha256"])
    pinned(lock_path, plan["wheel_lock_sha256"])
    pinned(wheel_index, plan["wheel_index_sha256"])
    index = read(wheel_index)
    require(set(p.name for p in wheels.iterdir()) == {item["filename"] for item in index},
            "the offline wheelhouse must match the exact index")
    for item in index:
        pinned(wheels / item["filename"], item["sha256"])
    return plan, lock_path, index


def stage_code(target):
    package = read(WATCHDOG / "source-manifest.json")
    manifest = []
    for name, item in sorted(package["members"].items()):
        if not item["destination"].startswith("opt/fd001-v2-watchdog/code/"):
            continue
        path = REPO / name
        pinned(path, item["sha256"])
        target_path = target / "source" / name
        target_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target_path)
        target_path.chmod(0o444)
        manifest.append(f"{item['sha256']}  {name}\n")
    raw = "".join(manifest).encode()
    require(len(manifest) == 45 and sha256(raw).hexdigest() == package["controller_source_manifest_sha256"],
            "wrong exact 45-member source manifest")
    (target / "source.sha256").write_bytes(raw)
    return sha256(raw).hexdigest()


def inventory(python):
    return execute(python, "-IB", "-c",
        "from importlib.metadata import distributions; import json;"
        "print(json.dumps(sorted((d.metadata['Name'].casefold(),d.version) for d in distributions()),"
        "separators=(',',':'),ensure_ascii=False))").rstrip(b"\n")


def relocate_entrypoints(python_home, site_packages):
    prefix = os.fsencode(python_home)
    changed = {}
    for script in (python_home / "bin").iterdir():
        if script.is_symlink() or not script.is_file():
            continue
        raw = script.read_bytes()
        if raw.startswith(b"#!") and prefix in raw:
            updated = raw.replace(prefix, b"/opt/s1/venv")
            script.write_bytes(updated)
            digest64 = urlsafe_b64encode(sha256(updated).digest()).rstrip(b"=").decode()
            changed[script] = ("sha256=" + digest64, str(len(updated)))
    for record in site_packages.glob("*.dist-info/RECORD"):
        with record.open(newline="") as stream:
            rows = list(csv.reader(stream))
        if not any((site_packages / row[0]).resolve() in changed for row in rows):
            continue
        with record.open("w", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            for name, checksum, size in rows:
                values = changed.get((site_packages / name).resolve(), (checksum, size))
                writer.writerow((name, *values))


def stage(out, archive, wheels):
    plan, lock, index = inputs(archive, wheels)
    require(not os.path.lexists(out), "output must be a new directory")
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".fd001-runtime-", dir=out.parent) as temp:
        scratch = Path(temp)
        target = scratch / "payload/opt/s1"
        target.mkdir(parents=True)
        with tarfile.open(archive, "r:gz") as packed:
            require(all(member.name == "python" or member.name.startswith("python/") for member in packed),
                    "unexpected CPython archive path")
            packed.extractall(target, filter="data")
        python_home = target / "venv"
        (target / "python").rename(python_home)
        python = python_home / "bin/python3.13"
        pinned(python, plan["cpython"]["executable_sha256"])
        require(execute(python, "-IB", "-c", "import platform; print(platform.python_version())").strip()
                == b"3.13.5", "wrong executable version")
        startup_pip = next(wheels / item["filename"] for item in index if item["project"] == "pip")
        execute(python, "-B", "-m", "pip", "--isolated", "install", "--no-index",
                "--no-cache-dir", "--no-compile", "--only-binary=:all:", "--require-hashes",
                "--find-links", wheels, "-r", lock, environment={"PYTHONPATH": str(startup_pip)})
        execute(python, "-IB", "-m", "pip", "--isolated", "check")
        installed = inventory(python)
        require(sha256(installed).hexdigest() == plan["dependency_inventory_sha256"], "dependency inventory differs")
        site_packages = python_home / "lib/python3.13/site-packages"
        (site_packages / "fd001-v2-source.pth").write_text("../../../../source/src\n")
        relocate_entrypoints(python_home, site_packages)

        code_digest = stage_code(target)
        runtime = execute(python, "-IB", "-c",
            "from pathlib import Path; import sys; from thesis_lab.s1_scope import canonical;"
            "from thesis_lab.s2_scope import Settings; p=Path(sys.argv[1]); "
            "s=Settings((p/'source/configs/s2_prospective_settings.json').read_bytes(),"
            "(p/'source/configs/s1_prospective_settings.json').read_bytes()); "
            "sys.stdout.buffer.write(canonical(dict(schema='s2-c-runtime-v2',code=sys.argv[2],"
            "settings=s.fingerprint,python='3.13.5',dependencies=sys.argv[3],wheels=sys.argv[4],"
            "uid=2111,gid=2111,os='ubuntu-24.04-amd64',mounts='fixed-iso9660-ro-ext4-rw')))",
            target, code_digest, sha256(installed).hexdigest(), digest(lock))
        (target / "runtime.json").write_bytes(runtime)
        (target / "dependencies.json").write_bytes(installed)
        shutil.copyfile(lock, target / "requirements.lock")
        for path in (target / "source.sha256", target / "runtime.json", target / "dependencies.json",
                     target / "requirements.lock", site_packages / "fd001-v2-source.pth"):
            path.chmod(0o444)
        payload = scratch / "payload"
        shutil.copytree(HERE / "rootfs/etc", payload / "etc")
        shutil.copyfile(HERE / "fstab.fragment", payload / "etc/fd001-v2-fstab.fragment")
        units = payload / "etc/systemd/system"
        shutil.copyfile(target / "source/operational/s2/architecture_c/s2-trusted.service",
                        units / "s2-trusted.service")
        (units / "s2-trusted.service").chmod(0o644)

        # Verify detached staging and prefix relocation using the real validator.
        relocated = scratch / "relocated"
        payload.rename(relocated)
        check_target = relocated / "opt/s1"
        check_python = check_target / "venv/bin/python3.13"
        execute(check_python, "-IB", "-c",
                "import runpy,sys; from pathlib import Path; p=Path(sys.argv[1]); "
                "sys.path.insert(0,str(p/'source/tools')); "
                "m=runpy.run_path(str(p/'source/tools/run_s2_trusted.py')); "
                "r,_=m['local_runtime']((p/'runtime.json').read_bytes(),p/'source'); "
                "m['verify_code_runtime'](r,p/'source',(p/'source.sha256').read_bytes())", check_target)
        require(inventory(check_python) == installed, "dependency identity changed after relocation")
        # Final ownership is assigned by the offline image operator. Normalize
        # modes independently of the staging account's umask.
        for path in (relocated, *relocated.rglob("*")):
            if not path.is_symlink():
                if path.is_dir():
                    path.chmod(0o755)
                else:
                    path.chmod(0o555 if path.stat().st_mode & stat.S_IXUSR else 0o444)
        lines = []
        for path in sorted(relocated.rglob("*")):
            item = {"path": path.relative_to(relocated).as_posix(), "mode": f"{stat.S_IMODE(path.lstat().st_mode):04o}"}
            if path.is_symlink():
                item["link"] = os.readlink(path)
                require(path.resolve().is_relative_to(relocated), "payload link escaped the staging tree")
            elif path.is_file():
                item["sha256"] = digest(path)
            lines.append(item)
        (relocated / "payload.json").write_text(json.dumps(lines, sort_keys=True, separators=(",", ":"))+"\n")
        (relocated / "payload.json").chmod(0o444)
        relocated.rename(out)
    return {"scope": "local offline staging; no image customization or guest launch",
            "source_manifest_sha256": code_digest, "runtime_sha256": sha256(runtime).hexdigest(),
            "dependency_inventory_sha256": sha256(installed).hexdigest(),
            "python_executable_sha256": plan["cpython"]["executable_sha256"],
            "payload_files_manifest_sha256": digest(out / "payload.json")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", required=True, type=Path)
    parser.add_argument("--wheelhouse", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    print(json.dumps(stage(args.out.resolve(), args.archive.resolve(), args.wheelhouse.resolve()), sort_keys=True))


if __name__ == "__main__":
    main()
