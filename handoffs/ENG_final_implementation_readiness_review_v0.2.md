# [ENG] Independent Final Implementation-Readiness Review — Agent Decision Models v0.2

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Reviewed branch:** \`res/agent-decision-models-v0.2-reconciliation\`  
**Reviewed commit:** \`0f8c4bd4ad3b27c5604554aa2b171ae2cfe352bf\`  
**Specification:** \`proposal/agent_decision_models_v0.2.md\`  
**RES response:** \`handoffs/RES_response_to_ENG_five_v0.2_corrections.md\`  
**RES handoff:** \`handoffs/RES_to_ENG_final_agent_decision_models_v0.2.md\`  
**Reviewer:** [ENG] Engineering & Experiments  
**Review status:** Independent review completed; changes requested before implementation readiness.

---

## 1. Executive decision

**NOT READY FOR IMPLEMENTATION.**

The v0.2 architecture, communication protocol, token-bucket semantics, warning-loss definition, predictor/state-shift diagnostics, and positive-weight cluster-bootstrap construction are substantially implementable. No architectural redesign is recommended. No irreparable mathematical or engineering infeasibility was identified.

One material statistical issue remains in Section 4.8: the candidate-versus-reference paired comparisons pool rows across different row-specific reference actions. Consequently, different candidate actions can be estimated on different conditional populations, and the current rule for selecting the lowest estimated-loss deviation does not guarantee a like-for-like comparison. This must be corrected by adding the actual reference action as a comparison stratum and to the simultaneous family.

There are also required clarifications to the independent shift-validation acceptance rule and the interpretation of bootstrap uncertainty, a feasibility preflight for the small FD001 engine cohort, and researcher decisions on D-014/D-015 before implementation.

No Python, architecture, frozen decision, or preregistration change is authorised by this review.

## 2. Issue classification

| # | Topic | Classification | ENG assessment |
|---:|---|---|---|
| 1 | Frozen predictor and five frozen choices | FEASIBLE AS WRITTEN | The primary procedure preserves the single sensor predictor, target/window choices, engine-level split-before-windowing, serialized-byte accounting and common packet encoding. |
| 2 | Four-way data partition | FEASIBLE AS WRITTEN | The within-outer-fold separation of \(D_{pred},D_{tune},D_{shift},D_{test}\) is clear. Role rotation across outer folds is compatible with repeated CV if engine identity is retained for pooled clustering. |
| 3 | OOF predictor outputs and \(p^{cf}\)/\(p^{full}\) comparison | FEASIBLE AS WRITTEN | Paired predictions on identical \(D_{shift}\) sensor rows isolate the predictor-fit-size comparison, provided the mapping from each shift engine to a fold predictor is fixed and recorded. |
| 4 | Joint state-cell occupancy | FEASIBLE WITH CLARIFICATION | The full Cartesian grid, equal-engine occupancy, TV and maximum cellwise distance are appropriate. Define per-engine paired TV/\(D_{\max}\) explicitly and state how any replay with zero decision points is handled. |
| 5 | Predictor/state-shift acceptance gate | FEASIBLE WITH CLARIFICATION | Tolerances are correctly left to preregistration, but “meets tolerance” must be operationalised using a predeclared uncertainty-aware rule. A point estimate alone is not adequate for a small validation cohort. |
| 6 | Four-outcome estimator validation on \(D_{shift}\) | FEASIBLE WITH CLARIFICATION | Section 4.7 says to evaluate \(\widehat q_y\) on \(D_{shift}\), but the acceptance gate does not explicitly identify a proper four-class score/calibration diagnostic and its tolerance. Add a predeclared multiclass score (e.g. multiclass Brier score) and calibration summary, without selecting values here. |
| 7 | Outcome-table equal-engine estimator | FEASIBLE AS WRITTEN | The engine-first, row-second weighting is coherent for the stated engine-average estimand. Keep action feasibility and the four-outcome normalisation checks. |
| 8 | Unsupported-state and reference fallback | FEASIBLE AS WRITTEN | The distinction among unsupported fallback, reference-no-improvement and no-feasible-deviation is useful and implementable. Smoothing must not create support. |
| 9 | Reference-action variation within a binned cell | FEASIBLE WITH CLARIFICATION — BLOCKER | The current matched set excludes rows where candidate \(a\) equals the reference but still pools the remaining rows across different reference actions. Candidate actions can therefore be compared on different populations. Add the actual reference action \(r=a_\mu(x^M,B)\) to the comparison index and condition the matched rows on \(a_\mu=r\). |
| 10 | Selection among qualifying deviations | FEASIBLE WITH CLARIFICATION — BLOCKER | Select among candidate deviations only within the same \((k,\theta,c,r)\) stratum, using the most negative paired estimate \(\widehat\Delta_{k,\theta,c,r,a}\). Do not rank candidates using estimates averaged over different reference-action strata. |
| 11 | Positive-weight bootstrap and zero-cell handling | FEASIBLE AS WRITTEN | Strictly positive engine weights ensure that every comparison admitted to the original family remains defined in every replicate. Invalid numerical replicates must fail the run, not be discarded. |
| 12 | Shared engine weights and paired dependence | FEASIBLE AS WRITTEN | Reusing one engine multiplier across all comparisons preserves within-engine pairing and induces the intended shared dependence, conditional on the fixed comparison data and fitted artifacts. |
| 13 | Finite comparison family and simultaneous UCB | FEASIBLE WITH CLARIFICATION | After adding reference-action strata, include every supported \((k,\theta,c,r,a)\) comparison across exact cells and all unique generated parents. Keep family membership independent of observed loss differences. State the empirical quantile convention for reproducibility. |
| 14 | Bootstrap coverage interpretation | FEASIBLE WITH CLARIFICATION | The stated asymptotic claim is defensible for independent engine clusters under regularity conditions. Explicitly say that the interval is conditional on the frozen predictor artifacts, state grid, tuning choices and policy/continuation; it does not quantify the full uncertainty from refitting the predictor or retuning the pipeline. |
| 15 | Expected value of requesting information | FEASIBLE WITH CLARIFICATION | In Section 6, define \(V_0\) as the minimum over feasible no-request actions only: \(\min_{a\in\{WARN,WAIT\}\cap\mathcal F(z,b)}Q_\theta(z,b,a)\). WAIT remains available; an unaffordable WARN must not enter the minimum as if feasible. |
| 16 | Shared budget, byte accounting and event order | FEASIBLE AS WRITTEN | The rate-plus-burst interpretation, atomic request/reply debit, full-bucket initialisation, one-refill-per-cycle rule and common alarm accounting boundary are coherent. |
| 17 | Same-cycle push/request coordination and post-reply rule | FEASIBLE AS WRITTEN | The current-cycle push mask and single fixed post-reply rule are sufficiently specified for deterministic replay. |
| 18 | FD001 sample-size adequacy | RESEARCHER DECISION REQUIRED | The canonical FD001 training split has 100 engine trajectories. Four engine-disjoint roles within each outer development fold, plus a high-dimensional state/action comparison family, can leave very few independent engines per role and per supported comparison. No partition allocation or support feasibility result is yet supplied. |
| 19 | D-013 conditional fallback | RESEARCHER DECISION REQUIRED, IF TRIGGERED | D-013 remains conditional and unapproved. If the independent shift gate fails and the disjoint predictor/value-engine allocation is proposed, it changes the frozen predictor fitting allocation: **FROZEN CHOICE AFFECTED**. Stop and obtain explicit researcher approval before activation. |
| 20 | D-014 independent shift partition | RESEARCHER DECISION REQUIRED | D-014 is an essential proposed design choice for the primary independent-validation procedure. It is not approved by ENG. The researcher must approve the partition principle and the fold-specific allocation before preregistration/implementation. |
| 21 | D-015 simultaneous uncertainty rule | RESEARCHER DECISION REQUIRED | D-015 is an essential proposed inference choice. ENG confirms its mathematical feasibility subject to the reference-action stratification correction, but cannot approve it on the researcher's behalf. |
| 22 | Reproducibility and implementation trace | FEASIBLE WITH CLARIFICATION | In addition to the seed and \(B_{boot}\), preregister the RNG/weight-generation convention, empirical quantile definition, fold-to-\(p^{cf}\) assignment, parent-set canonicalisation and deterministic action-selection order. |

No item is classified NOT FEASIBLE. Items 9 and 10 are substantive statistical blockers, not reasons to change the architecture.

## 3. Required smallest compatible corrections

### 3.1 Condition paired comparisons on the actual reference action

Let \(r_{e,t}=a_\mu(x^M_{e,t},B_{e,t})\) be the reference action computed on the exact monitor-observable state and exact current balance.

Extend the comparison index from:

\[
j=(k,\theta,c,a)
\]

to:

\[
j=(k,\theta,c,r,a).
\]

For each engine, define:

\[
T_{e,j}=
\left\{t:
g(x^M_{e,t})\in c,\;
r_{e,t}=r,\;
a\in\mathcal F_{e,t},\;
a\ne r
\right\}.
\]

Calculate the per-engine paired loss difference on this matched set, then average engines equally as in the existing specification.

This makes the alternative actions in a given \((k,\theta,c,r)\) comparison share the same reference-action stratum. At a given runtime state, only candidates different from its actual reference action are considered. If multiple deviations qualify, choose the most negative paired estimate within that same stratum; use the existing deterministic tie rule for ties.

### 3.2 Extend the simultaneous family

Include every supported candidate/reference-action tuple:

\[
\mathcal J=
\{(k,\theta,c,r,a):
|E_{k,\theta,c,r,a}|\ge n_{\min},
\ T_{e,j}\ne\varnothing\text{ for at least one }e
\}.
\]

Use the existing shared positive engine multipliers and maximum statistic over this expanded, fixed family. No change to the positive-weight bootstrap mechanism is needed. The \(n_{\min}\) rule remains an original-sample support rule and is not reapplied to bootstrap replicates.

### 3.3 Make the shift gate uncertainty-aware and include value-estimator validation

Before opening \(D_{shift}\), preregister:
- each primary metric and its practical tolerance;
- the engine-clustered uncertainty procedure;
- an acceptance rule requiring the appropriate one-sided upper confidence bound (or upper bound on absolute deviation) to lie within its tolerance;
- a multiclass proper score and calibration diagnostic for the four-outcome \(\widehat q_y\) estimates on \(D_{shift}\);
- the rule for reporting a failed or underpowered gate.

No tolerance, confidence level or numerical parameter is selected by ENG here. \(D_{shift}\) remains one-time validation only and must not be used to retune.

### 3.4 Clarify conditional bootstrap inference and reproducibility

State that the simultaneous UCB is conditional on the frozen fitted predictor(s), OOF prediction construction, state bins, reference/post-reply rules, tuning decisions and fixed comparison family. It does not include full pipeline refitting uncertainty. This is acceptable for the specified conditional decision gate; broader pipeline uncertainty would require a separately approved method.

Preregister the empirical quantile convention and random-number generator/weight-generation convention. Retain the same engine multipliers across the entire expanded family.

### 3.5 Correct the feasible no-request value notation

Replace the Section 6 shorthand with:

\[
V_0(z,b)=
\min_{a\in\{WARN,WAIT\}\cap\mathcal F(z,b)}
Q_\theta(z,b,a).
\]

This prevents an unaffordable WARN action from entering the no-request benchmark.

## 4. FD001 sample-size and feasibility assessment

The standard FD001 training partition contains 100 engine trajectories. The four-way split is statistically clean in principle, but the available independent unit is the engine, not the cycle. Thousands of cycles do not create thousands of independent engine clusters.

The joint state grid includes risk, information age, risk change, delivery type, budget, urgency profile and feasibility class. Even with backoff, the number of potential comparisons can be large relative to the engine count.

Before locking the experiment, the researcher and RES should review a fold-specific feasibility table containing:

1. Number of unique engines assigned to \(D_{pred},D_{tune},D_{shift},D_{test}\).
2. Predictor training size for \(f^{full}\) and each fold predictor used for OOF/\(p^{cf}\) outputs.
3. Number of unique engines and matched rows per exact cell, parent, reference action and candidate action.
4. Number and proportion of decisions using exact deviations, pooled deviations, reference-no-improvement and unsupported-reference-fallback.
5. The resulting effective size of \(\mathcal J\), and whether any comparisons meet the preregistered \(n_{\min}\).
6. The uncertainty/precision attainable for the independent shift gate.

If the data cannot support a meaningful independent \(D_{shift}\) and useful decision-value support, do not weaken the gate after seeing results or count cycles as independent samples. Return to RES/researcher for a revised, explicitly approved validation design. The fixed-age fallback remains available, but extensive fallback means the learned policy has not demonstrated broad supported decision coverage.

ENG does not select partition sizes, \(n_{\min}\), bins, \(\alpha\), bootstrap repetitions or acceptance tolerances.

## 5. Frozen choices and approval boundaries

- The five frozen methodological choices in Section 0.2 are preserved by the primary v0.2 procedure.
- No new architecture is required.
- No source code, Python, tests or preregistration were changed by ENG.
- Historical v0.1 must remain unchanged.
- D-013 remains conditional and unapproved. If invoked, **FROZEN CHOICE AFFECTED** and explicit researcher approval is required.
- D-014 and D-015 remain proposed and unapproved. ENG's feasibility assessment is not researcher approval.
- D-005 through D-012 are also proposals in v0.2; the specification's overall approval boundary remains in force.
- [CDX] remains blocked until the statistical blocker is resolved, the researcher approves the required decisions and the preregistration is approved.

## 6. Final readiness statement

**READY FOR IMPLEMENTATION: NO.**

The smallest blocking correction is to condition paired candidate/reference comparisons and action selection on the actual reference action, and to include that stratum in the simultaneous family. The shift-gate acceptance rule, four-outcome estimator validation, conditional inference statement and feasible-action notation also require the clarifications above.

After RES incorporates these bounded corrections, the researcher approves D-014/D-015 and the required preregistration, and the fold-specific FD001 feasibility preflight demonstrates adequate support for the intended claims, ENG can conduct a short confirmation review and recommend implementation approval.

No change to the architecture or frozen research choices is requested.
