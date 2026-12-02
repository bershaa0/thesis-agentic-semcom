# [ENG] S0 residual final verification
Date: 2026-12-02
Reviewed code/test commit: 6fcd1fe6796e4db907c9dae79e4a1a98469bae53
Previous reviewed code: 49d667b4cd0494bda140cdd843ba5f01a02e456c
Previous ENG handoff: ebf51f16f2f14e3c88c913573968ab2979b532e9
Normative v0.3.0: 09f81a6b2ad320ec99b3a8c07246a579554eb4c7
ENG contract: 8f264c4944f6c8710f947867c9412a67dfae5761; RES traceability PASS: cdbe6bd1380092dc5afe4054e8ded68b61b5e549.
Researcher authorization: exact quotation in CDX_S0_implementation_report.md § governing records, synthetic-only T1–T7, exact rational arithmetic and B2 model, no real data or empirical progression.
VERDICT: FAIL — R-02 closed; R-01 original gate bypass corrected, but directly affected prospective reserve-isolation regression remains. B5 acceptance withheld. S0 closure not recommended until the narrow regression is closed. Empirical readiness INCONCLUSIVE. B2 within-role logical controls substantially verified; cross-candidate reserve isolation FAIL, operational B2 UNVERIFIED.

## 1. Bounded scope
Compared previous pin to corrected pin: two commits ahead, eight changed files including access.py, s0_replay.py, s0_training.py, s0_workflow.py, two test modules, previous correction report and state. Inspected changed workflow, affected evidence and release dependencies, residual tests and prior handoff. Reopened relevant normative §§4.7.2,4.7.6,4.9,12,14.1 and contract, and recorded authorization. No unrelated closed finding reopened; no source changes or new scientific choices.

## 2. R-01 — original acceptance bypass corrected
- access.py:325–348: persistent candidate_search identity committed before actual assessment; same outer fold, reserve, configuration and distinct candidate IDs; CandidateSelection._assess in s0_training.py:350–390 iterates in committed order, stops on first actual PASS and require_success rechecks candidate_evidence.
- access.py:349–384: confirmation requires actual selected manifest and distinct ENG/researcher approval; ledger verifies actual stored selection; separate fit approval and recorded fit_authorized precede final fit. Confirmation cannot be replaced within the same ledger study/fold.
- s0_training.py:102–150: prospective direct attempts and final retained/full fits separated. s0_workflow.py:211–256: source identity checked, ledger._begin_final_fit precedes _fit_final and final freeze; selected plan, calibration, family and confirmation/fit authorization included in FrozenFold identity.
- access.py:385–492: prerequisite identity included in frozen artifact, release authorization, consumed result and finalization; generic read completion still insufficient, one-use and stored result checks retained. Five-fold terminal seal requires all five registered folds to pass.
- s0_training.py:153–183 CohortCoverage assesses actual paired engine IDs, distinct count, influence, total eligible rows and both class counts. s0_workflow.py:285–300 and 563–589: ShiftResult.passes requires both actual coverage and strict negative contrast; actual coverage computed from score against selected plan and included in report/result hash. Negative Brier cannot bypass coverage.
- tests/test_s0_corrections.py:333 onward: positive five-fold integration through freeze_for, run, finish_shift, separate test clearance; negative actual failed A1a/inconclusive S_plan, missing/foreign/substituted confirmation or source, absent/mismatched prerequisite, changed order, no separate fit permission and negative Brier with class shortfall. In the last case the actual negative contrast still produces terminal_stop and STOP seal. These are source/test inspection plus CDX-reported results, not independently executed.

### R-01 residual — critical cross-candidate reserve access regression
The new prospective OOF compilation is not constrained to the precommitted inspected reserve. This is directly caused by the R-01 correction, not a reopened unrelated issue.
- access.py:115–130 LocalManifest permits reserve to be a strict subset of candidate pred.
- access.py:325–345 select_candidates requires the same reserve across candidates but permits different candidate pred/shift partitions. It does not enforce that all engines accessed during prospective branch compilation belong to the common reserve or remain on the predictor side of every possible selected candidate.
- s0_training.py:237–250 prepare_candidate constrains only direct-size training/evaluation IDs to reserve, then invokes compile_branches with the complete candidate pred subset.
- s0_replay.py:179–210 compile_branches calls oof_risks(pred.training(manifest, manifest.roles.pred), ...) and replays every manifest.roles.pred engine. At prospective stage this inspects trajectories/outcomes outside reserve if reserve is a strict subset of candidate pred.
- s0_training.py:CandidateSelection._assess loops to later candidates after unsuccessful attempts; reserve.verify only checks declared inspected IDs, not actual accessed union.
- tests/test_s0_corrections.py:28–35 fixture always sets reserve=fit; first-admissible regression uses the same manifest with a different candidate ID and incomplete cohort declaration, not a changed candidate partition. Thus it does not exercise this path.

Static counterexample (illustrative fictional IDs only, not an actual allocation or executed test): fixed common reserve {1..6}; candidate A pred={1..7}, shift={8,9,10}; candidate B pred={1..6,8}, shift={7,9,10}; identical outer residual and protected roles. Direct-size fits with a legal unseen cohort can be confined to reserve, but candidate A prospective OOF reads engine 7 outside reserve. If A does not pass and B does, engine 7 enters B's shift role although already inspected in A. The existing declaration/ledger checks do not reject this history. This violates adopted v0.3.0 §4.9 lines 637–638 and §4.7.2 protected sequence: every inspected development engine must remain on predictor side; no inspected validation engine. No assertion that this occurred in CDX's fixture run or that real FD001 was accessed.

Minimum correction: ensure every prospective data/OOF access is confined to the precommitted authorized inspected reserve, or otherwise prospectively prove and enforce that every engine read is included in the common inspected ledger and stays predictor-side in every selectable candidate. No post-outcome expansion of reserve, candidate order or selection. Final full candidate OOF compilation remains after confirmed manifest and separate fit authorization. Add one negative synthetic cross-candidate partition test with reserve a strict subset of candidate pred and a previously inspected engine proposed in later shift; reject before any prohibited access/confirmation. Retain the successful existing acceptance-chain and five-fold path. Do not select actual allocations, redefine OOF or impose reserve=pred as a new scientific rule.

R-01 PARTIAL overall: original mandatory receipt, ordering, coverage and release defects closed; new directly affected reserve regression prevents closure.

## 3. R-02 — CLOSED
s0_workflow.py:32–56 BudgetPlan includes all fixed-age references plus periodic/event/edge_alarm baselines in exact (rate,cap) equality. Full reporting excluded from matched allowance test only; common codec preserved. Learned policy inherits reference settings through dataclasses.replace in freeze_fold. Existing report labels full as information_reference and retains actual accounted bytes. tests/test_s0_corrections.py residual R02 parametrizes both rate and cap mismatch across three baseline types (six rejection cases) and checks rational-equivalent rate representations plus differing full-reporting allowance and actual label. No directly affected accounting/ranking/continuation changes identified.

## 4. Consolidated original ten findings
| Finding | Disposition |
|---|---|
| C-01 | CLOSED: authentic acceptance and required prerequisite gate now enforced; reserve regression tracked under M-01. |
| C-02 | CLOSED (preserved) |
| C-03 | CLOSED for final OOF evidence (preserved); prospective reserve regression tracked under M-01. |
| C-04 | CLOSED (preserved; stronger prerequisite binding) |
| M-01 | PARTIAL: actual candidate evidence/selection/confirmation/coverage bound, prospective reserve-access regression remains. |
| M-02 | CLOSED (preserved) |
| M-03 | CLOSED (preserved) |
| M-04 | CLOSED: matched allowance check now present. |
| M-05 | Prior within-role synthetic noninterference closure preserved; cross-candidate reserve regression tracked under M-01, not a new unrelated finding. |
| M-06 | CLOSED documentary provenance; independent execution unavailable. |
Nine closed, one partial; the only remaining correction is R-01 reserve confinement. No broad review or methodology redesign.

## 5. Exact identity and independent execution
CDX final residual report blob 17a6d790762de1cb4bb2bad72e75d69605866ebb. Live CDX branch one commit ahead of requested code/test pin, only report and state changed. Reproduction command exports allowlisted pyproject, synthetic config, src, tests, runner and constraints, excludes data directory/default empirical config. Runner unchanged, ten allowlisted test modules, four intentional historical deselections (two parameterized canonical-loader cases, canonical reader, real training-file identity).
CDX reports 104 collected, 100 passed, 4 deselected, 0 failed, zero protected access attempts, clean pip check, Python 3.12.14 and pytest 9.2.0. All twelve reported SHA-256 values independently recomputed from exact pinned connector UTF-8 content and matched:
| File | SHA-256 |
|---|---|
| configs/s0_synthetic_fixture.json | 1c90698e98990b18c85f679ee3dfb75df666b04710e159de241fb4ba88bf96d7 |
| tests/s0_fixtures.py | 625fce29cb2da258f4f1ef9e8105a120ae0aa242c70c01fc6a2519377cb5f120 |
| tests/test_s0_a1.py | c9ccc62697f80a927da6e83e71c9c53da35a56100fc665ad40206889dd86c87c |
| tests/test_s0_b1_replay.py | 4c99ab32ed89c36b06ba3fd00a20bfb8ddf2e74a61e5ce7e5ca6520a943e7411 |
| tests/test_s0_corrections.py | db97b706b6104af12a81fa66dc2a183c67ff16fe51fe56441935bfc3a4e8855e |
| tests/test_s0_diagnostics_access.py | 98ca58110e43a63969f94458319c284545dc7a591b1159cadf6ea97694b07868 |
| tools/run_s0_checks.py | f161eb79a5f4bbf9decd7378f006acbeabdad30a5b5e8ac3d1ae63e7d0f5bbd5 |
| handoffs/CDX_phase_2_correction_constraints.txt | 23f8081d312f48a36d69290bfc6ee7174e1b33e4d4c36b42c45af1c912838894 |
| src/thesis_lab/access.py | 4e056fc2b206acd63808ceb3db478ff02b81847f9262adcab8ae09217531735e |
| src/thesis_lab/s0_replay.py | 406c1b8a0b1b19e5bdb2fba184c87382bbdb6f385d598c6a58ca9289bfcbec4a |
| src/thesis_lab/s0_training.py | e55456e8fa0c932bce8221f8fde3d9329a812a589c20fa60e2bec675e72dd2a7 |
| src/thesis_lab/s0_workflow.py | aab535626ebe550973d9be7b42522983bb42c05f040d741838cb67a0bb0d2f25 |
Canonical synthetic config digest independently recomputed from inspected mapping using sorted compact JSON: 143f0fb6fba0be43bf54a8d67f99ee17994b369e57367b3b8c8760298e60edbb (match). SHA implementation checked against standard abc vector. Hash checks establish listed source/test identity, not authenticated independent runtime results.
Fresh git ls-remote of CDX branch failed: fatal: unable to access 'https://github.com/bershaa0/thesis-agentic-semcom.git/': Could not resolve host: github.com. Python 3.13.5 available, unlike CDX 3.12.14. No verified executable allowlisted export obtained; no independent pytest/pip check executed. No raw FD001 access or metadata/hash command. Static residual path not independently executed.

## 6. Final disposition and stop
B5 acceptance withheld, R-02 closed, R-01 partial only due to directly affected reserve regression. B2 logical within-role routing/immutable ledger and foreign-fold isolation preserved; prospective cross-candidate protected-role isolation FAIL, B2 operational UNVERIFIED. Empirical readiness INCONCLUSIVE. Recommend only narrow reserve-confinement correction and targeted verification, not S0 closure yet. No source modification by ENG, real data access, numerical activation, actual allocation, S1 release, PREREG lock, merges or Phase 3B authorization. PREREG unlocked; D-013 dormant.
Permanent completion protocol from ebf51f1 remains binding within authorized scope: publish report and updated state, directly verify exact SHA and files, return PLANNER. ENG STOP.
