# ENG — R3 final targeted technical acceptance

Date: 2026-12-11. Documentary generated-only review. Overall HOLD pending explicit correction-scope ratification and separate physical qualification. No empirical authority.

## Verdicts
| Dimension | Verdict |
|---|---|
| Correction scope | CONDITIONAL — researcher ratification of s2_trusted.py required |
| F-01 | PASS — generated-only implementation and future membership verifier |
| Generated evidence | PASS — documentary authentication, not physical qualification |
| Historical evidence | PASS — recovered transcript and detached bindings, with provenance limitation |
| Final software | Technical PASS; formal acceptance conditional on scope ratification |
| Physical qualification readiness | Plan ready for separate authorization; physical acceptance HOLD |

## Baseline and exact delta
Reuse unaffected findings from ENG 3d3cfa92a71da545421f909c1b090329caa710d0 and RES 3c1b0e47071a865e4101d83b1b2e1c9660747299. GitHub commit metadata establishes direct sole-parent ancestry: original publication 8ed2b65cb3653ecb2af891bb25be8a6cb280a6e5 -> corrected implementation d5fe23714981a1d3f57bc926b2ab6eacc67a1675 -> publication 03857d096bfbf9e5018a0010247968072753fe37. Eight modified implementation paths: src/thesis_lab/s2_protected.py, src/thesis_lab/s2_protected_workflow.py, src/thesis_lab/s2_scope.py, src/thesis_lab/s2_trusted.py, tests/test_s2_protected_controller.py, tests/test_s2_protected_scope.py, tests/test_s2_protected_workflow.py, tools/prepare_s2_protected.py. Publication modifies only handoffs/CDX_FD001_protected_stage_preparation.md. No added paths. Original 10,059-character handoff is an exact unchanged prefix of corrected handoff.

All nine paths are within original 14-path boundary. Narrower correction scope is not silently waived. s2_protected_workflow.py has a concrete defect warranting conditional permission: unconditional PASS/COMPLETE previously misclassified reduced cohorts. Delta adds cohort to plan, reporting and result and derives completion labels; no replay/scoring algorithm change. s2_trusted.py is outside narrower proposed scope. Its change is technically necessary: old sealer required unconditional PASS/COMPLETE and would reject correctly labelled smoke or accept promoted smoke. New sealer reconstructs cohort from bound local plan, checks role/fold/manifest, all three cohort records, derived labels, exact artifact index and plan identity. This is a bounded strengthening, not a change to ledger consumption, quarantine, isolation or retry mechanisms. Explicit researcher ratification of this path remains required.

## F-01
protected_cohort requires integer unique canonical sorted IDs, registry size 20, valid fold and role. Commitment is identity of domain tag s2-c-protected-ordered-roster-v1, fold, role, confirmed manifest, protected plan and ordered IDs. Future empirical helper requires all 20 and independently supplied matching digest; helper is not custody authorization. ProtectedRequest empirical denial is unchanged. Generated full and smoke are distinguished, including both denominators; smoke yields SMOKE-PASS/SMOKE-COMPLETE. Request plan identity binds local roster; existing registry and named authorization bind request. Sealer checks plan/result/report agreement and rejects promoted smoke. No empirical completeness claim or real roster exposure. Focused tests cover omission, substitution, reordering, duplication, wrong fold/role/manifest/plan/registry size, absent commitment, empirical request denial and smoke promotion. No changes to consume/no-retry or controller isolation paths. F-01 PASS within generated-only scope.

F-02 adds generated REQUEST witness fixtures and test-only partial support/missing lookup injections, not production replay algorithm changes. Actual request/reply, 24-byte debit, signed OC=-1, NV=IB-OC, fallback and unresolved instrumentation are exercised by the focused test. Scientific interpretation remains RES responsibility.

## Evidence authentication
Read exact published handoff at 03857d096bfbf9e5018a0010247968072753fe37. Independently recomputed SHA256 of all five embedded blocks including trailing LF; all match:
- historical transcript dcc7362aedfb7f9c245ef97d1e9301ed2bf7227d63776fada5281b83ecccbb47
- focused transcript c1658c63820fe6a0f99c4729bca157aa93a2f75b3fedebcd31313c221377d7c8
- full TEST transcript 2df216dbff61110bdc3f4fac329860e8d5ae383e491b6cbf20bbaf552ef28bfa
- full TEST manifest 6bc0d18cc97d120a1818a02e4a5985ff788f2818ce899d5dd0890aaba0f8169f
- original manifest 656a9a322f18dbcadd134625d2c8bba3686e5d9e222b8113cc7c842ede5f4475

Independently recomputed canonical embedded seal SHA256 for all 15 scopes: 15/15 match; five new seals each 1030 bytes. All 90 worker hash/positive size bindings present, six per scope; terminal manifest identities match seal hashes and all terminal statuses SEALED. Fold ordering 0–4 in each inventory. This authenticates published documentary records, not independent raw worker-file or SQLite readback: those bytes are not published and CDX retained-file verification is trusted operator evidence. No historical reconstruction or rerun requested.

## Full generated TEST
Five full generated folds, each 20 engines, 32 policy groups, 640 traces, 660 reports, 4,552,880 worker bytes. Independently summed 30 bindings to 22,764,400 bytes and 3,200 traces. All five generated-full and registry complete. 3,300 reports. 27-event terminal ledger, SHA ca8cd1740d1fc2fe95bcdaea1933900f270d6b602c83077a7c8ff976b0716089; chain 1c45c5ddb18a25cd163c9f08e03a13503349cb50792fc268a22a846245ba0382. Chain is recorded, not reconstructed from raw ledger. Five seal identities:
- bc4c40f361c61b15fa2136edf483305a3ed7864902bf290fd4f1d2cd8603af83
- 0c6485164aac3dc07394b2321c500021378abee0b4b3a236e6557c9135444cd8
- 1c136edbfdd36182f0cd791472745daaff05dce3e05cce2efdf6972e0c6bdfb5
- 0a0254ecd5d82410c75f447597e308a07700c259c775e105b6b63d50dc8ecc4f
- a900f131770e5c3ea9adcc22d3b18c47360e5f9c48d234e4c46edf49c421acc2

Manifest command: /workspace/scratch/r3-test-venv/bin/python -B tools/run_s2_trusted_checks.py tests/test_s2_protected_controller.py::test_full_generated_test_qualification --basetemp=/workspace/scratch/r3-corrections-evidence/full-work. Python 3.13.5, pytest 9.2.0, numpy 2.5.5, scikit-learn 1.9.1. Exit 0. Wall 61.866647010 s; user 59.193739 plus system 2.323697 = 61.517436 CPU s; peak RSS 430856 KiB. Transcript 1 passed in 57.14 s; focused 4 passed in 32.00 s. Both guards zero. These are local logical subprocess measurements, not guest/cgroup/QEMU qualification; partial concurrent execution is disclosed by CDX. Full TEST test verifies retained SHIFT ledger and chain, copies prior results/seals with hash checks, invokes prerequisite, then runs only TEST. Descriptor and active-guest checks are mocked in logical test. No physical claims.

## Historical closure
Original 18-case transcript lists all 18 PASS including two v1 cases, 184.43 s and both zero guard counters. Recovered from tool session 68072, transcribed by CDX; original standalone stdout unavailable. Hash verifies published transcription, not original session independently. Original fixture mock code/runtime markers are not actual source/runtime attestations. Historical source binding rests on publication and CDX prior command record. Accept as sufficient documentary evidence in combination with retained-file readback manifest, not CI or independent raw execution attestation. No rerun merely for provenance.
Original SHIFT: 30 worker bindings, 117,717,570 bytes, 6,400 traces, 20 engines/fold. Original TEST: 30 bindings, 2,341,855 bytes, 160 traces, one engine/fold, historical smoke only. Both 27-event terminal summaries. New TEST prerequisite matches original manifest, SHIFT ledger 92e05e3899bd015b5f28cff35e17702fe3df2586aecda87f3268d0e5a2000744 and chain 4e1b1425c1933aa40c45b2e88341dc4766c05502f3ee87aabbfbd408247b9ea4. Source test and manifest support reuse, not SHIFT rerun. Historical evidence findings closed at documentary level; no raw artifact or original stdout access.

## Physical readiness
Existing unchanged operational/s2/architecture_c/README.md plan is sufficient; no ceiling reduction justified by logical measurements. Separate authorization required. Fresh corrected 45-entry code-only guest source/runtime identity, private generated roots /home/iot/fd001-r3-generated-qualification and -shift/-test plus -media siblings; one guest at a time, 4 vCPU, 8192 MiB RAM, 4 GiB output, 1800 s per physical scope. Account for five private output reservations per role and retained evidence. Use exact runbook builder and qualified interpreter /home/iot/thesis-s1-c/runtime/controller-venv/bin/python. Commands below are proposed only, using runbook functions unchanged:
```bash
prepare_role S2-SHIFT shift
# exact named generated approvals before execution
run_approved_role S2-SHIFT
# after terminal SHIFT and distinct ENG/RES acceptance
prepare_role S2-TEST test
# distinct named TEST approvals
run_approved_role S2-TEST
```
Each prepare_role runs fixture --phase plans, controller prepare for folds 0–4, fixture --phase packages then --phase registry. Each run_approved_role runs controller precommit, execute 0, execute-generated-logical 1–4, close. Exact definitions and environment in unchanged runbook. Do not substitute historical logical SHIFT for new physical qualification prerequisite. Expected six worker files per scope: protected-plan.json, probability-streams.json, replay-evidence.json, diagnostic-evidence.json, reporting-results.json, protected-result.json; plus descriptor, consume claim, resource record and seal. Full generated SHIFT 1280 traces/fold and 3318 reports; TEST 640 traces/fold and 660 reports. Require exact cohort/plan/registry bindings, zero fitting, terminal closure, byte-exact reconstruction, no retries, effective XML, emulator identity, journal, ACL/media restoration, worker cgroup CPU/time/peak memory/RSS, QEMU peak samples, detached output allocation/free space and measured ceiling compliance. Fold0 physical per role only; other folds logical. On failure stop/quarantine and preserve evidence, no consumed retry. Physical acceptance remains HOLD until actual separately authorized measurements.

## Remaining blockers and access
Only correction-scope ratification for s2_trusted.py remains for formal generated-only software acceptance, alongside independent RES disposition. Physical qualification remains separate. Empirical protected mode remains denied; lawful role-only custody and independent roster commitment, PREREG completion/lock and separate SHIFT then TEST clearance remain future gates. No empirical authority from this report.
Initial GitHub internal failures resolved on retry. Targeted GitHub delta/report/runbook retrieval only; no SentinelX, host, tests, fitting, protected data, physical execution, source changes, main merge, PREREG lock or Phase 3B. ENG STOP after publication verification.
