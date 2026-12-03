# CDX S1 Architecture C implementation handoff

**Date** 2026-12-03

**Branch** `cdx/s1-architecture-c-implementation`

**Implementation** `aa0e4f5c2e456b96774f275a06366dfea3277427`, directly based on `f7ead82ebe254944482f88f7ef5fd88d1eba0e51`.

**Disposition** Bounded implementation and generated verification complete. Independent ENG software acceptance and actual target qualification are separate. T1–T3 and historical O01–O16 are NOT_RUN. Operational B2 stays UNVERIFIED.

## Authority and scope

Verbatim researcher implementation authorization

> I accept the ENG Architecture C replacement contract at 482041d90626901b144511373e28f9c4d6dc068f. I authorize one bounded CDX implementation based on accepted code f7ead82ebe254944482f88f7ef5fd88d1eba0e51, restricted to the exact ENG changed-file allowlist and generated-fixture verification. Preserve A1+B1, approved scientific settings, scientific payload equivalence, protected roles, fold-local noninterference and historical accepted evidence. Require targeted regression and independent ENG software acceptance. I explicitly separate software implementation from physical deployment; institutional acceptability confirmation, operator and independent reviewer appointments, private host path approval and physical qualification authorization are deferred until before deployment. No host modifications, actual deployment, protected-data access, actual allocation, empirical activation, PREREG lock, merges or Phase 3B authorization.

The reviewed contract defines a trusted-operator S1 route with local hash-bound decisions, one-use host records and independent review. The previous signed route, its authorization semantics, approved settings and historical test evidence remain intact. Historical independent acceptance covered 175/175 tests at the earlier pin. That count remains historical. This revision receives new credit only for the execution below. [ENG contract](https://github.com/bershaa0/thesis-agentic-semcom/blob/482041d90626901b144511373e28f9c4d6dc068f/handoffs/ENG_S1_architecture_C_minimal_execution_contract.md) · [Control disposition](https://github.com/bershaa0/thesis-agentic-semcom/blob/482041d90626901b144511373e28f9c4d6dc068f/handoffs/ENG_S1_architecture_C_control_disposition.md) · [Historical ENG verification](https://github.com/bershaa0/thesis-agentic-semcom/blob/c41b766701730709a66625b5f71acc2e1443703e/handoffs/ENG_S1_correction_1_verification.md) · [Approved settings](https://github.com/bershaa0/thesis-agentic-semcom/blob/5c3c0111bc9f7f826cff660151eba4dcbbce5622/proposal/phase3a_S1_scientific_settings_proposal_v0.1.md) · [Normative v0.3.0](https://github.com/bershaa0/thesis-agentic-semcom/blob/09f81a6b2ad320ec99b3a8c07246a579554eb4c7/proposal/agent_decision_models_v0.3.0.md)

## Delivered controls and verification

| Group | Implementation | Generated verification |
|---|---|---|
| G1 | Both routes call the same scientific calculation after their separate authorization checks. Both use the complete report rebuild and safe numeric fitted-model evidence. | A complete passing generated pilot and a legitimate inconclusive case produced byte-identical canonical science under the signed and trusted wrappers. Fit, score, replay, branch, support, winner and complete report bytes were compared. |
| G2 | Exact versioned registry, approval, release, consume, local reserve and report schemas. Authorities resolve to exact local target, protocol, reviewer and researcher records. Strict mode and S1 reserve scope bind the request, payload, schedule, code and runtime. | Rejection of wrong identities, mode, evidence, payload and schema, original-registry or runtime substitutions, unsafe local members, forged envelopes and a self-consistent tampered scientific report. The shared protected-file/canonical-loader guard recorded zero attempts. |
| G3 | Durable host SQLite with exclusive admission and private local claims. One controller process owns the consumed capability. Its ordered phases build and seal the exact local ISO, burn launch before external invocation, verify actual device wiring while freshly paused, then start the guest. Shutdown precedes read-only harvest, report rebuild and a durable private seal. | Concurrent and duplicate consumption, launch and seal rejection, interruption after consume/launch/file output, stale SQLite copy rejection, before-read checks and generated mocked VM attach and harvest. The mock permits unrelated domains and rejects unexpected NIC, channel and filesystem devices. |
| G4 | Only the local release projection, consumed record, schedule and matching reserve are exposed to the guest. The batch gate can suppress continuation. Report review is embargoed procedurally until terminal closure. | Actual earlier generated sealed results differed in support, outcomes, counts and PASS status. Target fold 1 yielded byte-identical science. A STOP world denied target consumption and replacement. A sibling symlink could not expose a generated sentinel. |

A guarded supplementary comparison ran the signed route from the accepted **base commit** and the C route from this exact implementation. Both produced canonical scientific SHA-256 `9284d8a3ed85533e1234315f0eaf1c60a0e3c0f27f0809cca50802054b690170` on the same generated complete pilot. This comparison is separate from the pytest counts.

The controller keeps `consume attach launch harvest` in one process. It creates a new transient domain initially paused so effective wiring can be examined before starting any vCPU. The initial start has no saved-state restore path. The local claim marker can only stop a run. It cannot confer permission or replace the SQLite consume and does not provide whole-host rollback protection.

## Changed files and historical credit

| Scope | Exact paths |
|---|---|
| Narrow shared factoring | `src/thesis_lab/s1_scope.py`, `src/thesis_lab/s1_pilot.py` |
| C authority, ledger and result route | `src/thesis_lab/s1_trusted.py` |
| Fixed guest and controller | `tools/run_s1_trusted.py`, `tools/s1_trusted_controller.py` |
| Base and deployment | `operational/s1/architecture_c/README.md`, `operational/s1/architecture_c/build_guest_base.sh`, `operational/s1/architecture_c/domain.xml`, `operational/s1/architecture_c/s1-trusted.service` |
| Generated regressions and runner | `tests/test_s1_trusted.py`, `tests/test_s1_trusted_noninterference.py`, `tools/run_s1_trusted_checks.py` |
| Separate authorized documentation | `handoffs/CDX_S1_architecture_C_implementation_report.md` |

The signed `CertifiedReservePackage.open` calls the common exact scope comparison after its original signed receipt validation. Signed `run_pilot` and `validate_pilot_result` keep their authority and envelope, and reuse the extracted calculation and report-header check. This affects the legacy scope, pilot and noninterference modules, plus the O14/M02 generated sealed-study paths that call those wrappers. The O09 receipt tests check continued signed rejection. The acceptance logic in `s1_control.py`, normative settings and S0 code and tests were outside the code delta. S0 and the other unchanged host-ledger nodes keep historical credit at the accepted base. The four historical FD001-related deselections were outside these targeted batches.

## Exact execution and reproduction

| Batch | Collected | Passed | Failed | Deselected | Protected attempts | Exit |
|---|---:|---:|---:|---:|---:|---:|
| trusted | 33 | 33 | 0 | 0 | 0 | 0 |
| scope | 19 | 19 | 0 | 0 | 0 | 0 |
| pilot | 8 | 8 | 0 | 0 | 0 | 0 |
| noninterference | 22 | 22 | 0 | 0 | 0 | 0 |
| control | 17 | 17 | 0 | 0 | 0 | 0 |
| Total | 99 | 99 | 0 | 0 | 0 | 0 |

Generated breakdown G1 2 passed · G2 21 passed · G3 8 passed · G4 2 passed.

The run used CPython 3.13.5, Linux x86-64 glibc and the approved pinned CP313 wheel bundle with SHA-256 `8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105`. It created a fresh venv from the approved offline wheelhouse, used `PIP_NO_INDEX=1`, set `OMP_NUM_THREADS=1`, checked the exact source import, and ran `pip check` and the base script syntax check. The install used the unchanged constraints in `handoffs/CDX_phase_2_correction_constraints.txt`. The 57-file allowlisted execution export corresponded byte-for-byte to the implementation pin before and after the tests. The ZIP SHA-256 was `d859eef6039a9057cef126910d020ea5d51d3884d1bfbfda44b48e9b93ee3b11`.

Use the exact source pin and the approved wheels, then run each batch from an allowlisted export. Existing disposable signed-route fixture keys were reused for the affected historical tests and G1. Only fixture provisioning was overridden. The tests executed the original signed operations and their assertions. No keys were generated during this assignment or included in the export or GitHub publication.

```bash
export PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
python -m pip --no-cache-dir check
bash -n operational/s1/architecture_c/build_guest_base.sh
for group in trusted scope pilot noninterference control; do
  python -u tools/run_s1_trusted_checks.py --legacy-synthetic-keys "$EXISTING_GENERATED_FIXTURES" "$group"
done
```

[Guest and controller runbook](../operational/s1/architecture_c/README.md) · [Approved CP313 wheels](https://github.com/bershaa0/thesis-agentic-semcom/blob/dcd92d3ca98776ab3fbb503028c7f664f81c7133/handoffs/artifacts/S0_verification_5fbc74a_wheels_cp313_linux_x86_64.zip)

## Remaining prerequisites and limits

The next step is independent ENG software review of this exact revision. Before deployment, the researcher must confirm institutional acceptability, name the operator/custodian and independent reviewer, approve the private path and authorized code-only guest actions, and authorize generated T1–T3. The operator then needs the verified Ubuntu image and pinned guest CPython, a compatible private controller runtime and the existing confined virtualization/image tools. T1–T3 must verify the installed runtime, effective devices and mounts, one complete generated report, duplicate rejection and actual interruption handling. Separate lawful custody and exact batch release follow only after the actual qualification evidence is accepted.

The host and operator remain trusted. The design has no adversarial guarantee against privileged access, deliberate record fabrication, collusion, theft, prior public knowledge or consistent rollback of the complete host directory. The generated VM tests use simulated tool responses and cannot establish confinement on Ubuntu. No physical deployment, host package/system change, protected data or metadata access, allocation, empirical activation or PREREG lock occurred. D-013 stays dormant. No S2/S3 execution or Phase 3B authority is conveyed.

## Executed node inventory

### trusted

```text
tests/test_s1_trusted.py::test_G1_exact_scientific_payload_equivalence[False]
tests/test_s1_trusted.py::test_G1_exact_scientific_payload_equivalence[True]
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
tests/test_s1_trusted.py::test_G3_concurrent_consume_and_duplicate_attach_launch
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[consume]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[launch]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[after-result-files]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[restored-db]
tests/test_s1_trusted.py::test_G3_never_open_package_before_durable_consume
tests/test_s1_trusted.py::test_G3_validated_result_sealed_once_with_actual_private_files
tests/test_s1_trusted.py::test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files
tests/test_s1_trusted.py::test_G2_runtime_digest_and_precommit_records_are_rechecked
tests/test_s1_trusted_noninterference.py::test_G4_earlier_sealed_foreign_outcomes_do_not_change_target_science
tests/test_s1_trusted_noninterference.py::test_G4_sibling_sentinel_is_never_read_via_local_package
33 passed. Zero protected-access attempts. Exit 0.
Transcript SHA-256 81be07370d62f2d95c73c6dd43a4826c59ebca80635421ebb4434dd74b87eda2
```

### scope

```text
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad0]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad1]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad2]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[0.125]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[2/15]
tests/test_s1_scope.py::test_O07_nested_schedule_is_frozen_and_has_no_protected_keys
tests/test_s1_scope.py::test_O08_protected_keys_bind_exact_generated_subset_only
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[extra]
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[modified]
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[symlink]
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[unsigned]
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[wrong-role]
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[wrong-receipt]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[truncated]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[gap]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[duplicate]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[bad-schema]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[nonfinite]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[wrong-end]
19 passed. Zero protected-access attempts. Exit 0.
Transcript SHA-256 dd23eb1f46e525fbdace85f642ba1174b5e37d2f8dc66daece61d668b678e9f8
```

### pilot

```text
tests/test_s1_pilot.py::test_S1_coverage_distinct_engine_breadth_and_influence_are_exact
tests/test_s1_pilot.py::test_S1_reference_codec_fractional_debit_and_paid_free
tests/test_s1_pilot.py::test_S1_actual_fit_first_admissible_and_complete_reporting
tests/test_s1_pilot.py::test_S1_restricted_exhaustion_missing_training_class_is_inconclusive
tests/test_s1_pilot.py::test_S1_actual_nonnegative_direct_contrast_cannot_pass
tests/test_s1_pilot.py::test_C01_actual_refill_push_pull_and_cap[A]
tests/test_s1_pilot.py::test_C01_actual_refill_push_pull_and_cap[B]
tests/test_s1_pilot.py::test_M01_reject_self_consistent_outer_hash_with_fabricated_scientific_evidence
8 passed. Zero protected-access attempts. Exit 0.
Transcript SHA-256 5543ce6ce2efeb95b84d3950133ff302bb7e44791fe22cc223d0d8aca8c9f8cb
```

### noninterference

```text
tests/test_s1_noninterference.py::test_O12_paired_worlds_foreign_data_administrative_history_no_local_feedback
tests/test_s1_noninterference.py::test_O02_O03_O04_default_deny_domain_boundary
tests/test_s1_noninterference.py::test_O10_O15_attach_after_anchor_and_shutdown_before_readonly_harvest[False]
tests/test_s1_noninterference.py::test_O10_O15_attach_after_anchor_and_shutdown_before_readonly_harvest[True]
tests/test_s1_noninterference.py::test_O13_unit_forbids_restart_interactive_input_and_implicit_launch
tests/test_s1_noninterference.py::test_O06_O10_iso_package_and_seal_follow_consume
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[platform]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[descriptor]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[disk]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[hash]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[template]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[active]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[iso]
tests/test_s1_noninterference.py::test_C02_input_preparation_failure_is_terminal
tests/test_s1_noninterference.py::test_C02_created_but_unwitnessed_domain_can_be_cleaned_after_stop
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[result.json]
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[sealed.json]
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[sealed]
tests/test_s1_noninterference.py::test_M03_earlier_sealed_outcomes_only_affect_administrative_history
tests/test_s1_noninterference.py::test_C02_uncertain_anchor_stays_quarantined_after_checkpoint_returns
tests/test_s1_noninterference.py::test_M01_durable_pair_rejects_a_changed_result_or_manifest[result.json]
tests/test_s1_noninterference.py::test_M01_durable_pair_rejects_a_changed_result_or_manifest[sealed.json]
22 passed. Zero protected-access attempts. Exit 0.
Transcript SHA-256 30127122c2d94cb447f0b7127b9cb0c938cd0976c397c8a454a3302d768070e2
```

### control

```text
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[forged]
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[wrong-signer]
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[wrong-purpose]
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[foreign]
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[synthetic-to-real]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[manifest]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[fit]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[prereg]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[short]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[mean]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[coverage]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[report]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[b1]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[test-clearance]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[empirical]
tests/test_s1_control.py::test_O14_five_complete_generated_runs_permit_one_mock_test
tests/test_s1_control.py::test_M02_reject_substituted_original_plan_and_stale_fit
17 passed. Zero protected-access attempts. Exit 0.
Transcript SHA-256 f15345059f0444457b2e0093cab3d2bf29596f91bcd107a8442ff6e9f0523501
```


### Installed distributions

```text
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
setuptools==80.9.0
thesis-lab==0.1.0
threadpoolctl==3.8.0
tzdata==2026.6
wheel==0.45.1
```
