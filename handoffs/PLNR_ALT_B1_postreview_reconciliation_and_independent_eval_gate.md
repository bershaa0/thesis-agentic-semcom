# PLNR — Alternative B1 post-review reconciliation and independent-evaluation gate

**Prepared:** 2026-12-09  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Planning branch:** `exploration/alt-b1-closed-loop-plan`  
**Planning base before this record:** `e79e15fc4e6f4b02423d13c55abf5fdb6c7720f8`  
**Official main verified at reconciliation:** `d2ca864696590882ebb86d5fd4e9ee71f5bf4074`  
**Status:** Post-run reviews reconciled; next-stage protocol readiness only. This document does not authorize implementation, data access or execution.

## 1. Decision summary

The seven-arm development-only EXP-00 through EXP-03c closed-loop run is complete.

- **ENG terminal technical acceptance: PASS.**
- **RES scientific results review: COMPLETE.**
- **No candidate is selected or adopted.**
- **Official project status remains HOLD.**

PLNR accepts the two specialist reports for their stated scopes and limitations. The next defensible research direction is to prepare an independently authorized, non-TUNE20 evaluation centered on EXP-03b, retaining EXP-02 and EXP-03c as explicit high-premature-warning comparators. B1 and fixed-age remain controls.

This is a proposed next-stage direction, not an execution approval. Before any new empirical operation, RES and ENG must establish whether an admissible cohort independent of TUNE20 exists without accessing protected shift/test data. If no such non-protected cohort exists, stop and return the governance/data-availability decision to the researcher; do not substitute protected PRED or shift/test data.

## 2. Exact specialist publications reconciled

### CDX implementation and publication

- Implementation commit: `88502c8456a531fa7c51033d8d59f40227e2af69`
- Publication commit: `1d0a169992d617c5b2223aa60941660296c7741c`
- Branch: `cdx/alt-b1-closed-loop-exploration`
- Handoff: [CDX preparation](https://github.com/bershaa0/thesis-agentic-semcom/blob/1d0a169992d617c5b2223aa60941660296c7741c/handoffs/CDX_ALT_B1_closed_loop_preparation.md)

CDX preparation and generated verification are complete. Its generated tests are not a substitute for empirical results; the empirical run was later separately approved and executed.

### ENG terminal technical acceptance

- Branch: `eng/alt-b1-closed-loop-results-acceptance`
- Publication commit: `8d5f13a2cebbd6d35de526a932bbc2591310e5c4`
- Report: [ENG terminal results acceptance](https://github.com/bershaa0/thesis-agentic-semcom/blob/eng/alt-b1-closed-loop-results-acceptance/handoffs/ENG_ALT_B1_closed_loop_results_acceptance.md)
- Report blob SHA: `3ee4a2e55e903d3c235143b0ae83301599f27f2b`
- Verdict: **PASS — independent terminal technical acceptance.**

ENG verified the actual one-use execution record (job `job_11e33f6aeb76`, return code 0, 53.87 seconds, one launch and no retry), exact approval and input/code bindings, four output hashes, 40/40 pinned input identities, 4,200 engine records, 4,200 traces and exact reconstruction of 210/210 summaries. It also confirmed zero fitting attempts, zero path violations and no candidate selection in the run manifest.

ENG's limitations remain binding:
1. The approval JSON had exact canonical bytes and bindings but no detached cryptographic signer signature; human approval provenance is a trusted handoff attestation.
2. The retained audit record does not independently establish peak CPU or RSS.
3. Path/no-fit enforcement used trusted-process Python guards and exact allowlists, not a kernel-native sandbox.
4. Historical screening attachment provenance limitations remain as documented in earlier reviews.
5. The replay used TUNE20, which was already used for threshold selection; it is not independent validation.

### RES scientific results review

- Branch: `res/alt-b1-closed-loop-scientific-results-review`
- Publication commit: `91963e79799c3b751d93b7bffc8687a47f2cb246`
- Report: [RES scientific results review](https://github.com/bershaa0/thesis-agentic-semcom/blob/res/alt-b1-closed-loop-scientific-results-review/handoffs/RES_ALT_B1_closed_loop_scientific_results_review.md)
- Report blob SHA: `297eefa1d01e8c37f3294a5287e9b6b90ae233a8`
- Verdict: **COMPLETE — descriptive development-only assessment.**

RES's review was read-only. It performed no fitting, retuning, replay, additional empirical execution, protected shift/test access, raw PRED reopening or candidate construction.

## 3. Reconciled empirical findings

The study contains seven arms, five folds, two profiles and three communication rates. Each arm has 600 paired engine-configuration observations: 100 fold-specific engine identities, each represented under six profile/rate configurations. These are repeated, correlated development observations, not 600 independent engines or an external validation sample.

| Arm | Mean warning loss | Mean application bytes | Timely | Premature | Late | Missed |
|---|---:|---:|---:|---:|---:|---:|
| Fixed-age | 0.9033 | 407.68 | 435 | 58 | 35 | 72 |
| EXP-00 / original B1 | 0.9033 | 407.68 | 435 | 58 | 35 | 72 |
| EXP-01 | 0.9533 | 403.84 | 429 | 58 | 37 | 76 |
| EXP-02 | 0.5350 | 334.68 | 310 | 275 | 9 | 6 |
| EXP-03a | 0.9117 | 400.12 | 432 | 61 | 36 | 71 |
| EXP-03b | 0.8267 | 399.29 | 433 | 72 | 34 | 61 |
| EXP-03c | 0.5250 | 335.16 | 312 | 275 | 8 | 5 |

### RES candidate dispositions

| Candidate | RES disposition | Interpretation |
|---|---|---|
| EXP-01 | Not promising | 5.5% worse mean warning loss; small byte saving does not compensate. |
| EXP-02 | Scientifically promising, strongly caveated | 40.8% lower aggregate loss and 17.9% fewer bytes, but 217 additional premature warnings and 100% premature outcomes at rate 80. |
| EXP-03a | Inconclusive | 0.9% worse aggregate warning loss; no persuasive benefit. |
| EXP-03b | Scientifically promising | 8.5% lower aggregate warning loss, 2.1% fewer bytes, 11 fewer missed outcomes and 14 additional premature outcomes. |
| EXP-03c | Scientifically promising, strongly caveated | 41.9% lower aggregate loss and 17.8% fewer bytes, but 217 additional premature warnings and 100% premature outcomes at rate 80. |

EXP-03b has the most balanced observed trade-off and is RES's recommended priority for a subsequent independent evaluation. It is not established as robust: only three folds improve, warning loss is slightly worse at rates 160 and 320, and the worst realized paired single-observation deterioration is +8 loss units.

EXP-02 and EXP-03c are retained as explicit high-premature-warning comparators, not as unconditional winners. Their large aggregate loss reductions are driven substantially by the rate-80 behavior: all 200 rate-80 observations are premature for each. Their aggregate means must not conceal that operating-condition dependence.

The screening-stage worst-difference caps are eligibility rules on estimator contrasts. They do not guarantee the same bound on realized closed-loop per-engine outcomes. Every subsequent report must separately show realized paired harm distributions.

## 4. Scientific and statistical boundaries

The following limitations must travel with every downstream summary:

- The same TUNE20 cohort participated in threshold selection. The completed replay is selection-conditioned development evidence, not independent validation.
- The five folds are structured parts of one development study, not five independent external replications.
- Profile/rate configurations for an engine are repeated and correlated.
- RES made no confidence-interval, p-value, hypothesis-test, population-significance or unseen-engine generalization claim.
- The frozen warning-loss weights are simulated utility choices. Premature-warning operational burden, alarm fatigue, maintenance cost and intervention effectiveness were not independently measured.
- Lower aggregate loss does not by itself establish an operationally acceptable warning policy.
- No official method adoption, deployment recommendation, PREREG lock, protected-evaluation claim or Phase 3B authorization follows.

## 5. Proposed next milestone: independent-cohort evaluation readiness

**Milestone ID:** ALT-B1-INDEP-READINESS-01  
**Status:** Proposed; documentary and metadata-only readiness work. No empirical execution authority.

### Scientific objective

Prepare a frozen evaluation protocol with:

- **Primary candidate:** EXP-03b.
- **Primary comparator:** original B1 (EXP-00).
- **Reference comparator:** fixed-age.
- **Secondary trade-off comparators:** EXP-02 and EXP-03c.

Do not prioritize EXP-01 or EXP-03a for the next run unless RES identifies a specific scientific reason. Do not change any candidate predicate, threshold, loss weight, support rule, estimator, predictor, fallback, budget or byte-accounting rule in response to the completed TUNE20 results.

The proposed evaluation must use a cohort demonstrably not used in threshold selection. It must not be described as confirmatory or held-out unless the governing project protocol and cohort provenance actually support that description.

### Mandatory cohort stop condition

RES and ENG must determine, without reading protected payloads:

1. Whether a non-TUNE20 cohort exists that is already approved for this exploratory purpose.
2. Whether its cohort membership and data-role provenance can be established from existing metadata/manifests.
3. Whether it is genuinely independent of threshold selection and any candidate selection/tuning.
4. Whether it is non-protected and can be accessed without crossing the project's shift/test boundary.

Do not assume PRED, shift or test data are available. Do not open, hash, stage, copy or otherwise access protected payloads for this assignment. If the only candidate cohort is protected, or its role/provenance cannot be established from permitted metadata, stop and report that no admissible independent cohort is currently established. A separate governance decision and explicit researcher authorization would then be required; this assignment does not grant either.

## 6. Consolidated RES + ENG assignment

RES and ENG should work in parallel and return one joint readiness report, not serial micro-reviews. Reuse the completed ENG/RES results reviews above; do not repeat their numerical reconstruction or rerun TUNE20.

### RES — scientific protocol readiness

1. Freeze EXP-03b as the primary candidate, B1 as the primary comparator, fixed-age as the reference, and EXP-02/EXP-03c as secondary trade-off comparators. Confirm whether this comparison is scientifically coherent without changing the rules.
2. Reproduce the exact existing predicates and definitions from the already authenticated screening source. Do not invent a new ELM objective or reinterpret the risk caps as operational safety guarantees.
3. Define the primary estimand and outcome/reporting hierarchy before any new execution. Preserve premature (>30), timely (5–30 inclusive), late (0–4), and missed outcomes and the accepted profile-specific loss weights.
4. Require paired per-engine comparisons, realized harm distributions, fold/profile/rate breakdowns, actual serialized application bytes, support/fallback/action diagnostics and warning-burden reporting.
5. Specify how repeated configurations within engine and folds are handled; do not treat 600 observations as independent engines.
6. Assess whether the proposed cohort is scientifically independent of TUNE20 using only its documented role and provenance. If not established, mark BLOCKED.
7. State the limits of any conclusions from the proposed cohort and identify any unresolved operational acceptability question. Do not choose or adopt a candidate.

### ENG — technical and data-boundary readiness

1. Reuse the accepted CDX adapter, accepted S2 implementation and current ENG terminal results acceptance where exact identity and dependency coverage remain valid.
2. Identify, from permitted metadata only, any candidate non-TUNE20 development cohort and provide exact cohort/split/role identifiers, source paths, manifest references, sizes and hashes only where those metadata are already approved for inspection.
3. Prove that the proposed cohort was not used for threshold selection or candidate tuning. Do not infer independence from a folder name or split label alone.
4. Confirm whether predictor, estimator-family, reference-plan, threshold and risk-stream artifacts have exact compatible identities for the proposed cohort. Do not load models or parse empirical payloads during readiness.
5. Review whether the existing deterministic replay adapter can be reused unchanged. If changes are required, describe the minimum code delta and propose a separate implementation review; do not implement or run it in this assignment.
6. Define a future exact input allowlist, read-only boundary, isolated output namespace, deterministic output inventory, integrity checks and resource ceilings. No staging or copying is authorized now.
7. Explicitly state whether the cohort is non-protected and accessible under existing approval. If not, stop and name the precise governance gate.

### Joint deliverable

Publish one report on `exploration/alt-b1-closed-loop-plan`:

`handoffs/RES_ENG_ALT_B1_independent_evaluation_readiness.md`

It must include:
- Exact evidence pins for the completed CDX, ENG and RES publications.
- The proposed candidate/comparator hierarchy and frozen scientific definitions.
- Cohort provenance and independence assessment based only on permitted metadata.
- Exact technical input/runtime/interface compatibility or concrete blockers.
- Proposed estimands, reporting schema and statistical limitations.
- Proposed future execution boundaries, resource ceilings and output inventory.
- A clear disposition: READY FOR RESEARCHER APPROVAL, CONDITIONAL, or BLOCKED.
- An explicit statement that no empirical payload was accessed, no execution or fitting occurred, and no official methodology was adopted.

## 7. PLNR actions after the joint report

1. Verify the joint report's exact publication and all referenced identities.
2. If and only if RES and ENG both support a non-protected, independent cohort and a frozen protocol, prepare one exact researcher approval record binding the cohort, input hashes, code commit, host/workspace, runtime, allowed actions, resource ceilings, output path, one-use/no-retry behavior and verification plan.
3. If the independent cohort does not exist or is protected, do not route around the boundary. Return the exact blocker and ask the researcher for a separate governance decision.
4. After a future separately approved execution, require independent ENG technical acceptance and RES scientific assessment before any method decision.

## 8. Explicit non-authorizations

This record authorizes only the bounded documentary/metadata readiness assignment above. It does **not** authorize:

- empirical replay or screening reruns;
- model loading, fitting, training, estimator construction or retuning;
- opening, hashing, copying, staging or accessing raw PRED, shift or test payloads;
- protected-data access, scope consumption or data-role changes;
- changes to B1, candidate predicates, thresholds, loss weights, support, fallback, predictor or estimator families;
- official repository/main changes, PREREG lock, deployment, Phase 3B or methodology adoption.

**PLNR disposition:** The previous EXP-00 through EXP-03c run is closed and accepted within ENG's technical scope and RES's descriptive scientific scope. The next work is independent-cohort readiness, not another replay of TUNE20. Official project status remains HOLD.
