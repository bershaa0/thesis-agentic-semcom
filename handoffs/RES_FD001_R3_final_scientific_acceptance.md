# RES — R3 final targeted scientific acceptance

**Disposition: PASS for corrected generated-only scientific implementation and progression to separately authorized generated physical qualification. No empirical scientific acceptance.**

## Scope and pins

Repository: bershaa0/thesis-agentic-semcom. Correction branch: cdx/fd001-protected-stage-r3-corrections. Corrected implementation d5fe23714981a1d3f57bc926b2ab6eacc67a1675; publication 03857d096bfbf9e5018a0010247968072753fe37; original publication 8ed2b65cb3653ecb2af891bb25be8a6cb280a6e5. Previous RES acceptance 3c1b0e47071a865e4101d83b1b2e1c9660747299; scientific contract 5171cf8ae47cfc00059dd7490015f92c415fb2ea; normative 09f81a6b2ad320ec99b3a8c07246a579554eb4c7. CDX report handoffs/CDX_FD001_protected_stage_preparation.md at the correction publication, blob 350520f969590e760fd349924a12460dba7df093.

Review is limited to correction source differences, relevant generated tests and published detached evidence. Previous unaffected scientific findings remain accepted. No execution, fitting, host access, protected payloads or methodology changes. GitHub initially failed on earlier attempts; this review successfully retrieved the targeted evidence.

## F-01 — PASS, generated-only correction scope

The corrected s2_scope.py introduces PROTECTED_COHORT_SIZE=20 and protected_cohort. The commitment is the canonical identity of the tuple (domain tag s2-c-protected-ordered-roster-v1, fold, role, confirmed A1b manifest, protected-plan hash, ordered engine IDs). It requires integer unique canonical ascending IDs, role shift/test, fold 0–4, registry size exactly 20. Future empirical membership verification additionally requires exactly 20 engines and the independently supplied matching authorized commitment. The verifier is not itself a custodian or release path. ProtectedRequest still denies EMPIRICAL_PROTECTED; the focused test explicitly asserts rejection.

Generated mode distinguishes generated-full from generated-smoke, records actual engine count, declared registry count, completeness boolean and ordered commitment. Reduced generated fixtures receive SMOKE-PASS / SMOKE-COMPLETE, not full completion. ProtectedPlan verifies inventory size ×64 for SHIFT and ×32 for TEST and preserves modulo-2 SHIFT assignment. Registry validation shares the fixed size constant and preserves protected-plan binding.

The protected workflow writes the same cohort record into plan, report and terminal result. The trusted sealer recomputes cohort classification from the serialized local plan and checks role/fold/manifest, completion status, zero fit count and agreement across the three records. The test deliberately promotes a reduced fixture to PASS/COMPLETE and asserts rejection. F-01 tests for both roles cover omission, same-size substitution, reversal, duplication, wrong role/fold/manifest/plan, registry size mismatch and absent independent commitment. The two-engine TEST smoke path is explicitly tested. This closes the earlier reduced-cohort false completeness finding. Real independent roster authentication and the lawful empirical adapter remain future custody prerequisites, not claimed implemented empirical admission.

## Generated TEST coverage — PASS, documentary generated qualification

The published full generated TEST transcript reports 1 passed in 57.14 s; the focused transcript reports 4 passed in 32.00 s. Both report zero protected-access attempts and zero prohibited fit/reconstruction/reselection attempts. The full qualification test checks the retained original SHIFT ledger and seal identities, reuses its generated acceptance, and runs TEST size=20; it asserts each of five SEALED folds, 32 groups of 20 runs, 640 traces, 660 reporting records, generated-full and matching cohort in result/report. No SHIFT rerun.

I independently reduced the detached JSON manifest from the committed report: each fold has 20 actual and 20 registry engines, generated-full, completeness true, 640 traces, 660 reports, six worker file entries summing to 4,552,880 bytes, and terminal manifest equal to the recorded seal. Totals: 100 fold-engine assignments, 3,200 traces, 3,300 report records, 30 worker files, 22,764,400 bytes. Terminal ledger 27 events; chain 1c45c5ddb18a25cd163c9f08e03a13503349cb50792fc268a22a846245ba0382. Registry bd1dc2bad77d8874db9805676d4185ad5125b6164cab4ad3cb659664700f0567. Process measurement exit 0, 61.866647010 s wall, 59.193739 user and 2.323697 system CPU seconds, 430856 KiB peak RSS; local subprocess only, not physical guest qualification.

| Fold | Terminal seal SHA256 |
|---|---|
|0|bc4c40f361c61b15fa2136edf483305a3ed7864902bf290fd4f1d2cd8603af83|
|1|0c6485164aac3dc07394b2321c500021378abee0b4b3a236e6557c9135444cd8|
|2|1c136edbfdd36182f0cd791472745daaff05dce3e05cce2efdf6972e0c6bdfb5|
|3|0a0254ecd5d82410c75f447597e308a07700c259c775e105b6b63d50dc8ecc4f|
|4|a900f131770e5c3ea9adcc22d3b18c47360e5f9c48d234e4c46edf49c421acc2|

The original 6,400 SHIFT traces and 160 TEST smoke traces remain historical evidence, separate from the corrected full TEST exercise. CDX recovered their 60-file inventory without rerun; original transcript is transcribed from earlier tool output, not fresh execution or CI attestation. The published detached evidence gives documentary traceability; RES did not access raw worker files, independently rehash them, or execute tests. Reported CDX raw-file readback is not a RES readback. Generated outcomes are not FD001 performance.

## F-02 — PASS on combined targeted and previously accepted evidence

The new generated request fixture in tools/prepare_s2_protected.py uses five matched predictor engine/cycle rows at cycle 6, hand-authored forecasts and retained paid/free pairs (timely versus premature), debit equal to complete request/reply cost. It is not a new empirical estimator. The focused test test_f02_request_reports_through_real_generated_replay invokes actual protected_outputs with generated TEST rows and verifies actual decision-aware request and reply packets at cycle 6, same transaction ID, serialized 24-byte total and exact 24-byte balance reduction. Feasible action set contains REQUEST/WAIT/WARN. Paid/free populations match with five members. OC=-1 exactly. Full common support verifies NV=IB−OC; the partial condition keeps OC available but makes full V0, IB and NV unavailable, retaining separately labelled subset minimum.

| Witness | Evidence type | Pre-choice → actual post-reply |
|---|---|---|
| A,80 | natural full-support generated workflow | WARN → WAIT |
| A,160 | test-only mask removes WARN forecast at selected pre/post balances | WAIT → WAIT, partial |
| A,320 | deliberately empty generated post-debit family, natural fallback path | WAIT → WAIT, threshold_fallback |
| B,80 | test-only missing lookup for one completed transaction | unavailable → WAIT |

The injection wrappers call the real functions and do not replace deployed policy decisions. The test checks all completed transaction count against transitions; missing instrumentation leaves full rate unresolved, available=count−1, complete-case rate separate. Earlier accepted no-transaction test checks N/A, zero coverage when unresolved, and rejects missing transaction records. These are deliberate diagnostic conditions, not claims that partial/missing lookup arose spontaneously in an unmodified family.

**Positive OC qualification:** the new protected wrapper witness explicitly asserts only negative OC (−1); it does not demonstrate positive OC end-to-end in that wrapper. The unchanged and previously accepted S0 diagnostic test tests/test_s0_diagnostics_access.py::test_R01_paid_and_free_replay_share_prefix_reply_and_rules (lines 50–70) exercises real paid/free replay, matched branch losses and asserts positive OC=1/2. test_R01_only_complete_common_V0_and_term_specific_signed_contrasts additionally asserts OC=−3 and common-population identity. The same accepted request_values and paired_request_losses functions are reused unchanged, with the protected workflow request computation unchanged across the correction. Reuse of that accepted positive-sign evidence plus the new negative end-to-end protected witness is sufficient for the combined F-02 closure; no claim of a new positive protected replay or fresh execution of S0 tests. No additional scientific equation or requirement is introduced. If a separate positive-sign protected-wrapper execution is later explicitly required, that specific coverage has not been demonstrated by this publication; it is not necessary to repeat accepted diagnostics for this targeted combined-evidence review.

## Scientific invariance — PASS

Direct comparison of original publication to corrected implementation identifies exactly eight changed existing paths: s2_protected.py, s2_protected_workflow.py, s2_scope.py, s2_trusted.py, three protected test files and tools/prepare_s2_protected.py. No core predictor, B1, estimator, scoring, policy, budget or settings module changed in that delta.

Exact before/after source inspection:
- src/thesis_lab/s2_protected_workflow.py old blob 4ba063597d8960ee77e9ef8749c81bd97088c5b3, new a11929044494b171ccc315a1c1f11beb6dad53f2. Only imports, cohort classification, insertion of cohort metadata in plan/report/result and status derived from cohort changed. No request-value arithmetic, post-debit logic, policy execution, applicability, diagnostic denominator or warning/byte measurement changed.
- src/thesis_lab/s2_trusted.py old a4122e03a08ce84293f04752edbf33538fc7d994, new 8b8339aab8cabe0d4b0d5602cb15cb30a01162a6. Only imports and sealing checks for parsed plan, recomputed cohort, completion status and matching metadata changed; no scientific scoring or gate arithmetic modified.
- src/thesis_lab/s2_scope.py old 81886059ac1b2471837c3418e079d0ce855fb2c1, new aed0c8b14ed5852af6c6b21bf6fa64e82aba2336: roster helper and plan validation above, same assignment/inventory formulas.
- src/thesis_lab/s2_protected.py old e464bf3a8a0cd461c689de7dbc13dfb6418cff15, new 6c2d15cf39b0e3c8e4f21c56ed1ee384f1587ded: registry size literal replaced by same constant 20.
- Focused workflow test blob 6a223d68a0d587516902ccff3158f00a95669457; scope test 6273328208973042653e1588e65844de2f00488b; controller test ead0d03c2d5791f34b98c39980daac38660755ea; fixture tool 1fac27e543dc88252a88110e8642ab92dfa819a0.

Original A1+B1 strict W<0 and fallback, all five full/inner predictor bindings, D_pred-only climatology, A1c strict all-five rule, six policy comparators, frozen thresholds, profiles, warning window and byte settings remain accepted. No alternative adoption or new diagnostic veto. Existing 3,318 SHIFT and 660 TEST report keys per fold unchanged; actual generated cohort metadata now makes denominator scope explicit.

## Final verdicts and remaining dependencies

| Dimension | Verdict |
|---|---|
| F-01 | PASS within generated-only correction scope |
| F-02 | PASS on combined evidence; positive OC reused, not newly exercised in protected wrapper |
| Full generated TEST coverage | PASS, documentary evidence |
| Scientific invariance | PASS |
| Final scientific implementation acceptance | PASS for generated-only R3 |
| Subsequent generated physical qualification | Scientifically acceptable to propose; separate ENG/researcher authorization required |
| Empirical protected execution | BLOCKED / explicitly rejected |
| Empirical A1c/J2 and TEST scientific acceptance | NOT EVALUATED |
| PREREG | UNLOCKED |

Unlocked PREREG requires only the eventual accepted protected-stage implementation/source/runtime/platform identity bindings and the verified cohort metadata/completion interface; cite the corrected commit and both independent acceptance records in readiness reconciliation. Do not bind generated roster hashes as actual FD001 memberships or replace historical frozen-fold/registry identities. Real custody must independently authenticate exact ordered role commitments, retain one-use release and enforce empirical mode admission under separately approved implementation/authority. Physical host and guest evidence, independent ENG technical closure, researcher PREREG lock, separate SHIFT release, actual all-five A1c/J2 acceptance and separate TEST clearance remain outstanding. No rewrite or lock performed. Official execution HOLD; Phase 3B not authorized.

RES STOP after publication. No source changes, tests, physical or empirical execution, SentinelX, protected access, fitting, main merge or methodology modification.
