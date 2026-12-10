# RES — Independent R3 FD001 Scientific Implementation Acceptance

**Verdict: CONDITIONAL — core scientific implementation is faithful, but the protected TEST cohort-size gate and generated R3 evidence are incomplete.**

## 1. Review identity and scope

| Item | Exact identity |
|---|---|
| Repository | `bershaa0/thesis-agentic-semcom` |
| Reviewed implementation branch | `cdx/fd001-protected-stage-implementation` |
| Implementation commit | `8dea817c7ee3da22f5388b23f82902f8e00490bc` |
| CDX publication commit | `8ed2b65cb3653ecb2af891bb25be8a6cb280a6e5` |
| Governing RES scientific contract | `5171cf8ae47cfc00059dd7490015f92c415fb2ea` |
| Normative specification | `09f81a6b2ad320ec99b3a8c07246a579554eb4c7` |
| CDX report blob | `5672f63a22e4c961a4029b728e21047eb2147a98` |
| Review branch | `res/fd001-protected-stage-scientific-implementation-acceptance` |

This is a read-only scientific implementation review. I examined the exact committed implementation, accepted scientific contract, normative clauses, generated-fixture preparation, tests and CDX report. I did not run tests, fit models, access a host or SentinelX, access protected payloads, change scientific settings, or modify implementation files.

The review distinguishes implementation fidelity from empirical scientific acceptance. Generated verification does not establish A1c PASS on actual SHIFT engines, held-out TEST results, or the thesis hypothesis.

## 2. Executive findings

The core accepted scientific mechanisms are faithfully reused:

- The five-fold historical PRED/TUNE bindings and all 15 predictor model artifacts are pinned and checked.
- The actual full-fit model is used for both SHIFT and TEST; the two opposite inner-20 models are routed to SHIFT engines by the approved alternating modulo-2 assignment. TEST receives only the full-fit stream.
- The D_pred-only binary climatology, A1c paired Brier reduction, strict per-fold negative criterion, and all-five SHIFT disposition are implemented.
- The original B1 family is decoded and executed without rebuilding it. Eligibility remains strict worst-engine difference (W<0), with the frozen reference action retained whenever no eligible deviation is available.
- The six approved policies, profile-specific thresholds, applicable rates, four-outcome warning loss, shared packet codec and token-bucket accounting are bound to the approved settings.
- J2 replay validation and the reporting registry are fail-closed for many structural inconsistencies; the reporting key inventory is compared against the canonical frozen registry.
- R3's signed opportunity-cost arithmetic, common-support checks, term-specific availability, and all-completed-request denominator are traceable in the implementation.

Two limitations prevent unconditional acceptance:

1. **Protected TEST roster completeness is not enforced.** The code accepts a one-engine TEST role while the reporting registry declares a 20-engine cohort, and still emits `structural=PASS` and `reporting=COMPLETE`. CDX's all-five generated TEST exercise used exactly one generated engine per fold. This is a generated smoke test, not full-cohort TEST qualification, and the current guard would not reject the mismatch.
2. **Generated tests do not exercise the end-to-end R3 request branch.** The generated family has no feasible REQUEST action and no paid/free branch records. The unit test covers partial V0 and signed OC arithmetic, but not a full request/reply diagnostic replay, post-debit transition, or term-specific paired evidence path.

The empirical protected mode is explicitly rejected by the current request/authority code. Therefore no real SHIFT/TEST execution is possible under this implementation as reviewed. That is a protective boundary, not evidence of empirical readiness.

## 3. Scientific traceability matrix

| Requirement | Independent finding | Verdict |
|---|---|---|
| Five-fold frozen predictor and estimator bindings | The protected decoder checks the exact upstream inventory, S1/S2 settings fingerprints, five historical fold pins, three model artifacts per fold, frozen TUNE projections, selected thresholds, reference plans, estimator families, branch evidence, comparator descriptors and reporting registry. Historical model size/SHA pins are embedded for all 15 models. | PASS |
| Full-fit and cross-fit routing | Full model is evaluated on every authorized role engine. SHIFT additionally receives the cross-fit stream; TEST receives only full-fit. Exact output keys are checked against every engine endpoint. | PASS |
| Modulo-2 inner assignment | The protected role plan requires the ordered role roster and alternating assignment tuple; model training/evaluation IDs are checked against the opposite inner-20 groups before predictions are routed. | PASS, subject to exact role roster binding |
| Frozen D_pred-only climatology | The comparator is taken from the hash-pinned full predictor artifact's binary climatology and scored on the same SHIFT keys as the full predictor. The accepted PRED fit artifacts are reused; no fit or baseline recomputation is performed. | PASS |
| A1c identical rows and equal-engine aggregation | Every full prediction key must be present exactly once. Rows are averaged within engine, then engine contrasts are averaged equally. Class rows, distinct-engine class breadth and the approved replacement-sensitivity bound are checked. | PASS |
| A1c strict all-five rule | Per-fold A1c is PASS only with complete coverage and a strictly negative mean. Zero or positive is FAIL. The all-five disposition rejects missing folds and any valid nonnegative fold; the TEST prerequisite recomputes this disposition from the five sealed results. | PASS |
| Original B1 and reference fallback | Frozen families are decoded, checked against their canonical serialization and replayed through the unchanged B1 selector. The strict (W<0) veto, deterministic ranking and five lookup statuses are retained. Empty/no-eligible families legitimately use the reference; no deviation is forced. | PASS |
| Six policy comparators | The policy adapter constructs fixed-age, decision-aware, periodic, event-triggered, edge-alarm and full-reporting policies. Full reporting remains separate at 1,600 bytes per 100 cycles; constrained policies use 80/160/320 with the approved burst. | PASS |
| Profiles and thresholds | The decoder binds profile A to 3/4 and profile B to 1/2 or 5/8 according to the frozen fold identity. Edge alarm retains its separate 3/4 threshold. No tuning or threshold reselection occurs. | PASS |
| Four-outcome scoring | The unchanged scorer supplies premature, timely, late and missed outcomes. Profile-specific warning-loss weights are applied to each engine's first-warning outcome. | PASS |
| Serialized communication bytes | Replay validation checks exact codec re-encoding, packet byte debits, refill sequence, balance reconstruction, alarm cardinality and termination. The unchanged BudgetTrace derives total, per-kind and per-direction bytes from serialized ledger events. | PASS |
| J2 structural requirements | Input/output hashes, immutable stage artifacts, exact upstream pins, nonzero required replay, action feasibility, terminal trajectory handling, and one-use stage-ledger operations are implemented. The roster-size gap below prevents full TEST structural acceptance. | CONDITIONAL |
| R3 request-value terms | Static code follows (IB=V_0-V_{free}), (OC=V_{paid}-V_{free}), (NV=V_0-V_{paid}); OC remains signed; common support and population identity are checked; the identity is asserted only on a common population. | PASS, static implementation |
| R3 immediate decision-change | The code recomputes the pre-choice at the post-transaction balance, compares it with the actual fixed post-reply action, and uses all completed transactions as the denominator. Full, partial, threshold-fallback and unavailable instrumentation are distinguished. | PASS, static implementation |
| Reporting registry | Canonical registry equality, exact key counts (6 PRED, 3,318 SHIFT and 660 TEST per fold), threshold bindings, role applicability and explicit undefined conditions are checked. The actual role-engine count is not reconciled to the registry cohort size. | CONDITIONAL |
| Unsupported versus structural failure | Unsupported forecasts, infeasible branches, empty reliability bins and zero completed requests have explicit reasons. Invalid replay, broken pairing, missing instrumentation, malformed families and invalid byte accounting fail closed. | PASS |
| No methodology change | The accepted predictor, policy, estimator, B1, replay, scoring, message and diagnostic modules are unchanged from the accepted S2 implementation parent. No alternative methodology or new scientific threshold was introduced. | PASS |

## 4. Finding F-01 — TEST cohort size is not enforced

**Severity: material scientific/structural acceptance gap.**

The approved reporting registry declares both protected SHIFT and protected TEST cohorts to contain 20 engines. The implementation does not verify that the actual role plan contains all 20 engines.

Evidence:

- `src/thesis_lab/s2_scope.py`, lines 149–164: `ProtectedPlan.verify` accepts any roster size from 1 through 20 for either protected role. It validates sorting, uniqueness, role identity, assignment and declared replay inventory, but does not require 20 engines.
- `src/thesis_lab/s2_protected.py`, lines 217–236: `registry_keys` checks that the registry declares a 20-engine SHIFT and TEST cohort, but does not compare that declaration with `len(plan.role_engines)`.
- `src/thesis_lab/s2_protected.py`, lines 325–326 and 356–444: the registry is admitted, then all calculations use the supplied `plan.role_engines`; the terminal result is emitted with `structural: PASS` and `reporting: COMPLETE` after the reduced roster has been processed.
- `tests/test_s2_protected_controller.py`, lines 21–30: generated authority defaults to `size=1`.
- The same test, lines 125–149, runs SHIFT with 20 generated engines per fold, then creates TEST authority without overriding the default. Thus the five-fold generated TEST exercise uses one engine per fold.
- `tools/prepare_s2_protected.py`, lines 149–174, intentionally permits generated role fixture sizes from 1 through 20.

This explains the CDX report's disclosed 160 generated TEST traces: one generated engine × 32 traces × five folds. The reporting registry nevertheless retains the 20-engine cohort declaration and the complete 660-key registry. Producing every key does not establish that the declared 20-engine denominator was supplied.

The one-engine generated TEST exercise is acceptable as a smoke test if it is explicitly treated as reduced generated evidence. It is not full-cohort TEST qualification. More importantly, the implementation currently lacks a guard that would prevent a reduced roster from being labelled structurally PASS and reporting COMPLETE.

**Required before any empirical protected TEST adapter or acceptance:**

1. Enforce exactly 20 role engines for both SHIFT and TEST in the empirical release path.
2. Bind the exact ordered roster to the authorized fold-local role membership, not merely to a self-consistent plan hash and non-overlap with D_pred.
3. Require the actual roster count to equal the registry cohort size before emitting structural PASS or reporting COMPLETE.
4. Keep reduced-size generated fixtures explicitly generated-only and label their cohort denominator as the fixture size; they must never satisfy an empirical role-completeness predicate.

The current empirical request guard rejects real protected mode, so this finding does not authorize or enable a real TEST run. It is a required correction before that path is prepared.

## 5. Finding F-02 — R3 end-to-end generated evidence is incomplete

**Severity: evidence qualification gap; no static formula discrepancy identified.**

The R3 implementation was inspected in `src/thesis_lab/s2_protected_workflow.py`, lines 103–154, and the reused diagnostic implementation in `src/thesis_lab/s0_diagnostics.py`, lines 345–461.

The static implementation is consistent with the accepted R3 contract:

- Full (V_0) is unavailable when the no-request action set lacks common support; a supported-subset minimum is separately represented.
- IB, OC and NV use their correct signed differences and term-specific paired-support checks.
- Paid/free losses are calculated on the same matched population and equal-engine aggregation.
- OC is not clipped or constrained to be nonnegative.
- (NV=IB-OC) is asserted only when the terms share the same support population.
- The post-debit pre-choice uses the pre-reply information at the actual post-transaction balance and is compared with the actual fixed post-reply action.
- The denominator is all completed requests; unresolved actions prevent the full rate from being reported as complete, while a separately labelled complete-case rate is retained.

However, the generated fixture in `tools/prepare_s2_protected.py`, lines 80–112, uses only WAIT/WARN as feasible actions, declares REQUEST's comparator unavailable, and supplies an empty paid/free branch registry. The generated workflow therefore does not exercise a feasible request, paired paid/free branch scoring, signed OC from retained branch outcomes, or post-debit transition categories.

The direct unit test in `tests/test_s2_protected_workflow.py`, lines 46–60, checks a partial-support V0, a negative OC, no completed transactions and missing instrumentation. It does not exercise the end-to-end request diagnostic using a real generated request/reply replay and frozen paid/free evidence.

**Required before claiming generated end-to-end R3 qualification:** add a generated-only fixture with REQUEST feasible and properly matched paid/free evidence, and exercise full-support, partial/unavailable, signed OC, NV identity, and post-debit full/partial/threshold-fallback/unavailable cases. This requires no empirical data or scientific setting change.

## 6. Generated evidence assessment

CDX's report states:

- Focused verification: 18 passed, 0 failed, 0 skipped, in 184.43 seconds.
- Five-fold logical generated SHIFT: 6,400 traces and 16,590 report records; 20 generated engines per fold.
- Five-fold logical generated TEST: 160 traces and 3,300 report records; one generated engine per fold.
- Sixty sealed worker files reportedly passed size and SHA-256 readback.
- The fixture preparer used hand-authored numeric trees and generated training/lineage receipts; no model fitting or empirical data access occurred.

These figures are treated as **CDX-reported generated verification**, not as independently reproduced RES execution results. The test source and fixture construction were independently inspected. The exact generated sealed worker artifacts, per-fold terminal records, execution transcript and the 60-file hash inventory are not present in the reviewed GitHub publication, so RES could not independently read those outputs back from the repository.

Generated evidence is sufficient to support a useful software qualification claim for the exercised paths, including all-five generated SHIFT control flow and reduced-roster TEST smoke flow. It is not sufficient to establish:

- full 20-engine-per-fold TEST completeness;
- end-to-end R3 request/reply diagnostic coverage;
- empirical scientific validity or actual A1c PASS;
- physical host/guest qualification;
- empirical protected custody or release readiness.

The generated SHIFT tests exercise strict A1c direction and all-five closure. Their generated data and hand-authored models are not empirical performance evidence. The generated TEST one-engine-per-fold result must remain labelled as a smoke test.

## 7. Exact implementation and unchanged-source checks

The following scientific modules have identical Git blob SHAs at the accepted S2 implementation parent `b91283177a188a1e12e5006ca2a3eab635f8695b` and reviewed implementation `8dea817c7ee3da22f5388b23f82902f8e00490bc`:

| Reused module | Exact blob SHA |
|---|---|
| `src/thesis_lab/s2_predictor.py` | `caf4e11358663675510ee0b02bf1dfcf19dfce58` |
| `src/thesis_lab/s2_policy.py` | `8daca01e714d5a13c415dfb99a77952c18066fdd` |
| `src/thesis_lab/s2_workflow.py` | `25ad617dd884176b61e3de9d3d25fe3824ca5796` |
| `src/thesis_lab/b1.py` | `1846e245f94222a7684d5a2bd6b53101e1ee2d1f` |
| `src/thesis_lab/s0_diagnostics.py` | `ee1749e7cf8a6993aed63b911c13b753ddb266db` |
| `src/thesis_lab/s0_replay.py` | `c8a83b5de679b9c4986bcb1b8dce158bfff0f0a4` |
| `src/thesis_lab/scoring.py` | `22fb13f053ce31edf5322a0dc9be0048bf9b55ed` |
| `src/thesis_lab/s1_pilot.py` | `b9cddae5649c0e531a8515e719f4b7f9498310ad` |
| `src/thesis_lab/agent.py` | `38c216111115374340e77efff105bd470a1daafc` |
| `src/thesis_lab/replay.py` | `c7c35cf071fbff67801f4ac07e1527f1473b3672` |

The new protected modules are:

- `src/thesis_lab/s2_protected.py` — blob `e464bf3a8a0cd461c689de7dbc13dfb6418cff15`.
- `src/thesis_lab/s2_protected_workflow.py` — blob `4ba063597d8960ee77e9ef8749c81bd97088c5b3`.

The protected scope and generated fixtures are bound to the reviewed implementation commit. The approved S1 and S2 settings blobs are respectively `c1c8b3edc67bf0de134756de31bfcad83cffb0bd` and `47fc07d164da0af5f4adfca3120e5955d6d8292b`.

## 8. Separate verdicts

| Review dimension | Verdict | Explanation |
|---|---|---|
| Scientific implementation fidelity | **CONDITIONAL** | Core scientific logic is reused and correctly bound; TEST roster completeness is not enforced. |
| A1c implementation | **PASS** | Per-fold scoring, equal-engine contrast, approved coverage, strict negative rule and all-five SHIFT closure are implemented. This is not empirical A1c acceptance. |
| J2 implementation | **CONDITIONAL** | Generated custody/replay controls are substantially present; role-size and exact empirical membership binding remain incomplete for future protected execution. |
| Policy and reporting fidelity | **CONDITIONAL** | Six policies, thresholds, loss, byte accounting and canonical keys are correct; actual role denominator is not checked against the registry's declared 20. |
| R3 static implementation fidelity | **PASS** | Formula signs, common-support rules, term-specific availability and completed-request denominator match the contract. |
| R3 generated end-to-end evidence | **NOT ESTABLISHED** | Generated fixtures do not make REQUEST feasible or provide paid/free branches. |
| Generated evidence sufficiency | **CONDITIONAL** | Useful generated software qualification is reported; the TEST run is reduced to one engine per fold and exact outputs are not committed for independent readback. |
| Empirical protected-stage readiness | **BLOCKED** | The code explicitly rejects empirical protected requests; actual role-only packages, membership verification and separate release authorization are absent. |

## 9. Remaining scientific blockers and minimum closure

No general methodology redesign is needed. The minimum closure is:

1. Add exact 20-engine role-size enforcement and authorized role-membership binding before any empirical protected role can be admitted. Reconcile this actual roster with the registry's declared 20-engine denominator.
2. Preserve reduced-size generated fixtures as generated-only smoke tests; do not allow them to emit an empirical-completeness PASS.
3. Add a generated-only end-to-end R3 request fixture with paired paid/free branch evidence and post-debit transition cases.
4. Retain the exact generated output seals, terminal ledger summaries, execution transcript and artifact inventory in the authorized evidence location, with hashes suitable for independent readback.
5. Obtain separate ENG operational acceptance and researcher authorization for any empirical adapter, host/custody binding, PREREG lock, SHIFT release and later TEST clearance.

These are implementation/evidence closure conditions, not changes to A1+B1, thresholds, estimator families, policy comparators, warning loss, communication accounting or protected fold-local roles.

## 10. Final disposition

**CONDITIONAL scientific implementation acceptance.**

The core mathematical and replay implementation is faithful to the accepted R3 FD001 methodology. A1c and original B1 semantics are preserved; the six-policy suite, four-outcome scoring and serialized-byte accounting are traceable; the accepted scientific modules were not modified.

Unconditional acceptance is withheld because the implementation can mark a reduced one-engine TEST cohort as structurally complete against a registry that declares 20 engines, and generated R3 evidence does not exercise the full request diagnostic path. No empirical scientific acceptance, protected data access, PREREG lock, main merge or Phase 3B authorization follows from this review.

## 11. Source references

All references below are pinned to implementation commit `8dea817c7ee3da22f5388b23f82902f8e00490bc`, unless another commit is stated:

- `src/thesis_lab/s2_protected.py`: historical pins and admission (lines 20–120, 244–271, 274–396); inference and A1c (399–455); all-five disposition (458–468); registry validation (217–236).
- `src/thesis_lab/s2_protected_workflow.py`: replay and byte validation (22–71); R3 request diagnostics (103–154); four-outcome diagnostics (157–193); paired state and full protected pipeline (323–444).
- `src/thesis_lab/s2_scope.py`: generated-only protected request guard and roster validation (101–177); full/inner fold plan (180–210).
- `src/thesis_lab/s2_policy.py`: six policy adapters and selected thresholds (37–65); paid/free branch evidence (67–95).
- `src/thesis_lab/s2_workflow.py`: exact reporting registry and denominators (121–201).
- `src/thesis_lab/b1.py`: strict B1 selection, reference fallback and common forecasts (203–246).
- `src/thesis_lab/messages.py`: serialized packet encoding, byte ledger, shared budget and exact balance reconciliation.
- `tools/prepare_s2_protected.py`: generated fixture roster and request construction (149–174); no-REQUEST generated family construction (80–112).
- `tests/test_s2_protected_controller.py`: reduced-size default and five-fold generated dispatch (21–30, 125–149).
- `tests/test_s2_protected_workflow.py`: generated role reporting and byte checks (15–44); direct R3 unit coverage only (46–60).
- `handoffs/CDX_FD001_protected_stage_preparation.md` at publication commit `8ed2b65cb3653ecb2af891bb25be8a6cb280a6e5`: CDX-reported test and generated batch results, and explicit physical/empirical limitations.
- Accepted RES scientific contract `5171cf8ae47cfc00059dd7490015f92c415fb2ea`, especially §§5–6 and R3.
- Adopted normative specification `09f81a6b2ad320ec99b3a8c07246a579554eb4c7`, especially §§4.7.3–4.7.6, 4.8, 6, 7 and 9.

**RES STOP:** This review does not authorize implementation changes, tests, empirical data access, protected execution, PREREG lock, merge or Phase 3B.
