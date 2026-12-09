# RES — Alternative B1 Supplemental Scientific Review

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT — NASA C-MAPSS FD001  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Independent branch:** `res/alt-b1-supplemental-scientific-review`  
**Base planning branch:** `exploration/alt-b1-closed-loop-plan`  
**Exact base HEAD:** `ceee13aa448d925407a1259fd7d9bd2700631dde`  
**Review scope:** Independent scientific authentication and interpretation of the supplied development-only screening definitions and results. Documentary/read-only.  
**Verdict:** **CONDITIONAL PASS — exact predicate interpretation and screening summary are scientifically interpretable; closed-loop benefit, acceptable harm tolerance and generalization remain unestablished.**

## Executive determination

The supplemental source-recovery record resolves the previous scientific-definition blocker. The six executable predicates are explicit, use exact rational arithmetic, and are nested as reported. The five-distinct-engine minimum is a real common eligibility floor and is consistent with the accepted S2 contract's minimum distinct-engine support requirement. EXP-02 is not a separately specified ELM objective: its executable rule is mean-only improvement subject to that common support floor.

The results establish that relaxing the original strict all-engine veto creates eligible development contrasts. They do **not** establish that any alternative improves actual warning decisions, communication efficiency, per-engine operational outcomes, or performance on unseen engines. EXP-02 and EXP-03c in particular admit engine deterioration in approximately 93% of their eligible contrasts. EXP-03a and EXP-03b impose meaningful deterministic upper bounds on observed per-engine deterioration, but those bounds are candidate tolerances, not validated safety limits.

I recommend one isolated development-only closed-loop comparison of all five predeclared alternatives, with EXP-01 and EXP-03a as the most conservative candidate arms, EXP-03b as an intermediate tolerance arm, and EXP-03c/EXP-02 explicitly treated as high-harm boundary arms. This is a recommendation to measure the trade-off, not a selection or adoption decision. Omitting the more permissive arms after seeing their screening harm counts would itself create post-screening selection.

No model fitting, threshold retuning, forced deviations, protected-data access, implementation, experiment execution, PREREG lock, or official methodology change is authorized by this report.

## 1. Evidence reviewed and provenance

### 1.1 Authoritative supplemental records

1. `handoffs/PLNR_ALT_B1_supplemental_source_recovery.md`, blob SHA `89fde8303f54bfd02225bd9617f8105b1f8e55e5`, at planning HEAD `ceee13aa448d925407a1259fd7d9bd2700631dde`.
2. `handoffs/PLNR_RES_ENG_ALT_B1_supplemental_evidence_assignment.md`, blob SHA `80f404826e0fa51eb8f2516defb9151e4cebf660`, at the same planning HEAD.
3. Governing workflow: `context/WORKFLOW_OPERATING_MODEL.md`, blob SHA `ac46a59d82b61a40e6d73196f72708fcb82dfbf0`.
4. Accepted RES S2 scientific execution contract: `handoffs/RES_S2_scientific_execution_contract.md`, commit `93d557feee7030af8004ab01f3ede606e14b0e82`.
5. Accepted RES empirical S2-TUNE scientific terminal acceptance: `handoffs/RES_S2_empirical_tune_scientific_acceptance.md`, commit `f81d9f46a6a6478f031d655731e8d16aafac9296`.
6. Existing PLNR exploration plan: `handoffs/PLNR_alt_B1_closed_loop_exploration_plan.md`, planning commit `ceee13aa448d925407a1259fd7d9bd2700631dde`.

The previous RES preflight was a conversational assessment and was not a committed report. It correctly withheld authentication when the command and output were not yet available. The supplemental PLNR report now supplies the exact predicate transcription, screening summary, input hash checks and provenance limitations.

### 1.2 Researcher-supplied artifact identities

| Artifact | SHA256 |
|---|---|
| Supplied screening command copy | `4dbab8fd37a7dcad0c5640bd2004461e44a7af0a80bd8dd6a628edc681084ad6` |
| Supplied screening result text | `3efb7bb7e0513fbba7ad64eb094868556bed18f3b39b94f630d6d2a9d4495dde` |
| Canonical parsed result JSON | `c222e9cd2d75bc02e61d9157e8e8e8fd0784f8f18f19d4a4b90ac6afeb301fdf` |

The supplied command names `/home/iot/thesis-s2-c-tune` as its evidence root. PLNR reports hash-only verification of the five terminal seal files and five estimator-family files. All ten identities matched the command's embedded expectations. The check did not expose sealed payloads.

**Provenance qualification:** the supplied command-copy SHA identifies the researcher-supplied copy, not a historical Git blob or original filesystem path. Its historical creation time, original commit/path and first execution transcript are not established. The supplied result is corroborated by its internal PASS checks and the ten live input hash matches as recorded by PLNR; RES did not rerun the screening, reopen sealed payloads, or independently recreate the screening computation. No repeat screening is warranted absent a concrete discrepancy.

## 2. Exact authenticated definitions

For a supported contrast, let (d_e) be the paired warning-loss difference for distinct contributing engine (e), with negative values denoting improvement and positive values denoting deterioration.

[
\mu = \frac{1}{n}\sum_{e=1}^{n} d_e,
\qquad
W = \max_{e} d_e,
\qquad
n \geq 5.
]

The executable predicates are:

| ID | Exact eligibility predicate | Scientific interpretation |
|---|---|---|
| EXP-00 | (W < 0) | Original B1 strict all-engine improvement: every contributing engine improves. |
| EXP-01 | (mu < 0 \land W \leq 0) | Weak Pareto: no contributing engine deteriorates and the equal-engine mean strictly improves. |
| EXP-02 | (mu < 0) | Mean-only improvement; no separate per-engine deterioration cap. |
| EXP-03a | (mu < 0 \land W \leq 1/4) | Mean improvement with worst observed engine deterioration capped at 0.25 loss units. |
| EXP-03b | (mu < 0 \land W \leq 1/2) | Mean improvement with worst observed engine deterioration capped at 0.50 loss units. |
| EXP-03c | (mu < 0 \land W \leq 1) | Mean improvement with worst observed engine deterioration capped at 1.00 loss unit. |

The five-engine condition is common to all methods; it is not an extra EXP-02-only condition.

### 2.1 Nesting

The predicates imply the exact set nesting:

[
EXP\text{-}00
\subseteq EXP\text{-}01
\subseteq EXP\text{-}03a
\subseteq EXP\text{-}03b
\subseteq EXP\text{-}03c
\subseteq EXP\text{-}02.
]

Reason:
- (W<0) implies (W\leq0), and also implies a negative mean.
- (mu<0, W\leq0) satisfies every more permissive positive upper bound.
- (1/4\leq1/2\leq1); each successive cap admits a superset.
- EXP-02 removes the upper bound on (W) entirely.

This is mathematical nesting, not an inference from the observed counts.

### 2.2 What the predicates do and do not constrain

For every EXP-01/03 contrast, (mu<0) requires a net equal-engine mean improvement. The (W) constraint limits the largest positive engine difference among the engines included in that contrast.

The predicates do **not**:
- cap the number or proportion of engines that may deteriorate (except EXP-01, which permits none);
- cap total deterioration summed over harmed engines separately from the mean condition;
- impose a lower bound on the improvement of any particular engine;
- provide a confidence bound or population-level guarantee;
- establish a probability of harm or a tail-risk measure.

Thus a positive (W) cap is a maximum per-engine harm tolerance, not a limit on how many engines may be harmed. A negative mean can be achieved when substantial gains on some engines offset smaller losses on several others.

## 3. EXP-02 terminology

The supplied executable rule for EXP-02 is exactly:

[
\boxed{\mu<0,\quad n\geq5.}
]

It does not calculate or optimize a separately defined ELM objective, fit a new ELM estimator, or apply an individual-engine harm constraint. The five-engine floor is shared by all candidates.

Accordingly, **“Support-Constrained ELM” overstates what this implementation does**. For scientific reporting, describe EXP-02 as **mean-only improvement with minimum five-engine support**. Retain the EXP-02 identifier for traceability, but do not attribute an additional ELM objective to it unless a separately authenticated source establishes one. This is a terminology correction, not a change to the executable predicate.

## 4. Five-engine support interpretation

The implementation requires at least five distinct contributing engines for each contrast. This is a meaningful minimum support rule and is consistent with the accepted S2 scientific contract, which retains (n_{min}=5) for distinct-engine family support and separately specifies class-bin support requirements.

The floor means a contrast supported by fewer than five distinct engines is ineligible/unsupported rather than assigned a fabricated mean or worst-engine value.

It does **not** mean:
- five engines are sufficient for representative population coverage;
- the engines are an independent random sample;
- every engine or stratum has equal support;
- all class/bin coverage requirements have passed;
- uncertainty is small or a harm bound is statistically guaranteed.

The exact engine identities and support set must remain paired and auditable in any future replay. Two candidate contrasts must not be compared as if they were matched if their contributing engine sets differ. The future evaluation must retain the existing support/strata/fallback rules and report unsupported cases explicitly.

## 5. Warning-loss scale and interpretation of the risk limits

The accepted S2 scientific execution contract specifies two simulated urgency profiles in (P,T,L,M) order (premature, timely, late, missed):

[
\theta_A=(1,0,2,4),\qquad
\theta_B=(1,0,4,8).
]

Timely warning is the zero reference loss. The premature penalty is normalized to one; late and missed penalties are positive and larger, with profile B assigning greater relative urgency to avoiding late and missed outcomes. These are simulated decision-cost profiles, not empirically elicited industrial utility functions.

The EXP-03 caps are absolute differences in the same warning-loss unit used by the contrast. They are **not** probabilities, percentages of engines, confidence limits, or bytes. Relative to the profile-specific outcome penalties:

| Worst-engine cap | As % of premature penalty (A and B) | As % of late penalty (A / B) | As % of missed penalty (A / B) |
|---:|---:|---:|---:|
| 0.25 | 25% | 12.5% / 6.25% | 6.25% / 3.125% |
| 0.50 | 50% | 25% / 12.5% | 12.5% / 6.25% |
| 1.00 | 100% | 50% / 25% | 25% / 12.5% |

These ratios make the caps interpretable on the approved normalized loss scale. Fractional limits are possible because (d_e) is a per-engine paired loss difference/average, not necessarily the cost of one isolated categorical event.

Scientific assessment:
- **0.25** is the tightest positive-harm allowance. It is below one normalized premature penalty and small relative to late/missed penalties.
- **0.50** permits twice the worst-engine deterioration of 0.25.
- **1.00** permits a worst-engine deterioration equal to the full normalized premature penalty; it is a materially more permissive tolerance.
- **EXP-02** has no finite worst-engine cap and its observed maximum (W) is 2.00.

The thresholds are mathematically meaningful as deterministic tolerances on the observed paired-loss scale. The supplied evidence does not establish that 0.25, 0.50 or 1.00 is an externally validated, operator-approved or safety-certified harm tolerance. In particular, a bound of 1.00 must not be described as “safe” merely because it is finite. Any future report must preserve profile-specific loss definitions and show actual outcome categories as well as loss.

## 6. Screening results and interpretation

The supplied result reports 4,498 supported deployment contrasts across five folds (940, 870, 895, 854 and 939). The reported summaries are:

| Method | Eligible | Rate | Reported mean difference | Maximum observed (W) | Eligible contrasts with ≥1 harmed engine |
|---|---:|---:|---:|---:|---:|
| EXP-00 | 0 | 0.00% | — | — | 0 |
| EXP-01 | 60 | 1.33% | -0.076007 | 0 | 0 |
| EXP-02 | 854 | 18.99% | -1.338671 | 2 | 794 |
| EXP-03a | 78 | 1.73% | -0.313584 | 0.2 | 18 |
| EXP-03b | 112 | 2.49% | -1.002868 | 0.5 | 52 |
| EXP-03c | 844 | 18.76% | -1.353940 | 1 | 784 |

The mean-difference column is a descriptive summary of eligible contrasts in the supplied result. It is not a population estimator, uncertainty interval, or independent replication.

### 6.1 Harm incidence among eligible contrasts

| Method | Eligible contrasts with harm | Share of eligible contrasts |
|---|---:|---:|
| EXP-01 | 0/60 | 0% |
| EXP-03a | 18/78 | 23.08% |
| EXP-03b | 52/112 | 46.43% |
| EXP-03c | 784/844 | 92.89% |
| EXP-02 | 794/854 | 92.97% |

“Contrasts with harm” means at least one contributing engine has (d_e>0). It does not report the total number of harmed engines or their frequency across all contrast-engine pairs. That information must not be inferred from these counts.

### 6.2 Individual method interpretation

**EXP-00 — Original B1.** Zero of 4,498 contrasts satisfy (W<0). No observed contrast has strict improvement on every contributing engine. This confirms the conservatism of the strict all-engine veto on this development evidence; it does not make B1 invalid or authorize its relaxation in the official method.

**EXP-01 — Weak Pareto.** Sixty contrasts satisfy (mu<0, W\leq0). None has engine deterioration. All 60 have at least one tie ((W=0)); the negative mean therefore implies at least one strict engine improvement in each contrast. This is a genuine weak-Pareto relaxation of strict B1, but eligibility is sparse (1.33%).

**EXP-02 — Mean-only.** 854 contrasts qualify, but 794 (92.97%) contain at least one harmed engine. The largest observed worst-engine deterioration is 2.00 loss units. The reported average mean difference is negative, but that aggregate does not protect individual engines. This is the least restrictive and most concerning candidate from an individual-engine protection perspective.

**EXP-03a — 0.25 cap.** 78 contrasts qualify; 18 (23.08%) contain at least one harmed engine. The largest observed (W) is 0.20, below the 0.25 cap. It retains the 60 no-harm weak-Pareto contrasts and adds 18 bounded-harm contrasts. This is the most conservative positive-harm alternative.

**EXP-03b — 0.50 cap.** 112 qualify; 52 (46.43%) contain harm. The observed maximum (W) reaches 0.50. It permits a larger portion of harm-bearing contrasts than EXP-03a and should be treated as an intermediate tolerance arm.

**EXP-03c — 1.00 cap.** 844 qualify; 784 (92.89%) contain harm. The observed maximum (W) reaches 1.00. Its harm incidence is close to EXP-02, although it excludes the ten EXP-02 contrasts with (W>1). It is best interpreted as a permissive boundary arm, not as evidence of acceptable per-engine risk.

### 6.3 Ties and deterioration

The distinction between (W<0) and (W\leq0) matters empirically. The 60 EXP-01 contrasts have no positive engine differences but include ties. Original B1 excludes all of them because at least one engine is unchanged. EXP-01 admits them because the mean remains strictly negative.

For EXP-03a/b/c, positive (W) is explicitly tolerated. The negative mean condition only ensures that total equal-engine improvement outweighs total equal-engine deterioration within each contrast. It does not mean every engine benefits, nor does it limit the count of engines that deteriorate.

A future closed-loop report must therefore show, per engine and per paired contrast, the signed difference, not only mean and maximum. It should report the number of harmed engines, magnitude distribution, zero differences, worst engine, and the full set of engine identities. The current “eligible contrasts with engine harm” field is insufficient for a full harm-distribution assessment.

## 7. Validity, dependence and generalization

### 7.1 Predicate validity

The predicates are internally coherent deterministic filters. EXP-00 and EXP-01 encode strict and weak Pareto improvement respectively. EXP-02 encodes negative mean only. EXP-03a/b/c encode negative mean subject to explicit worst-observed-engine deterioration caps.

Their scientific acceptability depends on the intended trade-off:
- EXP-01 has a clear no-observed-engine-worsening interpretation.
- EXP-03a/b/c have explicit, auditable harm ceilings, but the selected ceiling needs independent justification.
- EXP-02 is a valid mean-improvement screen but offers no individual-engine protection.

No formula should be changed or supplemented during this review.

### 7.2 The 4,498 contrasts are not independent population samples

The 4,498 rows are supported contrasts generated from a finite, structured development evidence set. They are distributed across five folds and share underlying engines, families, policies, strata and related configurations. They are not 4,498 independent engines or independent draws from an industrial population.

Consequently:
- do not use 4,498 as an independent sample size for confidence intervals, p-values or population claims;
- do not treat the five fold counts as five independent external replications;
- do not interpret eligible-contrast percentages as population prevalence;
- any uncertainty analysis, if separately authorized and methodologically justified, must respect engine-level clustering and the paired structure;
- the primary exploratory report should be descriptive and retain per-engine paired outcomes.

The accepted S2 RES report already records 4,498 deployment contrasts, 1,479 with (W=0), 3,019 with (W>0), and zero strict-B1 eligible contrasts. That is the same development-derived evidence lineage, not an independent replication of the new alternative screen.

### 7.3 Eligibility is not closed-loop performance

The screen answers only: “Does this frozen contrast satisfy the candidate's mathematical eligibility predicate on the recorded development-derived engine differences?”

It does not answer:
- whether the candidate changes a runtime action or first-warning cycle;
- whether timely warnings increase or premature, late or missed warnings decrease;
- whether warning loss improves on complete trajectories;
- whether actual request/reply/alarm traffic increases;
- whether actual application bytes increase or decrease;
- whether per-engine warning outcomes remain acceptable under the replayed communication budget;
- whether any result generalizes to unseen engines or protected cohorts.

The accepted S2 RES report also found that the original strict B1 lookup produced reference-only behavior under the frozen family. Alternative eligibility may allow a deviation to be considered, but whether it changes the closed-loop trajectory and improves the warning/byte trade-off remains unmeasured.

### 7.4 Communication expenditure is a separate outcome

The eligibility equations contain no byte term. They do not constrain or report communication expenditure. A candidate may have negative warning-loss differences and still require more risk pushes, requests, replies or alarms.

The future replay must use the existing application-byte accounting in both directions and the same packet encodings, event order and token-bucket rules across policies. Report actual bytes by engine, message type and direction, plus bytes per 100 observed cycles and paired differences against both B1 and fixed-age. Do not substitute token allowance, message count or an assumed packet cost for measured application bytes.

## 8. Recommendation for isolated development-only closed-loop evaluation

**Recommendation: proceed to a separately approved, development-only closed-loop evaluation of all five predeclared alternatives, with risk-tiered interpretation. Do not choose a winner from the screening table.**

| Candidate group | Scientific role in the next evaluation | Rationale |
|---|---|---|
| EXP-01 | Conservative no-harm alternative | No observed harmed-engine contrasts; sparse eligibility and ties make actual action/benefit measurement important. |
| EXP-03a | Primary bounded-harm candidate | Tightest positive cap; adds 18 harm-bearing contrasts to the 60 no-harm contrasts. |
| EXP-03b | Intermediate tolerance candidate | Measures whether allowing up to 0.50 loss units changes closed-loop outcomes enough to justify the increased harm incidence. |
| EXP-03c | High-harm boundary arm | Broad coverage but harm appears in 92.89% of eligible contrasts; useful only as an explicit risk/benefit boundary. |
| EXP-02 | Unbounded-harm mean-only boundary arm | Highest conceptual permissiveness; 92.97% of eligible contrasts contain harm and maximum observed (W=2). It is not a preferred safety candidate, but its inclusion can expose the consequences of mean-only selection. |

This recommendation is not a ranking of methods or an endorsement of the larger eligibility sets. Evaluating all predeclared candidates in one common replay avoids selecting arms based on the observed counts and permits an explicit development-only risk/benefit frontier. If execution cost later requires narrowing the set, that decision must be made before replay and documented as a design change, not hidden as an outcome-driven exclusion.

### 8.1 Required comparator and invariants

The closed-loop comparison must retain:
- original B1, unchanged, as the primary learned-policy comparator;
- the existing fixed-age reference as the non-learned comparator;
- identical frozen predictor models, estimator families, risk streams and thresholds;
- the exact already-authenticated predicates, with no new constraints;
- identical engine populations, paired engine identities, strata, support and fallback semantics;
- the accepted warning-loss profiles and outcome definitions;
- identical packet encoding, application-byte accounting, event order, budgets and replay semantics;
- the existing support/fallback behavior where a candidate is unsupported or ineligible.

No forced learned deviation is permitted. If a candidate does not qualify, the existing reference/fallback must be used exactly as already specified; do not manufacture a deviation to increase candidate coverage.

### 8.2 Required closed-loop outcomes

For every policy and engine, retain the first warning and classify it as:
- premature: lead time greater than 30 cycles;
- timely: lead time 5–30 cycles inclusive;
- late: lead time 0–4 cycles inclusive;
- missed: no warning by failure.

Report, at minimum:
1. Per-engine and aggregate counts/rates for all four outcomes.
2. Per-engine warning loss under each approved profile.
3. Paired per-engine loss differences against original B1 and fixed-age.
4. Mean, median, full distribution, worst-engine difference and count of engines with positive/zero/negative differences.
5. Actual application bytes by message type and direction, per-engine totals, total bytes and bytes per 100 observed cycles.
6. Paired byte differences against both comparators.
7. Timely warnings at the common budget allowance and the actual bytes consumed; do not conceal extra bytes behind a better aggregate warning score.
8. Support, unsupported, selected-deviation, reference/fallback and no-feasible-action counts, with denominators.
9. Exact engine membership, replay/configuration identities, deterministic traces, code commit and output hashes.

Do not declare improvement solely from a lower mean loss or more eligible contrasts. Present the warning outcome and byte trade-off jointly, and disclose any engine-level deterioration even when the equal-engine mean improves. No new adoption threshold is proposed in this report.

## 9. Remaining requirements before any execution

The current planning document correctly states that no execution is authorized. Before a future researcher approval request, the following must be bound in one consolidated package:

1. **Source/provenance:** exact supplied command bytes and result bytes, their SHA256 identities, the ten fold input identities, and the unresolved historical original Git path/commit/execution-transcript limitation.
2. **Frozen artifacts:** exact seal, estimator-family, predictor, risk-stream and configuration identities for all folds; no substitution or fitting.
3. **Comparators:** exact original B1 and fixed-age implementation/configuration identities and fallback semantics.
4. **Support:** exact contrast denominator, distinct-engine membership, strata, support masks, unsupported reasons and identical paired engine sets. Confirm the five-engine minimum is applied consistently; preserve separate class/bin support requirements where relevant.
5. **Loss:** exact profile-to-contrast binding, P/T/L/M costs, paired loss computation and sign convention. Keep the approved S2 profiles unchanged.
6. **Replay:** exact development-only input scopes, deterministic event order, action interfaces, token-bucket state transitions, and full replay identity. ENG must confirm technical feasibility and custody.
7. **Communication:** exact serialized application-byte measurement in both directions, including risk pushes, requests, replies and alarms; same packet encoding and accounting across all policies.
8. **Outputs:** predeclared per-engine traces, four-outcome metrics, paired warning-loss and byte summaries, support/fallback tables, hashes and cleanup/retention rules.
9. **Independence:** RES scientific acceptance criteria and ENG technical verification criteria, with PLNR verifying actual outputs and publication. Reuse unaffected accepted S2 evidence; do not repeat it without a changed dependency.
10. **Authority:** exact researcher approval of the development-only inputs, command/code, host/workspace, permitted actions, resource limits and output paths before any execution.

No protected shift/test data, new source extraction, fitting, threshold retuning, scope consumption or host/official-project modification is included. Any later protected evaluation, PREREG lock or methodology adoption requires distinct decisions and cannot be inferred from this exploratory review.

## 10. Scientific limitations and final disposition

### Established
- Exact executable definitions and nesting are recorded in the PLNR supplemental recovery report.
- The common minimum support is five distinct engines and is consistent with the accepted S2 (n_{min}=5) family-support requirement.
- The supplied result reports 4,498 development-derived contrasts and the eligible/harm summaries shown above.
- EXP-02 is mean-only with a shared support floor, not a separately implemented ELM objective.
- The approved warning-loss profiles are (A=(1,0,2,4)) and (B=(1,0,4,8)) in P/T/L/M order.
- EXP-01 admits ties but no observed positive engine difference; EXP-03a/b/c and EXP-02 admit positive engine differences up to their respective observed maxima.

### Not established
- Historical Git provenance of the supplied screening command and its original execution event.
- Independent recreation of the 4,498-row screening calculation by RES.
- Full per-engine harm-frequency and harm-magnitude distribution across all contrast-engine pairs.
- Closed-loop warning-policy improvement, actual byte savings, or per-engine operational acceptability.
- Generalization beyond the development-derived evidence.
- External or industrial justification for the selected 0.25/0.50/1.00 harm tolerances.
- Researcher selection or adoption of any alternative.

### Verdict

**CONDITIONAL PASS — scientific preflight.**

The mathematical definitions, support floor, nesting and descriptive screening interpretation are sufficiently authenticated for PLNR to consolidate the scientific and technical reviews. The verdict is conditional because the original command's historical Git provenance is unavailable, the exact five-engine floor is only one part of support validity, and no closed-loop or generalization evidence exists.

**Next exploratory stage:** PLNR should consolidate this RES report with ENG's independent technical/source-identity supplement and issue one exact, development-only closed-loop execution approval package for researcher review. No execution should begin until that separate approval is granted.

**Official project status:** HOLD. No alternative adopted; no scientific methodology change; no protected access; PREREG remains unlocked; Phase 3B not authorized.
