# CDX S0 reserve-isolation correction

**Date** 2026-12-02

**Branch** `cdx/s0-synthetic-implementation`

**Reviewed code** `6fcd1fe6796e4db907c9dae79e4a1a98469bae53`

**Exact corrected code and test commit** `5fbc74a26fa0115cf00ff5a4d39a5453f460fc5f`

**Disposition** CDX completed the M-01 reserve-isolation correction under R-01 and verified it in the authorised synthetic suite. Return to PLANNER for narrow independent ENG verification. S0 acceptance and B5 sign-off remain pending.

The branch tip before this correction was `483eb6047f9ac3c9604762aef2ecfb69a51c489c`, which added documentation after the reviewed code. The scope follows Section 2 of ENG's residual verification. RES v0.3.0 at `09f81a6b2ad320ec99b3a8c07246a579554eb4c7`, the technical contract at `8f264c4944f6c8710f947867c9412a67dfae5761`, RES traceability at `cdbe6bd1380092dc5afe4054e8ded68b61b5e549` and the existing synthetic-only authorisation govern this work. [ENG residual verification](https://github.com/bershaa0/thesis-agentic-semcom/blob/808cc080024fbd520a32415778fb2836e98390ff/handoffs/ENG_S0_residual_final_verification.md) · [Researcher authorisation](CDX_S0_implementation_report.md#governing-records-and-exact-authorisation)

## Correction and evidence

Before reading any candidate trajectories or endpoints, the ledger checks the entire ordered search. Every candidate must share one certified inspected-reserve source, retain all inspected engines on its predictor side, and preserve the declared fold, exclusions, protected roles and settings. The ledger records the ordered candidate and reserve identities before assessment. An existing search cannot be replaced with a different order or an expanded reserve.

Prospective direct-size fits, predictions and reference-branch checks use only the certified reserve. The branch check records each declared evaluation engine, actual direct-fit artifact, reference profile and trace digest. These traces provide prospective branch support. The deployed B1 family is built separately from the selected candidate's complete final OOF artifacts. The ledger records immutable manifest confirmation and separate fitting authorisation before the workflow reads the final predictor and tune data. Final fitting verifies that the final predictor snapshot contains the exact precommitted reserve rows and endpoints. Final branch compilation requires the retained inner-fit lineage.

| Requirement | Regression evidence |
|---|---|
| Reject a cross-candidate reserve violation before access or confirmation | `test_R01_cross_candidate_reserve_violation_rejected_before_access` uses candidate A with predictor IDs 1–7 and candidate B with 1–6 plus 8. The common inspected reserve is 1–6, and B's shift includes 7. Both the direct preparation path and the ledger reject a complete predictor subset offered as a prospective input. The ledger also rejects a substituted reserve and a later proposal that moves inspected engine 6 to shift. The test records zero trajectory or endpoint reads and no ledger event for the invalid proposals. |
| Keep a valid smaller reserve and precommitted order | `test_R01_strict_reserve_search_preserves_later_candidate_and_final_oof` uses the two distinct predictor partitions with the certified six-engine reserve. The first candidate is inconclusive, and the second passes. The test observes reserve reads only after order commitment and on IDs 1–6, with actual prospective branch evidence on evaluation engines 5 and 6. Reordering the candidates, expanding the reserve after the outcome, or confirming the wrong candidate fails. Final OOF covers the selected predictor set, including engine 8, after confirmation and separate fit authorisation. No prospective access includes engine 7. |
| Preserve the acceptance chain and baseline fairness | `test_C04_five_actual_negatives_and_separate_final_release` passes the existing five-fold integration through separate final release. The earlier R-01 regression tests still reject missing prerequisites, nonpassing prospective evidence and inadequate actual shift coverage. All six matched-rate/burst mismatch cases and the separately labelled full-reporting case under R-02 pass. |

## Changed files

| Path | Change |
|---|---|
| `src/thesis_lab/access.py` | Bind the common reserve source independently of candidate predictor partitions. Validate the ordered search before any trajectory or endpoint access. |
| `src/thesis_lab/a1.py` | Accept a certified reserve for direct-size prediction and scoring only within its declared engine set. |
| `src/thesis_lab/s0_training.py` | Compute and bind prospective branch evidence inside the reserve. Verify its exact projection in the later final-fit source. |
| `src/thesis_lab/s0_replay.py` | Require final retained inner fits for complete candidate OOF compilation. |
| `src/thesis_lab/s0_workflow.py` | Route final data by header and defer trajectory and endpoint checks until fit authorisation. |
| `tests/test_s0_corrections.py` | Exercise both cross-candidate rejection and successful final compilation with a strict-subset reserve. Update existing fixtures to supply the certified reserve. |
| `context/01_STATE.md` | Record the corrected code, verification and next review. |
| `handoffs/CDX_S0_reserve_isolation_correction_report.md` | Record the correction and full execution transcript. |

## Verification boundary

The audited runner collected 106 tests. It passed 102, failed zero and intentionally deselected four historical cases. Two are parametrisations of the truncated-trajectory test that call the canonical FD001 loader, one exercises the verified canonical reader, and one checks real training-file identity. The export omitted the data directory and empirical configuration. The runner reported zero protected-access attempts, and `pip check` found no broken requirements. The transcript includes dependency versions, the fixture file hash and the canonical synthetic configuration hash.

These results cover logical isolation in the synthetic workflow. Python fixture objects and the synthetic ledger provide no process or OS enforcement for real-data custody. Operational B2 and independent ENG verification remain outstanding. No real FD001 reads, hashes or metadata inspection, empirical settings activation, actual allocation, pilot access, preregistration lock, merges or Phase 3B work occurred. D-013 remains dormant.

## Reproduction

From the repository root with Bash and Python 3.12.14:

```bash
set -euo pipefail
code=5fbc74a26fa0115cf00ff5a4d39a5453f460fc5f
verification=$(mktemp -d)
mkdir "$verification/source"
git archive "$code" -- pyproject.toml configs/s0_synthetic_fixture.json src tests \
  tools/run_s0_checks.py handoffs/CDX_phase_2_correction_constraints.txt |
  tar -xf - -C "$verification/source"
cd "$verification/source"
python3 -m venv "$verification/venv"
source "$verification/venv/bin/activate"
python -m pip --no-cache-dir --disable-pip-version-check install \
  -c handoffs/CDX_phase_2_correction_constraints.txt -e '.[dev]'
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
printf 'Code/test commit %s\n' "$code"
python -m pip --no-cache-dir check
python tools/run_s0_checks.py
```

## Verification transcript

```text
Code/test commit 5fbc74a26fa0115cf00ff5a4d39a5453f460fc5f
Linux 6.18.64 x86_64
glibc 2.41
Debian GNU/Linux 13 (trixie)
Python 3.12.14 (main, Aug 25 2026, 14:00:49) [Clang 22.1.3 ]
pip 25.0.1 from /tmp/thesis-s0-reserve.xf1LsX/venv/lib/python3.12/site-packages/pip (python 3.12)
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
Imported thesis_lab from the allowlisted export

$ python -m pip --no-cache-dir check
No broken requirements found.

$ sha256sum (fixture, source, tests, runner and dependency files only)
1c90698e98990b18c85f679ee3dfb75df666b04710e159de241fb4ba88bf96d7  configs/s0_synthetic_fixture.json
625fce29cb2da258f4f1ef9e8105a120ae0aa242c70c01fc6a2519377cb5f120  tests/s0_fixtures.py
c9ccc62697f80a927da6e83e71c9c53da35a56100fc665ad40206889dd86c87c  tests/test_s0_a1.py
4c99ab32ed89c36b06ba3fd00a20bfb8ddf2e74a61e5ce7e5ca6520a943e7411  tests/test_s0_b1_replay.py
54a1ffeaa9811cce3ca4a3f1fa751d70388f0c6ac35a1a6cc3bbb986d25fb4ba  tests/test_s0_corrections.py
98ca58110e43a63969f94458319c284545dc7a591b1159cadf6ea97694b07868  tests/test_s0_diagnostics_access.py
f161eb79a5f4bbf9decd7378f006acbeabdad30a5b5e8ac3d1ae63e7d0f5bbd5  tools/run_s0_checks.py
23f8081d312f48a36d69290bfc6ee7174e1b33e4d4c36b42c45af1c912838894  handoffs/CDX_phase_2_correction_constraints.txt
ea84add18b716bc34fa3de4bd7e193b4fa16a3b8f543e8066ce6e54dd8ca93bb  src/thesis_lab/a1.py
646e98fcd3ca28feb255f394ad5d6ee810677cea1a4b8dc01bdf2fe38c6d442d  src/thesis_lab/access.py
b8fbf8888832f766039bea0bd47c1ceaa3a367e055f71599a60ae4b88c62d816  src/thesis_lab/s0_replay.py
abb6bdcb51ba3b73f45fdad98bb19f52652dae4d8c202b21d2f780c2ef5f560e  src/thesis_lab/s0_training.py
d795225fd7fef6d85af3ade0a6c8b5d19153f0114b119c08e89004dd56f61f4a  src/thesis_lab/s0_workflow.py
Canonical S0 config: 143f0fb6fba0be43bf54a8d67f99ee17994b369e57367b3b8c8760298e60edbb

$ python tools/run_s0_checks.py
============================= test session starts ==============================
platform linux -- Python 3.12.14, pytest-9.2.0, pluggy-1.7.0 -- /tmp/thesis-s0-reserve.xf1LsX/venv/bin/python
rootdir: /tmp/thesis-s0-reserve.xf1LsX/source
configfile: pyproject.toml
collecting ... collected 106 items / 4 deselected / 102 selected

tests/test_budget.py::test_ledger_counts_both_directions PASSED          [  0%]
tests/test_budget.py::test_bucket_accrues_by_observed_cycles_and_caps PASSED [  1%]
tests/test_budget.py::test_overspend_raises PASSED                       [  2%]
tests/test_scoring.py::test_boundaries PASSED                            [  3%]
tests/test_scoring.py::test_warning_after_failure_rejected PASSED        [  4%]
tests/test_scoring.py::test_summary_counts_sum_to_n PASSED               [  5%]
tests/test_splits.py::test_each_engine_tested_once_and_no_overlap PASSED [  6%]
tests/test_splits.py::test_deterministic PASSED                          [  7%]
tests/test_phase2_data.py::test_loader_preserves_keys_and_orders_shuffled_rows PASSED [  8%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[short] PASSED [  9%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[nan] PASSED [ 10%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[fractional] PASSED [ 11%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[gap] PASSED [ 12%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[duplicate] PASSED [ 13%]
tests/test_phase2_data.py::test_outer_partition_and_explicit_role_manifest PASSED [ 14%]
tests/test_phase2_data.py::test_features_are_prefix_causal_and_do_not_use_metadata_or_other_engines PASSED [ 15%]
tests/test_phase2_data.py::test_oof_lineage_and_frozen_predictor_reject_unapproved_roles PASSED [ 16%]
tests/test_phase2_diagnostics.py::test_matched_reports_cluster_by_engine_and_stratify_actual_reference PASSED [ 17%]
tests/test_phase2_diagnostics.py::test_simultaneous_bounds_reuse_engine_weights_and_use_erratum_sign PASSED [ 18%]
tests/test_phase2_diagnostics.py::test_request_targets_are_retained_but_request_contrasts_and_eligibility_are_gated PASSED [ 19%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family0] PASSED [ 20%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family1] PASSED [ 21%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family2] PASSED [ 22%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family3] PASSED [ 23%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family4] PASSED [ 24%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family5] PASSED [ 25%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family6] PASSED [ 26%]
tests/test_phase2_replay.py::test_shared_budget_has_full_balance_exact_refills_and_atomic_transactions PASSED [ 27%]
tests/test_phase2_replay.py::test_failed_encoding_cannot_partially_charge_request_reply PASSED [ 28%]
tests/test_phase2_replay.py::test_replay_orders_push_request_reply_and_alarm_with_local_observations PASSED [ 29%]
tests/test_phase2_replay.py::test_post_reply_masks_unaffordable_warning_and_terminal_cycle_is_observed PASSED [ 30%]
tests/test_phase2_replay.py::test_pending_pushes_coalesce_and_send_latest_risk_when_affordable PASSED [ 31%]
tests/test_phase2_replay.py::test_reply_clears_pending_push_and_updates_the_sender_reference PASSED [ 32%]
tests/test_phase2_replay.py::test_oof_lineage_connects_to_development_branch_targets PASSED [ 33%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[risk_packet-0.1-None] PASSED [ 34%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[request-None-None] PASSED [ 35%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[reply-0.8-None] PASSED [ 36%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[alarm-None-None] PASSED [ 37%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[config-None-ok] PASSED [ 38%]
tests/test_phase2_replay.py::test_paired_replay_requires_same_schema_even_with_equal_byte_counts PASSED [ 39%]
tests/test_phase2_replay.py::test_maximum_silence_reason_is_traced PASSED [ 40%]
tests/test_phase2_replay.py::test_budget_managers_isolate_engines_and_reject_inactive_events PASSED [ 41%]
tests/test_s0_a1.py::test_A01_real_fixture_fit_uses_only_training_climatology_and_prefix_features PASSED [ 42%]
tests/test_s0_a1.py::test_A01_paired_brier_weights_engines_before_rows PASSED [ 43%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[empty] PASSED [ 44%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[duplicate] PASSED [ 45%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[missing] PASSED [ 46%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[nan] PASSED  [ 47%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[outside] PASSED [ 48%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[target] PASSED [ 49%]
tests/test_s0_a1.py::test_A02_lineage_comparator_and_attempt_completeness PASSED [ 50%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.75-PASS] PASSED [ 50%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.5-FAIL] PASSED [ 51%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.25-FAIL] PASSED [ 52%]
tests/test_s0_a1.py::test_A04_influence_capacity_rationale_and_first_admissible PASSED [ 53%]
tests/test_s0_a1.py::test_T1_empirical_paths_and_foreign_subsets_fail_closed PASSED [ 54%]
tests/test_s0_b1_replay.py::test_B01_eligibility_checks_every_engine_before_ranking PASSED [ 55%]
tests/test_s0_b1_replay.py::test_B02_counts_unique_engines_and_stratifies_actual_reference_and_feasibility PASSED [ 56%]
tests/test_s0_b1_replay.py::test_B03_full_grid_ordered_parents_and_dedup_without_merging_protected_axes PASSED [ 57%]
tests/test_s0_b1_replay.py::test_B04_lookup_status_rank_mean_tie_priority_and_first_level PASSED [ 58%]
tests/test_s0_b1_replay.py::test_P01_pair_preserves_complete_configuration_and_reference_only_parity PASSED [ 59%]
tests/test_s0_b1_replay.py::test_P01_all_declared_baseline_adapters_use_the_same_wire_codec PASSED [ 60%]
tests/test_s0_b1_replay.py::test_T3_T4_T5_bound_branch_rows_drive_learned_replay_and_reporting PASSED [ 61%]
tests/test_s0_b1_replay.py::test_P02_charges_exact_startup_and_alarm_and_atomic_shared_budget PASSED [ 62%]
tests/test_s0_b1_replay.py::test_P03_events_respect_terminal_request_mask_reply_reset_and_absorption PASSED [ 63%]
tests/test_s0_diagnostics_access.py::test_R01_only_complete_common_V0_and_term_specific_signed_contrasts PASSED [ 64%]
tests/test_s0_diagnostics_access.py::test_R01_paid_and_free_replay_share_prefix_reply_and_rules PASSED [ 65%]
tests/test_s0_diagnostics_access.py::test_R02_recomputes_actual_post_debit_scope_and_keeps_transaction_denominator PASSED [ 66%]
tests/test_s0_diagnostics_access.py::test_R03_paired_occupancy_and_mandatory_registry PASSED [ 67%]
tests/test_s0_diagnostics_access.py::test_R04_entry_mass_and_classwise_reliability_keep_required_zero_engines PASSED [ 68%]
tests/test_s0_diagnostics_access.py::test_R05_optional_intervals_disabled_and_fail_without_altering_point PASSED [ 69%]
tests/test_s0_diagnostics_access.py::test_X01_paired_worlds_perturb_foreign_outcomes_counts_and_terminal_bits[False] PASSED [ 70%]
tests/test_s0_diagnostics_access.py::test_X01_paired_worlds_perturb_foreign_outcomes_counts_and_terminal_bits[True] PASSED [ 71%]
tests/test_s0_diagnostics_access.py::test_X02_release_is_bound_and_consumed_before_read_abort_across_restart PASSED [ 72%]
tests/test_s0_diagnostics_access.py::test_X03_reference_only_still_needs_separate_test_clearance_and_study_seal PASSED [ 73%]
tests/test_s0_diagnostics_access.py::test_X03_structural_corruption_blocks_test_after_valid_shift_attempt PASSED [ 74%]
tests/test_s0_diagnostics_access.py::test_T2_frozen_full_fit_can_score_only_a_consumed_generated_shift_subset PASSED [ 75%]
tests/test_s0_corrections.py::test_C01_reject_registry_substitution_and_accepts_only_actual_frozen_scope PASSED [ 76%]
tests/test_s0_corrections.py::test_C02_reject_partial_shift_and_tampered_predictions_or_declared_rows PASSED [ 77%]
tests/test_s0_corrections.py::test_C03_reject_incomplete_forged_and_out_of_scope_oof PASSED [ 78%]
tests/test_s0_corrections.py::test_C04_caller_pass_read_completion_and_substituted_results_cannot_unlock PASSED [ 79%]
tests/test_s0_corrections.py::test_M01_prospective_candidate_is_bound_to_cohorts_reserve_and_actual_fits PASSED [ 80%]
tests/test_s0_corrections.py::test_M01_common_holdout_has_actual_sizes_without_replacing_retained_oof_fits PASSED [ 81%]
tests/test_s0_corrections.py::test_M02_actual_learned_completed_transactions_and_infeasible_v0 PASSED [ 82%]
tests/test_s0_corrections.py::test_M03_r4_reporting_provenance_by_actual_branch_and_comparator PASSED [ 83%]
tests/test_s0_corrections.py::test_M04_mandatory_reductions_and_scope_reject_dropped_policy PASSED [ 84%]
tests/test_s0_corrections.py::test_M05_custodian_routes_worlds_actual_tune_and_learned_artifacts PASSED [ 85%]
tests/test_s0_corrections.py::test_C04_five_actual_negatives_and_separate_final_release PASSED [ 86%]
tests/test_s0_corrections.py::test_R01_nonpassing_prospective_attempts_cannot_confirm_or_freeze[failed_actual_a1a] PASSED [ 87%]
tests/test_s0_corrections.py::test_R01_nonpassing_prospective_attempts_cannot_confirm_or_freeze[inconclusive_s_plan] PASSED [ 88%]
tests/test_s0_corrections.py::test_R01_manifest_selection_and_prerequisite_bindings_are_mandatory PASSED [ 89%]
tests/test_s0_corrections.py::test_R01_negative_brier_does_not_rescue_unmet_actual_shift_coverage PASSED [ 90%]
tests/test_s0_corrections.py::test_R01_precommitted_order_and_final_fit_after_confirmation PASSED [ 91%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change0-periodic] PASSED [ 92%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change0-event] PASSED [ 93%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change0-edge_alarm] PASSED [ 94%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change1-periodic] PASSED [ 95%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change1-event] PASSED [ 96%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change1-edge_alarm] PASSED [ 97%]
tests/test_s0_corrections.py::test_R02_full_reporting_remains_a_separate_information_reference PASSED [ 98%]
tests/test_s0_corrections.py::test_R01_cross_candidate_reserve_violation_rejected_before_access PASSED [ 99%]
tests/test_s0_corrections.py::test_R01_strict_reserve_search_preserves_later_candidate_and_final_oof PASSED [100%]

S0 guard: 0 protected access attempts
====================== 102 passed, 4 deselected in 23.68s ======================
```
