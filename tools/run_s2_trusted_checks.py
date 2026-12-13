"""Run authorized generated S2 checks under the original protected-source guard."""
import os
from pathlib import Path
import runpy
import sys
from contextlib import ExitStack
from unittest.mock import patch

import unittest

ROOT = Path(__file__).resolve().parents[1]


GUARDED_ROOTS = ("/home/iot/thesis-s1-c-empirical", "/home/iot/thesis-s2-c-",
                 "/etc/thesis-s2-protected")


def protected_open(path, extra=()):
    raw = os.fsdecode(path)
    prefixes = GUARDED_ROOTS + extra
    # Short-circuit direct paths. Resolve the original spelling so symlink/..
    # cannot be collapsed before resolving the symlink.
    return (("/" + os.path.abspath(raw).lstrip("/")).startswith(prefixes)
            or os.path.realpath(raw).startswith(prefixes))


def guard_open(event, args, attempts):
    if (event == "open" and isinstance(args[0], (str, bytes, os.PathLike))
            and protected_open(args[0])):
        attempts.append("protected deployment path")
        raise PermissionError("generated-only run prohibits empirical custody paths")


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
        guard_open(event, args, guard.attempts)
        guard.audit(event, args)

    sys.addaudithook(audit)
    nodes = sys.argv[1:] or [str(path.relative_to(ROOT)) for path in sorted((ROOT/"tests").glob("test_s2_*.py"))
                            if not path.name.startswith("test_s2_protected_")]
    focused = nodes == ["--telemetry"]
    if not focused:
        import pytest
    protected = focused or any("test_s2_protected_" in name for name in nodes)
    if not protected:
        return pytest.main(["-o", "addopts=", "-p", "no:cacheprovider", "-vv", *nodes], plugins=[guard])
    from sklearn.ensemble import GradientBoostingClassifier
    from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
    from thesis_lab import b1, predictor, s2_policy, s2_predictor, s2_workflow

    fit_attempts = []
    def deny(*args, **kwargs):
        fit_attempts.append("fit, reconstruction or reselection entrypoint")
        raise PermissionError("protected generated checks prohibit fitting and family construction")

    with ExitStack() as stack:
        for target, names in (
            (predictor, ("_fit", "fit_frozen_predictor", "oof_risks")),
            (s2_predictor, ("_fit", "fit_predictors", "rebuild_predictor_evidence")),
            (b1, ("summarize_branch_rows", "build_family")),
            (s2_policy, ("summarize_branch_rows", "final_families")),
            (s2_workflow, ("_selection", "build_tune_outputs", "verify_tune_outputs", "final_families")),
            *((model, ("fit",)) for model in (GradientBoostingClassifier, DecisionTreeClassifier,
                                              DecisionTreeRegressor)),
        ):
            for name in names:
                stack.enter_context(patch.object(target, name, deny))
        if focused:
            guard.pytest_sessionstart(None)
            try:
                case = runpy.run_path("tests/test_s2_protected_controller.py",
                                      run_name="offline_telemetry")["TelemetryTests"]
                suite = unittest.defaultTestLoader.loadTestsFromTestCase(case)
                result = int(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
            finally:
                guard.pytest_sessionfinish(type("Session", (), {})(), result if "result" in locals() else 1)
            print(f"S0 guard: {len(guard.attempts)} protected access attempts")
            result = 1 if guard.attempts else result
        else:
            result = pytest.main(["-o", "addopts=", "-p", "no:cacheprovider", "-vv", *nodes], plugins=[guard])
    print(f"R3 guard: {len(fit_attempts)} prohibited fit, reconstruction or reselection attempts")
    return 1 if fit_attempts else result


if __name__ == "__main__":
    sys.exit(main())
