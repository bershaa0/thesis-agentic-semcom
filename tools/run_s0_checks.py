"""Run only audited synthetic S0 tests and compatible Phase 2 regressions."""

from pathlib import Path
import os
import sys

SUITES = (
    "tests/test_budget.py", "tests/test_scoring.py", "tests/test_splits.py",
    "tests/test_phase2_data.py", "tests/test_phase2_diagnostics.py", "tests/test_phase2_replay.py",
    "tests/test_s0_a1.py", "tests/test_s0_b1_replay.py", "tests/test_s0_diagnostics_access.py",
    "tests/test_s0_corrections.py",
)

# The first two invoke the canonical-loader API even with synthetic fixtures.
# The last verifies the checked-in FD001 training bytes. All three are outside S0.
EXCLUDED = (
    "test_truncated_trajectory_cannot_create_training_labels",
    "test_verified_fd001_reader_retains_only_explicit_engines",
    "test_configured_fd001_path_resolves_to_canonical_training_file",
)
PROTECTED = frozenset({"train_FD001.txt", "test_FD001.txt", "RUL_FD001.txt"})


class SyntheticOnly:
    def __init__(self):
        self.attempts = []
        self.original = None

    def audit(self, event, args):
        if event == "open" and isinstance(args[0], (bytes, str)):
            if os.path.basename(os.fsdecode(args[0])).casefold() in {p.casefold() for p in PROTECTED}:
                self.attempts.append("protected file open")
                raise PermissionError("S0 disallows FD001 file access")

    def pytest_sessionstart(self, session):
        from thesis_lab.data import RunToFailureData

        self.original = RunToFailureData.__dict__["from_fd001"]

        def blocked(cls, *_args, **_kwargs):
            self.attempts.append("canonical loader")
            raise PermissionError("S0 disallows the canonical full-source loader")

        RunToFailureData.from_fd001 = classmethod(blocked)

    def pytest_sessionfinish(self, session, exitstatus):
        from thesis_lab.data import RunToFailureData

        RunToFailureData.from_fd001 = self.original
        if self.attempts:
            session.exitstatus = 1

    def pytest_terminal_summary(self, terminalreporter):
        terminalreporter.write_line(f"S0 guard: {len(self.attempts)} protected access attempts")


def main():
    import pytest

    os.chdir(Path(__file__).absolute().parents[1])
    guard = SyntheticOnly()
    sys.addaudithook(guard.audit)
    deselect = [f"--deselect=tests/test_phase2_data.py::{name}" for name in EXCLUDED]
    return pytest.main(["-p", "no:cacheprovider", "-vv", *deselect, *SUITES], plugins=[guard])


if __name__ == "__main__":
    sys.exit(main())
