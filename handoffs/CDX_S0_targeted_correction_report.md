# CDX S0 targeted correction report

**Date** 2026-12-02

**Branch** `cdx/s0-synthetic-implementation`

**Reviewed code** `05f7da91e2e144f88855c613ec969674d38c18f0`

**Exact corrected code and test commit** `49d667b4cd0494bda140cdd843ba5f01a02e456c`

**Disposition** Complete for the authorised synthetic correction. Return to PLANNER for independent targeted ENG verification. S0 acceptance and B5 sign-off remain pending.

## Governing records

- [ENG independent verification at 9f7c5c5](https://github.com/bershaa0/thesis-agentic-semcom/blob/9f7c5c5fe3ed2306b1daceee5258e1b09dcc9371/handoffs/ENG_S0_independent_implementation_verification.md)
- [Normative RES v0.3.0 at 09f81a6](https://github.com/bershaa0/thesis-agentic-semcom/blob/09f81a6b2ad320ec99b3a8c07246a579554eb4c7/proposal/agent_decision_models_v0.3.0.md)
- [ENG contract at 8f264c4](https://github.com/bershaa0/thesis-agentic-semcom/blob/8f264c4944f6c8710f947867c9412a67dfae5761/handoffs/ENG_S0_final_technical_implementation_contract.md) and [RES traceability PASS at cdbe6bd](https://github.com/bershaa0/thesis-agentic-semcom/blob/cdbe6bd1380092dc5afe4054e8ded68b61b5e549/handoffs/RES_S0_final_scientific_traceability_check.md)
- The exact researcher S0 authorisation remains recorded in [the original implementation handoff](CDX_S0_implementation_report.md#governing-records-and-exact-authorisation). The local and remote branch initially matched at `7629c051f0181d7135cf7477161d4c5cec4862a0`, which differed from the reviewed code in the original evidence report and project state only.

## Ten finding closures for ENG re-verification

| Finding | Changed files and correction | Regression evidence |
|---|---|---|
| C-01 | `s0_workflow.py`, `s0_diagnostics.py`. The accepted path freezes a typed applicability matrix by fold, budget, profile, stream, policy and cohort. The workflow derives results from actual fit scores, replay traces, branch forecasts and receipts. Metric records bind the computed value, originating evidence ID and exact slot. Component-specific availability checks distinguish legitimate absence from bogus or substituted measurements. Caller Boolean and status assertions no longer produce gate evidence. | `test_C01_reject_registry_substitution_and_accepts_only_actual_frozen_scope` refuses an all-unavailable registry, omitted component, wrong-slot report, altered value and caller PASS. The historical R03 regression now expects rejection of the prior false-PASS input. |
| C-02 | `a1.py`, `s0_training.py`, `s0_workflow.py`. The immutable schedule binds actual fits, model settings, comparator inputs, eligible-row rule and predictor assignments. Full evaluation requires every manifest shift engine and exact eligible keys, verified in the consumed view. A prediction with a self-computed hash still has to match actual model output. Scoring and authoritative shift receipts use generated scores only. | `test_C02_reject_partial_shift_and_tampered_predictions_or_declared_rows` rejects omitted shift members, omitted committed rows and self-hashed fictitious risks. `test_C04_five_actual_negatives_and_separate_final_release` runs five actual generated full fits and complete evaluations. |
| C-03 | `s0_replay.py`, `b1.py`, `s0_training.py`. The branch producer recomputes OOF risk from the same certified predictor subset and checks actual retained inner model identities. It enumerates every reference decision on every required engine and profile. Deployment family construction consumes that complete certificate and exact reference settings. Caller-defined raw row sets remain usable for historical arithmetic examples only. | `test_C03_reject_incomplete_forged_and_out_of_scope_oof` rejects raw rows, mismatched source, altered replay settings, missing engine rows and substituted outcomes. The positive reference-only integration has complete evidence but deliberately insufficient original support. |
| C-04 | `access.py`, `s0_workflow.py`. Generic consume records read completion only. The dedicated synthetic run derives and persists a result digest from actual scoring, replay and registry validation. The separate finalisation action requires that exact result digest on the same ledger and release. A study seal requires five finished strict-negative folds, and test access still requires separate permission. | `test_C04_caller_pass_read_completion_and_substituted_results_cannot_unlock` rejects arbitrary PASS, a genuine result on a read-only ledger, a changed score and reuse of the spent release. `test_C04_five_actual_negatives_and_separate_final_release` proves the positive path and expires the resulting view. Existing restart and abort regressions still pass. |
| M-01 | `s0_training.py`, `a1.py`. Prospective candidates bind their actual immutable schedule, frozen reporting scope, certified OOF support, inspected reserve, protected roles and per-cohort influence and coverage rationale. The common-holdout path uses actual direct-size fits with a shared unseen cohort and separate retained OOF artifacts. A failed or restricted search is inconclusive unless a schedule-independent necessary contradiction is proved across lawful roles. | `test_M01_prospective_candidate_is_bound_to_cohorts_reserve_and_actual_fits` rejects reserve, fit and reporting substitutions and verifies incomplete-cohort and influence outcomes. `test_M01_common_holdout_has_actual_sizes_without_replacing_retained_oof_fits` verifies an admissible generated common cohort. |
| M-02 | `replay.py`, `s0_replay.py`, `s0_diagnostics.py`, `s0_workflow.py`. OOF branches generate a separate post-debit/no-request support table from matched prefixes. Actual learned-policy wire transactions join both pre- and post-reply decisions. The diagnostic evaluates the no-request action at the actual post-debit budget, and the denominator includes every completed transaction. When REQUEST is infeasible, feasible common-support V0 remains reportable. | `test_M02_actual_learned_completed_transactions_and_infeasible_v0` observes actual completed learned-policy transactions and an infeasible REQUEST state with a valid V0. Existing R01/R02 regressions retain partial/no support, signed OC and complete-case coverage checks. |
| M-03 | `s0_diagnostics.py`, `s0_workflow.py`. R4 uses a frozen local D_pred OOF action/profile comparator and branches from the actual replay prefix with the fixed continuation. Paired score records bind the comparator and branch population. When a required engine has no score, Brier and CIL are unavailable for the required cohort, with separately labelled scored-only values and coverage. | `test_M03_r4_reporting_provenance_by_actual_branch_and_comparator` checks both hashes and rejects replacing the bound report. The R04 fixture checks required-cohort unavailability alongside scored-only Brier, CIL and bin mass. |
| M-04 | `s0_diagnostics.py`, `s0_workflow.py`. Reporting includes overall fallback maximum, equal-engine risk and threshold summaries, equal-engine KS/Wasserstein and paired absolute differences. Received-risk change uses distinct decoded deliveries. Paired warnings, byte cost, and the complete declared baseline/stream/report scopes derive from actual traces. Full reporting is labelled as the information reference. | `test_M04_mandatory_reductions_and_scope_reject_dropped_policy` distinguishes unequal row weights, checks paired and maximum reductions, rejects dropping a baseline, and verifies that repeated decisions after one delivery do not multiply its recorded change. |
| M-05 | `s0_workflow.py`, `access.py`. A custodian routes only local certified pred/tune inputs into the actual freeze path. The path fits the sensor model on D_pred, builds local OOF families, runs the predeclared synthetic calibration settings on D_tune, and freezes learned replay and report scope in the same artifact hash used for release. Protected views keep their own lifetime checks. | `test_M05_custodian_routes_worlds_actual_tune_and_learned_artifacts` perturbs foreign trajectories and counts through the custodian and exercises a foreign terminal stop. Local fingerprints stay equal, while a changed authorised tune stream changes the frozen calibration binding without changing the predictor fit. It rejects shift data in the tune role. C04 tests also check an expired view and entire-artifact release binding. |
| M-06 | `tools/run_s0_checks.py` adds the targeted suite to the audited allowlist. The exact commit was exported by path, using a fresh virtual environment and pinned dependencies. The transcript below identifies the commit and includes full pytest output, dependency results, and fixture/runner hashes. | 92 collected, 88 passed, 0 failed, 4 intentionally deselected, 0 protected access attempts. `pip check` found no broken requirements. |

The retained arithmetic, grid and replay tests still exercise the accepted engine weighting, exact sign and ranking rules, parent order, event ordering, warning outcomes, decoded wire cost and shared budget. Historical bootstrap or caller-provided fixture arithmetic has no route into the new acceptance or release path.

## Limits and stop

Everything above uses generated fixtures. The eligibility schedules are frozen for those fixtures, and the learner's scoped calibration executes predeclared synthetic settings. No actual numerical calibration, data allocation or pilot release was performed. No real FD001 file was opened, hashed or subject to a metadata command. The executable export omitted the data directory and default empirical placeholders.

The custodian and release ledger establish logical control flow only. Python-private constructors and process-local objects are not an OS security boundary. Operational B2 still requires independent checks of process identities, mounts and permissions, foreign caches, networking, shared logs, crash behavior and human-mediated feedback. S1 and Phase 3B remain unauthorised. PREREG remains unlocked and D-013 stays dormant.

## Reproduce the exact code/test run

From the repository root with Python 3.12.14 and Bash:

```bash
set -euo pipefail
code=49d667b4cd0494bda140cdd843ba5f01a02e456c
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
Code/test commit 49d667b4cd0494bda140cdd843ba5f01a02e456c
Linux 6.18.64 x86_64
glibc 2.41
Debian GNU/Linux 13 (trixie)
Python 3.12.14 (main, Aug 25 2026, 14:00:49) [Clang 22.1.3 ]
pip 25.0.1 from /tmp/thesis-s0-correction.75WYlB/venv/lib/python3.12/site-packages/pip (python 3.12)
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

$ sha256sum (fixture, regression, runner and dependency files only)
1c90698e98990b18c85f679ee3dfb75df666b04710e159de241fb4ba88bf96d7  configs/s0_synthetic_fixture.json
625fce29cb2da258f4f1ef9e8105a120ae0aa242c70c01fc6a2519377cb5f120  tests/s0_fixtures.py
c9ccc62697f80a927da6e83e71c9c53da35a56100fc665ad40206889dd86c87c  tests/test_s0_a1.py
4c99ab32ed89c36b06ba3fd00a20bfb8ddf2e74a61e5ce7e5ca6520a943e7411  tests/test_s0_b1_replay.py
f7b59c34271be67d6a048c0822a6f5a74c3e99ca2a04e704d77e1acdc936f6f8  tests/test_s0_corrections.py
651c4db612ba8c2eae90e60e713c31622198e72c5433b5c5a378854221268689  tests/test_s0_diagnostics_access.py
f161eb79a5f4bbf9decd7378f006acbeabdad30a5b5e8ac3d1ae63e7d0f5bbd5  tools/run_s0_checks.py
23f8081d312f48a36d69290bfc6ee7174e1b33e4d4c36b42c45af1c912838894  handoffs/CDX_phase_2_correction_constraints.txt
Canonical S0 config: 143f0fb6fba0be43bf54a8d67f99ee17994b369e57367b3b8c8760298e60edbb

$ python tools/run_s0_checks.py
============================= test session starts ==============================
platform linux -- Python 3.12.14, pytest-9.2.0, pluggy-1.7.0 -- /tmp/thesis-s0-correction.75WYlB/venv/bin/python
rootdir: /tmp/thesis-s0-correction.75WYlB/source
configfile: pyproject.toml
collecting ... collected 92 items / 4 deselected / 88 selected

tests/test_budget.py::test_ledger_counts_both_directions PASSED          [  1%]
tests/test_budget.py::test_bucket_accrues_by_observed_cycles_and_caps PASSED [  2%]
tests/test_budget.py::test_overspend_raises PASSED                       [  3%]
tests/test_scoring.py::test_boundaries PASSED                            [  4%]
tests/test_scoring.py::test_warning_after_failure_rejected PASSED        [  5%]
tests/test_scoring.py::test_summary_counts_sum_to_n PASSED               [  6%]
tests/test_splits.py::test_each_engine_tested_once_and_no_overlap PASSED [  7%]
tests/test_splits.py::test_deterministic PASSED                          [  9%]
tests/test_phase2_data.py::test_loader_preserves_keys_and_orders_shuffled_rows PASSED [ 10%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[short] PASSED [ 11%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[nan] PASSED [ 12%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[fractional] PASSED [ 13%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[gap] PASSED [ 14%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[duplicate] PASSED [ 15%]
tests/test_phase2_data.py::test_outer_partition_and_explicit_role_manifest PASSED [ 17%]
tests/test_phase2_data.py::test_features_are_prefix_causal_and_do_not_use_metadata_or_other_engines PASSED [ 18%]
tests/test_phase2_data.py::test_oof_lineage_and_frozen_predictor_reject_unapproved_roles PASSED [ 19%]
tests/test_phase2_diagnostics.py::test_matched_reports_cluster_by_engine_and_stratify_actual_reference PASSED [ 20%]
tests/test_phase2_diagnostics.py::test_simultaneous_bounds_reuse_engine_weights_and_use_erratum_sign PASSED [ 21%]
tests/test_phase2_diagnostics.py::test_request_targets_are_retained_but_request_contrasts_and_eligibility_are_gated PASSED [ 22%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family0] PASSED [ 23%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family1] PASSED [ 25%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family2] PASSED [ 26%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family3] PASSED [ 27%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family4] PASSED [ 28%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family5] PASSED [ 29%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family6] PASSED [ 30%]
tests/test_phase2_replay.py::test_shared_budget_has_full_balance_exact_refills_and_atomic_transactions PASSED [ 31%]
tests/test_phase2_replay.py::test_failed_encoding_cannot_partially_charge_request_reply PASSED [ 32%]
tests/test_phase2_replay.py::test_replay_orders_push_request_reply_and_alarm_with_local_observations PASSED [ 34%]
tests/test_phase2_replay.py::test_post_reply_masks_unaffordable_warning_and_terminal_cycle_is_observed PASSED [ 35%]
tests/test_phase2_replay.py::test_pending_pushes_coalesce_and_send_latest_risk_when_affordable PASSED [ 36%]
tests/test_phase2_replay.py::test_reply_clears_pending_push_and_updates_the_sender_reference PASSED [ 37%]
tests/test_phase2_replay.py::test_oof_lineage_connects_to_development_branch_targets PASSED [ 38%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[risk_packet-0.1-None] PASSED [ 39%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[request-None-None] PASSED [ 40%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[reply-0.8-None] PASSED [ 42%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[alarm-None-None] PASSED [ 43%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[config-None-ok] PASSED [ 44%]
tests/test_phase2_replay.py::test_paired_replay_requires_same_schema_even_with_equal_byte_counts PASSED [ 45%]
tests/test_phase2_replay.py::test_maximum_silence_reason_is_traced PASSED [ 46%]
tests/test_phase2_replay.py::test_budget_managers_isolate_engines_and_reject_inactive_events PASSED [ 47%]
tests/test_s0_a1.py::test_A01_real_fixture_fit_uses_only_training_climatology_and_prefix_features PASSED [ 48%]
tests/test_s0_a1.py::test_A01_paired_brier_weights_engines_before_rows PASSED [ 50%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[empty] PASSED [ 51%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[duplicate] PASSED [ 52%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[missing] PASSED [ 53%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[nan] PASSED  [ 54%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[outside] PASSED [ 55%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[target] PASSED [ 56%]
tests/test_s0_a1.py::test_A02_lineage_comparator_and_attempt_completeness PASSED [ 57%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.75-PASS] PASSED [ 59%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.5-FAIL] PASSED [ 60%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.25-FAIL] PASSED [ 61%]
tests/test_s0_a1.py::test_A04_influence_capacity_rationale_and_first_admissible PASSED [ 62%]
tests/test_s0_a1.py::test_T1_empirical_paths_and_foreign_subsets_fail_closed PASSED [ 63%]
tests/test_s0_b1_replay.py::test_B01_eligibility_checks_every_engine_before_ranking PASSED [ 64%]
tests/test_s0_b1_replay.py::test_B02_counts_unique_engines_and_stratifies_actual_reference_and_feasibility PASSED [ 65%]
tests/test_s0_b1_replay.py::test_B03_full_grid_ordered_parents_and_dedup_without_merging_protected_axes PASSED [ 67%]
tests/test_s0_b1_replay.py::test_B04_lookup_status_rank_mean_tie_priority_and_first_level PASSED [ 68%]
tests/test_s0_b1_replay.py::test_P01_pair_preserves_complete_configuration_and_reference_only_parity PASSED [ 69%]
tests/test_s0_b1_replay.py::test_P01_all_declared_baseline_adapters_use_the_same_wire_codec PASSED [ 70%]
tests/test_s0_b1_replay.py::test_T3_T4_T5_bound_branch_rows_drive_learned_replay_and_reporting PASSED [ 71%]
tests/test_s0_b1_replay.py::test_P02_charges_exact_startup_and_alarm_and_atomic_shared_budget PASSED [ 72%]
tests/test_s0_b1_replay.py::test_P03_events_respect_terminal_request_mask_reply_reset_and_absorption PASSED [ 73%]
tests/test_s0_diagnostics_access.py::test_R01_only_complete_common_V0_and_term_specific_signed_contrasts PASSED [ 75%]
tests/test_s0_diagnostics_access.py::test_R01_paid_and_free_replay_share_prefix_reply_and_rules PASSED [ 76%]
tests/test_s0_diagnostics_access.py::test_R02_recomputes_actual_post_debit_scope_and_keeps_transaction_denominator PASSED [ 77%]
tests/test_s0_diagnostics_access.py::test_R03_paired_occupancy_and_mandatory_registry PASSED [ 78%]
tests/test_s0_diagnostics_access.py::test_R04_entry_mass_and_classwise_reliability_keep_required_zero_engines PASSED [ 79%]
tests/test_s0_diagnostics_access.py::test_R05_optional_intervals_disabled_and_fail_without_altering_point PASSED [ 80%]
tests/test_s0_diagnostics_access.py::test_X01_paired_worlds_perturb_foreign_outcomes_counts_and_terminal_bits[False] PASSED [ 81%]
tests/test_s0_diagnostics_access.py::test_X01_paired_worlds_perturb_foreign_outcomes_counts_and_terminal_bits[True] PASSED [ 82%]
tests/test_s0_diagnostics_access.py::test_X02_release_is_bound_and_consumed_before_read_abort_across_restart PASSED [ 84%]
tests/test_s0_diagnostics_access.py::test_X03_reference_only_still_needs_separate_test_clearance_and_study_seal PASSED [ 85%]
tests/test_s0_diagnostics_access.py::test_X03_structural_corruption_blocks_test_after_valid_shift_attempt PASSED [ 86%]
tests/test_s0_diagnostics_access.py::test_T2_frozen_full_fit_can_score_only_a_consumed_generated_shift_subset PASSED [ 87%]
tests/test_s0_corrections.py::test_C01_reject_registry_substitution_and_accepts_only_actual_frozen_scope PASSED [ 88%]
tests/test_s0_corrections.py::test_C02_reject_partial_shift_and_tampered_predictions_or_declared_rows PASSED [ 89%]
tests/test_s0_corrections.py::test_C03_reject_incomplete_forged_and_out_of_scope_oof PASSED [ 90%]
tests/test_s0_corrections.py::test_C04_caller_pass_read_completion_and_substituted_results_cannot_unlock PASSED [ 92%]
tests/test_s0_corrections.py::test_M01_prospective_candidate_is_bound_to_cohorts_reserve_and_actual_fits PASSED [ 93%]
tests/test_s0_corrections.py::test_M01_common_holdout_has_actual_sizes_without_replacing_retained_oof_fits PASSED [ 94%]
tests/test_s0_corrections.py::test_M02_actual_learned_completed_transactions_and_infeasible_v0 PASSED [ 95%]
tests/test_s0_corrections.py::test_M03_r4_reporting_provenance_by_actual_branch_and_comparator PASSED [ 96%]
tests/test_s0_corrections.py::test_M04_mandatory_reductions_and_scope_reject_dropped_policy PASSED [ 97%]
tests/test_s0_corrections.py::test_M05_custodian_routes_worlds_actual_tune_and_learned_artifacts PASSED [ 98%]
tests/test_s0_corrections.py::test_C04_five_actual_negatives_and_separate_final_release PASSED [100%]

S0 guard: 0 protected access attempts
====================== 88 passed, 4 deselected in 12.86s =======================
```
