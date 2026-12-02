# CDX S0 final residual correction

**Date** 2026-12-02

**Branch** `cdx/s0-synthetic-implementation`

**Reviewed code** `49d667b4cd0494bda140cdd843ba5f01a02e456c`

**Exact corrected code and test commit** `6fcd1fe6796e4db907c9dae79e4a1a98469bae53`

**Disposition** Both residual corrections implemented and verified in the authorised synthetic suite. Return to PLANNER for bounded independent ENG verification. S0 acceptance and B5 sign-off remain pending.

The branch started at `a56e5cc75a4edbf34fe8be532f0a7685e8947d05`. The two files changed between the reviewed code and that tip were the targeted correction report and project state. The normative and technical pins and researcher authorisation are recorded in the earlier handoffs. [ENG final residual findings](https://github.com/bershaa0/thesis-agentic-semcom/blob/ebf51f16f2f14e3c88c913573968ab2979b532e9/handoffs/ENG_S0_targeted_final_verification.md) · [S0 authorisation](CDX_S0_implementation_report.md#governing-records-and-exact-authorisation)

## Residual closure and regression evidence

| Finding | Correction | Regression evidence |
|---|---|---|
| R-01 prospective acceptance | The ledger precommits the local candidate order before executing actual synthetic direct-size attempts and OOF evidence checks. Only the first successful A1a/S_plan candidate can receive an immutable confirmation that binds the exact selected manifest, candidate and source. Separate synthetic ENG review, researcher confirmation and final-fit approval are required before final models are fitted. The frozen artifact, release approval and consumed shift result carry the prerequisite identity. Shift acceptance requires both the strict negative paired Brier contrast and the confirmed essential coverage rule applied to the actual paired engines, eligible rows and class counts. | `test_R01_nonpassing_prospective_attempts_cannot_confirm_or_freeze` rejects actual failed A1a and inconclusive S_plan. `test_R01_manifest_selection_and_prerequisite_bindings_are_mandatory` rejects absent evidence, a receipt from another ledger, changed manifest, reused confirmation, mismatched source, substituted search evidence and absent or altered release prerequisites. `test_R01_precommitted_order_and_final_fit_after_confirmation` verifies first-admissible order and that final fits occur only after confirmation and separate approval. `test_R01_negative_brier_does_not_rescue_unmet_actual_shift_coverage` verifies that an authentic negative contrast with insufficient class coverage produces a terminal stop. The existing five-fold positive integration proceeds through all prerequisites and still requires separate generated test clearance. |
| R-02 baseline fairness | Exact declared rates and burst caps must agree across the fixed-age reference and every budget-matched periodic, event and edge-alarm baseline. The learned comparison inherits the fixed reference's settings as before. Full reporting may declare independent resources and remains labelled `information_reference` with its actual charged bytes. | `test_R02_reject_budget_matched_baseline_allowance_mismatch` rejects both mismatch types independently for each of the three baselines. `test_R02_full_reporting_remains_a_separate_information_reference` accepts equivalent rate representations for matched policies and different rate/burst settings for full reporting. It verifies the information-reference label on actual replay reports. |

## Exact changed files

| Path | Change |
|---|---|
| `src/thesis_lab/access.py` | Persistent ordered search, immutable confirmation, separate fit authorisation and prerequisite-bound release and acceptance. |
| `src/thesis_lab/s0_training.py` | Split prospective direct-size fits from post-confirmation final fits. Issue the actual selection receipt and apply the existing predeclared coverage rule to measured cohorts. |
| `src/thesis_lab/s0_replay.py` | Reuse certified OOF branch compilation for prospective evidence. Final compilation retains the check against actual retained final inner artifacts. |
| `src/thesis_lab/s0_workflow.py` | Require the ledger transition for freezing and apply essential coverage to actual shift results. Check matched rate and burst while retaining full reporting as the information reference. |
| `tests/test_s0_corrections.py` | Residual negative and positive tests. Route the existing integrated tests through the prerequisite sequence. |
| `tests/test_s0_diagnostics_access.py` | Preserve earlier restart, abort, read-only and provenance regressions under the prerequisite sequence. |
| `context/01_STATE.md` | Record the handoff and identify the tested commit. |
| `handoffs/CDX_S0_final_residual_correction_report.md` | This report and exact execution transcript. |

## Verification boundary and outstanding work

The audited runner collected 104 cases. It passed 100, failed zero and intentionally deselected four historical cases. Two of those cases call the canonical loader with truncated test fixtures, one checks the canonical reader, and one checks the actual FD001 file identity. The allowlisted export omitted the entire data directory, and the runner reported zero protected-access attempts. `pip check` found no broken requirements.

All data, candidate plans, approvals and release tokens used here are synthetic fixtures. The result establishes logical ordering and binding in the existing synthetic ledger. Operational B2 access, process and custody controls still require their separate audit. No real FD001 reads, hashes or metadata inspection, empirical activation, actual allocation, pilot access, preregistration lock, merge, or Phase 3B work occurred. D-013 remains dormant. S0 acceptance awaits independent ENG verification.

## Exact reproduction

From the repository root with Python 3.12.14 and Bash:

```bash
set -euo pipefail
code=6fcd1fe6796e4db907c9dae79e4a1a98469bae53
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
Code/test commit 6fcd1fe6796e4db907c9dae79e4a1a98469bae53
Linux 6.18.64 x86_64
glibc 2.41
Debian GNU/Linux 13 (trixie)
Python 3.12.14 (main, Aug 25 2026, 14:00:49) [Clang 22.1.3 ]
pip 25.0.1 from /tmp/thesis-s0-residual.RWMnxc/venv/lib/python3.12/site-packages/pip (python 3.12)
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

$ sha256sum (fixture, changed source, regressions, runner and dependency files only)
1c90698e98990b18c85f679ee3dfb75df666b04710e159de241fb4ba88bf96d7  configs/s0_synthetic_fixture.json
625fce29cb2da258f4f1ef9e8105a120ae0aa242c70c01fc6a2519377cb5f120  tests/s0_fixtures.py
c9ccc62697f80a927da6e83e71c9c53da35a56100fc665ad40206889dd86c87c  tests/test_s0_a1.py
4c99ab32ed89c36b06ba3fd00a20bfb8ddf2e74a61e5ce7e5ca6520a943e7411  tests/test_s0_b1_replay.py
db97b706b6104af12a81fa66dc2a183c67ff16fe51fe56441935bfc3a4e8855e  tests/test_s0_corrections.py
98ca58110e43a63969f94458319c284545dc7a591b1159cadf6ea97694b07868  tests/test_s0_diagnostics_access.py
f161eb79a5f4bbf9decd7378f006acbeabdad30a5b5e8ac3d1ae63e7d0f5bbd5  tools/run_s0_checks.py
23f8081d312f48a36d69290bfc6ee7174e1b33e4d4c36b42c45af1c912838894  handoffs/CDX_phase_2_correction_constraints.txt
4e056fc2b206acd63808ceb3db478ff02b81847f9262adcab8ae09217531735e  src/thesis_lab/access.py
406c1b8a0b1b19e5bdb2fba184c87382bbdb6f385d598c6a58ca9289bfcbec4a  src/thesis_lab/s0_replay.py
e55456e8fa0c932bce8221f8fde3d9329a812a589c20fa60e2bec675e72dd2a7  src/thesis_lab/s0_training.py
aab535626ebe550973d9be7b42522983bb42c05f040d741838cb67a0bb0d2f25  src/thesis_lab/s0_workflow.py
Canonical S0 config: 143f0fb6fba0be43bf54a8d67f99ee17994b369e57367b3b8c8760298e60edbb

$ python tools/run_s0_checks.py
============================= test session starts ==============================
platform linux -- Python 3.12.14, pytest-9.2.0, pluggy-1.7.0 -- /tmp/thesis-s0-residual.RWMnxc/venv/bin/python
rootdir: /tmp/thesis-s0-residual.RWMnxc/source
configfile: pyproject.toml
collecting ... collected 104 items / 4 deselected / 100 selected

tests/test_budget.py::test_ledger_counts_both_directions PASSED          [  1%]
tests/test_budget.py::test_bucket_accrues_by_observed_cycles_and_caps PASSED [  2%]
tests/test_budget.py::test_overspend_raises PASSED                       [  3%]
tests/test_scoring.py::test_boundaries PASSED                            [  4%]
tests/test_scoring.py::test_warning_after_failure_rejected PASSED        [  5%]
tests/test_scoring.py::test_summary_counts_sum_to_n PASSED               [  6%]
tests/test_splits.py::test_each_engine_tested_once_and_no_overlap PASSED [  7%]
tests/test_splits.py::test_deterministic PASSED                          [  8%]
tests/test_phase2_data.py::test_loader_preserves_keys_and_orders_shuffled_rows PASSED [  9%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[short] PASSED [ 10%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[nan] PASSED [ 11%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[fractional] PASSED [ 12%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[gap] PASSED [ 13%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[duplicate] PASSED [ 14%]
tests/test_phase2_data.py::test_outer_partition_and_explicit_role_manifest PASSED [ 15%]
tests/test_phase2_data.py::test_features_are_prefix_causal_and_do_not_use_metadata_or_other_engines PASSED [ 16%]
tests/test_phase2_data.py::test_oof_lineage_and_frozen_predictor_reject_unapproved_roles PASSED [ 17%]
tests/test_phase2_diagnostics.py::test_matched_reports_cluster_by_engine_and_stratify_actual_reference PASSED [ 18%]
tests/test_phase2_diagnostics.py::test_simultaneous_bounds_reuse_engine_weights_and_use_erratum_sign PASSED [ 19%]
tests/test_phase2_diagnostics.py::test_request_targets_are_retained_but_request_contrasts_and_eligibility_are_gated PASSED [ 20%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family0] PASSED [ 21%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family1] PASSED [ 22%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family2] PASSED [ 23%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family3] PASSED [ 24%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family4] PASSED [ 25%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family5] PASSED [ 26%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family6] PASSED [ 27%]
tests/test_phase2_replay.py::test_shared_budget_has_full_balance_exact_refills_and_atomic_transactions PASSED [ 28%]
tests/test_phase2_replay.py::test_failed_encoding_cannot_partially_charge_request_reply PASSED [ 29%]
tests/test_phase2_replay.py::test_replay_orders_push_request_reply_and_alarm_with_local_observations PASSED [ 30%]
tests/test_phase2_replay.py::test_post_reply_masks_unaffordable_warning_and_terminal_cycle_is_observed PASSED [ 31%]
tests/test_phase2_replay.py::test_pending_pushes_coalesce_and_send_latest_risk_when_affordable PASSED [ 32%]
tests/test_phase2_replay.py::test_reply_clears_pending_push_and_updates_the_sender_reference PASSED [ 33%]
tests/test_phase2_replay.py::test_oof_lineage_connects_to_development_branch_targets PASSED [ 34%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[risk_packet-0.1-None] PASSED [ 35%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[request-None-None] PASSED [ 36%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[reply-0.8-None] PASSED [ 37%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[alarm-None-None] PASSED [ 38%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[config-None-ok] PASSED [ 39%]
tests/test_phase2_replay.py::test_paired_replay_requires_same_schema_even_with_equal_byte_counts PASSED [ 40%]
tests/test_phase2_replay.py::test_maximum_silence_reason_is_traced PASSED [ 41%]
tests/test_phase2_replay.py::test_budget_managers_isolate_engines_and_reject_inactive_events PASSED [ 42%]
tests/test_s0_a1.py::test_A01_real_fixture_fit_uses_only_training_climatology_and_prefix_features PASSED [ 43%]
tests/test_s0_a1.py::test_A01_paired_brier_weights_engines_before_rows PASSED [ 44%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[empty] PASSED [ 45%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[duplicate] PASSED [ 46%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[missing] PASSED [ 47%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[nan] PASSED  [ 48%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[outside] PASSED [ 49%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[target] PASSED [ 50%]
tests/test_s0_a1.py::test_A02_lineage_comparator_and_attempt_completeness PASSED [ 51%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.75-PASS] PASSED [ 52%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.5-FAIL] PASSED [ 53%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.25-FAIL] PASSED [ 54%]
tests/test_s0_a1.py::test_A04_influence_capacity_rationale_and_first_admissible PASSED [ 55%]
tests/test_s0_a1.py::test_T1_empirical_paths_and_foreign_subsets_fail_closed PASSED [ 56%]
tests/test_s0_b1_replay.py::test_B01_eligibility_checks_every_engine_before_ranking PASSED [ 57%]
tests/test_s0_b1_replay.py::test_B02_counts_unique_engines_and_stratifies_actual_reference_and_feasibility PASSED [ 58%]
tests/test_s0_b1_replay.py::test_B03_full_grid_ordered_parents_and_dedup_without_merging_protected_axes PASSED [ 59%]
tests/test_s0_b1_replay.py::test_B04_lookup_status_rank_mean_tie_priority_and_first_level PASSED [ 60%]
tests/test_s0_b1_replay.py::test_P01_pair_preserves_complete_configuration_and_reference_only_parity PASSED [ 61%]
tests/test_s0_b1_replay.py::test_P01_all_declared_baseline_adapters_use_the_same_wire_codec PASSED [ 62%]
tests/test_s0_b1_replay.py::test_T3_T4_T5_bound_branch_rows_drive_learned_replay_and_reporting PASSED [ 63%]
tests/test_s0_b1_replay.py::test_P02_charges_exact_startup_and_alarm_and_atomic_shared_budget PASSED [ 64%]
tests/test_s0_b1_replay.py::test_P03_events_respect_terminal_request_mask_reply_reset_and_absorption PASSED [ 65%]
tests/test_s0_diagnostics_access.py::test_R01_only_complete_common_V0_and_term_specific_signed_contrasts PASSED [ 66%]
tests/test_s0_diagnostics_access.py::test_R01_paid_and_free_replay_share_prefix_reply_and_rules PASSED [ 67%]
tests/test_s0_diagnostics_access.py::test_R02_recomputes_actual_post_debit_scope_and_keeps_transaction_denominator PASSED [ 68%]
tests/test_s0_diagnostics_access.py::test_R03_paired_occupancy_and_mandatory_registry PASSED [ 69%]
tests/test_s0_diagnostics_access.py::test_R04_entry_mass_and_classwise_reliability_keep_required_zero_engines PASSED [ 70%]
tests/test_s0_diagnostics_access.py::test_R05_optional_intervals_disabled_and_fail_without_altering_point PASSED [ 71%]
tests/test_s0_diagnostics_access.py::test_X01_paired_worlds_perturb_foreign_outcomes_counts_and_terminal_bits[False] PASSED [ 72%]
tests/test_s0_diagnostics_access.py::test_X01_paired_worlds_perturb_foreign_outcomes_counts_and_terminal_bits[True] PASSED [ 73%]
tests/test_s0_diagnostics_access.py::test_X02_release_is_bound_and_consumed_before_read_abort_across_restart PASSED [ 74%]
tests/test_s0_diagnostics_access.py::test_X03_reference_only_still_needs_separate_test_clearance_and_study_seal PASSED [ 75%]
tests/test_s0_diagnostics_access.py::test_X03_structural_corruption_blocks_test_after_valid_shift_attempt PASSED [ 76%]
tests/test_s0_diagnostics_access.py::test_T2_frozen_full_fit_can_score_only_a_consumed_generated_shift_subset PASSED [ 77%]
tests/test_s0_corrections.py::test_C01_reject_registry_substitution_and_accepts_only_actual_frozen_scope PASSED [ 78%]
tests/test_s0_corrections.py::test_C02_reject_partial_shift_and_tampered_predictions_or_declared_rows PASSED [ 79%]
tests/test_s0_corrections.py::test_C03_reject_incomplete_forged_and_out_of_scope_oof PASSED [ 80%]
tests/test_s0_corrections.py::test_C04_caller_pass_read_completion_and_substituted_results_cannot_unlock PASSED [ 81%]
tests/test_s0_corrections.py::test_M01_prospective_candidate_is_bound_to_cohorts_reserve_and_actual_fits PASSED [ 82%]
tests/test_s0_corrections.py::test_M01_common_holdout_has_actual_sizes_without_replacing_retained_oof_fits PASSED [ 83%]
tests/test_s0_corrections.py::test_M02_actual_learned_completed_transactions_and_infeasible_v0 PASSED [ 84%]
tests/test_s0_corrections.py::test_M03_r4_reporting_provenance_by_actual_branch_and_comparator PASSED [ 85%]
tests/test_s0_corrections.py::test_M04_mandatory_reductions_and_scope_reject_dropped_policy PASSED [ 86%]
tests/test_s0_corrections.py::test_M05_custodian_routes_worlds_actual_tune_and_learned_artifacts PASSED [ 87%]
tests/test_s0_corrections.py::test_C04_five_actual_negatives_and_separate_final_release PASSED [ 88%]
tests/test_s0_corrections.py::test_R01_nonpassing_prospective_attempts_cannot_confirm_or_freeze[failed_actual_a1a] PASSED [ 89%]
tests/test_s0_corrections.py::test_R01_nonpassing_prospective_attempts_cannot_confirm_or_freeze[inconclusive_s_plan] PASSED [ 90%]
tests/test_s0_corrections.py::test_R01_manifest_selection_and_prerequisite_bindings_are_mandatory PASSED [ 91%]
tests/test_s0_corrections.py::test_R01_negative_brier_does_not_rescue_unmet_actual_shift_coverage PASSED [ 92%]
tests/test_s0_corrections.py::test_R01_precommitted_order_and_final_fit_after_confirmation PASSED [ 93%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change0-periodic] PASSED [ 94%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change0-event] PASSED [ 95%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change0-edge_alarm] PASSED [ 96%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change1-periodic] PASSED [ 97%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change1-event] PASSED [ 98%]
tests/test_s0_corrections.py::test_R02_reject_budget_matched_baseline_allowance_mismatch[change1-edge_alarm] PASSED [ 99%]
tests/test_s0_corrections.py::test_R02_full_reporting_remains_a_separate_information_reference PASSED [100%]

S0 guard: 0 protected access attempts
====================== 100 passed, 4 deselected in 25.74s ======================
```
