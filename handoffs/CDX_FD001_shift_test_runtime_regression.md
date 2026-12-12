# FD001 SHIFT–TEST compatibility regression evidence

On 2026-12-12 the focused correction run passed both selected tests in
8.681 seconds (unittest elapsed time). The shell process exited with status
0. This is the retained execution transcript requested by ENG review
`dc580c90f165f9e25caf37665e194c53c2c85fda`. No tests were rerun for publication.

## Implementation and runtime

The run used the corrected working tree in `/workspace/work` immediately
before it was committed as `c30a3832ffde5f3634943a31201715b01660d72d`.
No source or test edits intervened. Its Git tree is
`e6b7ec16d3d47e367bb50a15c7b362bb40601a43`. The 45-member source manifest
recomputed at that clean commit matches the digest printed below.
The test and runner are outside that export.

| Path | Git blob |
|---|---|
| src/thesis_lab/s2_trusted.py | 5a1cf9731f98af7516053d71342971345d7dd2af |
| tools/prepare_s2_protected.py | 38fe325ee67e4a3b1e779d2656167ebeb7319368 |
| tests/test_s2_protected_controller.py | 8b0703977c0a0d8ff0f016ec1e0800c23091ba56 |
| tools/run_s2_trusted_checks.py | 496d04b657bb090467e60d7cfaae36d8c1a6aa07 |

The offline workspace used Python 3.12.14, NumPy 2.3.5, pandas 2.2.3,
scikit-learn 1.8.0 and SciPy 1.17.0. Versions were checked separately
in the same workspace. The test command itself did not print versions.

## Exact command from /workspace/work

```bash
PYTHONPATH=src:tools python -B - <<'PY'
import sys,unittest,run_s2_trusted_checks
sys.argv=["tools/run_s2_trusted_checks.py","--telemetry"]
unittest.defaultTestLoader.testNamePatterns=["*test_historical_shift_prerequisite_and_downgrade","*test_exact_source_inventory"]
raise SystemExit(run_s2_trusted_checks.main())
PY
```

## Retained combined output

```text
test_exact_source_inventory (offline_telemetry.TelemetryTests.test_exact_source_inventory) ... ok
test_historical_shift_prerequisite_and_downgrade (offline_telemetry.TelemetryTests.test_historical_shift_prerequisite_and_downgrade) ... ok
45-member GNU source manifest SHA-256 dcf4ee75d1fda80379c7ad61cbff3c5ff098dfd9d3b0fe19338504a8cc305d68
S0 guard: 0 protected access attempts
R3 guard: 0 prohibited fit, reconstruction or reselection attempts

----------------------------------------------------------------------
Ran 2 tests in 8.681s

OK
```

The loader selected only the two named tests. The transition test used
synthetic predecessor records and a mocked journal read. This evidence
covers compatibility and source inventory. It makes no claim about
guest execution, pinned inference or the deployed historical records.
