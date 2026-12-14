"""Run G1–G4 and affected historical nodes, using existing test-only keys."""

import argparse
import os
from pathlib import Path
import runpy
import shutil
import sys

GROUPS = {
    "trusted": ("tests/test_s1_trusted.py", "tests/test_s1_trusted_noninterference.py"),
    "scope": ("tests/test_s1_scope.py",),
    "pilot": ("tests/test_s1_pilot.py",),
    "noninterference": ("tests/test_s1_noninterference.py",),
    "control": ("tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering",
                "tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route",
                "tests/test_s1_control.py::test_O14_five_complete_generated_runs_permit_one_mock_test",
                "tests/test_s1_control.py::test_M02_reject_substituted_original_plan_and_stale_fit"),
}


def legacy_signing(keys_dir):
    """Reuse authorized test-only material to exercise the unchanged signed code."""
    from thesis_lab.s1_control import Signer, Trust, public_fingerprint
    from thesis_lab.s1_scope import sha

    def provision(_tmp_path):
        exe = Path(shutil.which("openssl")).resolve()
        pinned = (str(exe), sha(exe.read_bytes()))
        signers, keys = {}, []
        for principal in ("researcher", "eng", "custodian", "anchor"):
            private = keys_dir / f"{principal}.private.pem"
            public = keys_dir / f"{principal}.public.pem"
            if (not private.is_file() or private.is_symlink() or private.stat().st_mode & 0o077
                    or not public.is_file() or public.is_symlink()):
                raise PermissionError("private, pre-existing synthetic fixtures required")
            fingerprint = public_fingerprint(pinned, public)
            signers[principal] = Signer(pinned, principal, "synthetic-audit", private, fingerprint)
            keys.append(("synthetic-audit", principal, fingerprint, public))
        return signers, Trust(pinned, tuple(keys))
    return provision


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--legacy-synthetic-keys", type=Path, required=True,
                        help="absolute directory of existing disposable legacy fixture keys only")
    parser.add_argument("group", choices=(*GROUPS, "all"))
    args = parser.parse_args()
    keys = args.legacy_synthetic_keys
    if not keys.is_absolute() or keys.resolve() != keys:
        raise PermissionError("exact existing fixture-key path required")
    root = Path(__file__).resolve().parents[1]
    os.chdir(root)
    sys.path.insert(0, str(root / "tests"))
    import pytest
    guard = runpy.run_path(str(root / "tools/run_s0_checks.py"))["SyntheticOnly"]()
    sys.addaudithook(guard.audit)
    # Override only legacy fixture provisioning. All assertions and signed
    # cryptographic operations still run, with no new key generation.
    import test_s1_scope
    def signing(tmp_path):
        return legacy_signing(keys)(tmp_path)
    test_s1_scope.signing = pytest.fixture(signing)
    groups = GROUPS.values() if args.group == "all" else (GROUPS[args.group],)
    return int(pytest.main(["-p", "no:cacheprovider", "-vv", *(node for group in groups for node in group)],
                           plugins=[guard]))


if __name__ == "__main__":
    sys.exit(main())
