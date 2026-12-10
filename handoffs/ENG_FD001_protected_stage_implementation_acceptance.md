# ENG — Independent R3 FD001 protected-stage implementation acceptance

**2026-12-10 | Overall: HOLD.** Source-level generated-only implementation accepted; generated verification evidence and physical qualification remain open. Documentary/read-only review: no tests rerun, host access, physical guest launch, or protected/empirical payload access.

## Verdicts

| Dimension | Verdict |
|---|---|
| Software implementation | **PASS — generated-only scope** |
| Generated-only verification | **HOLD — run evidence not authenticated; full-size TEST coverage incomplete** |
| Physical qualification readiness | **HOLD — proposal exists; no physical evidence or measurements** |
| Empirical SHIFT/TEST readiness | **NOT AUTHORIZED — empirical protected mode rejected** |
| Official project | **UNCHANGED — HOLD; PREREG unlocked** |

Software PASS is limited to the generated-only R3 package.

## Identities and ancestry

- Accepted base: b91283177a188a1e12e5006ca2a3eab635f8695b
- PLNR package: bb1c979ee8456fd6dfa3966e26363f9e65b0ebf9
- RES contract: 5171cf8ae47cfc00059dd7490015f92c415fb2ea
- ENG contract: c158dcc81aed528077fcce2dac5bec000a8c2742
- CDX implementation: 8dea817c7ee3da22f5388b23f82902f8e00490bc
- CDX publication: 8ed2b65cb3653ecb2af891bb25be8a6cb280a6e5
- CDX report: handoffs/CDX_FD001_protected_stage_preparation.md

GitHub confirms the implementation's sole parent is the exact accepted production base. The publication's sole parent is the implementation and it adds only the CDX report.

The exact 14-path allowlist is satisfied: the implementation commit changes 13 paths, and the publication adds the fourteenth. Existing paths: src/thesis_lab/s2_scope.py, src/thesis_lab/s2_trusted.py, tools/run_s2_trusted.py, tools/s2_trusted_controller.py, tools/run_s2_trusted_checks.py, operational/s2/architecture_c/README.md, operational/s2/architecture_c/build_guest_base.sh. New paths: src/thesis_lab/s2_protected.py, src/thesis_lab/s2_protected_workflow.py, tools/prepare_s2_protected.py, tests/test_s2_protected_scope.py, tests/test_s2_protected_workflow.py, tests/test_s2_protected_controller.py. Publication-only path: handoffs/CDX_FD001_protected_stage_preparation.md. No out-of-allowlist change found. The build script updates the guest manifest inventory to 45 members; the fixture preparer remains controller-side.

## Frozen evidence and role admission

The five tuples in src/thesis_lab/s2_protected.py were compared against the exact RES five-fold table. All five manifest, TUNE seal, frozen-fold, reporting-registry and protected-plan bindings match. A1b confirmation: 35c9a2f133739c85b871b09e0da6e7b40f2d51e62ab28ebe8d4f0af182676159; historical source: fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30; runtime: 93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289; freeze: bf3ca9a55976358930c0248ad749199dcf6bda0d7179f004cc61a17591ec4d72.

All 15 retained full/inner model size/SHA entries match accepted ENG PRED report 7f97b730ba16e452e554c1f0c0f2602aa1eac465; no model was downloaded or rehashed. Source review confirms same-fold PRED/TUNE request and seal bindings, model verifier use, selected-threshold/policy/reference/family validation, canonical reporting registry reconstruction, duplicate/foreign key rejection and frozen-family deserialization without rebuilding. Registry partition is 3,318 SHIFT, 660 TEST and 6 PRED keys/fold, 16 compound schemas and 12 threshold bindings.

This is static binding verification against accepted documentary identities. No positive empirical admission was attempted and no protected payload was opened.

## Role separation, authority, no-retry and sealing

Separate S2-SHIFT and S2-TEST identities, roots, ledgers, claims and output namespaces are implemented; original PRED/TUNE request schema and dispatch are preserved.

ProtectedRequest rejects EMPIRICAL_PROTECTED; the fixture preparer only creates generated packages; generated namespace checks reject overlap with reserved empirical roots; protected controller execution against the historical empirical control root is denied. This is intentional R3 fail-closed behavior, not an empirical release mechanism. Generated approvals bind target, protocol, registry, named reviewer/researcher projections, generated lock and freeze. They are synthetic records, not proof of real human authority.

The ledger requires five ordered scopes, durable consume-before-attachment, no reuse/retry, quarantine after uncertain/failed consumption, and TEST denial until closed all-five generated SHIFT evidence plus distinct ENG/RES PASS records. Six exact worker files are required; the result binds the other five by hash/size, requires structural PASS, reporting COMPLETE and fit_count=0. Physical harvest rejects unsafe/missing/extra output and reconstructs from bound inputs before sealing.

## No-fit and integrity

The protected worker calls protected_outputs and portable prediction/replay; it does not call PRED fitting, TUNE building, threshold selection or family construction. The result declares fit_count=0, enforced by the host sealer. The generated test runner patches known predictor fit/OOF, model-fit, family-builder and threshold-selection entrypoints to deny/count attempts.

Source review confirms exact package/upstream inventory and hashes, post-run input revalidation, 64 SHIFT replays/engine and 32 TEST replays/engine, serialized byte/refill/balance/feasibility checks, exact reporting-key set, six-file output inventory and hash binding. Controller enforces output capacity and 1,800-second protected scope ceiling.

## Generated verification — HOLD

CDX reports 18 passed, 0 failed, 0 skipped in 184.43 seconds (16 protected tests plus two PRED/TUNE v1 compatibility tests); 6,400 SHIFT traces; 16,590 SHIFT report records; 160 TEST traces; 3,300 TEST report records; 60 sealed worker files; zero prohibited access/fit/family/reselection attempts. Test source corroborates 16 protected cases after parameter expansion and covers schema/version, substitution, lineage, A1c sign/no-pooling, replay/reporting, request diagnostics, lock/approval, consume/quarantine, sequencing and noninterference.

Gaps:
1. No raw pytest transcript, machine-readable summary or output manifest is committed. GitHub commit status/check-runs and push workflow-run queries returned no records. Thus 18/18 is CDX-reported, not ENG-authenticated; tests were not rerun.
2. All-five logical TEST uses one engine/fold: 5 × 1 × 32 = 160 traces. Declared full TEST inventory is 5 × 20 × 32 = 3,200 traces. A separate two-engine workflow test covers 64 TEST traces, not full all-five TEST. SHIFT uses 20 engines/fold and 6,400 traces.
3. Six files/scope × ten scopes is consistent with 60, and sealer hashes them, but no detached 60-file SHA256/size readback manifest is published.
4. Generated freeze fixtures do not positively authenticate the historical freeze; empirical admission was not tested and remains prohibited.

**Verdict: HOLD.** Required closure: original commit-bound test transcript, detached 60-file readback manifest, and full-size 20-engine/fold generated TEST logical inventory (or prospectively accepted equivalent coverage argument). No historical rerun or empirical access.

## Physical qualification — HOLD

Architecture C runbook proposes control root /home/iot/fd001-r3-generated-qualification, separate SHIFT/TEST roots and media siblings, fold 0 physical per role, folds 1–4 generated-logical. TEST preparation follows generated SHIFT terminal closure and ENG/RES acceptance. Commands are specified: prepare SHIFT, named approvals, run SHIFT (physical execute 0 plus logical folds); then prepare TEST, distinct approvals and run TEST.

Proposed envelope: 4 vCPU, 8,192 MiB RAM, 4 GiB output, 1,800 seconds/scope, one guest at a time. Controller checks descriptor ceilings, elapsed time and output capacity. Runbook additionally requires effective domain XML, ACL restoration, emulator identity, journal, worker cgroup CPU/time/RSS, QEMU peak, detached output allocation/free space and exact artifact bytes. Five 4-GiB output reservations plus retained evidence need capacity planning. These are proposed, not measured/approved ceilings. No physical command, guest, media or host access occurred.

**Verdict: HOLD** pending separate operational authorization and actual measurements.

## Remaining blockers and access statement

1. Retain the original focused-test transcript bound to 8dea817c7ee3da22f5388b23f82902f8e00490bc, including command, interpreter/dependency identity, counts and guard counters.
2. Supply detached six-file-per-scope SHA256/size readback manifest and five-fold terminal summaries for the 60 files.
3. Complete full-size generated TEST logical coverage (20 engines/fold, 3,200 traces) or approve an equivalent coverage argument.
4. Obtain separate operational authorization before physical generated qualification; retain and independently review process, cgroup, QEMU, media, ACL, journal, storage and output evidence.
5. Keep empirical protected execution disabled until lawful custody/exposure exists for mixed train_FD001, same-fold role-only packages and TEST isolation. Development extraction authority does not transfer.
6. Preserve separate RES scientific review, PREREG completion/researcher lock, one-time SHIFT release, all-five SHIFT review and distinct ENG/researcher TEST clearance.

Targeted GitHub retrieval only: implementation/publication, PLNR/RES/ENG contracts, accepted PRED inventory and affected code/tests/runbook; ancestry, changed paths, status and workflow endpoints checked. No SentinelX, host, tests, empirical data, fitting, implementation change, main merge, PREREG lock, SHIFT/TEST release or official status modification.

## Final ENG disposition

- **SOFTWARE IMPLEMENTATION: PASS** — exact 14-path boundary, direct accepted ancestry, generated-only fail-closed package.
- **GENERATED-ONLY VERIFICATION: HOLD** — 18/18 and 60-file readback are reported, not authenticated; full-size TEST coverage incomplete.
- **PHYSICAL QUALIFICATION: HOLD** — proposal only; no physical run/measurements.
- **EMPIRICAL SHIFT/TEST: NOT AUTHORIZED** — empirical protected custody unavailable.

**OVERALL: HOLD.** No empirical execution, PREREG lock, physical qualification or Phase 3B on this review alone.

ENG STOP.
