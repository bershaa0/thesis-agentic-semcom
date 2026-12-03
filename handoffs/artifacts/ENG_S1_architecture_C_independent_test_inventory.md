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

## Final independent execution update
Checkpoint 1 commit 726d5ab450f741b90a5581598bcd7b4f61e73245 retained; no repeated nodes. The complete 57-member allowlisted source was reconstructed from the verified 47-member baseline and exact GitHub delta. All 57 Git blob identities match (45 unchanged baseline files, 12 changed/new paths); final source-identity manifest SHA256 048e5c23cddd6b41a486278625070ef881ae467bb36ddfdc15e5bbdf8e40b171. This is a reconstructed exact member inventory, not the original CDX ZIP bytes; its original ZIP digest was not independently recovered. The changed execution sources were verified before executing them, and all 57 verified again after execution. Bash syntax check of the actual C build script passed; script not executed. Exact changed-file Git blobs:

| Path | Git blob SHA1 |
|---|---|
| src/thesis_lab/s1_scope.py | d9eaab6b8b6e08d3c8a25c1fe1d90948fc0e04f3 |
| src/thesis_lab/s1_pilot.py | 4e4bef02f29d89d1d9bb20103a3f06e4abf74ab5 |
| src/thesis_lab/s1_trusted.py | 295e7bca283050e3173c6b7792ace02d1e597f45 |
| tools/run_s1_trusted.py | 55b58016acdf246773edc62ba2139261d3d14c2b |
| tools/s1_trusted_controller.py | 2c104ae774308afdc2c5b6a949437c0fba4e6ff5 |
| tools/run_s1_trusted_checks.py | 7b7391b3a320ec1f69f0c559d4464fe47e352306 |
| tests/test_s1_trusted.py | 6a753876b087ea91a54cf574b21f8ff4a18f2a1e |
| tests/test_s1_trusted_noninterference.py | c6f2233687a36d81cf85bdd254ce67b90a1adb31 |
| operational/s1/architecture_c/README.md | dbdcd78e31f3d3133e880d27fd510ff9982ddabe |
| operational/s1/architecture_c/build_guest_base.sh | 7930ffa8c14d54a7ce44d1424753b9f1d37c2409 |
| operational/s1/architecture_c/domain.xml | ec2a0e1c28de4ddeab44ed3ee4c8b078d104818d |
| operational/s1/architecture_c/s1-trusted.service | 69c57c327a7f90f01aefd6b4b636bbd53ea71717 |

Unchanged signed authority module blob 9eff911591e4de98f2d22b46896eeb66a8b20c5b; unchanged settings blob c1c8b3edc67bf0de134756de31bfcad83cffb0bd. Actual settings SHA256 c1b392d28520278965f39605d5de2a5a2202d4d327abc16e9b5f02954b799f62. Actual signed authority module SHA256 c3eac20c5a4b2ce3fbf27b17b1a40493db7fb6279801f842342a256dede0357c.

### C generated batches (all listed nodes PASSED)
Same pinned venv, original SyntheticOnly guard, key-generation subprocess guard, exact original test files. Independent local runner used pytest -p no:cacheprovider -vv tests/test_s1_trusted.py tests/test_s1_trusted_noninterference.py -k G2/G3/G4 in separate bounded batches. No signing fixture invoked. All six regression batches exit 0. Interactive streaming unavailable (StreamingExecNotEnabledContainerError); G4 completed with file-backed execution and exit marker, without repeating an executed node.

G2: 33 collected, 12 deselected in this batch, 21 selected, 21 passed in 14.49s, 0 protected access attempts, exit 0. Raw log SHA256 99cfd8c381903a1dc300ab1e2d15f16c12850ced1735562fc9b24e851ab15403.
```
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[study-foreign]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[run-retry]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[fold-1]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[mode-empirical-pilot]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[descriptor-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[config-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[runtime-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[code-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[schedule-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[data-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_approval_hash_does_not_replace_actual_local_records
tests/test_s1_trusted.py::test_G2_distinct_schema_stage_role_and_no_signed_fallback
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[header]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[extra]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[symlink]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[rows]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[endpoint]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[foreign-config]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[fake-consume]
tests/test_s1_trusted.py::test_G2_tampered_result_still_fails_with_consistent_outer_digest
tests/test_s1_trusted.py::test_G2_runtime_digest_and_precommit_records_are_rechecked
```

G3: 33 collected, 25 deselected in this batch, 8 selected, 8 passed in 13.73s, 0 protected access attempts, exit 0. Raw log SHA256 a49456d7a1256580e435c178912bd11170d4720aa2a69c8967284521b77a5f11.
```
tests/test_s1_trusted.py::test_G3_concurrent_consume_and_duplicate_attach_launch
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[consume]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[launch]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[after-result-files]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[restored-db]
tests/test_s1_trusted.py::test_G3_never_open_package_before_durable_consume
tests/test_s1_trusted.py::test_G3_validated_result_sealed_once_with_actual_private_files
tests/test_s1_trusted.py::test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files
```

G4: 33 collected, 31 deselected in this batch, 2 selected, 2 passed in 44.85s, 0 protected access attempts, exit 0. Raw log SHA256 30a630b6488a719f24004c2404697aadfad584f0c78321a02cec4468e8e0deca.
```
tests/test_s1_trusted_noninterference.py::test_G4_earlier_sealed_foreign_outcomes_do_not_change_target_science
tests/test_s1_trusted_noninterference.py::test_G4_sibling_sentinel_is_never_read_via_local_package
```

### Supplementary science and interruption probe (not counted as pytest nodes)
Executed exact C trusted route on the original G1 generated inputs, with actual C precommit/consume, reserve open and complete result rebuild. Independently executed the exact original post-authorization calculation body from the verified baseline ZIP (AST extraction starting at settings assignment and ending before operational envelope; return science only). No signed authorization was mocked, bypassed in production, or executed. Compared entire canonical science bytes and identities. On the full case actually sealed fold 0, durably authorized fold 1, simulated process loss immediately before consume/claim (closed lock without normal __exit__), reopened, and tested the documented admission/closure operations. No actual VM or package-manager call. Guard included canonical-loader denial and no-keygen audit. Exit 0 means the supplementary probe assertions completed, not that the closure behavior passed the contract.

Raw log SHA256 7f8f20f4dbdc591048c4b778d483ab13dd0972eb0977c45f017b9084e16f3e3b. Observed lines:
```
short=False pure_original_equals_C=True science_sha256=9284d8a3ed85533e1234315f0eaf1c60a0e3c0f27f0809cca50802054b690170 result=PASS selected=40
preconsume_interrupt authorize_again REJECTED: wrong fold order or duplicate authorization
preconsume_interrupt consume_again REJECTED: scope is unavailable for one-use consume
preconsume_interrupt close_batch REJECTED: no terminal batch disposition
preconsume_interrupt: stranded authorized-only fold, no terminal STOP/close via documented sequence
short=True pure_original_equals_C=True science_sha256=7030b5b531023b53ac052c8561c33cac4083967b019ee9a1f7cce7c5e152c3e4 result=INCONCLUSIVE selected=None
S0 guard: 0 protected access attempts
```

### Final count
| Group | Required | Independent PASS | Fail among executed original nodes | NOT_RUN |
|---|---:|---:|---:|---:|
| Architecture C | 33 | 31 | 0 | 2 |
| Legacy scope | 19 | 13 | 0 | 6 |
| Legacy pilot | 8 | 5 | 0 | 3 |
| Legacy noninterference | 22 | 4 | 0 | 18 |
| Legacy control | 17 | 0 | 0 | 17 |
| Total | 99 | 53 | 0 | 46 |

The 46 NOT_RUN nodes require the existing authorized disposable synthetic key pairs (including transitive mock_study fixture). Exact outstanding inventory is the CDX report at c96e54c6262af9247f931cd96cadee74affc0694 minus the 53 PASSED node IDs explicitly listed in this evidence file. No previously completed independent nodes were available before checkpoint 1; CDX 99/99 is not independent credit. Key fixture recovery in the accessible workspace failed; no replacement keys were generated. No original node was failed due to environment; they were not run. G1 complete scientific calculation equivalence established by separate probe; actual signed-route G1 nodes remain NOT_RUN. G2 and G4 generated tests passed. G3 eight original nodes passed but the extra ordinary interruption probe establishes a concrete closure gap. See final verification report for disposition. All raw logs remain in the local working evidence directory; this committed file is a documentary exact-node inventory and transcript summaries, not a byte-identical copy of all raw log bytes.
