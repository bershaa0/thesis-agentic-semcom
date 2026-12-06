"""Run authorized generated S2 checks under the original protected-source guard."""
import os
from pathlib import Path
import runpy
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]


def main():
    os.chdir(ROOT)
    guard = runpy.run_path("tools/run_s0_checks.py")["SyntheticOnly"]()
    def audit(event, args):
        if event == "subprocess.Popen":
            program, command = args[:2]
            if Path(program).name in {"virsh", "qemu-img", "qemu-system-x86_64", "guestfish",
                                      "xorriso", "mkfs.ext4", "ssh-keygen"} or "genpkey" in command:
                guard.attempts.append("physical tool or signing key generation")
                raise PermissionError("generated-only run prohibits physical tools and signing keys")
        if event == "open" and isinstance(args[0], (str, bytes)):
            path = os.fsdecode(args[0])
            if path.startswith(("/home/iot/thesis-s1-c-empirical", "/home/iot/thesis-s2-c-")):
                guard.attempts.append("protected deployment path")
                raise PermissionError("generated-only run prohibits empirical custody paths")
        guard.audit(event, args)

    sys.addaudithook(audit)
    nodes = sys.argv[1:] or [str(path.relative_to(ROOT)) for path in sorted((ROOT/"tests").glob("test_s2_*.py"))]
    return pytest.main(["-o", "addopts=", "-p", "no:cacheprovider", "-vv", *nodes], plugins=[guard])


if __name__ == "__main__":
    sys.exit(main())
