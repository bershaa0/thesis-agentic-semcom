# ENG correction 1 — exact independent execution and retained inventory
2026-12-04 | Reviewed implementation f57b718c82ded201425c752e439401c53f60727e; CDX publication 537425820142b9d61f672750de6d2393d8124ae3. Prior independent evidence 2fd4a0b9cdf8cdf5f8936d096c9ebf278a66ac48. Original 99-node CDX inventory at c96e54c6262af9247f931cd96cadee74affc0694, recovered directly through GitHub. All 55 original requested new executions passed; 47 independent prior nodes retained; 102 unique accepted nodes.

## Source and runtime identity
Approved mounted baseline source archive SHA256 72a2decf0f1592994e793770d2a3752d5cea5b526a24e06664f8ef1ff92fd537; 47/47 original archive file SHA256 and Git blobs verified against approved baseline runtime manifest. The exact corrected source was reconstructed in an isolated workspace using baseline plus direct GitHub file contents/patches. All 45 unchanged baseline files match their original bytes and Git blobs, and all 12 changed/new paths match the exact corrected GitHub blobs. Final 57/57 file identity manifest (sorted path, SHA256, Git blob) SHA256 115eda9dea7ba323eac05f087258476fde6d73116f313fa28d4afc36446a00fb. This is reconstructed source, not byte-identical CDX ZIP; the original correction ZIP digest was not reproduced. Executed dependencies were verified before use; final source manifest including non-executed documentary/build files was checked after execution. No source correction made.

| Delta path from accepted baseline | Exact corrected Git blob |
|---|---|
| src/thesis_lab/s1_scope.py | d9eaab6b8b6e08d3c8a25c1fe1d90948fc0e04f3 |
| src/thesis_lab/s1_pilot.py | 4e4bef02f29d89d1d9bb20103a3f06e4abf74ab5 |
| src/thesis_lab/s1_trusted.py | a77f7c649e67ccaf7006dcafdf6c24a2410dc906 |
| tools/s1_trusted_controller.py | 1642d2a9cf3167f4511a30c1b2dac6233f246a34 |
| tools/run_s1_trusted.py | 55b58016acdf246773edc62ba2139261d3d14c2b |
| tools/run_s1_trusted_checks.py | 7b7391b3a320ec1f69f0c559d4464fe47e352306 |
| tests/test_s1_trusted.py | 66f56ffd35755bbc478abca682c6049715104beb |
| tests/test_s1_trusted_noninterference.py | c6f2233687a36d81cf85bdd254ce67b90a1adb31 |
| operational/s1/architecture_c/README.md | ce0e392c6c459247255cc377e18d6e8f6706b285 |
| operational/s1/architecture_c/build_guest_base.sh | 7930ffa8c14d54a7ce44d1424753b9f1d37c2409 |
| operational/s1/architecture_c/domain.xml | ec2a0e1c28de4ddeab44ed3ee4c8b078d104818d |
| operational/s1/architecture_c/s1-trusted.service | 69c57c327a7f90f01aefd6b4b636bbd53ea71717 |

Unchanged signed authority blob 9eff911591e4de98f2d22b46896eeb66a8b20c5b; settings blob c1c8b3edc67bf0de134756de31bfcad83cffb0bd, SHA256 c1b392d28520278965f39605d5de2a5a2202d4d327abc16e9b5f02954b799f62. Signed pilot and scope factoring unchanged from previous C. CPython 3.13.5 from /opt/pyvenv/bin/python3.13 (venv resolves to /usr/bin/python3.13); fresh --without-pip venv; approved CP313 wheel ZIP SHA256 8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105. Offline install with original constraints, 27 installed distributions matched approved inventory (pip 25.0.1, setuptools 80.9.0, wheel 0.45.1, pytest 9.2.0, pluggy 1.7.0); pip check PASS before and after; exact source import path verified; Bash syntax PASS (build script not executed).
Original SyntheticOnly audit + canonical loader plugin; PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1. Four disposable Ed25519 test pairs generated only in isolated private keys directory (umask 077; mode 0700 directory), principal modes synthetic-audit only. Independent local runner mirrored delivered runner's fixture provisioning override: actual original Signer/Trust/public_fingerprint and signing operations and all assertions unchanged. Additional audit denies genpkey/genrsa during pytest. No mock replacement of signed operations. No production keys. After all executions, removed eight key files and their directory; checked no remaining named private/public fixture PEM or other PEM/key files in test temporary tree. No key bytes included in publication. Ordinary deletion, no secure-erasure claim.

## Recovered setup failures (not credited tests)
Direct raw GitHub retrieval failed DNS (curl exit 6); exact text/patch retrieval from GitHub connector succeeded and hashes verified. Initial pip option ordering returned exit 2, corrected to pip install --no-index. Initial legacy runner used --basetemp paths whose parent did not exist, yielding FileNotFoundError for /mnt/data/eng_c_final/testtmp/scope (analogous pilot/noninterference/control); 6+3+18+17 setup errors, zero PASSED lines, no test assertions executed. Original logs preserved in logs/setup-failure; parent directory created, only unexecuted tests run. Setup-error transcript SHA256: scope 583b3863b79d98620b37933298e3730b9e2602f59c6b0552b21c27f43976e163; pilot da67368d14e11ceae0c7b94ca051f672f48412c94303688beba15cdb32f7f80d; noninterference c5240b6f06a1da2a98535dc37f7f8ed128db553fbc0f0fe5e84ea42bb7316fd4; control 061814cf11ca953338cb99e0ddf0936e95159f9384469a8d39c862594f5af2b3. No successful test repeated for recovery.

## Newly executed independent batches — exact node inventory
File-backed pytest -p no:cacheprovider -vv --basetemp (private batch directory), explicit node list, timeout 600 seconds per batch, separate logs and exit marker. Actual output independently reconciled locally: each selected node appears exactly once as PASSED, seven exit markers 0 and seven source guard summaries 0. No failure among completed executions. New passed-node list in batch order SHA256 92a1600114b69862258b28074a535d27af510fcd4dbf465fab817c27f8beb136. Below are documentary transcripts of the actual node outcomes, not byte-identical raw pytest logs. Log hashes refer to local original transcript bytes.

| Batch | Collected | Passed | Failed | Guard attempts | Exit | Seconds | Raw log SHA256 |
|---|---:|---:|---:|---:|---:|---:|---|
| scope | 6 | 6 | 0 | 0 | 0 | 3.04 | 5bb8f1beee8975a64710084c52a19d61349d2a0c7454ee526e5a516cce67b42c |
| pilot | 3 | 3 | 0 | 0 | 0 | 34.82 | a8fb84cb3331cab188ee613d5ada3885a2d30d9cfe469976987a8616ee7df595 |
| noninterference | 18 | 18 | 0 | 0 | 0 | 101.16 | 36664bd96279084c191439c0e440e630340f3d85795f7e631aff07bed3218570 |
| control | 17 | 17 | 0 | 0 | 0 | 54.23 | 9071c2d2ac95026224d967dc56ada644f23bb9ce434afde9b29e97af8166db03 |
| g1 | 2 | 2 | 0 | 0 | 0 | 31.69 | 74273820ad283f1a611f5c09bd2acd6221c1ec6868944bf32382da33207ee0d3 |
| affected | 6 | 6 | 0 | 0 | 0 | 49.09 | 2dca86935e274045c958e1572dd66f1847d742dbb158d410ec3f2a66dec77554 |
| correction | 3 | 3 | 0 | 0 | 0 | 17.33 | c20352394373d5fd07d71184aad0933246635ecdbeb4912ccf8e0931eda6a782 |
| Total | 55 | 55 | 0 | 0 | all 0 | 291.36 | — |

### scope
```
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[extra] PASSED
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[modified] PASSED
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[symlink] PASSED
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[unsigned] PASSED
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[wrong-role] PASSED
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[wrong-receipt] PASSED
S0 guard: 0 protected access attempts
```

### pilot
```
tests/test_s1_pilot.py::test_S1_actual_fit_first_admissible_and_complete_reporting PASSED
tests/test_s1_pilot.py::test_S1_restricted_exhaustion_missing_training_class_is_inconclusive PASSED
tests/test_s1_pilot.py::test_M01_reject_self_consistent_outer_hash_with_fabricated_scientific_evidence PASSED
S0 guard: 0 protected access attempts
```

### noninterference
```
tests/test_s1_noninterference.py::test_O12_paired_worlds_foreign_data_administrative_history_no_local_feedback PASSED
tests/test_s1_noninterference.py::test_O10_O15_attach_after_anchor_and_shutdown_before_readonly_harvest[False] PASSED
tests/test_s1_noninterference.py::test_O10_O15_attach_after_anchor_and_shutdown_before_readonly_harvest[True] PASSED
tests/test_s1_noninterference.py::test_O06_O10_iso_package_and_seal_follow_consume PASSED
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[platform] PASSED
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[descriptor] PASSED
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[disk] PASSED
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[hash] PASSED
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[template] PASSED
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[active] PASSED
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[iso] PASSED
tests/test_s1_noninterference.py::test_C02_input_preparation_failure_is_terminal PASSED
tests/test_s1_noninterference.py::test_C02_created_but_unwitnessed_domain_can_be_cleaned_after_stop PASSED
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[result.json] PASSED
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[sealed.json] PASSED
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[sealed] PASSED
tests/test_s1_noninterference.py::test_M03_earlier_sealed_outcomes_only_affect_administrative_history PASSED
tests/test_s1_noninterference.py::test_C02_uncertain_anchor_stays_quarantined_after_checkpoint_returns PASSED
S0 guard: 0 protected access attempts
```

### control
```
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[forged] PASSED
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[wrong-signer] PASSED
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[wrong-purpose] PASSED
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[foreign] PASSED
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[synthetic-to-real] PASSED
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[manifest] PASSED
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[fit] PASSED
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[prereg] PASSED
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[short] PASSED
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[mean] PASSED
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[coverage] PASSED
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[report] PASSED
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[b1] PASSED
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[test-clearance] PASSED
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[empirical] PASSED
tests/test_s1_control.py::test_O14_five_complete_generated_runs_permit_one_mock_test PASSED
tests/test_s1_control.py::test_M02_reject_substituted_original_plan_and_stale_fit PASSED
S0 guard: 0 protected access attempts
```

### g1
```
tests/test_s1_trusted.py::test_G1_exact_scientific_payload_equivalence[False] PASSED
tests/test_s1_trusted.py::test_G1_exact_scientific_payload_equivalence[True] PASSED
S0 guard: 0 protected access attempts
```

### affected
```
tests/test_s1_trusted.py::test_G3_concurrent_consume_and_duplicate_attach_launch PASSED
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[after-result-files] PASSED
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[consume] PASSED
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[launch] PASSED
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[restored-db] PASSED
tests/test_s1_trusted_noninterference.py::test_G4_earlier_sealed_foreign_outcomes_do_not_change_target_science PASSED
S0 guard: 0 protected access attempts
```

### correction
```
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[interrupted-authorization] PASSED
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[failed-preflight] PASSED
tests/test_s1_trusted.py::test_A01_abort_cannot_replace_consumed_quarantine PASSED
S0 guard: 0 protected access attempts
```

## Retained independent evidence — 47 distinct nodes
The previous 53-node independent ledger is directly retrieved from exact ENG commit 2fd4a0b9cdf8cdf5f8936d096c9ebf278a66ac48. The six explicit affected nodes above were removed from the credit set and rerun. Diff inspection: only additive abort/closure helpers and CLI dispatch changes plus additive tests and runbook changes; existing G2 direct authorization/record/runtime/input/result tests, G3 attach/harvest/seal and before-consume tests, G4 sibling sentinel test and previously executed legacy scope/pilot/noninterference nodes do not exercise changed dispatch or new terminal-abort path. No changed scientific or signed-route dependencies. Preserve these exact 47 prior PASSED identities, not newly executed here:
```
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad0] RETAINED PASS
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad1] RETAINED PASS
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad2] RETAINED PASS
tests/test_s1_scope.py::test_O07_exact_rational_encoding[0.125] RETAINED PASS
tests/test_s1_scope.py::test_O07_exact_rational_encoding[2/15] RETAINED PASS
tests/test_s1_scope.py::test_O07_nested_schedule_is_frozen_and_has_no_protected_keys RETAINED PASS
tests/test_s1_scope.py::test_O08_protected_keys_bind_exact_generated_subset_only RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[truncated] RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[gap] RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[duplicate] RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[bad-schema] RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[nonfinite] RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[wrong-end] RETAINED PASS
tests/test_s1_pilot.py::test_S1_coverage_distinct_engine_breadth_and_influence_are_exact RETAINED PASS
tests/test_s1_pilot.py::test_S1_reference_codec_fractional_debit_and_paid_free RETAINED PASS
tests/test_s1_pilot.py::test_S1_actual_nonnegative_direct_contrast_cannot_pass RETAINED PASS
tests/test_s1_pilot.py::test_C01_actual_refill_push_pull_and_cap[A] RETAINED PASS
tests/test_s1_pilot.py::test_C01_actual_refill_push_pull_and_cap[B] RETAINED PASS
tests/test_s1_noninterference.py::test_O02_O03_O04_default_deny_domain_boundary RETAINED PASS
tests/test_s1_noninterference.py::test_O13_unit_forbids_restart_interactive_input_and_implicit_launch RETAINED PASS
tests/test_s1_noninterference.py::test_M01_durable_pair_rejects_a_changed_result_or_manifest[result.json] RETAINED PASS
tests/test_s1_noninterference.py::test_M01_durable_pair_rejects_a_changed_result_or_manifest[sealed.json] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[study-foreign] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[run-retry] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[fold-1] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[mode-empirical-pilot] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[descriptor-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[config-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[runtime-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[code-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[schedule-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[data-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_approval_hash_does_not_replace_actual_local_records RETAINED PASS
tests/test_s1_trusted.py::test_G2_distinct_schema_stage_role_and_no_signed_fallback RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[header] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[extra] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[symlink] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[rows] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[endpoint] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[foreign-config] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[fake-consume] RETAINED PASS
tests/test_s1_trusted.py::test_G2_tampered_result_still_fails_with_consistent_outer_digest RETAINED PASS
tests/test_s1_trusted.py::test_G2_runtime_digest_and_precommit_records_are_rechecked RETAINED PASS
tests/test_s1_trusted.py::test_G3_never_open_package_before_durable_consume RETAINED PASS
tests/test_s1_trusted.py::test_G3_validated_result_sealed_once_with_actual_private_files RETAINED PASS
tests/test_s1_trusted.py::test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files RETAINED PASS
tests/test_s1_trusted_noninterference.py::test_G4_sibling_sentinel_is_never_read_via_local_package RETAINED PASS
```

## Acceptance reconciliation
| Group | Retained | Newly executed | Distinct accepted |
|---|---:|---:|---:|
| Architecture C incl. three A01 tests | 25 | 11 | 36 |
| Legacy scope | 13 | 6 | 19 |
| Legacy pilot | 5 | 3 | 8 |
| Legacy noninterference | 4 | 18 | 22 |
| Legacy control | 0 | 17 | 17 |
| Total | 47 | 55 | 102 |

47 retained and 55 newly executed are disjoint; their union comprises original 99 + three correction nodes. Prior historical 175/175 remains separate earlier-pin evidence. No counting the six reruns twice. No new unrelated tests, no actual qualification, no protected access. G1 complete signed/C byte equivalence and legitimate inconclusive assertions passed in the two original actual signed-route tests. Previous independent scientific payload digests remain separate, not falsely reported as new log measurements. G3 A01 targeted cases passed; G1–G4 software disposition in companion final verification report.
