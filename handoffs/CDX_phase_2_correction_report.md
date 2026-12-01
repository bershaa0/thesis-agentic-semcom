# CDX Phase 2 correction report

Date: 2026-12-01
Branch: `cdx/phase-2-development`
Reviewed implementation: `93f03a42947b2702f7553c2f4b05a3afb89586b0`
Corrected code and tests: `6a7261ba168e8114d3c5ce92a3225ccca96fac95`
Disposition: Corrections submitted for targeted independent ENG re-verification. Phase 2 acceptance is pending.

Inputs: [ENG review at 0b329a6](https://github.com/bershaa0/thesis-agentic-semcom/blob/0b329a6499b08fedf5a15a9acc12d08aff3437a1/handoffs/ENG_phase_2_implementation_review.md), [RES v0.2.4 and v0.2.5 erratum at f1d529a](https://github.com/bershaa0/thesis-agentic-semcom/tree/f1d529ae8b603e0c5ae5e6d4a5c83d57eeff8e30/proposal), and [ENG contract and authorisation at a6d2a9e](https://github.com/bershaa0/thesis-agentic-semcom/tree/a6d2a9ec8079de8d5e8203efafec25832bf61dad/handoffs). Local and remote branch tips matched the reviewed implementation before correction.

## Finding-by-finding closure evidence

| Finding | CDX correction | Verification |
|---|---|---|
| B-01 | `oof_risks` returns immutable per-engine streams carrying their inner-fold lineage. The stream fingerprint covers engine ID, ordered cycle risks, manifest, and predictor artifact identity. Development branch generation requires the bundle and verifies its binding before replay. | The OOF-to-branch integration test rejects a raw full-fit Series, a full-fit lineage, a wrong inner-fold lineage, and substituted full-fit values under valid OOF lineage. |
| B-02 | Both fitting entry points require `RunToFailureData`. The real FD001 factory verifies the researcher-provided canonical training bytes before parsing the same buffer. The synthetic factory requires independently declared endpoints. The generic parser continues to accept truncated inputs for permitted inference. | Parameterised tests reject a structurally valid but truncated file under the training filename, including reused engine IDs, for both fitting paths. The verified reader test checks supplied engine selection and detached row access. |
| M-01 | REQUEST branch labels remain available. Comparison construction excludes REQUEST whether it is the candidate or the reference. The diagnostics expose a gated status when no permitted comparison remains. | The mixed-feasibility regression retains a WARN/WAIT contrast and confirms a REQUEST contrast cannot enter the family or become eligible. The corrected D-015 sign test still passes. |
| M-02 | The codec fingerprints layouts and ordered fields for all packet kinds. Paired replay requires a common fingerprint before consuming risk inputs. Wire decoding verifies the envelope and canonical bytes before any packet debit. Replay delivers the decoded push/reply. | All five packet kinds round-trip. A pair with different layouts and equal byte counts is refused. Equivalent big-endian layout notation produces the same fingerprint. Transaction rollback and per-engine ledger isolation also pass. |
| M-03 | Each observed cycle has an immutable edge event with risk, prior delivered reference, all applicable triggers, affordability, pending state before evaluation and after push handling, and actual push/reply delivery and end-of-cycle pending state. | Tests cover initial report, risk change, maximum silence, unaffordable push, coalescing, latest-risk delivery, and clearing a pending flag on reply. |
| M-04 | The default path now resolves to `data/train_FD001.txt`. The explicit configuration command in [data/README.md](../data/README.md) checks identity and readability without parsing rows. | The unit test and the shell command both verified the configured checked-in file at 3,515,356 bytes. Only the path changed in the default configuration. |
| M-05 | A fresh virtual environment was installed with the exact dependency constraints and used to run the full suite and `pip check`. | 46 passed. No broken requirements found. The full command output, OS, interpreter and installed package versions appear below. |

The tests also assert that the first-cycle mean equals the current sensor value. Parent-route deduplication remains deferred with the unspecified parent hierarchy. The byte layouts exercised here are fixtures. The existing required semantic fields and caller-supplied wire layout contract are retained.

Predictor fitting and replay tests used synthetic data. The real training file was read only for byte identity. No dataset role allocation, held-out evaluation, REQUEST value estimation, numerical calibration or preregistration lock was performed. ENG-003/004/005 and Section 4.7.6 remain gated.

## Reproduce the verification

From the repository root on Linux with Python 3.12.14:

```bash
validation=$(mktemp -d)
python3 -m venv "$validation"
source "$validation/bin/activate"
python -m pip --no-cache-dir install pip==25.0.1
python -m pip --no-cache-dir install -c handoffs/CDX_phase_2_correction_constraints.txt -e '.[dev]'
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
python -m pip --no-cache-dir check
python -m thesis_lab.data --config configs/default.yaml
python -m pytest -p no:cacheprovider -vv
```

## Verification transcript

```text
6a7261ba168e8114d3c5ce92a3225ccca96fac95
Linux 6.18.64 x86_64
glibc 2.41
Debian GNU/Linux 13 (trixie)
Python 3.12.14 (main, Aug 25 2026, 14:00:49) [Clang 22.1.3 ]
pip 25.0.1 from /tmp/thesis-correction-venv.4TbJEG/lib/python3.12/site-packages/pip (python 3.12)
cloudpickle==3.1.3
contourpy==1.4.0
cycler==0.12.1
fonttools==4.69.1
iniconfig==2.3.1
joblib==1.6.0
kiwisolver==1.5.1
matplotlib==3.11.2
narwhals==2.29.0
numpy==2.5.5
packaging==26.4
pandas==3.1.1
pillow==13.0.0
pip==25.0.1
pluggy==1.7.0
Pygments==2.21.0
pyparsing==3.3.3
pytest==9.2.0
python-dateutil==4.0.0
PyYAML==6.0.4
scikit-learn==1.9.1
scipy==1.18.1
thesis-lab==0.1.0
threadpoolctl==3.8.0
tzdata==2026.6

$ python -m pip --no-cache-dir check
No broken requirements found.

$ python -m thesis_lab.data --config configs/default.yaml
data/train_FD001.txt: readable, 3515356 bytes, canonical FD001 training SHA-256 verified

$ python -m pytest -p no:cacheprovider -vv
============================= test session starts ==============================
platform linux -- Python 3.12.14, pytest-9.2.0, pluggy-1.7.0 -- /tmp/thesis-correction-venv.4TbJEG/bin/python
rootdir: /workspace/thesis-agentic-semcom
configfile: pyproject.toml
testpaths: tests
collecting ... collected 46 items

tests/test_budget.py::test_ledger_counts_both_directions PASSED          [  2%]
tests/test_budget.py::test_bucket_accrues_by_observed_cycles_and_caps PASSED [  4%]
tests/test_budget.py::test_overspend_raises PASSED                       [  6%]
tests/test_phase2_data.py::test_loader_preserves_keys_and_orders_shuffled_rows PASSED [  8%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[short] PASSED [ 10%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[nan] PASSED [ 13%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[fractional] PASSED [ 15%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[gap] PASSED [ 17%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[duplicate] PASSED [ 19%]
tests/test_phase2_data.py::test_outer_partition_and_explicit_role_manifest PASSED [ 21%]
tests/test_phase2_data.py::test_features_are_prefix_causal_and_do_not_use_metadata_or_other_engines PASSED [ 23%]
tests/test_phase2_data.py::test_oof_lineage_and_frozen_predictor_reject_unapproved_roles PASSED [ 26%]
tests/test_phase2_data.py::test_truncated_trajectory_cannot_create_training_labels[fit_frozen_predictor] PASSED [ 28%]
tests/test_phase2_data.py::test_truncated_trajectory_cannot_create_training_labels[oof_risks] PASSED [ 30%]
tests/test_phase2_data.py::test_verified_fd001_reader_retains_only_explicit_engines PASSED [ 32%]
tests/test_phase2_data.py::test_configured_fd001_path_resolves_to_canonical_training_file PASSED [ 34%]
tests/test_phase2_diagnostics.py::test_matched_reports_cluster_by_engine_and_stratify_actual_reference PASSED [ 36%]
tests/test_phase2_diagnostics.py::test_simultaneous_bounds_reuse_engine_weights_and_use_erratum_sign PASSED [ 39%]
tests/test_phase2_diagnostics.py::test_request_targets_are_retained_but_request_contrasts_and_eligibility_are_gated PASSED [ 41%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family0] PASSED [ 43%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family1] PASSED [ 45%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family2] PASSED [ 47%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family3] PASSED [ 50%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family4] PASSED [ 52%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family5] PASSED [ 54%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family6] PASSED [ 56%]
tests/test_phase2_replay.py::test_shared_budget_has_full_balance_exact_refills_and_atomic_transactions PASSED [ 58%]
tests/test_phase2_replay.py::test_failed_encoding_cannot_partially_charge_request_reply PASSED [ 60%]
tests/test_phase2_replay.py::test_replay_orders_push_request_reply_and_alarm_with_local_observations PASSED [ 63%]
tests/test_phase2_replay.py::test_post_reply_masks_unaffordable_warning_and_terminal_cycle_is_observed PASSED [ 65%]
tests/test_phase2_replay.py::test_pending_pushes_coalesce_and_send_latest_risk_when_affordable PASSED [ 67%]
tests/test_phase2_replay.py::test_reply_clears_pending_push_and_updates_the_sender_reference PASSED [ 69%]
tests/test_phase2_replay.py::test_oof_lineage_connects_to_development_branch_targets PASSED [ 71%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[risk_packet-0.1-None] PASSED [ 73%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[request-None-None] PASSED [ 76%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[reply-0.8-None] PASSED [ 78%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[alarm-None-None] PASSED [ 80%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[config-None-ok] PASSED [ 82%]
tests/test_phase2_replay.py::test_paired_replay_requires_same_schema_even_with_equal_byte_counts PASSED [ 84%]
tests/test_phase2_replay.py::test_maximum_silence_reason_is_traced PASSED [ 86%]
tests/test_phase2_replay.py::test_budget_managers_isolate_engines_and_reject_inactive_events PASSED [ 89%]
tests/test_scoring.py::test_boundaries PASSED                            [ 91%]
tests/test_scoring.py::test_warning_after_failure_rejected PASSED        [ 93%]
tests/test_scoring.py::test_summary_counts_sum_to_n PASSED               [ 95%]
tests/test_splits.py::test_each_engine_tested_once_and_no_overlap PASSED [ 97%]
tests/test_splits.py::test_deterministic PASSED                          [100%]

============================== 46 passed in 1.66s ==============================
```
