# CDX S0 synthetic implementation report

**Date** 2026-12-02

**Branch** `cdx/s0-synthetic-implementation`

**Accepted base** `6a7261ba168e8114d3c5ce92a3225ccca96fac95`

**Exact code and test commit** `05f7da91e2e144f88855c613ec969674d38c18f0`

**Disposition** COMPLETE for the authorised synthetic implementation. Independent ENG implementation verification is pending.

## Governing records and exact authorisation

- [Normative RES v0.3.0, settings register, decision log and PREREG at 09f81a6](https://github.com/bershaa0/thesis-agentic-semcom/tree/09f81a6b2ad320ec99b3a8c07246a579554eb4c7)
- [ENG technical contract at 8f264c4](https://github.com/bershaa0/thesis-agentic-semcom/blob/8f264c4944f6c8710f947867c9412a67dfae5761/handoffs/ENG_S0_final_technical_implementation_contract.md)
- [RES scientific traceability PASS at cdbe6bd](https://github.com/bershaa0/thesis-agentic-semcom/blob/cdbe6bd1380092dc5afe4054e8ded68b61b5e549/handoffs/RES_S0_final_scientific_traceability_check.md)

> "I approve the S0 technical implementation contract at 8f264c4944f6c8710f947867c9412a67dfae5761 and RES scientific traceability PASS at cdbe6bd1380092dc5afe4054e8ded68b61b5e549. I approve the exact rational arithmetic convention and proposed B2 fold-local access/release model. I authorize CDX to implement T1–T7 and execute synthetic-only acceptance and regression tests on a dedicated branch based on accepted Phase 2 commit 6a7261ba168e8114d3c5ce92a3225ccca96fac95. Preserve normative v0.3.0, all frozen decisions and safeguards. Empirical parameters remain inactive. No real FD001 reads, numerical activation, actual allocation, pilot access, PREREG lock, merges or Phase 3B authorization. ENG independent implementation verification remains required."

## T1–T7 completion matrix and changed files

| Task | Files and evidence |
|---|---|
| T1 Configuration, provenance and access | `configs/s0_synthetic_fixture.json` and `src/thesis_lab/access.py` require explicit generated mode, pinned input revisions, null empirical settings and inactive intervals. Certified in-memory subsets carry fold, role, engine IDs, endpoints and immutable content/provenance hashes. Predictor fitting accepts only certified local predictor engines. |
| T2 A1 | `src/thesis_lab/a1.py` records actual fit/evaluation instances, training-only climatologies and fit, configuration and prediction hashes. It scores paired rows exactly, checks every attempted size and five distinct full-fit signs, and records missing or failed attempts and prospective candidate feasibility. Retained actual inner artifacts support declared `p_cf` assignments against the frozen `p_full` on identical keys. |
| T3 B1 | `src/thesis_lab/b1.py` enumerates the structural grid and canonically deduplicated parent paths, checks complete local branch evidence against actual reference and exact feasibility, and applies original unique-engine support. Strict `max(D_e) < 0` eligibility precedes mean ranking, tolerance, byte cost and action-priority ties. The historical bootstrap helper remains outside S0 deployment. |
| T4 Replay and baselines | `src/thesis_lab/s0_replay.py` and the S0 hooks in `agent.py`, `replay.py` and `messages.py` reuse the accepted predictor, fixed-age continuation, codec, shared budget and scorer. Adapters cover fixed age, decision aware, full reporting, periodic, event reporting and edge alarm. The replay logs separate startup and push/reply timing, enforces terminal/request masks, fixed post-reply and absorbing first warning, and compares a pair using the same risk input and complete frozen settings. |
| T5 Reporting | `src/thesis_lab/s0_diagnostics.py` implements the mandatory registry and scope checks, A1 attempt/stability reports, predictor distribution and occupancy, B1 support/fallback reporting, R3 conditionally defined V0/IB/OC/NV and completed-transaction effects, R4 class-specific bin support and required-cohort availability, and R5 inactive/invalid interval handling. It also exposes exact loss and byte accounting by replay and predeclared cohort. |
| T6 Structural and release controls | `access.py` and `s0_diagnostics.py` bind the synthetic manifest, release, approval and frozen artifacts. The fixture ledger consumes the dedicated token before protected subset verification/read, records successful completion separately, and rejects repeats across ledger instances. A terminal five-fold seal can veto the study without altering local artifacts. A valid reference-only path still needs distinct final clearance. |
| T7 Verification | `tests/s0_fixtures.py` generates synthetic inputs. `tests/test_s0_a1.py`, `tests/test_s0_b1_replay.py` and `tests/test_s0_diagnostics_access.py` exercise the contract. `tools/run_s0_checks.py` runs the audited new suite and applicable Phase 2 regressions. The exact dependency list, fixture hashes and full pytest and pip output are included below. |

The branch adds this handoff and updates `context/01_STATE.md`. The pinned methodology and decision/PREREG records were used as inputs. Existing empirical placeholders were not read by the S0 path.

## ENG Section 9 acceptance mapping

All cases below passed in the full recorded run. Test names are shown by their unique prefixes.

| Case | Tests and assertions |
|---|---|
| A01 | `test_A01_real_fixture_fit_uses_only_training_climatology_and_prefix_features`, `test_A01_paired_brier_weights_engines_before_rows`. Actual training-only class frequencies, 30-cycle labels, first-cycle and causal features, and unequal-length equal-engine scoring. |
| A02 | `test_A02_invalid_scoring_is_structural` (six cases), `test_A02_lineage_comparator_and_attempt_completeness`. Invalid or missing rows, non-finite/out-of-range scores, substituted comparator/predictions, incomplete and missing attempts. |
| A03 | `test_A03_strict_sign_for_every_direct_size_and_full_fold` (three cases). Negative, zero and positive signs, distinct full-fit folds, no pooled rescue, missing/duplicate rejection. |
| A04 | `test_A04_influence_capacity_rationale_and_first_admissible`. Boundary equality, one engine, invalid eta, missing coverage, common-holdout contradictions, restricted versus exhaustive status, and frozen first-admissible order. |
| B01 | `test_B01_eligibility_checks_every_engine_before_ranking`. Negative eligibility, vetoes at signed zero and positive engine effect, near-zero exact signs, invalid loss, and ranking tolerance independence. |
| B02 | `test_B02_counts_unique_engines_and_stratifies_actual_reference_and_feasibility`. Distinct engine support, actual REQUEST reference, exact signature, missing/duplicate/corrupt rows. |
| B03 | `test_B03_full_grid_ordered_parents_and_dedup_without_merging_protected_axes`. Full declared exact grid, ordered intermediate parents, deduplication by members, and loss-independent membership. |
| B04 | `test_B04_lookup_status_rank_mean_tie_priority_and_first_level` plus `test_T3_T4_T5_bound_branch_rows_drive_learned_replay_and_reporting`. Five statuses, no forced deviation, rank by mean over worst effect, first qualifying parent, tie cost/priority, and a learned action reaching replay. |
| P01 | `test_P01_pair_preserves_complete_configuration_and_reference_only_parity` and `test_P01_all_declared_baseline_adapters_use_the_same_wire_codec`. Pairing both fixture profiles, mismatched wire/budget/sender/artifact rejection, edge observability boundary and baseline wire reuse. |
| P02 | `test_P02_charges_exact_startup_and_alarm_and_atomic_shared_budget` and applicable Phase 2 ledger and round-trip regressions. Startup subtype, no edge startup, full independent initial budgets, exact refill and rollback, all packet kinds, and exactly-once alarm totals. |
| P03 | `test_P03_events_respect_terminal_request_mask_reply_reset_and_absorption` and Phase 2 pending/reply/ordering regressions. Same-cycle and terminal masking, latest-risk coalescing, separate push/reply timestamps, fixed nonrecursive post-reply, terminal row and warning boundaries. |
| R01 | `test_R01_only_complete_common_V0_and_term_specific_signed_contrasts` and `test_R01_paid_and_free_replay_share_prefix_reply_and_rules`. Complete/partial/no common support, same-prefix paid/free, signed OC, NV without free when defined, and term-specific support populations. |
| R02 | `test_R02_recomputes_actual_post_debit_scope_and_keeps_transaction_denominator`. Post-debit actual reference and feasible scope, full/partial/fallback/unavailable, all completed denominator, N/A and labelled complete-case rate. |
| R03 | `test_R03_paired_occupancy_and_mandatory_registry` plus learned replay/reporting integration. Per-engine versus aggregate occupancy including absent cells, zero-decision stop, distance summaries and complete scoped registry enforcement. |
| R04 | `test_R04_entry_mass_and_classwise_reliability_keep_required_zero_engines`. Valid four-class vectors, paired Brier and frozen climatology, CIL, class/bin original support, four entries per vector, CE absence and required/scored-only mass. |
| R05 | `test_R05_optional_intervals_disabled_and_fail_without_altering_point`. Inactive intervals, zero scale and invalid replicate leave the valid point intact with an explicit reason. |
| X01 | `test_X01_paired_worlds_perturb_foreign_outcomes_counts_and_terminal_bits` (supported and empty variants) and `test_T1_empirical_paths_and_foreign_subsets_fail_closed`. Frozen local candidate selection, model/output hashes, scores, comparator, family, worst-engine signs and replay under foreign row-count, trajectory and terminal-result changes. |
| X02 | `test_X02_release_is_bound_and_consumed_before_read_abort_across_restart` and `test_T2_frozen_full_fit_can_score_only_a_consumed_generated_shift_subset`. Unauthorised role/hash/approval rejection, consume-before-read, artifact-specific scoring, no restart/abort retry, and expired view checks. |
| X03 | `test_X03_reference_only_still_needs_separate_test_clearance_and_study_seal` and `test_X03_structural_corruption_blocks_test_after_valid_shift_attempt`. Reference-only validity alone grants no release. Corruption produces a terminal stop. |

## Synthetic access boundary and outstanding prerequisites

The test entry points were inspected before execution. The guarded runner has an explicit suite allowlist, deselects four historical cases that call the canonical loader or verify the actual training file, blocks protected file opens, and disables the canonical loader at test-session start. The final run imported the project from an allowlisted Git export that omitted the dataset directory. Hash commands covered fixture, runner and dependency files only. The runner observed zero protected access attempts.

A1 fits, branch targets, all scores and release transitions in this report are generated fixture results. The release ledger is a logical single-custodian simulation for frozen manifest through shift and test gates. It grants no real access. B2 operational verification still requires separate worker identities/workspaces, enforced permissions and checks of filesystem, cache, shared logs, network and human feedback paths. System-level crash/durability auditing and independent ENG implementation verification remain pending. The diagnostic registry expects a prospectively declared applicability scope. Empirical settings, that scope, actual cohort/manifest approvals, later-stage releases and any optional statistical interval settings remain future prerequisites. No S1, pilot or Phase 3B work was performed. D-013 remains dormant.

## Reproduce the synthetic run

From the repository root with Python 3.12.14 and Bash:

```bash
set -euo pipefail
code=05f7da91e2e144f88855c613ec969674d38c18f0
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
python -m pip --no-cache-dir check
python tools/run_s0_checks.py
```

## Verification transcript

```text
Code/test commit 05f7da91e2e144f88855c613ec969674d38c18f0
Linux 6.18.64 x86_64
glibc 2.41
Debian GNU/Linux 13 (trixie)
Python 3.12.14 (main, Aug 25 2026, 14:00:49) [Clang 22.1.3 ]
pip 25.0.1 from /tmp/thesis-s0-verify.59GmFL/venv/lib/python3.12/site-packages/pip (python 3.12)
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

$ sha256sum (fixture and constraints paths only)
1c90698e98990b18c85f679ee3dfb75df666b04710e159de241fb4ba88bf96d7  configs/s0_synthetic_fixture.json
625fce29cb2da258f4f1ef9e8105a120ae0aa242c70c01fc6a2519377cb5f120  tests/s0_fixtures.py
1cb4ed20ece8116f724deb178c4150bc997f26d7971d01c9fc5c77f4af58c141  tests/test_s0_a1.py
1256c960659e97fff20da6e1b9a153437ac945cf554a01743991191e852b5355  tests/test_s0_b1_replay.py
fa218c5d0b5771b06c56571bdbda1806f531674949036503811396e6d68989b4  tests/test_s0_diagnostics_access.py
e38d7a75bf9c502a5bc3ae06cdac49488dbdd502fb3a9adc8e289cdfe3f1f0af  tools/run_s0_checks.py
23f8081d312f48a36d69290bfc6ee7174e1b33e4d4c36b42c45af1c912838894  handoffs/CDX_phase_2_correction_constraints.txt
Canonical S0 config: 143f0fb6fba0be43bf54a8d67f99ee17994b369e57367b3b8c8760298e60edbb

$ python tools/run_s0_checks.py
============================= test session starts ==============================
platform linux -- Python 3.12.14, pytest-9.2.0, pluggy-1.7.0 -- /tmp/thesis-s0-verify.59GmFL/venv/bin/python
rootdir: /tmp/thesis-s0-verify.59GmFL/source
configfile: pyproject.toml
collecting ... collected 81 items / 4 deselected / 77 selected

tests/test_budget.py::test_ledger_counts_both_directions PASSED          [  1%]
tests/test_budget.py::test_bucket_accrues_by_observed_cycles_and_caps PASSED [  2%]
tests/test_budget.py::test_overspend_raises PASSED                       [  3%]
tests/test_scoring.py::test_boundaries PASSED                            [  5%]
tests/test_scoring.py::test_warning_after_failure_rejected PASSED        [  6%]
tests/test_scoring.py::test_summary_counts_sum_to_n PASSED               [  7%]
tests/test_splits.py::test_each_engine_tested_once_and_no_overlap PASSED [  9%]
tests/test_splits.py::test_deterministic PASSED                          [ 10%]
tests/test_phase2_data.py::test_loader_preserves_keys_and_orders_shuffled_rows PASSED [ 11%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[short] PASSED [ 12%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[nan] PASSED [ 14%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[fractional] PASSED [ 15%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[gap] PASSED [ 16%]
tests/test_phase2_data.py::test_loader_rejects_invalid_schema_and_keys[duplicate] PASSED [ 18%]
tests/test_phase2_data.py::test_outer_partition_and_explicit_role_manifest PASSED [ 19%]
tests/test_phase2_data.py::test_features_are_prefix_causal_and_do_not_use_metadata_or_other_engines PASSED [ 20%]
tests/test_phase2_data.py::test_oof_lineage_and_frozen_predictor_reject_unapproved_roles PASSED [ 22%]
tests/test_phase2_diagnostics.py::test_matched_reports_cluster_by_engine_and_stratify_actual_reference PASSED [ 23%]
tests/test_phase2_diagnostics.py::test_simultaneous_bounds_reuse_engine_weights_and_use_erratum_sign PASSED [ 24%]
tests/test_phase2_diagnostics.py::test_request_targets_are_retained_but_request_contrasts_and_eligibility_are_gated PASSED [ 25%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family0] PASSED [ 27%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family1] PASSED [ 28%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family2] PASSED [ 29%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family3] PASSED [ 31%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family4] PASSED [ 32%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family5] PASSED [ 33%]
tests/test_phase2_diagnostics.py::test_invalid_bootstrap_families_fail_before_resampling[family6] PASSED [ 35%]
tests/test_phase2_replay.py::test_shared_budget_has_full_balance_exact_refills_and_atomic_transactions PASSED [ 36%]
tests/test_phase2_replay.py::test_failed_encoding_cannot_partially_charge_request_reply PASSED [ 37%]
tests/test_phase2_replay.py::test_replay_orders_push_request_reply_and_alarm_with_local_observations PASSED [ 38%]
tests/test_phase2_replay.py::test_post_reply_masks_unaffordable_warning_and_terminal_cycle_is_observed PASSED [ 40%]
tests/test_phase2_replay.py::test_pending_pushes_coalesce_and_send_latest_risk_when_affordable PASSED [ 41%]
tests/test_phase2_replay.py::test_reply_clears_pending_push_and_updates_the_sender_reference PASSED [ 42%]
tests/test_phase2_replay.py::test_oof_lineage_connects_to_development_branch_targets PASSED [ 44%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[risk_packet-0.1-None] PASSED [ 45%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[request-None-None] PASSED [ 46%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[reply-0.8-None] PASSED [ 48%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[alarm-None-None] PASSED [ 49%]
tests/test_phase2_replay.py::test_packet_round_trip_for_each_kind[config-None-ok] PASSED [ 50%]
tests/test_phase2_replay.py::test_paired_replay_requires_same_schema_even_with_equal_byte_counts PASSED [ 51%]
tests/test_phase2_replay.py::test_maximum_silence_reason_is_traced PASSED [ 53%]
tests/test_phase2_replay.py::test_budget_managers_isolate_engines_and_reject_inactive_events PASSED [ 54%]
tests/test_s0_a1.py::test_A01_real_fixture_fit_uses_only_training_climatology_and_prefix_features PASSED [ 55%]
tests/test_s0_a1.py::test_A01_paired_brier_weights_engines_before_rows PASSED [ 57%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[empty] PASSED [ 58%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[duplicate] PASSED [ 59%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[missing] PASSED [ 61%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[nan] PASSED  [ 62%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[outside] PASSED [ 63%]
tests/test_s0_a1.py::test_A02_invalid_scoring_is_structural[target] PASSED [ 64%]
tests/test_s0_a1.py::test_A02_lineage_comparator_and_attempt_completeness PASSED [ 66%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.75-PASS] PASSED [ 67%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.5-FAIL] PASSED [ 68%]
tests/test_s0_a1.py::test_A03_strict_sign_for_every_direct_size_and_full_fold[0.25-FAIL] PASSED [ 70%]
tests/test_s0_a1.py::test_A04_influence_capacity_rationale_and_first_admissible PASSED [ 71%]
tests/test_s0_a1.py::test_T1_empirical_paths_and_foreign_subsets_fail_closed PASSED [ 72%]
tests/test_s0_b1_replay.py::test_B01_eligibility_checks_every_engine_before_ranking PASSED [ 74%]
tests/test_s0_b1_replay.py::test_B02_counts_unique_engines_and_stratifies_actual_reference_and_feasibility PASSED [ 75%]
tests/test_s0_b1_replay.py::test_B03_full_grid_ordered_parents_and_dedup_without_merging_protected_axes PASSED [ 76%]
tests/test_s0_b1_replay.py::test_B04_lookup_status_rank_mean_tie_priority_and_first_level PASSED [ 77%]
tests/test_s0_b1_replay.py::test_P01_pair_preserves_complete_configuration_and_reference_only_parity PASSED [ 79%]
tests/test_s0_b1_replay.py::test_P01_all_declared_baseline_adapters_use_the_same_wire_codec PASSED [ 80%]
tests/test_s0_b1_replay.py::test_T3_T4_T5_bound_branch_rows_drive_learned_replay_and_reporting PASSED [ 81%]
tests/test_s0_b1_replay.py::test_P02_charges_exact_startup_and_alarm_and_atomic_shared_budget PASSED [ 83%]
tests/test_s0_b1_replay.py::test_P03_events_respect_terminal_request_mask_reply_reset_and_absorption PASSED [ 84%]
tests/test_s0_diagnostics_access.py::test_R01_only_complete_common_V0_and_term_specific_signed_contrasts PASSED [ 85%]
tests/test_s0_diagnostics_access.py::test_R01_paid_and_free_replay_share_prefix_reply_and_rules PASSED [ 87%]
tests/test_s0_diagnostics_access.py::test_R02_recomputes_actual_post_debit_scope_and_keeps_transaction_denominator PASSED [ 88%]
tests/test_s0_diagnostics_access.py::test_R03_paired_occupancy_and_mandatory_registry PASSED [ 89%]
tests/test_s0_diagnostics_access.py::test_R04_entry_mass_and_classwise_reliability_keep_required_zero_engines PASSED [ 90%]
tests/test_s0_diagnostics_access.py::test_R05_optional_intervals_disabled_and_fail_without_altering_point PASSED [ 92%]
tests/test_s0_diagnostics_access.py::test_X01_paired_worlds_perturb_foreign_outcomes_counts_and_terminal_bits[False] PASSED [ 93%]
tests/test_s0_diagnostics_access.py::test_X01_paired_worlds_perturb_foreign_outcomes_counts_and_terminal_bits[True] PASSED [ 94%]
tests/test_s0_diagnostics_access.py::test_X02_release_is_bound_and_consumed_before_read_abort_across_restart PASSED [ 96%]
tests/test_s0_diagnostics_access.py::test_X03_reference_only_still_needs_separate_test_clearance_and_study_seal PASSED [ 97%]
tests/test_s0_diagnostics_access.py::test_X03_structural_corruption_blocks_test_after_valid_shift_attempt PASSED [ 98%]
tests/test_s0_diagnostics_access.py::test_T2_frozen_full_fit_can_score_only_a_consumed_generated_shift_subset PASSED [100%]

S0 guard: 0 protected access attempts
======================= 77 passed, 4 deselected in 2.82s =======================
```
