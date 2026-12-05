# ENG — Physical integration exact independent test inventory
2026-12-05 | Corrected pin 729ec363391a73c108d2f9d3820f02ccf0d3adc5 | CDX publication f326bdf8f2d45234624679f7bc88dab6d969561e | Historical ENG acceptance 2ee2455f8f6fb884d223d1dbb6f21c83a2a77275.
Independent execution completed during the preceding authorized recovery. Final audit inspected existing raw logs and rehashed source; no new tests executed. 86 distinct new-at-pin passes (73 PI + 13 affected historical) and 89 retained historical = 175 distinct accepted nodes. This is not a full-suite rerun or a new empirical result.

## Execution evidence and recovery
Raw logs remain in the isolated review workspace /mnt/data/eng_pi_review. Below are documentary extracts of exact passing node identities and actual batch summaries, not byte-identical copies of raw logs. Raw transcript hashes were independently recalculated during final audit. Each of the six credited logs contains “S0 guard: 0 protected access attempts”. The original 6 PASS and subsequent 66 PASS are credited individually despite nonzero batch status; errors/failure are not credited. The owner case then passed as unprivileged UID/GID 1000. No other successful test rerun.
| Raw log | Observed outcome | SHA256 |
|---|---|---|
| pi.log | 6 passed, 67 fixture errors, 7.84s | b8039683a022a624edd3b5a7681ff8353075a0bfaa76036dd396980a0c2a4d5d |
| pi_recovery.log | 66 passed, 1 failed, 10.14s | 22b15a98949c58c19173f043bdce664b3aa31175056d25071ac2a3013d575058 |
| owner_recovery.log | 1 passed, 0.96s | 53e8f2c24d2831e5075336ceba464784300d5de37f3643e90f88a70dfcb7dc33 |
| historical1.log | 7 passed, 8.06s | 11670ecb92a63893d455c2608d7a53fcc631daa5216d354ff5644790393fe172 |
| historical2.log | 4 passed, 16.90s | d1d85d1bb6cfb0ea125fa97bc0c936e1399d0bbb4495c17db80c078a8df8d4e2 |
| historical_g4.log | terminated before first outcome; no credit | 5f70d7b65fa3ff8b6cc9ff8c61b754815b82cfbd0ce290fb9b28b1128fd66598 |
| historical_g4_recovery.log | 2 passed, 45.72s, exit 0 | bbef727448e95099e47a4468fcfa43605cf3f3c67aef8665d90c3418187a68b1 |
| recovery_environment.log | private 0700 /tmp scratch and ACL evidence | 87266eb4588f74a44921d084363c276a1a0cd1fd092496284dc0dab3bde2294d |
| collection.log | 73 PI nodes collected | 8eb6f48f867b21074d46973c3c08e6d6be2df20ea73a0306affcf7bc05d119f7 |
| install.log | isolated offline editable installation | 0348e76376cb4e12b5c15f58ed80d550219dde55400c9e4b27cb861a42c399b8 |
| nonroot_install.log | unprivileged isolated installation and inventory | 7b653142c26713aef5a0ecbcda99440ebaac38482713fc63b3d8b058bb81670c |

Initial setup traceback: _private_directory rejects directory with inherited setgid; PermissionError: exact private control directory required. Shared /mnt/data parent mode 2775, resulting fixture mode 2700 vs 0700. Recovery log records /tmp 1777, new root/check/child 0700, owner 0:0, no default ACL. umask 077. Remaining root-run owner negative case at tests/test_s1_trusted.py:813: Failed: DID NOT RAISE any of (ValueError, PermissionError), because the foreign UID 0 coincided with the root test operator. Repeated only this node in separate UID/GID 1000 scratch; PASS. First G4 transcript ends “Session terminated, killing shell... ...killed.” before a verdict. Recovered both uncompleted G4 nodes using single-thread settings OMP, OPENBLAS, MKL, BLIS, NUMEXPR=1, no settings/code/assertion changes.

Source archive SHA256 6d2548896ddc6d04429f3fc3a1141199efc85c38b375654dc3809829cbddb2bf (researcher-supplied commit ZIP, not the CDX allowlisted ZIP). Only 57 named code/test members extracted. Blob inventory SHA256 12e16e4b3bc1ff34017f893eedc0931e03985fe2addefd6672fbb3194bbfcd50; both original and nonroot extracted copies rehashed against every recorded Git blob, zero mismatches. Approved wheel ZIP 8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105; 27 distribution inventory SHA256 10e92f4e04194d113de3e298e47bf1178aae8e08330e826b1b88ba2f19b604ca; CPython 3.13.5, pytest 9.2.0, pluggy 1.7.0. ACL ZIP 755de163b09ca91506271337e47e5f031226ab5334883fa03460b116993585e5. Guard.py SHA256 3dd0a59fd398f65d22e6e162a4ef1abe4aa98d92cb75e780aee95c0086388894, identical in both environments. Original SyntheticOnly audit + extra subprocess prohibition of physical tools and key generation. Test-only Popen adapter redirects exactly /usr/bin/getfacl and /usr/bin/setfacl to bundled loader and original binaries with absolute library path, rejects ACL target outside disposable fixture directory. CDX fixture maps the named ACL UID at test boundary; real scratch ACL operations, not proof actual host UID 64055 access. No implementation or test edits. No signing keys generated.

Independent raw log parsing: 86 PASSED lines, 86 distinct IDs, exact equality to collected 73 PI + named 13 historical list and actual_pass_nodes.txt. Sorted LF-terminated passing ID list SHA256 0b7c141674056b0fd0cb5e48000860851c370d4fc0397033f3e42e694c18f4f8. Historical comparison independently retrieved previous 102 IDs and CDX 89 retained and 13 affected; exact disjoint union. The following lists identify the actual credited outcomes, grouped by the observed recovery sequence (order within groups follows canonical CDX inventory).

### Initial PI valid passes — 6 credited
```text
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[root] PASSED
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[fold] PASSED
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[base] PASSED
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[input] PASSED
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[overlay] PASSED
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[output] PASSED
S0 guard: 0 protected access attempts
6 passed, 67 errors in 7.84s
```

### PI recovery — 66 credited
```text
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[policy] PASSED
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[schema] PASSED
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[escaped] PASSED
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[symlink] PASSED
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[link] PASSED
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[fifo] PASSED
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[default-acl] PASSED
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[unexpected] PASSED
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[mount] PASSED
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[external-data] PASSED
tests/test_s1_trusted.py::test_PI01_pinned_platform_tools_and_policy_are_exact PASSED
tests/test_s1_trusted.py::test_PI03_consume_burn_grants_pause_and_exact_immutable_media PASSED
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[partial] PASSED
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[create] PASSED
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[xml] PASSED
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[process] PASSED
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-grant] PASSED
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-create] PASSED
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[revoke] PASSED
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[ambiguous] PASSED
tests/test_s1_trusted.py::test_PI05_pending_acl_intent_prevents_a01_journal_only_close PASSED
tests/test_s1_trusted.py::test_PI06_contract_q35_shape_and_exact_process_identity[default-dac] PASSED
tests/test_s1_trusted.py::test_PI06_contract_q35_shape_and_exact_process_identity[omit-dac-require-pin] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-missing] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-duplicate] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-other-bus] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-source] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-attribute] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[audio-alsa] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[audio-duplicate] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[watchdog-none] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[watchdog-child] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[bad-index] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[duplicate-index] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[foreign-source] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[extra-backing] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[alias] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[address] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[usb] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[pci] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[emulator] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[boot] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[mac-none] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[image-profile] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[operator-dac] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[missing-readonly] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[interface] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[graphics] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[console] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[channel] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[filesystem] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[hostdev] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[extension] PASSED
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[shared-memory] PASSED
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[uid] PASSED
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[gid] PASSED
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[groups] PASSED
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[complain] PASSED
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[unconfined] PASSED
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[uuid] PASSED
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[host.sqlite] PASSED
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[host.claims] PASSED
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold0/input.iso] PASSED
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold1/sealed] PASSED
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold2/media-acl-intent.json] PASSED
tests/test_s1_trusted.py::test_PI08_new_identities_reject_old_registry_schedule_and_header PASSED
S0 guard: 0 protected access attempts
1 failed, 66 passed in 10.14s
```

### Unprivileged foreign-owner recovery — 1 credited
```text
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[owner] PASSED
S0 guard: 0 protected access attempts
1 passed in 0.96s
```

### Affected G3 — 7 credited
```text
tests/test_s1_trusted.py::test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files PASSED
tests/test_s1_trusted.py::test_G3_never_open_package_before_durable_consume PASSED
tests/test_s1_trusted.py::test_G3_concurrent_consume_and_duplicate_attach_launch PASSED
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[consume] PASSED
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[launch] PASSED
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[after-result-files] PASSED
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[restored-db] PASSED
S0 guard: 0 protected access attempts
7 passed in 8.06s
```

### Affected A01/G2 — 4 credited
```text
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[interrupted-authorization] PASSED
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[failed-preflight] PASSED
tests/test_s1_trusted.py::test_A01_abort_cannot_replace_consumed_quarantine PASSED
tests/test_s1_trusted.py::test_G2_runtime_digest_and_precommit_records_are_rechecked PASSED
S0 guard: 0 protected access attempts
4 passed in 16.90s
```

### G4 recovery — 2 credited
```text
tests/test_s1_trusted_noninterference.py::test_G4_earlier_sealed_foreign_outcomes_do_not_change_target_science PASSED
tests/test_s1_trusted_noninterference.py::test_G4_sibling_sentinel_is_never_read_via_local_package PASSED
S0 guard: 0 protected access attempts
2 passed in 45.72s; batch exit 0
```

## Retained historical independent evidence — 89 exact IDs
All below from original independent acceptance at 2ee2455f8f6fb884d223d1dbb6f21c83a2a77275; previous inventory blob da08edfe10bc72931949000c9ab4b4865ab48a8d. No new execution credit. Review confirms no change to scientific, guest, ledger, signed and shared dependencies. The only modified existing test is the affected controller integration; apparent text boundary change in G3 validated-seal test was independently checked and its function unchanged. The retained set is exactly previous 102 minus the 13 executed existing IDs.
```text
tests/test_s1_control.py::test_M02_reject_substituted_original_plan_and_stale_fit RETAINED PASS
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[foreign] RETAINED PASS
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[forged] RETAINED PASS
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[synthetic-to-real] RETAINED PASS
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[wrong-purpose] RETAINED PASS
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[wrong-signer] RETAINED PASS
tests/test_s1_control.py::test_O14_five_complete_generated_runs_permit_one_mock_test RETAINED PASS
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[b1] RETAINED PASS
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[coverage] RETAINED PASS
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[empirical] RETAINED PASS
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[fit] RETAINED PASS
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[manifest] RETAINED PASS
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[mean] RETAINED PASS
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[prereg] RETAINED PASS
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[report] RETAINED PASS
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[short] RETAINED PASS
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[test-clearance] RETAINED PASS
tests/test_s1_noninterference.py::test_C02_created_but_unwitnessed_domain_can_be_cleaned_after_stop RETAINED PASS
tests/test_s1_noninterference.py::test_C02_input_preparation_failure_is_terminal RETAINED PASS
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[active] RETAINED PASS
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[descriptor] RETAINED PASS
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[disk] RETAINED PASS
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[hash] RETAINED PASS
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[iso] RETAINED PASS
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[platform] RETAINED PASS
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[template] RETAINED PASS
tests/test_s1_noninterference.py::test_C02_uncertain_anchor_stays_quarantined_after_checkpoint_returns RETAINED PASS
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[result.json] RETAINED PASS
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[sealed.json] RETAINED PASS
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[sealed] RETAINED PASS
tests/test_s1_noninterference.py::test_M01_durable_pair_rejects_a_changed_result_or_manifest[result.json] RETAINED PASS
tests/test_s1_noninterference.py::test_M01_durable_pair_rejects_a_changed_result_or_manifest[sealed.json] RETAINED PASS
tests/test_s1_noninterference.py::test_M03_earlier_sealed_outcomes_only_affect_administrative_history RETAINED PASS
tests/test_s1_noninterference.py::test_O02_O03_O04_default_deny_domain_boundary RETAINED PASS
tests/test_s1_noninterference.py::test_O06_O10_iso_package_and_seal_follow_consume RETAINED PASS
tests/test_s1_noninterference.py::test_O10_O15_attach_after_anchor_and_shutdown_before_readonly_harvest[False] RETAINED PASS
tests/test_s1_noninterference.py::test_O10_O15_attach_after_anchor_and_shutdown_before_readonly_harvest[True] RETAINED PASS
tests/test_s1_noninterference.py::test_O12_paired_worlds_foreign_data_administrative_history_no_local_feedback RETAINED PASS
tests/test_s1_noninterference.py::test_O13_unit_forbids_restart_interactive_input_and_implicit_launch RETAINED PASS
tests/test_s1_pilot.py::test_C01_actual_refill_push_pull_and_cap[A] RETAINED PASS
tests/test_s1_pilot.py::test_C01_actual_refill_push_pull_and_cap[B] RETAINED PASS
tests/test_s1_pilot.py::test_M01_reject_self_consistent_outer_hash_with_fabricated_scientific_evidence RETAINED PASS
tests/test_s1_pilot.py::test_S1_actual_fit_first_admissible_and_complete_reporting RETAINED PASS
tests/test_s1_pilot.py::test_S1_actual_nonnegative_direct_contrast_cannot_pass RETAINED PASS
tests/test_s1_pilot.py::test_S1_coverage_distinct_engine_breadth_and_influence_are_exact RETAINED PASS
tests/test_s1_pilot.py::test_S1_reference_codec_fractional_debit_and_paid_free RETAINED PASS
tests/test_s1_pilot.py::test_S1_restricted_exhaustion_missing_training_class_is_inconclusive RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[bad-schema] RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[duplicate] RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[gap] RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[nonfinite] RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[truncated] RETAINED PASS
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[wrong-end] RETAINED PASS
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[extra] RETAINED PASS
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[modified] RETAINED PASS
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[symlink] RETAINED PASS
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[unsigned] RETAINED PASS
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[wrong-receipt] RETAINED PASS
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[wrong-role] RETAINED PASS
tests/test_s1_scope.py::test_O07_exact_rational_encoding[0.125] RETAINED PASS
tests/test_s1_scope.py::test_O07_exact_rational_encoding[2/15] RETAINED PASS
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad0] RETAINED PASS
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad1] RETAINED PASS
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad2] RETAINED PASS
tests/test_s1_scope.py::test_O07_nested_schedule_is_frozen_and_has_no_protected_keys RETAINED PASS
tests/test_s1_scope.py::test_O08_protected_keys_bind_exact_generated_subset_only RETAINED PASS
tests/test_s1_trusted.py::test_G1_exact_scientific_payload_equivalence[False] RETAINED PASS
tests/test_s1_trusted.py::test_G1_exact_scientific_payload_equivalence[True] RETAINED PASS
tests/test_s1_trusted.py::test_G2_approval_hash_does_not_replace_actual_local_records RETAINED PASS
tests/test_s1_trusted.py::test_G2_distinct_schema_stage_role_and_no_signed_fallback RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[code-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[config-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[data-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[descriptor-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[fold-1] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[mode-empirical-pilot] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[run-retry] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[runtime-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[schedule-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] RETAINED PASS
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[study-foreign] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[endpoint] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[extra] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[fake-consume] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[foreign-config] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[header] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[rows] RETAINED PASS
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[symlink] RETAINED PASS
tests/test_s1_trusted.py::test_G2_tampered_result_still_fails_with_consistent_outer_digest RETAINED PASS
tests/test_s1_trusted.py::test_G3_validated_result_sealed_once_with_actual_private_files RETAINED PASS
```

Total 86 + 89 = 175 distinct accepted. No physical target qualification implied. P1–P3 and T1–T3 NOT_RUN.
