"""Generated-only suite and machine-readable O01–O16 evidence index."""

import argparse
import json
from pathlib import Path
import runpy
import sys

SUITES = (
    "tests/test_s1_scope.py", "tests/test_s1_pilot.py",
    "tests/test_s1_control.py", "tests/test_s1_noninterference.py",
)
# These mappings identify software evidence and outstanding witnessed procedures.
CHECKS = (
    ("offline inventory and suites", "verify guest/base/host inventory and clean offline install"),
    ("domain XML and signed descriptor", "five sequential domains, identities, mounts and effective devices"),
    ("unsafe paths and devices", "negative guest sentinel/elevation probes plus ACL/MAC review"),
    ("no NIC/shared channels in template", "physical disconnection and guest DNS/TCP/local probes"),
    ("paired worlds", "seed and probe foreign cache/log/credential/HOME/temp/output sentinels"),
    ("signed exact package and row boundaries", "attach generated locally certified ISO and denied variants"),
    ("nested ID-only scope", "observe reserved disk admission and withheld later roles"),
    ("S1-only and mock deferred keys", "probe tune/shift/test disks and forbidden canonical loader"),
    ("Ed25519 role, mode and scope checks", "review appointed key custody and signed receipt exchange"),
    ("concurrent one-use consume and launch events", "record durable consume, independent acknowledgement and attach order"),
    ("restart, rollback and terminal quarantine", "witness pre/post consume, attach and output crash checkpoints"),
    ("paired generated local output equality", "repeat paired worlds on fresh approved VMs"),
    ("fixed noninteractive template and immutable order", "witness foreign-result bait and signed operator attestations"),
    ("mock later clearances", "witness complete synthetic future clearance chain and denial matrix"),
    ("read-only harvest and output boundary", "witness detach, read-only harvest, quarantine, no readback"),
    ("no software acceptance authority", "independent ENG review and separate authorization"),
)


def audit_manifest(*, original_status, s1_status):
    return {"schema": 1, "scope": "generated-software-only", "original_exit": original_status,
            "s1_exit": s1_status, "operational_audit": "UNVERIFIED",
            "checks": [{"id": f"O{k:02}", "software": software, "needed": needed,
                        "actual_status": "NOT_RUN", "evidence_digest": None,
                        "operator": None, "command": None, "environment": None,
                        "expected": None, "observed": None, "exit": None, "timestamp": None}
                       for k, (software, needed) in enumerate(CHECKS, 1)]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--audit-manifest", type=Path)
    args = parser.parse_args()
    import os
    import pytest
    runner = runpy.run_path(str(Path(__file__).with_name("run_s0_checks.py")))
    os.chdir(Path(__file__).resolve().parents[1])
    # Run S0 in its own process with the unmodified historical allowlist.
    import subprocess
    original = subprocess.run([sys.executable, "-u", "tools/run_s0_checks.py"], check=False)
    guard = runner["SyntheticOnly"]()
    sys.addaudithook(guard.audit)
    result = int(pytest.main(["-p", "no:cacheprovider", "-vv", *SUITES], plugins=[guard]))
    if args.audit_manifest is not None:
        args.audit_manifest.write_text(json.dumps(audit_manifest(original_status=original.returncode,
                                            s1_status=result), sort_keys=True, indent=2) + "\n")
    return original.returncode or result


if __name__ == "__main__":
    sys.exit(main())
