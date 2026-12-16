#!/usr/bin/env python3
"""Build a root-owned venv from an externally approved offline dependency lock."""

import argparse
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess

from bundle import PREFIX, approvals, digest, require, verify_source

INVENTORY = ("from importlib.metadata import distributions; import json; "
             "print(json.dumps(sorted((d.metadata['Name'].casefold(), d.version) "
             "for d in distributions()), separators=(',', ':')))")


def root_file(path):
    item = path.stat()
    require(path.is_absolute() and path.resolve() == path and stat.S_ISREG(item.st_mode)
            and item.st_uid == 0 and not item.st_mode & 0o022
            and all(parent.stat().st_uid == 0 and not (parent.stat().st_mode & 0o022)
                    for parent in path.parents), "runtime input must be root-owned and non-writable")


def run(argv):
    return subprocess.check_output(argv, env={"PATH": "/usr/bin:/bin", "LC_ALL": "C",
                                             "PIP_CONFIG_FILE": "/dev/null", "PIP_NO_INDEX": "1",
                                             "PIP_DISABLE_PIP_VERSION_CHECK": "1",
                                             "PYTHONDONTWRITEBYTECODE": "1"})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("build", "verify"))
    parser.add_argument("--approvals", type=Path, required=True)
    parser.add_argument("--approved-sha256", required=True)
    parser.add_argument("--wheelhouse", type=Path)
    parser.add_argument("--requirements", type=Path)
    args = parser.parse_args()
    require(os.geteuid() == 0, "root required")
    approved = approvals(args.approvals, args.approved_sha256, verify_source())
    require(os.uname().nodename == approved["intended_host"], "wrong approved host")
    require(digest(Path("/etc/machine-id").read_bytes()) == approved["host_identity_sha256"], "host identity mismatch")
    interpreter = Path(approved["python_target"])
    root_file(interpreter)
    require(digest(interpreter.read_bytes()) == approved["python_sha256"], "interpreter digest mismatch")
    require(digest(Path("/usr/bin/python3").read_bytes()) == approved["system_python_sha256"],
            "system interpreter differs from unit launcher pin")
    require(run([interpreter, "-I", "-B", "-c", "import platform; print(platform.python_version())"]).decode().strip()
            == approved["python_version"], "interpreter version mismatch")
    base = Path("/") / PREFIX
    require(base.resolve() == base and (base / "installation.json").is_file(), "missing inert bundle")
    venv = base / "venv"
    runner = venv / "bin/python"
    created = False
    try:
        if args.action == "build":
            require(args.wheelhouse is not None and args.requirements is not None and not os.path.lexists(venv),
                    "offline wheelhouse, exact requirements and absent venv required")
            root_file(args.requirements)
            require(digest(args.requirements.read_bytes()) == approved["requirements_sha256"],
                    "approved dependency lock digest mismatch")
            require(args.wheelhouse.resolve() == args.wheelhouse and args.wheelhouse.is_dir(), "invalid wheelhouse")
            wheels = sorted(args.wheelhouse.iterdir())
            require(wheels and all(path.suffix == ".whl" for path in wheels), "wheelhouse must contain only wheels")
            for wheel in wheels:
                root_file(wheel)
            # Pinned requirement files use only names, versions and SHA-256 hashes.
            import re
            lines = [line.strip() for line in args.requirements.read_text().splitlines()
                     if line.strip() and not line.lstrip().startswith("#")]
            require(lines and all(re.fullmatch(
                r"[A-Za-z0-9_.-]+==[A-Za-z0-9_.+!-]+( --hash=sha256:[a-f0-9]{64})+", line
            ) for line in lines), "dependency lock contains unsupported requirements")
            venv.mkdir(mode=0o755)
            created = True
            run([interpreter, "-I", "-m", "venv", "--symlinks", venv])
            run([runner, "-I", "-m", "pip", "--isolated", "install", "--no-index",
                 "--only-binary=:all:", "--require-hashes", "--find-links", args.wheelhouse, "-r", args.requirements])
        require(runner.resolve() == interpreter and venv.resolve() == venv, "venv interpreter mismatch")
        for path in (venv, *venv.rglob("*")):
            item = path.lstat()
            if stat.S_ISLNK(item.st_mode):
                resolved = path.resolve()
                require(item.st_uid == 0 and (resolved == interpreter or resolved.is_relative_to(venv)),
                        "foreign runtime symlink")
            else:
                require(item.st_uid == 0 and not item.st_mode & 0o022, "runtime writable by another account")
        run([runner, "-I", "-m", "pip", "--isolated", "check"])
        inventory = run([runner, "-I", "-B", "-c", INVENTORY]).strip()
        require(digest(inventory) == approved["dependency_inventory_sha256"], "dependency inventory mismatch")
    except BaseException:
        if created:
            shutil.rmtree(venv)
        raise
    print(json.dumps({"mode": "disabled", "dependency_inventory_sha256": digest(inventory)}))


if __name__ == "__main__":
    main()
