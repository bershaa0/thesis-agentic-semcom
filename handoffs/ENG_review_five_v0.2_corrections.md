# [ENG] Independent Feasibility Review — Five Targeted Corrections to Agent Decision Models v0.2

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Specification reviewed:** proposal/agent_decision_models_v0.2.md  
**RES branch:** res/agent-decision-models-v0.2-reconciliation  
**RES review baseline:** 2d0171bc153814c5ba7825b776eeffe0a10455a0  
**Reviewer:** [ENG] Engineering & Experiments  
**Review date:** 2026-11-30  
**Status:** Five corrections reviewed; two require bounded clarification; researcher approval and preregistration remain pending.

---

## 1. Executive verdict

**The five targeted corrections are feasible in principle. No correction requires rejecting or redesigning the two-agent architecture.**

RES has materially improved v0.2 since the previous ENG review. In particular:

- REQUEST-branch training and deployment now use the same fixed post-reply threshold rule.
- Predictor-output shift is treated as an explicit validation problem, with a conditional disjoint-fit fallback and a clear frozen-choice warning.
- The monitor state now explicitly excludes absolute engine time and lifetime proxies.
- State/action deviations are accepted only with unique-engine support and a simultaneous paired engine-bootstrap upper confidence bound.
- The budget-debit effect is correctly distinguished from the nonnegative opportunity cost of an exact optimal value function.

### 1.1 Classification summary

| Correction | Classification | ENG conclusion |
|---|---|---|
| 1. Post-reply target/deployment alignment | **FEASIBLE AS WRITTEN** | The fixed post-reply rule is deterministic and identical in training and deployment. |
| 2. Predictor-output shift validation and conditional fallback | **FEASIBLE WITH CLARIFICATION** | The paired probe is sound in principle; state-occupancy diagnostics and tune-set reuse need tighter specification. |
| 3. Monitor state and engine-time definition | **FEASIBLE AS WRITTEN** | The observable state and leakage boundary are explicit; the state remains intentionally approximate. |
| 4. Simultaneous paired-bootstrap support/backoff | **FEASIBLE WITH CLARIFICATION** | The max-statistic approach is appropriate, but empty bootstrap cells and within-cell reference-action variation need deterministic handling. |
| 5. Opportunity-cost theorem correction | **FEASIBLE AS WRITTEN** | The policy-conditional effect is correctly signed; the optimal-value monotonicity theorem is now properly qualified. |

**Overall:** 3 FEASIBLE AS WRITTEN; 2 FEASIBLE WITH CLARIFICATION; 0 NOT FEASIBLE.

The conditional D-013 fallback is a **RESEARCHER DECISION REQUIRED only if its preregistered trigger is met**. It is not activated by the current primary procedure.

---

## 2. Correction 1 — REQUEST target/deployment alignment

**Classification: FEASIBLE AS WRITTEN.**

### What RES corrected

Section 4.5 now defines one fixed post-reply rule:

\[
\pi^{post}_\theta(z^+,b^+)=
\begin{cases}
WARN,&r^+\geq\tau_\theta\text{ and }c_A\leq b^+,\\
WAIT,&\text{otherwise.}
\end{cases}
\]

The same rule is used:
- when generating every development REQUEST counterfactual;
- in the deployed decision-aware monitor after a successful reply;
- in the REQUEST branch's continuation-value calculation;
- in the request-effect diagnostic.

Cross-fitted value estimates no longer select fold-specific post-reply actions.

### ENG assessment

This resolves the training/deployment mismatch identified in the previous review. The branch target now corresponds to the same post-reply behaviour that will be executed on held-out engines.

It also simplifies implementation: after a request/reply transaction, the monitor applies a deterministic threshold-and-affordability test exactly once. The decision-value estimator is responsible for the pre-request choice, not a second learned decision immediately after the reply.

This is a deliberate restriction of the policy class, but it is coherent with the stated one-step improvement design. It does not claim global POMDP optimality.

### Implementation contract

CDX should implement one shared post-reply function and call that same function from:
1. offline REQUEST-branch generation;
2. held-out replay;
3. request-effect diagnostics.

The warning threshold, profile mapping, alarm cost and budget check must be supplied from the same frozen configuration artifact. No separate training-only or deployment-only implementation should exist.

**No further correction is required for this item.** The profile-specific versus shared threshold remains a preregistration choice, not an engineering defect.

---

## 3. Correction 2 — Predictor-output shift validation and conditional fallback

**Classification: FEASIBLE WITH CLARIFICATION.**

### What RES corrected

Section 4.7 now recognises that cross-fitted predictors used to generate value-table training inputs are trained on fewer engines than the final predictor used at held-out inference.

RES proposes:
- an independent inner tune-engine probe;
- \(p^{full}\), produced by the final fold predictor;
- \(p^{cf}\), produced by the fold predictor assigned using the same deterministic fold-assignment rule as training OOF predictions;
- paired comparison of \(p^{cf}\) and \(p^{full}\) on identical tune-engine cycle rows;
- engine-weighted distribution summaries, KS and Wasserstein-1 distances, warning-threshold crossing rates, calibration/Brier summaries and engine-clustered uncertainty intervals;
- practical tolerances fixed in preregistration;
- a conditional return to RES if the tolerances fail.

The proposed engine-disjoint predictor-fit/value-estimator-fit alternative is explicitly marked **FROZEN CHOICE AFFECTED** and requires researcher approval and proposed D-013 before adoption.

### ENG assessment

The paired \(p^{cf}\)-versus-\(p^{full}\) comparison on the same tune-engine rows is the correct core diagnostic. It isolates the effect of using a predictor trained on a smaller engine subset from differences in the underlying tune-engine sensor trajectories.

The OOF-training-output versus \(p^{full}\)-tune-output comparison is also useful as a combined training/deployment distribution check, although it can reflect both model-fit and engine-cohort differences.

The conditional disjoint-fit fallback is conceptually valid: one frozen predictor artifact generates value-estimator training inputs on separate engines and is then used on held-out engines. It would reduce the predictor-fit sample and change the fitted predictor artifact, so RES is correct to flag the frozen-choice impact.

### Clarifications required

**A. Compare the actual value-estimator state distribution, not only marginal risk outputs.**

The value estimator uses risk, information age, risk change, budget, last-delivery type and action-feasibility class. The proposed diagnostics focus mainly on marginal \(p\) distributions and threshold crossing rates.

Add tune-engine diagnostics for:
- the distribution of received-risk-change values and bins;
- joint occupancy of the preregistered risk/risk-change state cells;
- action-feasibility-class occupancy;
- exact-cell, pooled-cell and fixed-age-fallback rates under OOF-like versus final-predictor inputs;
- action-specific unique-engine support after applying the state abstraction.

The purpose is not to demand identical distributions. It is to detect whether predictor-output differences move the final predictor's states into unsupported or materially different value-table regions.

**B. Clarify tune-set reuse.**

The tune engines are also used for state-bin selection, smoothing/backoff, support and uncertainty settings, reference-policy parameters and validation diagnostics. A Brier/calibration result on the same repeatedly used tune engines should not be presented as independent confirmatory validation.

Smallest compatible resolution:
- either reserve a separate development diagnostic subset for predictor calibration/acceptance; or
- explicitly label tune Brier/calibration summaries as tuning diagnostics, and ensure the distribution-shift acceptance rule itself is fixed before examining those results.

If warning thresholds are selected on the tune set, freeze them before calculating the threshold-crossing diagnostic, or reserve a separate probe subset for that diagnostic.

**C. Specify the conditional fallback allocation before it can be activated.**

If the shift criterion fails, RES must specify the outer-fold allocation among predictor-fit engines, value-estimator-fit engines, tune engines and held-out engines. The exact allocation and reduced predictor sample must be reviewed before the researcher approves D-013. No numerical allocation is selected by ENG.

### D-013 boundary

The current primary OOF procedure does not itself alter the frozen predictor choice. If the disjoint-fit fallback is invoked, the predictor fitting-engine allocation and resulting predictor artifact change.

Therefore:

**RESEARCHER DECISION REQUIRED — conditional only.** Do not activate D-013 automatically when a diagnostic fails. Return the evidence, proposed allocation and expected sample-size consequences to the researcher for explicit approval.

---

## 4. Correction 3 — Monitor state and engine-time definition

**Classification: FEASIBLE AS WRITTEN.**

### What RES corrected

Section 4.2 now defines the estimator state as:

\[
z_{e,t}=
(m_t,b_r(r_t),b_a(a_t),b_\Delta(\Delta r_t),
d_t,b_B(B_t),\theta,\mathcal F_t).
\]

It explicitly states:
- cycle index \(t\) is a replay coordinate;
- absolute engine cycle, engine ID, total engine length, failure cycle and lifetime percentage are excluded from the estimator state;
- information age is the only time-derived state feature;
- engine ID is used for clustering, pairing and bootstrap only;
- no-message, last-delivery type, urgency profile and action-feasibility class are retained during backoff.

### ENG assessment

This is an implementable and auditable information boundary. It prevents the value estimator from using a cycle-count-only lifetime proxy and keeps the model's decision inputs within the monitor's permitted semantic observations.

The distinction between replay coordinates and model features is important and is now explicit.

The state is not guaranteed to be Markov-sufficient. Two histories can share the same abstract state while having different unrepresented histories or latent degradation conditions. RES acknowledges that the abstraction is partial and relies on uncertainty safeguards and held-out evaluation. That is acceptable for this research design, provided the thesis does not describe the state as fully sufficient or the estimator as an exact POMDP belief state.

### Implementation contract

CDX must:
- retain cycle index for replay order and age computation;
- exclude cycle index and engine ID from the value-estimator feature key;
- use only the declared monitor-visible state fields;
- preserve the explicit no-message sentinel;
- log engine ID separately for grouping and paired resampling.

**No further correction is required for this item.** Adding absolute cycle or lifetime-derived features later would be a research-method change and must not be done as an implementation convenience.

---

## 5. Correction 4 — Simultaneous paired-bootstrap support and backoff

**Classification: FEASIBLE WITH CLARIFICATION.**

### What RES corrected

Section 4.8 now compares each candidate action with the fixed-age reference action using per-engine paired loss differences:

\[
D_{e,c,a}=
\frac{1}{N_{e,c,a}}
\sum_{t\in T_{e,c,a}}
\left[
\ell_\theta(Y^a_{e,t})
-\ell_\theta(Y^{a_\mu}_{e,t})
\right].
\]

The proposed paired cluster bootstrap resamples engine IDs, retains all rows and action branches for each sampled engine, and computes a simultaneous maximum estimation-error statistic across preregistered cells, candidate actions, profiles and backoff parents.

A candidate deviation is supported only if:

\[
|E_{c,a}|\geq n_{\min}
\quad\text{and}\quad
UCB^{sim}_{1-\alpha}(\Delta_{c,a,\theta})<0.
\]

The deterministic backoff order is specified. The reference action is used if no exact or pooled cell supports a deviation.

### ENG assessment

The statistical direction is appropriate:
- engine, not cycle, is the resampling unit;
- action branches are paired within engine;
- the reference and candidate use the same development starting states and future trajectory;
- the simultaneous max statistic addresses selection across the declared family of cells, actions, profiles and backoff levels;
- the acceptance rule requires evidence of improvement over the reference, not merely a lower point estimate.

This is more defensible than independent per-cell intervals or unadjusted action selection.

### Clarifications required

**A. Empty cells in bootstrap replicates.**

A global engine bootstrap can produce a replicate in which no resampled engine contributes to a rare cell/action pair. Its bootstrap estimate is then undefined. The current text does not define how that replicate enters the maximum statistic.

Specify a deterministic treatment before implementation. Options include a conservative rule that makes the affected candidate ineligible, or a suitable bootstrap construction that guarantees defined estimates while preserving the joint engine-level dependence. Do not silently drop undefined cell/replicate combinations, because doing so can make the simultaneous bound anti-conservative.

Also clarify whether bootstrap replicates with support below \(n_{\min}\), but nonzero support, still contribute a defined estimate to the max statistic. The original-sample \(n_{\min}\) eligibility test and the bootstrap calculation should not be conflated.

**B. Reference-action variation inside a binned cell.**

The reference action \(a_\mu(z,b)\) can depend on exact risk, age and balance, while the estimator pools observations into bins. If a bin contains rows for which the fixed-age reference action differs, the candidate action may equal the reference on some rows but be a genuine deviation on others.

Specify one of the following:
- align the relevant bin boundaries with the fixed-age policy's action boundaries; or
- define \(T_{e,c,a}\) and \(E_{c,a}\) only over rows where candidate \(a\) is feasible and differs from \(a_\mu(z,b)\), and calculate the paired reference loss on exactly those same rows.

This ensures that the estimated improvement refers to an actual policy deviation.

**C. Finite comparison family and computational implementation.**

The max statistic must operate over a fixed, finite, preregistered family of cells and generated backoff parents. Define the parent-cell enumeration and tie order in code-independent terms. The procedure may be computationally demanding, but it is not conceptually infeasible for FD001 if the state grid is kept finite and the paired engine contributions are cached/vectorised.

The specification already says that if the simultaneous procedure is computationally infeasible, ENG must propose a named family-wise alternative before approval. That safeguard is appropriate. Unadjusted per-cell intervals are not an acceptable substitute.

### Recommended minimum acceptance tests

1. A bootstrap replicate preserves paired candidate/reference branches for each sampled engine.
2. Duplicate engine draws retain their multiplicity.
3. No undefined cell estimate is silently omitted from the maximum statistic.
4. The comparison family is identical across bootstrap replicates.
5. The candidate/reference row set is identical within each paired difference.
6. Backoff is deterministic and never crosses profile, no-message, delivery-type or feasibility classes.
7. Unsupported cells always fall back to \(a_\mu\).

These clarifications do not invalidate the max-statistic method. They make its implementation reproducible and its simultaneous coverage defensible.

---

## 6. Correction 5 — Opportunity-cost theorem correction

**Classification: FEASIBLE AS WRITTEN.**

### What RES corrected

Section 6 now defines the policy-conditional quantities:

\[
IB^{ref}=V_0-V_{free},
\qquad
OC^{ref}=V_{paid}-V_{free},
\]

\[
NV^{ref}=IB^{ref}-OC^{ref}
=V_0-Q_{REQUEST}.
\]

It explicitly states that:
- \(OC^{ref}\) can be positive or negative under a fixed continuation;
- negative values must not be clipped or automatically treated as arithmetic errors;
- the policy-conditional information benefit can also be signed and is not canonical Bayesian EVSI;
- nonnegative opportunity cost is guaranteed only for an exact optimal value function over nested feasible-policy sets, where the decision-maker can ignore surplus resources.

### ENG assessment

This is mathematically correct.

For an exact optimal expected-loss value function, if \(b\) has at least all the feasible policies available at \(b-c\), then:

\[
V^*(z,b)\leq V^*(z,b-c),
\]

or equivalently:

\[
V^*(z,b-c)-V^*(z,b)\geq0.
\]

That theorem does not apply to a fixed, potentially non-optimal continuation that may automatically use additional tokens for actions that worsen warning loss.

The revised text now separates the optimal-value theorem from the actual fixed-policy estimand. It also retains the algebraic decomposition without imposing a false sign restriction.

### Implementation contract

- Preserve signed \(IB^{ref}\), \(OC^{ref}\) and \(NV^{ref}\).
- Do not clip negative values.
- Report engine-clustered uncertainty intervals.
- Do not label \(IB^{ref}\) canonical EVSI.
- Do not claim optimality for the fixed-age continuation or the repeated one-step decision-aware policy.

**No further correction is required for this item.**

---

## 7. Additional cross-correction consistency checks

The five corrections are mutually compatible at the specification level:

1. The fixed post-reply rule is used by the REQUEST target, deployed monitor and request-effect diagnostic.
2. Predictor-output shift is tested before accepting the OOF-trained value estimator for held-out inference.
3. The state key excludes absolute engine time while preserving the replay coordinate needed to construct age and outcomes.
4. The paired-bootstrap comparison evaluates deviations from the same fixed-age reference policy.
5. The signed budget-debit effect is consistent with the fixed-policy continuation and is not confused with an optimal-value opportunity cost.

The primary v0.2 procedure retains the five frozen methodological choices listed in Section 0.2. The conditional D-013 fallback is correctly identified as the exception that would alter predictor fitting-engine allocation if invoked.

### Scope boundary

The v0.2 document remains a scientific draft. The corrections do not approve:
- numerical loss weights or warning thresholds;
- state bins, smoothing or support cutoffs;
- bootstrap confidence level or replicate count;
- predictor-output acceptance tolerances;
- packet sizes, token rates or burst cap;
- D-005 through D-013;
- implementation or final held-out experiments.

Those matters remain subject to preregistration and researcher approval.

---

## 8. Final engineering decision

### Feasible as written
- Correction 1 — fixed post-reply target/deployment alignment.
- Correction 3 — monitor state and engine-time boundary.
- Correction 5 — signed budget-debit effect and correctly qualified optimal-value theorem.

### Feasible with clarification
- Correction 2 — predictor-output shift validation, joint state-support diagnostics and tune-set reuse.
- Correction 4 — simultaneous paired-bootstrap method, empty-cell handling and reference-action variation within bins.

### Not feasible
- None of the five corrections.

### Researcher decision required
- D-013 only if the preregistered predictor-output shift criterion fails and RES proposes the disjoint predictor/value-engine allocation.
- The numerical and methodological parameters remain subject to normal researcher approval and preregistration.

**Final verdict: CONDITIONALLY FEASIBLE.**

The five corrections resolve the substantive objections from the previous ENG review. Two bounded statistical/implementation details remain, but neither requires changing the architecture or the frozen predictor under the primary procedure.

ENG recommends that RES incorporate the clarifications in Sections 3 and 5, then submit the consolidated v0.2 specification for researcher approval. CDX should not begin implementation until that approval and the required preregistration are complete.

**Review boundary:** no Python implementation was written; no tests were run; no source files, frozen choices, decision-log entries or preregistration values were changed.
