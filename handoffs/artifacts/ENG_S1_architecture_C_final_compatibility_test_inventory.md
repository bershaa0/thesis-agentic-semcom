# ENG — Final compatibility correction: independent test inventory
2026-12-05 | Exact implementation fa4934e42eca41827bc5906b7c817b6e8ff62504; publication f4a5904336fc4e8c7ab83ff27a183082bf37b943. Governing amendment 23dc4b4a8a5330a1726c77fe4a84230728826eca; previous independent acceptance 2d54c1274d9e8020498fffacdc09f477c2750f17. Actual independent generated-only execution completed in isolated container. No new physical probes or deployment.

## Identity and reproduction
Direct raw GitHub retrieval failed (curl exit 6 DNS). Recovered within authority by extracting only the 57 allowlisted code/test members from researcher-supplied 729ec36 ZIP SHA256 6d2548896ddc6d04429f3fc3a1141199efc85c38b375654dc3809829cbddb2bf. This is the same archive digest recorded in prior ENG acceptance. Applied exact localized CDX patches in isolated scratch (not a source change to obtain PASS). Four reconstructed changed files match both their published SHA256 and directly retrieved final Git blob. 53 other source members remain byte-identical to prior archive. Full 57-member identity inventory recalculated before and after execution, exact equality; SHA256 2dcb630def93f77ef82ab412e47c3e4de7c26e570d5bf5665e64a0e6749467dc. 32-member guest manifest independently recomputed SHA256 25494e45e068316153c952828408685a79598dc68460696d8c22373d6f035cfa, exact CDX pin. Direct comparison and final blob re-fetch of all four changed files and nine critical unchanged files also match. No claim of byte-identical reproduction of CDX source.zip. Original probe transfer ZIP in Library could not be materialized (no authorized raw-byte path); reproduced exact 4143-byte literal from GitHub and verified against original physical evidence digest directly established in ENG amendment. AST extraction from actual test source SHA256 a8c846ec38def6f3aaf5d9ef038a1e4ed1f29a199644d3a76abdbd72ddc50b41; exact equality to reconstructed fixture. No new host access.

| Changed file | Actual local SHA256 | Verified final Git blob |
|---|---|---|
| tools/s1_trusted_controller.py | 133c909bdc7a8bc9997cc9c464ec836d2a42e99197a6ed9806e44e339bcf84bf | 38d7bfbfdede6b6cd5db305a20ff43791fbffae2 |
| tests/test_s1_trusted.py | 44f5ebb59652141d16b2d7a4161b66633bd788e6063d09af140246cb6874602a | bef176254a8aeb495687fb8c8917efec6ffda71e |
| operational/s1/architecture_c/domain.xml | 8c6fb5c33c2e42295d899fea5abe8845320bf45b5033d829b4a10c1f2a601da3 | 828818cb7640a006790b011282846fd55dbdb902 |
| operational/s1/architecture_c/README.md | 4566ee5c8811cfc297f27ff181fb927ae8d1cbce9306dbc10677148913237d01 | bc1346211f411329a29917383c57f39ef6aeeccd |

Execution scratch /tmp/eng-final-compat.9zs7kB. Fresh private root and testtmp 0700, UID/GID 1000:1000, no named or default ACL entries; /tmp 1777, umask 077. Avoided previously observed shared-filesystem setgid inheritance and root foreign-owner fixture ambiguity. CPython 3.13.5 (runtime header main, Jun 25 2025, GCC 14.2.0), Linux 6.18.64 x86_64, glibc 2.41, pytest 9.2.0, pluggy 1.7.0. Approved wheel ZIP SHA256 8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105; fresh offline venv, approved constraints, 27 installed distributions, pip check PASS before/after, exact allowlisted package import. ACL utility ZIP SHA256 755de163b09ca91506271337e47e5f031226ab5334883fa03460b116993585e5, all listed members verified; getfacl/setfacl 2.3.2 actual executable through bundled loader/library path. No host install or permission changes. Original SyntheticOnly audit + canonical loader guard; extra audit denies virtualization/image/physical/key-generation subprocesses. Test harness redirects only exact /usr/bin/getfacl and /usr/bin/setfacl invocations to supplied portable binaries, requires a single target inside the disposable batch scratch, no shell; real scratch ACL operations. Accepted test fixture already maps named QEMU ACL to the test UID at test boundary; no physical UID64055 access claimed. Source and assertions untouched after exact reconstruction.

Command pattern (two exact selected node lists below): run as isolated UID/GID1000 with clear supplementary groups, umask077, PIP_NO_INDEX=1, PYTEST_DISABLE_PLUGIN_AUTOLOAD=1, PYTHONDONTWRITEBYTECODE=1, OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=BLIS_NUM_THREADS=NUMEXPR_NUM_THREADS=1, LC_ALL=C.UTF-8. From source: `venv/bin/python -u guard.py -o addopts= -vv -rs --basetemp=PRIVATE_BATCH_PATH <exact nodes>`, guard adds -p no:cacheprovider. ENG_TEST_TMP binds ACL adapter to that batch path. Test collection 60 exact IDs. No retries of passing tests. Initial attempt to open a streaming shell session was rejected by local tool before execution; normal synchronous installation/run succeeded.

## Actual independent execution
| Batch | Collected | Passed | Failed | Skipped | Protected attempts | Physical/key attempts | Actual portable ACL calls | Exit | Seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Affected historical, including conditional pin node | 51 | 51 | 0 | 0 | 0 | 0 | 785 | 0 | 13.14 |
| New CP04/CP05 | 9 | 9 | 0 | 0 | 0 | 0 | 707 | 0 | 9.42 |
| Total | 60 | 60 | 0 | 0 | 0 | 0 | 1492 | both 0 | 22.56 |

Direct local log parse: 60 PASSED lines, 60 distinct IDs, exact ordered equality with selected.nodes; no failed, skipped or deselected tests. Both batches contain source guard and subprocess guard zero-attempt summaries and explicit exit=0. Exact LF-terminated selected.nodes and actual_pass.nodes SHA256 180ab396c719aad13472e9eb128503fb5aeda4544644f984dcce4e8d87ef6d32, also exact CDX selection digest. The following are documentary extracts of actual independent passes and batch summaries; hashes refer to original local raw log bytes, not this markdown.

| Local evidence | SHA256 |
|---|---|
| collect.log | 95a6e59d1e4787bff34a72ed2b703c2d7119dd34dca91d01ba83658ca41c1873 |
| install.log | 562c4dbecf39cd04aafd20414edeb823aafd50f2461e3acf45f7458cd0af1f7d |
| dependencies.txt | 10e92f4e04194d113de3e298e47bf1178aae8e08330e826b1b88ba2f19b604ca |
| guard.py | f246c66f198f8cc677067ce077d4e7ccd9e6f1b62a6389935d4b8cf92ba9997b |
| source.identity | 2dcb630def93f77ef82ab412e47c3e4de7c26e570d5bf5665e64a0e6749467dc |
| source.sha256 | 25494e45e068316153c952828408685a79598dc68460696d8c22373d6f035cfa |
| selected.nodes | 180ab396c719aad13472e9eb128503fb5aeda4544644f984dcce4e8d87ef6d32 |
| actual_pass.nodes | 180ab396c719aad13472e9eb128503fb5aeda4544644f984dcce4e8d87ef6d32 |
| affected.log | f83e45f0f889ccae28e081c8a2f02a0e1f80c011d92d1a26218466221a33f336 |
| new.log | 7163451e34dea0c29934c692ffbda8f819e13aed1e8f43a92d5da9f63e6a6d23 |

### Affected 51 historical nodes — newly executed at final pin
```text
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[root] PASSED
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[fold] PASSED
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[base] PASSED
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[input] PASSED
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[overlay] PASSED
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[output] PASSED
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
tests/test_s1_trusted.py::test_PI03_consume_burn_grants_pause_and_exact_immutable_media PASSED
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[xml] PASSED
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[process] PASSED
tests/test_s1_trusted.py::test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files PASSED
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[owner] PASSED
tests/test_s1_trusted.py::test_PI01_pinned_platform_tools_and_policy_are_exact PASSED
S0 guard: 0 protected access attempts
51 passed in 13.14s
ENG physical/key attempts: 0 portable ACL calls: 785 pytest exit: 0
exit=0
```

### Nine new nodes — six new test groups
```text
tests/test_s1_trusted.py::test_CP04_render_and_observed_source_dac PASSED
tests/test_s1_trusted.py::test_CP04_reject_source_dac_variants PASSED
tests/test_s1_trusted.py::test_CP05_kernel_exe_preferred PASSED
tests/test_s1_trusted.py::test_CP05_permission_denied_fallback PASSED
tests/test_s1_trusted.py::test_CP05_no_fallback_other_failures PASSED
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[valid] PASSED
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[wrong-argv] PASSED
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[owner-drift] PASSED
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[nonpaused] PASSED
S0 guard: 0 protected access attempts
9 passed in 9.42s
ENG physical/key attempts: 0 portable ACL calls: 707 pytest exit: 0
exit=0
```

## Retained 124 historical independent results
Directly retrieved previous 175-node independent inventory from 2d54c1274d9e8020498fffacdc09f477c2750f17, blob adb9cb1d3e9dffb39cc0a9125b541ea4564b92d1. Programmatic exact set difference removes the 51 affected rerun IDs, leaving these 124 distinct nodes, disjoint from all 60 newly executed. Scientific/settings, worker, ledger, signed and shared controller dependencies unchanged. Remaining PI01, PI04 other fault branches, PI05 and PI08 historical assertions unchanged; fixture adaptation is solely compatible XML/process/pin wiring, not a change to their tested fault paths or approval/schedule semantics. No broad regression reopened. Retained credit is historical, not claimed executed at this pin.
```text
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[policy] RETAINED PASS
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[schema] RETAINED PASS
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[escaped] RETAINED PASS
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[symlink] RETAINED PASS
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[link] RETAINED PASS
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[fifo] RETAINED PASS
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[default-acl] RETAINED PASS
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[unexpected] RETAINED PASS
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[mount] RETAINED PASS
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[external-data] RETAINED PASS
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[partial] RETAINED PASS
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[create] RETAINED PASS
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-grant] RETAINED PASS
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-create] RETAINED PASS
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[revoke] RETAINED PASS
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[ambiguous] RETAINED PASS
tests/test_s1_trusted.py::test_PI05_pending_acl_intent_prevents_a01_journal_only_close RETAINED PASS
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[host.sqlite] RETAINED PASS
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[host.claims] RETAINED PASS
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold0/input.iso] RETAINED PASS
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold1/sealed] RETAINED PASS
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold2/media-acl-intent.json] RETAINED PASS
tests/test_s1_trusted.py::test_PI08_new_identities_reject_old_registry_schedule_and_header RETAINED PASS
tests/test_s1_trusted.py::test_G3_never_open_package_before_durable_consume RETAINED PASS
tests/test_s1_trusted.py::test_G3_concurrent_consume_and_duplicate_attach_launch RETAINED PASS
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[consume] RETAINED PASS
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[launch] RETAINED PASS
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[after-result-files] RETAINED PASS
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[restored-db] RETAINED PASS
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[interrupted-authorization] RETAINED PASS
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[failed-preflight] RETAINED PASS
tests/test_s1_trusted.py::test_A01_abort_cannot_replace_consumed_quarantine RETAINED PASS
tests/test_s1_trusted.py::test_G2_runtime_digest_and_precommit_records_are_rechecked RETAINED PASS
tests/test_s1_trusted_noninterference.py::test_G4_earlier_sealed_foreign_outcomes_do_not_change_target_science RETAINED PASS
tests/test_s1_trusted_noninterference.py::test_G4_sibling_sentinel_is_never_read_via_local_package RETAINED PASS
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

Combined 60 current +124 historical =184 distinct accepted nodes. 175 original =51 rerun +124 retained; nine new. No double-counting. P1–P3 readiness is only to attempt separate authorized disposable physical acceptance. Diagnostic probe remains historical, T1–T3 not completed, no empirical authority.
