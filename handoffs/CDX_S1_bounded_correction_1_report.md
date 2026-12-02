# CDX S1 bounded correction round 1

**Date** 2026-12-02

**Branch** `cdx/s1-bounded-correction-1`

**Exact implementation pin** `f7ead82ebe254944482f88f7ef5fd88d1eba0e51`

**Exact implementation base** `9bcb6255f9f4bd579c8f5cd69230a3f54dd15b01`

**Disposition** CDX corrected the five findings and verified the generated software package. Independent ENG software acceptance and execution remain mandatory. Physical O01–O16 are all NOT_RUN and operational B2 remains UNVERIFIED.

## Authority

Verbatim researcher authorization

> I accept the ENG S1 independent software verification FAIL at c7c8f22689c6669c1ef0b2d8a20493cde6cba2c2. I authorize one bounded CDX correction of ENG-S1-C01, C02, M01, M02 and M03 only, based on implementation 9bcb6255f9f4bd579c8f5cd69230a3f54dd15b01. Preserve accepted S0, normative v0.3.0, all approved scientific settings, adaptations A–E and O01–O16. Require targeted regression tests, the complete authorized synthetic suite, a new exact implementation pin and verified portable source archive. Independent ENG verification and execution remain mandatory. No scientific redesign, physical deployment, real-data access, actual allocation, empirical activation, PREREG lock, merges or Phase 3B authorization.

The original CDX artifacts remain at `31d930db32ae6e69a0d0e58d43a25f3cae53ed6c`. Accepted S0 remains `5fbc74a26fa0115cf00ff5a4d39a5453f460fc5f`. The settings file and original S0 source, tests and runner are byte-identical. [ENG verification](https://github.com/bershaa0/thesis-agentic-semcom/blob/c7c8f22689c6669c1ef0b2d8a20493cde6cba2c2/handoffs/ENG_S1_independent_implementation_verification.md) · [ENG contract](https://github.com/bershaa0/thesis-agentic-semcom/blob/a2ae4bfe779318035faed7ec7b5be7a9956f9aef/handoffs/ENG_S1_operational_implementation_contract_v0.2.md) · [RES settings](https://github.com/bershaa0/thesis-agentic-semcom/blob/5c3c0111bc9f7f826cff660151eba4dcbbce5622/proposal/phase3a_S1_scientific_settings_proposal_v0.1.md) · [Normative v0.3.0](https://github.com/bershaa0/thesis-agentic-semcom/blob/09f81a6b2ad320ec99b3a8c07246a579554eb4c7/proposal/agent_decision_models_v0.3.0.md)

## Correction matrix

| Finding | Defect at original pin | Correction | Generated regression evidence |
|---|---|---|---|
| ENG-S1-C01 | Both profiles supplied 8/5 to an interface expecting bytes per 100 cycles. The original probe measured 2/125 bytes per cycle. | `s1_pilot.reference_configuration` supplies G=160. S0 budget code, 48-byte initial balance and cap, approved packet layout and both urgency profiles are unchanged. | `test_C01_actual_refill_push_pull_and_cap[A/B]` drains an actual manager, observes each exact credit and cap, checks first push affordability at ten cycles, and executes the first affordable atomic pull at fifteen cycles. The original rate assertion now checks the interface units. |
| ENG-S1-C02 | Original probes relaunched the same consumed receipt after repairing preflight and consumed interrupted authorization from a fresh controller. An active guest left by a failed witness could not be cleaned after STOP. | `Ledger.consumed_stage` guards ISO staging, launch and harvest from the first authenticated check. Pre-consume authorization is live only in its original process, alongside its anchored commitment. A failed stage revokes capabilities and commits STOP or persists quarantine when the ledger cannot be reconciled. `shutdown_stopped_run` checks the original anchored launch and exact live UUID, with STOP committed before cleanup. | `test_C02_preflight_failure_burns_consumed_receipt` exercises platform/network, descriptor, permissions, disk hash, template, active VM and ISO hash failures and tries each repaired path. Related C02 tests cover failed ISO preparation, missing checkpoint followed by restoration, and create/witness failure followed by exact cleanup. `test_O11_restart_irreversible_stop_no_replacement_or_foreign_feedback` includes the previously missing interrupted pre-consume test. |
| ENG-S1-M01 | An arbitrary placeholder science dictionary passed harvest after its outer digest was recomputed. The ledger accepted a bare result hash and anchored SEALED without file and directory synchronization. | `s1_pilot.validate_pilot_result` verifies the versioned complete report against the exact release, canonical schedule, and certified reserve. It verifies all attempts and fit lineage, derives labels and comparator from certified trajectories, safely evaluates numeric fitted trees, then rebuilds paired scores, branches, support, diagnostics and the fixed deferred registry. `Ledger.record_terminal` verifies the detached manifest against the validated result and harvest receipt. It synchronizes the exact immutable result, manifest and containing directory before anchoring SEALED. | `test_M01_reject_self_consistent_outer_hash_with_fabricated_scientific_evidence` changes the placeholder, scope, attempt inventory, comparator, risk, support, applicability and receipt with refreshed outer hashes. `test_O10_O15_attach_after_anchor_and_shutdown_before_readonly_harvest` now seals actual generated pilot evidence. M01 durability tests inject separate result, manifest and directory failures and reject changed file/manifest bytes. M03 also seals valid INCONCLUSIVE evidence. |
| ENG-S1-M02 | The original generated gate accepted five envelopes without independent PREREG or ENG final clearance, and lacked one-use shift transitions and immutable original-plan binding. | `MockLaterStages` binds to the original schedule and selected SEALED S1 candidate. The original-plan binder checks exact identity. Separate signed transitions freeze manifest, fit, artifact, ENG validation, researcher PREREG and shift release. Bound signed shift results follow one-use consumption. Only the exact immutable seal of five passing results permits separate ENG and researcher final signatures and one-use test consumption. | `test_O14_mock_later_gate_has_no_empirical_route`, `test_O14_five_complete_generated_runs_permit_one_mock_test` and `test_M02_reject_substituted_original_plan_and_stale_fit` exercise missing, stale, foreign and duplicate approvals, nonpassing evidence, incomplete seal and the full positive sequence. |
| ENG-S1-M03 | Original paired worlds targeted fold 0 and could only vary later-fold data and global precommit history. | The original test is preserved. The new comparison runs target fold 1 after two actual, different earlier sealed fold-0 pilot results. Target inputs remain fixed. A third world commits an aggregate STOP. | `test_M03_earlier_sealed_outcomes_only_affect_administrative_history` checks that earlier outcome counts, support, evaluation rows and PASS status differ. Target science bytes and hashes match despite different administrative chains. In the STOP world, target consumption and replacement are denied. |

| Finding | Source at the exact implementation pin | Targeted tests at that pin |
|---|---|---|
| C01 | `src/thesis_lab/s1_pilot.py:88` | `tests/test_s1_pilot.py:102` |
| C02 | `src/thesis_lab/s1_control.py:435`, `tools/s1_controller.py:171`, `tools/s1_controller.py:204` | `tests/test_s1_control.py:77`, `tests/test_s1_noninterference.py:216`, `tests/test_s1_noninterference.py:254`, `tests/test_s1_noninterference.py:267`, `tests/test_s1_noninterference.py:375` |
| M01 | `src/thesis_lab/s1_pilot.py:347`, `src/thesis_lab/s1_control.py:510`, `tools/s1_controller.py:257` | `tests/test_s1_pilot.py:139`, `tests/test_s1_noninterference.py:284`, `tests/test_s1_noninterference.py:391` |
| M02 | `src/thesis_lab/s1_scope.py:280`, `src/thesis_lab/s1_control.py:562` | `tests/test_s1_control.py:258` and the O14 tests in the same file |
| M03 | `src/thesis_lab/s1_control.py:510`, `src/thesis_lab/s1_pilot.py:314` | `tests/test_s1_noninterference.py:326` |

Before-pin probe output and final test names are in the [execution transcript](artifacts/S1_execution.txt).

The v2 result uses numeric fitted trees for independently checking predictions at harvest. The guest verifies exact equality against the pinned sklearn predictor. Harvest uses those trees and certified inputs to recompute the report, without retraining or loading guest pickle data. This verifies consistency and scope under the trusted measured worker model. Physical verification that the authorized immutable guest emitted the local result remains part of the independent host audit.

## Exact synthetic execution

| Suite | Collected | Selected | Passed | Failed | Deselected | Protected attempts |
|---|---:|---:|---:|---:|---:|---:|
| Original authorized S0 | 106 | 102 | 102 | 0 | 4 | 0 |
| S1 generated | 73 | 73 | 73 | 0 | 0 | 0 |

The exact source ZIP was extracted into a data-free workspace. The runner command was `python -u tools/run_s1_operational_checks.py --audit-manifest ../S1_operational_audit_manifest.json`. Both suites used the original protected-source guard. The four historic tests deselected by the unchanged S0 runner cover two canonical-loader variants, the canonical reader, and real training-file identity. CPython 3.13.5, all approved distributions and a fresh offline venv were verified with `PIP_NO_INDEX=1`. Shell syntax, `pip check` and the combined runner exited zero. [Execution transcript](artifacts/S1_execution.txt) · [Environment transcript](artifacts/S1_environment.txt) · [Runtime manifest](artifacts/S1_runtime_manifest.json)

## Changed-file inventory

| Purpose | Exact changes |
|---|---|
| Implementation | `src/thesis_lab/s1_control.py`, `src/thesis_lab/s1_pilot.py`, `src/thesis_lab/s1_scope.py`, `tools/s1_controller.py` |
| Tests | `tests/test_s1_control.py`, `tests/test_s1_noninterference.py`, `tests/test_s1_pilot.py`, `tests/test_s1_scope.py` |
| Runbook | `operational/s1/README.md` |
| Publication | `handoffs/CDX_S1_bounded_correction_1_report.md`, `context/01_STATE.md` |
| Evidence | `handoffs/artifacts/S1_source.zip`, `handoffs/artifacts/S1_source.zip.sha256`, `handoffs/artifacts/S1_runtime_manifest.json`, `handoffs/artifacts/S1_execution.txt`, `handoffs/artifacts/S1_environment.txt`, `handoffs/artifacts/S1_operational_audit_manifest.json` |

The GitHub publication receipt supplies the exact final documentation HEAD containing this report and the replacement artifacts.

## Portable evidence and handoff

The actual ZIP contains 47 allowed regular files. Its SHA-256 is `72a2decf0f1592994e793770d2a3752d5cea5b526a24e06664f8ef1ff92fd537`. The runtime manifest records every file's path, Git blob identity, mode and SHA-256. All extracted bytes and Git blob identities match the exact implementation pin. The approved CP313 wheel bundle was reused unchanged at SHA-256 `8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105`. Follow the [offline runbook](../operational/s1/README.md#reproduce-the-portable-suite).

Download the [source ZIP](artifacts/S1_source.zip) and its checksum as binary artifacts and transfer them to ENG using an approved attachment channel if that environment cannot resolve GitHub. From an environment with authenticated GitHub CLI access, this command retrieves the actual ZIP bytes from the publication commit. Replace `PUBLISHED_HEAD` with the exact final documentation SHA in the publication receipt.

```bash
gh api 'repos/bershaa0/thesis-agentic-semcom/contents/handoffs/artifacts/S1_source.zip?ref=PUBLISHED_HEAD' \
  --jq .content | base64 -d > S1_source.zip
sha256sum S1_source.zip
```

All actual O01–O16 entries remain NOT_RUN in the [audit index](artifacts/S1_operational_audit_manifest.json). The generated tests used fixture keys and mock platform events. Actual host setup, hypervisor enforcement, physical power-loss behavior and the independent execution and data release remain subject to separate authority. No FD001 data or protected metadata was accessed. Empirical settings remain inactive, PREREG stays unlocked and D-013 stays dormant.
