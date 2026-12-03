# ENG Architecture C independent targeted execution — checkpoint 1
2026-12-03. Reviewed implementation aa0e4f5c2e456b96774f275a06366dfea3277427; CDX publication c96e54c6262af9247f931cd96cadee74affc0694. These are actual independent executions, not CDX result credits. All tests below are exact nodes in the 99-node CDX inventory, with no new signing keys or protected source access.

## Environment and provenance
Baseline archive SHA256 72a2decf0f1592994e793770d2a3752d5cea5b526a24e06664f8ef1ff92fd537; 47/47 source member SHA256 matched the mounted approved runtime manifest. GitHub cumulative comparison showed baseline f7ead82ebe254944482f88f7ef5fd88d1eba0e51 plus only two commits (12 implementation paths, one separate handoff); baseline members unchanged except the two shared files. Exact GitHub patch applied to local copy; git hash-object verified s1_scope.py d9eaab6b8b6e08d3c8a25c1fe1d90948fc0e04f3 and s1_pilot.py 4e4bef02f29d89d1d9bb20103a3f06e4abf74ab5. No actual data included. This initial execution export contains the baseline plus those exact two changed files, not all new C paths. Imports verified from this exact source location. None of the 22 selected nodes requires a new C module.

CPython 3.13.5; approved wheel ZIP SHA256 8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105; fresh venv with --without-pip; pip 25.0.1/setuptools 80.9.0/wheel 0.45.1 bootstrapped from offline wheelhouse; offline constraints, editable project and dev install, pip check PASS. 27 installed distributions matched CDX report inventory by name/version. PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1. Original unmodified tools/run_s0_checks.py SyntheticOnly audit + plugin; independent subprocess audit rejects key generation. Explicit key-free node batches only; no fixture patch needed. No synthetic signing material recovered. No protected files read, no new key generation.

## Exact executed node inventory (all PASSED)
Scope batch: exit 0, 13 passed in 0.14 s, S0 guard 0 protected access attempts. Raw local log SHA256 3a22a6af5c62dd27c69789573f2554b5e1490fc1f5c624230fea7f53e84c024e.
```
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad0]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad1]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad2]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[0.125]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[2/15]
tests/test_s1_scope.py::test_O07_nested_schedule_is_frozen_and_has_no_protected_keys
tests/test_s1_scope.py::test_O08_protected_keys_bind_exact_generated_subset_only
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[truncated]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[gap]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[duplicate]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[bad-schema]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[nonfinite]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[wrong-end]
```
Pilot batch: exit 0, 5 passed in 13.02 s, S0 guard 0 protected access attempts. Raw local log SHA256 47237a3a41a4475c43b4bb10197da078ea9ec26b7d469c6a7fa73ae91123beff.
```
tests/test_s1_pilot.py::test_S1_coverage_distinct_engine_breadth_and_influence_are_exact
tests/test_s1_pilot.py::test_S1_reference_codec_fractional_debit_and_paid_free
tests/test_s1_pilot.py::test_S1_actual_nonnegative_direct_contrast_cannot_pass
tests/test_s1_pilot.py::test_C01_actual_refill_push_pull_and_cap[A]
tests/test_s1_pilot.py::test_C01_actual_refill_push_pull_and_cap[B]
```
Noninterference batch: exit 0, 4 passed in 0.13 s, S0 guard 0 protected access attempts. Raw local log SHA256 3354a2531e22ef99dedce279672b043cb90df851704997fff602e22cf736b57b.
```
tests/test_s1_noninterference.py::test_O02_O03_O04_default_deny_domain_boundary
tests/test_s1_noninterference.py::test_O13_unit_forbids_restart_interactive_input_and_implicit_launch
tests/test_s1_noninterference.py::test_M01_durable_pair_rejects_a_changed_result_or_manifest[result.json]
tests/test_s1_noninterference.py::test_M01_durable_pair_rejects_a_changed_result_or_manifest[sealed.json]
```
These are documentary transcripts, not byte-identical copies of raw logs. Independent 22/99 credited, 0 failures, 77 outstanding as of checkpoint; do not rerun these 22. CDX claimed 99/99 remains separately identified. No software or target acceptance at this checkpoint.
