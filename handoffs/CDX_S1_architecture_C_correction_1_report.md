# CDX S1 Architecture C correction 1

**Date** 2026-12-04

**Branch** `cdx/s1-architecture-c-correction-1`

**Implementation** `f57b718c82ded201425c752e439401c53f60727e`, directly based on `aa0e4f5c2e456b96774f275a06366dfea3277427`.

**Disposition** ENG-C-A01 addressed and verified with generated fixtures. Independent ENG software acceptance and execution remain pending.

## Authorization

Verbatim researcher authorization

> I accept the ENG Architecture C verification report at 2fd4a0b9cdf8cdf5f8936d096c9ebf278a66ac48. I authorize one bounded CDX correction of ENG-C-A01 only, using the existing quarantine mechanism and a minimal terminal-abort procedure with targeted regression. I also authorize temporary disposable synthetic signing-key generation exclusively inside the isolated generated-fixture testing environment for completing the 46 outstanding independent regression tests and directly affected verification. No empirical keys, production signing infrastructure, host key generation, key publication or restoration of removed Architecture C controls. Preserve the 53 independently passed tests wherever unaffected, the historical accepted evidence, A1+B1 and scientific payload equivalence. No general investigation, scientific redesign, physical deployment, host modifications, protected-data access, actual allocation, empirical activation, PREREG lock, merges or Phase 3B authorization.

[ENG finding](https://github.com/bershaa0/thesis-agentic-semcom/blob/2fd4a0b9cdf8cdf5f8936d096c9ebf278a66ac48/handoffs/ENG_S1_architecture_C_independent_verification.md) · [Independent inventory](https://github.com/bershaa0/thesis-agentic-semcom/blob/2fd4a0b9cdf8cdf5f8936d096c9ebf278a66ac48/handoffs/artifacts/ENG_S1_architecture_C_independent_test_inventory.md) · [Governing contract](https://github.com/bershaa0/thesis-agentic-semcom/blob/482041d90626901b144511373e28f9c4d6dc068f/handoffs/ENG_S1_architecture_C_minimal_execution_contract.md)

## Correction and evidence

ENG reproduced a durable fold-1 authorization followed by process loss before consume. Retrying authorization or consume failed correctly. With fold 0 sealed and no quarantine record, the original CLI could not reach terminal closure. A missing platform tool could also stop the loop before quarantine.

The explicit `abort FOLD --registry-sha256 … --scope-sha256 …` command checks the original committed approvals, registry and exact ordered next scope under the existing host lock. It allows only absent or exact authorization-only local history, without a consume claim or live capability. The command records STOP through `TrustedLedger.quarantine` and revokes any in-process authorization for that scope. `close` can use the journal-only path after this explicit abort when every recorded consume and launch already has a seal. Post-consume recovery still follows the prior quarantine and cleanup path.

The targeted CLI regression seals a complete generated fold-0 report, then checks two fold-1 failure modes. In the first, the host lock is lost after durable authorization. In the second, a platform tool fails before any authorization. Both initially lack a terminal disposition. The exact abort enables closure with fold 0 SEALED, fold 1 STOP and folds 2–4 NOT_ATTEMPTED. Earlier result and manifest bytes match exactly before and after the abort. The tests reject wrong registry/scope hashes, substituted approvals, sealed and out-of-order scopes, repeated abort, consumed-state abort, reauthorization, replacement run IDs and further consumption. Instrumentation fails the test if abort or its close path touches the worker, reserve or platform.

| Path | Change |
|---|---|
| `src/thesis_lab/s1_trusted.py` | Locked pre-consume state checks and reuse of quarantine. Positive proof for journal-only close. |
| `tools/s1_trusted_controller.py` | Exact-scope `abort` command and journal-only close after the verified pre-consume abort. |
| `tests/test_s1_trusted.py` | Three targeted cases for interrupted authorization, failed preflight and consumed-state denial. |
| `operational/s1/architecture_c/README.md` | Fixed operator stop sequence and exact abort and close commands. |
| `handoffs/CDX_S1_architecture_C_correction_1_report.md` | This separately published handoff. |

The signed route, A1+B1 scientific calculation and output envelopes remain unchanged. The two outstanding G1 cases were also executed by CDX on this pin and compared full canonical scientific payloads.

## Exact-pin test results

| CDX batch | Collected | Passed | Failed | Deselected | Protected attempts | Exit |
|---|---:|---:|---:|---:|---:|---:|
| targeted | 3 | 3 | 0 | 0 | 0 | 0 |
| affected | 6 | 6 | 0 | 0 | 0 | 0 |
| outstanding | 46 | 46 | 0 | 0 | 0 | 0 |
| Total | 55 | 55 | 0 | 0 | 0 | 0 |

- `targeted` transcript SHA-256 `13c91932f753ecfa40f56f9ff3fb76f7a20b0a9ab8f092a9cf5550b7f5108b63`.
- `affected` transcript SHA-256 `e8afc47d9a913e3235a0ed743e5bf9dac099661b297b33fc6ddb68e574ba767a`.
- `outstanding` transcript SHA-256 `3f5c4843e314d743120c99f5e96fcdf26a8777e4ebc982795d96875e59c1f82d`.

The allowlisted 57-file ZIP was checked against the exact Git blobs before and after running. SHA-256 `3e1d2744d3eaf9aaa198e95a7ead2c9bfa0ddc67383bcb800dc30b32f60c8982`. CPython 3.13.5 used the approved CP313 wheel bundle with SHA-256 `8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105` in a fresh offline venv. The environment used the original pinned constraints, and `pip check` passed. The original source-access guard ran in each batch. Four disposable synthetic Ed25519 pairs were generated inside the isolated test environment, used only for the existing signed fixtures, and removed after execution. Keys were excluded from the source export and publication.

The 46-node batch is CDX evidence only. It is the exact prior CDX inventory minus ENG's 53 independent passes. ENG must still complete those 46 independently. The following six previously passed nodes exercise the adjacent terminal lifecycle and should also be independently rerun on this pin, alongside the three new tests. The other 47 independent passes are unaffected and were left out of the CDX rerun.

```text
tests/test_s1_trusted.py::test_G3_concurrent_consume_and_duplicate_attach_launch
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[after-result-files]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[consume]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[launch]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[restored-db]
tests/test_s1_trusted_noninterference.py::test_G4_earlier_sealed_foreign_outcomes_do_not_change_target_science
```

All actual deployment and T1–T3 remain pending separate authority. Historical O01–O16 remain NOT_RUN, operational B2 remains UNVERIFIED, and the trusted-operator limitation remains in force. No protected inputs, host deployment, empirical release or later research stage was exercised.

Publication SHA is the GitHub commit carrying this report. [Updated operator instructions](../operational/s1/architecture_c/README.md#terminal-abort-before-consumption)
