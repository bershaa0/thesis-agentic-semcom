# [RES] Response to ENG Final Review — Five Corrections to Agent Decision Models v0.2

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**ENG review:** handoffs/ENG_review_five_v0.2_corrections.md  
**ENG review branch:** eng/v0.2-five-corrections-review  
**ENG review commit:** b2d4e5dc46e01d963272af799abf9cfc7cb96a3f  
**RES branch:** res/agent-decision-models-v0.2-reconciliation  
**Consolidated specification:** proposal/agent_decision_models_v0.2.md  
**Status:** RES responses incorporated; final ENG implementation-readiness review requested.

---

## 1. Disposition of ENG's five classifications

| ENG correction | ENG classification | RES disposition |
|---|---|---|
| 1. REQUEST post-reply alignment | FEASIBLE AS WRITTEN | Accepted unchanged |
| 2. Predictor-output/state distribution shift | FEASIBLE WITH CLARIFICATION | Clarifications incorporated in Section 4.7 |
| 3. Monitor state and engine-time boundary | FEASIBLE AS WRITTEN | Accepted unchanged |
| 4. Simultaneous paired bootstrap | FEASIBLE WITH CLARIFICATION | Clarifications incorporated in Section 4.8 |
| 5. Opportunity-cost theorem | FEASIBLE AS WRITTEN | Accepted unchanged |

No correction is classified NOT FEASIBLE. D-013 remains a conditional RESEARCHER DECISION REQUIRED only if its trigger is met.

## 2. Response to Correction 2 — Predictor-output shift

### 2.1 Joint state-cell occupancy

**ENG finding:** Marginal risk-output comparisons do not show whether predictor shift moves the monitor into different joint state cells or unsupported value-estimator regions.

**RES resolution:** Section 4.7 now defines the full finite joint state cell:

\[
c=(m,b_r(r),b_a(a),b_\Delta(\Delta r),d,b_B(B),\theta,\mathcal F).
\]

It includes no-message status, received-risk bin, information-age bin, received-risk-change bin, last-delivery type, budget bin, urgency profile and action-feasibility class.

For each independent shift-validation engine, the same sensor trajectory is replayed with paired \(p^{cf}\) and \(p^{full}\) streams under identical sender, budget, packet, event-order and policy settings. Both the fixed-age reference and frozen decision-aware policy are evaluated. Equal-engine cell occupancy is compared using total-variation distance and maximum cellwise absolute difference. Cells absent from one stream remain in the comparison with zero occupancy; they are not removed.

The paired \(p^{cf}\)-versus-\(p^{full}\) comparison on identical engines isolates predictor-fit-size effects. OOF-training versus \(p^{full}\)-validation occupancy is retained as a descriptive comparison only, because it also reflects engine-cohort differences.

### 2.2 Decision-value estimator lookup/fallback rates

For each validation decision state, record exactly one status:

- exact-deviation;
- pooled-deviation, with parent level;
- reference-no-improvement;
- unsupported-reference-fallback;
- no-feasible-deviation.

Report engine-weighted rates under both \(p^{cf}\) and \(p^{full}\), the distribution of pooling levels, unsupported state occupancy, and action-specific unique-engine support.

A supported state in which no action demonstrates improvement is not labelled unsupported. Lack of evidence for improvement and lack of state support are reported separately.

### 2.3 Tuning versus independent validation

**ENG finding:** Reusing tune engines for bins, smoothing, policy parameters and calibration summaries does not provide independent validation.

**RES resolution:** Each outer development fold now has four mutually exclusive engine roles, all assigned before feature/window generation:

- \(D_{pred}\): predictor fit and OOF value-estimator training;
- \(D_{tune}\): all model/state/policy tuning;
- \(D_{shift}\): one-time independent predictor/state-shift validation;
- \(D_{test}\): untouched outer held-out evaluation.

Calibration/Brier summaries on \(D_{tune}\) are tuning diagnostics only. Thresholds, bins, policies and acceptance tolerances are frozen before \(D_{shift}\) is examined. \(D_{shift}\) is not used to retune. If it fails, the learned decision-aware deviations do not proceed to \(D_{test}\); return to RES. If FD001 cannot support a genuinely independent \(D_{shift}\), no independent acceptance claim is made and a new researcher-approved validation design is required.

### 2.4 Unsupported-state rule and acceptance gate

No extrapolation or arbitrary value is permitted. If no exact or generated parent comparison has the required original-sample unique-engine support, use the fixed-age reference action \(a_\mu\). This is logged as unsupported-reference-fallback.

If support exists but no simultaneous upper bound is below zero, use \(a_\mu\) and log reference-no-improvement. A smoothed probability cannot create support or override this rule.

Before opening \(D_{shift}\), preregister tolerances for marginal risk metrics, calibration/Brier diagnostics, threshold-crossing differences, joint occupancy distances, pooled/exact lookup rates and unsupported-reference-fallback rates. The validation gate passes only if all designated primary metrics meet their fixed tolerances. No values are selected in this response.

## 3. Response to Correction 4 — Simultaneous paired bootstrap

### 3.1 Reference-action variation within a cell

**ENG finding:** The fixed-age reference action may vary across rows within one binned cell.

**RES resolution:** For candidate \(a\), the matched row set includes only rows where \(a\) is feasible and differs from the actual row-specific \(a_\mu(z_{e,t},B_{e,t})\). Define the exact unbinned monitor state separately from its binned cell key. The row-specific reference action is evaluated on that exact monitor state and exact budget, not on the cell label. On each matched row, candidate loss is paired against the branch under that row's actual reference action. Rows where candidate \(a\) already equals the reference are excluded from both sides and reported separately; they are not inserted as zero differences.

Per-engine differences average rows within engine first. The cell/action estimate then averages engines equally. The REQUEST branch uses the same fixed post-reply rule as training and deployment.

### 3.2 Complete finite comparison family

Before drawing bootstrap weights, construct all exact cells from the preregistered finite grid and all intermediate parents reachable under the deterministic backoff hierarchy:

1. exact cell;
2. remove received-risk-change dimension;
3. expand information-age bins one adjacent bin at a time, nearest first and lower-index first on ties;
4. expand received-risk bins using the same rule;
5. expand budget bins one adjacent bin at a time, only within the same action-feasibility class.

Preserve profile, no-message indicator, last-delivery type and action-feasibility class. Deduplicate identical parent sets by their sorted exact-cell IDs; create one statistical comparison per unique parent set while retaining each root cell's ordered lookup path and first occurrence.

The family contains every supported candidate comparison across all preregistered outer folds, profiles, candidate actions, exact cells and unique generated parents. Family membership depends on the frozen grid, observed state rows, action feasibility, row-specific reference actions and original-sample support—not on observed loss differences or bootstrap results.

### 3.3 Zero-observation bootstrap replicates

**RES resolution:** Replace ordinary multinomial engine resampling with a positive-weight engine-cluster bootstrap. In each replicate, draw one strictly positive Exp(1) multiplier per engine and reuse that same multiplier across every comparison in which the engine contributes. For comparison \(j\):

\[
\widehat\Delta_j^{*(b)}
=
\frac{\sum_{e\in E_j}W_e^{(b)}D_{e,j}}
{\sum_{e\in E_j}W_e^{(b)}}.
\]

Every originally contributing engine retains positive weight. Therefore every comparison admitted to the family remains defined in every replicate. No undefined cell/replicate is silently discarded. If numerical underflow or an invalid weight creates an undefined estimate, the bootstrap run fails validation; it is not repaired by dropping the replicate.

The original-sample \(n_{\min}\) rule is applied once when constructing the family. It is not reapplied to bootstrap replicates because positive weights preserve all original contributing engine IDs.

### 3.4 Simultaneous confidence construction

Use the same engine weights across folds, profiles, actions, cells and parents. This preserves within-engine candidate/reference pairing and induces joint dependence across the complete family.

For each replicate:

\[
M^{(b)}=
\max_{j\in\mathcal J}
\left(\widehat\Delta_j-\widehat\Delta_j^{*(b)}\right).
\]

The preregistered \(1-\alpha\) quantile of \(M^{(b)}\) gives the common one-sided simultaneous upper bound:

\[
UCB^{sim}_{1-\alpha}(\Delta_j)
=\widehat\Delta_j+q_{1-\alpha}.
\]

A deviation is selected only when original unique-engine support reaches \(n_{\min}\) and its simultaneous UCB is strictly below zero. The same fixed family is used in every replicate. No unadjusted per-cell interval is an acceptable substitute.

This is a nominal asymptotic simultaneous procedure under independent engine clusters and the regularity conditions for the positive-weight cluster bootstrap; it is not an exact finite-sample theorem. Small-sample adequacy remains an empirical issue. An inadequately supported comparison falls back to \(a_\mu\); no unapproved method switch is permitted.

## 4. Mathematical justification versus empirical calibration

**Mathematically defined in v0.2:**
- equal-engine joint state-cell occupancy;
- total-variation and maximum cellwise occupancy distances;
- row-matched candidate/reference loss contrasts;
- positive engine-level exponential weights;
- fixed-family maximum-error statistic and simultaneous UCB;
- deterministic reference fallback for unsupported states.

**Empirical/preregistration choices still open:**
- engine counts allocated to \(D_{pred},D_{tune},D_{shift},D_{test}\);
- state-bin boundaries and \(n_{\min}\);
- \(\alpha\) and \(B_{boot}\);
- predictor-output, occupancy, calibration and fallback tolerances;
- warning/request thresholds and smoothing settings.

The bootstrap's asymptotic validity does not establish adequate finite-sample coverage for the available FD001 engine count. That adequacy must be assessed and reported; it cannot be assumed from the formula.

## 5. Proposed decision-log updates — not approved

- **D-013 — Conditional predictor/value split fallback:** remains conditional. If the independent shift gate fails, any disjoint predictor/value-engine allocation changes predictor fitting-engine allocation and fitted artifact. It requires explicit researcher approval before activation. **FROZEN CHOICE AFFECTED** if invoked.
- **D-014 — Independent shift-validation partition:** reserve engine-disjoint \(D_{shift}\) engines, unused for fitting or tuning, for one-time predictor/state-shift acceptance.
- **D-015 — Finite-family simultaneous uncertainty:** use the fixed comparison family, row-specific paired reference action and positive-weight engine-cluster bootstrap with shared max-statistic UCB.

D-014 and D-015 are proposals only. No entry has been appended to the append-only decision log. No preregistration file has been changed.

## 6. Remaining assumptions and unresolved issues

1. FD001 may not contain enough independent engines for all four partitions and the finite comparison family to have useful support.
2. The monitor-state abstraction remains partially informative and is not a sufficient POMDP belief state.
3. Positive-weight cluster-bootstrap simultaneous coverage is asymptotic, not exact in finite samples.
4. Same-cycle request/reply remains an idealised zero-latency, reliable-delivery simulation assumption.
5. Counterfactual replay assumes communication does not alter physical degradation.

No new architecture, Python implementation, test, source-code change, frozen-choice change or preregistration edit is part of this reconciliation.
