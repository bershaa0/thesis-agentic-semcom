# [ENG] Final Engineering Assessment — Agent Decision Models v0.2.1

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Specification:** \`proposal/agent_decision_models_v0.2.1.md\`  
**Specification branch:** \`res/agent-decision-models-v0.2-reconciliation\`  
**Specification commit reviewed:** \`c1862ed64ed1047157e45f009de99025dc496e3a\`  
**Handoff:** \`handoffs/RES_to_ENG_final_correction_cycle_v0.2.1.md\`  
**Review date:** 2026-11-30  
**Reviewer:** [ENG] Engineering & Experiments  
**Status:** Final bounded review; empirical FD001 preflight not executed; implementation remains blocked.

---

## 1. Final verdict

# NOT READY — SUBSTANTIVE BLOCKER REMAINS

The v0.2.1 specification resolves the six bounded review areas at the mathematical/specification level, with one important distinction: the sixth area is an empirical preflight requirement, not a mathematical correction. It cannot be completed from the current repository because the raw FD001 training file, a proposed four-role engine manifest and replay-derived support outputs are unavailable.

**Five findings are FEASIBLE AS WRITTEN. The sixth is RESEARCHER DECISION REQUIRED and remains an A-level implementation blocker until the empirical preflight and role-allocation approval are complete.**

No architecture redesign is recommended. No accepted architectural decision is reopened. No Python implementation or tests were run.

## 2. Classification of all six findings

| No. | Finding | Classification | Severity / status |
|---:|---|---|---|
| 1 | Reference-action stratification | **FEASIBLE AS WRITTEN** | No blocker |
| 2 | Predictor-shift validation | **FEASIBLE AS WRITTEN** | No blocker |
| 3 | Four-outcome estimator validation | **FEASIBLE AS WRITTEN** | No blocker |
| 4 | Feasible no-request baseline and request value | **FEASIBLE AS WRITTEN** | No blocker |
| 5 | Conditional bootstrap inference and finite family | **FEASIBLE AS WRITTEN** | No blocker |
| 6 | FD001 partition/action-support feasibility preflight | **RESEARCHER DECISION REQUIRED** | **A — Implementation-blocking** |

There are no findings classified NOT FEASIBLE. No new B-level issue warrants reopening the bounded correction cycle.

---

## 3. Detailed mathematical and implementation assessment

### 3.1 Reference-action stratification

**Classification: FEASIBLE AS WRITTEN.**

Sections 4.8.1–4.8.4 resolve the previous pooling problem.

Verified:
- The reference action \(r_{e,t}=a_\mu(x^M_{e,t},B_{e,t})\) is computed from the exact monitor-observable state and exact current balance, before state binning.
- The comparison stratum is \(s=(k,\theta,c,r)\), and the complete comparison ID is \(\iota=(k,\theta,c,r,a)\).
- The matched row set \(T_{e,s}\) is common to every candidate action in the same reference-action stratum.
- Candidate and reference branches begin from the same row/state.
- Exact feasible-action signatures are retained in cells and every parent. A parent that combines signatures must be split before family construction.
- Candidate actions are restricted to feasible alternatives \(a\in\mathcal F(c)\setminus\{r\}\).
- Runtime selection recomputes the actual reference action and considers only candidates in that same stratum.
- Candidates are not ranked across reference actions, cells or parents.

This is the required correction. It ensures that WARN, WAIT and REQUEST alternatives are not compared against a pooled or representative reference action.

**Implementation note:** use the exact balance and exact reference action when constructing row strata. Do not infer \(r\) from a binned state or substitute the most common reference action in a cell.

### 3.2 Predictor-shift validation

**Classification: FEASIBLE AS WRITTEN.**

Sections 4.7.1–4.7.3 and 4.7.6 now establish:
- mutually exclusive \(D_{pred},D_{tune},D_{shift},D_{test}\) roles within each outer fold;
- OOF predictor outputs for value-estimator fitting, with each engine excluded from its own OOF predictor fit;
- paired \(p^{cf}\) and \(p^{full}\) replays on identical \(D_{shift}\) sensor rows;
- frozen thresholds and policy parameters before \(D_{shift}\) is opened;
- per-engine and equal-engine aggregate joint state-cell occupancy comparisons;
- total-variation and maximum-cell occupancy distances;
- preservation of the full finite cell grid, including cells absent from one stream;
- exact feasible-action signatures in state cells and parent construction;
- action-specific support, lookup/backoff status and unsupported-reference-fallback rates;
- one-time independent validation, with no post-validation refitting, retuning or tolerance relaxation;
- a shared engine-clustered simultaneous uncertainty gate across the finite set of primary validation metrics.

The \(D_{tune}\) / \(D_{shift}\) separation is explicit. Tune diagnostics cannot establish independent acceptance. The paired same-row \(p^{cf}/p^{full}\) comparison is the relevant predictor-fit-size diagnostic; the OOF-training-output versus validation-output comparison is correctly labelled descriptive because it also changes the engine cohort.

The acceptance gate is statistically coherent as a predeclared non-inferiority/shift gate. Its tolerances, minimum independent-engine support, confidence level and bootstrap repetitions remain unselected and must be justified and locked before validation.

**Conditional D-013:** the engine-disjoint predictor/value-fit alternative is not activated. If the gate fails, D-013 would change predictor fitting-engine allocation and the fitted predictor artifact. This is a **FROZEN CHOICE AFFECTED** change and requires explicit researcher approval before adoption.

### 3.3 Four-outcome estimator validation

**Classification: FEASIBLE AS WRITTEN.**

Section 4.7.4 evaluates all four terminal outcomes:
- premature;
- timely;
- late;
- missed.

Verified:
- The estimator returns a normalised four-class probability vector.
- The primary independent scoring stream is \(p^{full}\), matching the frozen deployed predictor stream.
- The primary proper score is the multiclass Brier score, including all four classes.
- The comparison baseline is a frozen action/profile-specific climatology forecast constructed only from \(D_{pred}\) OOF branch outcomes.
- Model and baseline Brier scores use the same supported \(D_{shift}\) branch rows.
- Classwise calibration-in-the-large and fixed-bin reliability summaries are reported.
- Empty and under-supported calibration bins are exposed.
- Supported calibration-bin mass and unsupported-bin mass are separately reported.
- Unsupported states are not assigned fabricated forecasts or treated as calibrated merely because the runtime policy falls back to the reference.
- Acceptance tolerances and uncertainty are preregistered and engine-clustered.

The validation separates proper probabilistic scoring from calibration diagnostics. It does not claim that calibration alone establishes discrimination or that the value estimator is a second sensor prognostic model.

**No further mathematical correction is required.** The numerical acceptance thresholds and probability-bin definitions remain researcher/preregistration choices.

### 3.4 Feasible no-request baseline and request value

**Classification: FEASIBLE AS WRITTEN.**

Section 6 defines:

\[
\mathcal A_0(z,b)=\{WARN,WAIT\}\cap\mathcal F(z,b)
\]

and

\[
V_0(z,b)=\min_{a\in\mathcal A_0(z,b)}Q_\theta(z,b,a).
\]

This is the correct feasible no-request baseline:
- REQUEST is excluded by definition.
- WARN is excluded when the alarm packet is unaffordable.
- WAIT remains feasible before terminal failure.
- A request is considered only if the engine is nonterminal, no current-cycle push has delivered \(p_t\), and the complete request/reply transaction is affordable.
- The paid branch uses \(b^-=b-c_Q-c_R\); the free-reply counterfactual uses the same reply and post-reply policy without the debit.
- The request value is not calculated as a finite alternative when REQUEST is infeasible.
- The request comparison respects the same state, profile, continuation and shared-budget accounting.

The policy-conditional budget-debit effect remains signed. No false nonnegativity constraint is imposed on the fixed-policy quantity.

**No further correction is required.**

### 3.5 Bootstrap validity and finite comparison family

**Classification: FEASIBLE AS WRITTEN.**

Sections 4.8.2–4.8.3 now specify a finite family before resampling.

Verified:
- The comparison index includes fold, profile, cell/parent, actual reference action and candidate action: \((k,\theta,c,r,a)\).
- Every exact cell and deterministic intermediate parent is enumerated.
- Identical parent sets are deduplicated while root lookup paths are retained.
- Family membership depends on the frozen grid/backoff hierarchy, observed \(D_{pred}\) rows, exact reference actions, feasibility signatures and original-sample unique-engine support—not loss differences, candidate ranking or bootstrap results.
- All candidates within a reference-action stratum share the same matched rows and contributing engine set.
- Comparisons below \(n_{min}\) are excluded before resampling and fall back.
- One strictly positive exponential multiplier is drawn per persistent engine ID and reused across all comparisons, folds, profiles and parent levels.
- Positive weights ensure that every originally admitted comparison remains defined in every replicate.
- No undefined replicate is deleted or silently ignored.
- The original-sample support threshold is not incorrectly re-applied to weighted replicates.
- The max-statistic upper bound and inverse-empirical-CDF quantile convention are explicit.
- The inferential scope is correctly conditional on fitted artifacts, OOF predictions, tuning choices, fixed state grid, branch rules and family membership.

The procedure is a positive-weight engine-cluster multiplier bootstrap with a simultaneous one-sided max-statistic. Its stated coverage is asymptotic under independent engine clusters and regularity conditions; it is not an exact finite-sample guarantee and does not include full-pipeline refitting uncertainty.

**No further mathematical correction is required.** The actual family size, support counts and finite-sample adequacy cannot be assessed until the FD001 preflight is performed.

### 3.6 FD001 empirical feasibility preflight

**Classification: RESEARCHER DECISION REQUIRED.**  
**Severity: A — Implementation-blocking.**

The structural arithmetic is internally consistent, but the empirical preflight has not been run.

The repository's \`data/README.md\` records the canonical FD001 training cohort as 100 run-to-failure engines and 20,631 rows. The raw \`train_FD001.txt\` is absent from the repository. A search of the current project files also found no raw FD001 training file.

The current implementation inspection confirms:
- \`configs/default.yaml\` specifies five outer folds and \`tune_fraction: 0.25\`;
- \`src/thesis_lab/data.py\` currently implements a three-role \`train/tune/test\` grouped split, not the four-role design;
- \`src/thesis_lab/replay.py\` remains \`NotImplemented\`;
- there is no four-role manifest or replay-derived action-support report.

#### Structural count report

| Role/pool, per outer fold | Engines | Evidence/status |
|---|---:|---|
| FD001 training cohort | 100 | Repository metadata; raw rows not independently inspected |
| Outer test \(D_{test}\) | 20 | Five equal folds |
| Outer development | 80 | 100 − 20 |
| Tune \(D_{tune}\) | 20 | 0.25 × 80 |
| Remaining pool | 60 | Must be divided between \(D_{pred}\) and \(D_{shift}\) |
| Predictor-fit \(D_{pred}\) | Unknown | Allocation not selected |
| Independent validation \(D_{shift}\) | Unknown | Allocation not selected |

Therefore:

\[
|D_{pred,k}|+|D_{shift,k}|=60,\quad
|D_{tune,k}|=20,\quad
|D_{test,k}|=20.
\]

#### Empirical support/backoff/fallback report

| Required empirical output | Current result |
|---|---|
| Four-role engine manifest | Not available |
| OOF predictor training-engine counts | Not calculated |
| Exact \((k,\theta,c,r,a)\) unique-engine support | Unknown |
| Finite comparison family size \(|\mathcal J|\) | Unknown |
| Comparisons excluded below \(n_{min}\) | Unknown |
| Exact-cell deviation rate | Unknown |
| Each backoff-level usage rate | Unknown |
| Reference-no-improvement rate | Unknown |
| Unsupported-reference-fallback rate | Unknown |
| No-feasible-deviation rate | Unknown |
| Four-outcome Brier/calibration results | Not calculated |
| \(D_{shift}\) precision and simultaneous acceptance gate | Not calculated |
| Invalid/undefined bootstrap metrics | Not tested |

These are **not zero rates** and must not be interpreted as evidence of adequate support. They are unavailable because the required data and replay evidence are absent.

#### Minimum evidence required to close this blocker

1. Obtain the raw NASA FD001 training file.
2. Prepare a deterministic candidate four-role manifest for every outer fold, without changing the frozen five-fold split or 0.25 tuning fraction.
3. Present the proposed \(D_{pred}/D_{shift}\) allocation and OOF fold convention to the researcher for approval.
4. Use the actual state bins and preregistered support settings to calculate the full reference-action-stratified support table and finite family size.
5. Produce exact-cell, backoff, reference-fallback and no-feasible-deviation rates by fold, policy, profile and predictor stream.
6. Produce the independent \(D_{shift}\) predictor/state-shift and four-outcome validation report with engine-clustered uncertainty.
7. Return the evidence to the researcher before locking the role allocation and preregistration.

Do not count cycles as independent engines, merge \(D_{tune}\) with \(D_{shift}\), weaken support thresholds after seeing results, or invent fallback rates.

---

## 4. New issue severity register

### A — Implementation-blocking

**A1. FD001 empirical preflight unavailable.**

The raw dataset, approved/candidate four-role manifest and replay outputs are missing. The current source code has only the three-role split and an unimplemented replay function. Consequently, independent-engine support, \(|\mathcal J|\), backoff usage, unsupported/fallback rates and \(D_{shift}\) validation cannot be established.

This is the sole substantive blocker identified in the six-area review.

### B — Non-blocking

No new B-level issue is raised. The following are already explicit limitations or accepted assumptions and are not reopened:
- the monitor-state abstraction is not guaranteed to be a sufficient POMDP belief state;
- bootstrap coverage is asymptotic and conditional on frozen fitted objects;
- same-cycle request/reply assumes reliable zero-latency in-process simulation;
- communication is assumed not to change the physical degradation trajectory.

---

## 5. Remaining researcher approvals

The decision log currently records D-001 through D-004 only. The following proposals remain unapproved:

| Decision | Subject | Approval status |
|---|---|---|
| D-005 | Four-outcome warning-loss objective with hard shared budget | Pending |
| D-006 | Decision-value estimator and fixed post-reply rule | Pending |
| D-007 | Mask redundant same-cycle REQUEST after fresh push | Pending |
| D-008 | Reply resets sender reference; total interactive-system estimand | Pending |
| D-009 | Warning sink and system-wide byte accounting | Pending |
| D-010 | Token-bucket rate/burst semantics and full initial balance | Pending |
| D-011 | Pending-push coalescing and reset lifecycle | Pending |
| D-012 | Paired urgency profiles and deterministic tie rule | Pending |
| D-013 | Conditional predictor/value engine-disjoint fallback | Conditional; unapproved; FROZEN CHOICE AFFECTED if invoked |
| D-014 | Independent \(D_{shift}\) partition and approved \(D_{pred}/D_{shift}\) allocation | Pending |
| D-015 | Reference-action-stratified simultaneous inference | Pending |

The researcher must also approve and lock the preregistration values, including:
- four-outcome loss weights and profile definitions;
- warning/request thresholds and sender parameters;
- the four-role engine manifest and OOF fold convention;
- state bins, backoff hierarchy, \(n_{min}\), \(\alpha\), bootstrap count and RNG convention;
- predictor-shift, Brier, calibration, reliability, supported-mass and fallback tolerances;
- packet costs, budget/refill grid, burst cap and all remaining protocol parameters.

The five frozen methodological choices in Section 0.2 are preserved. D-001 through D-004 are not changed. No decision-log or preregistration edits were made.

---

## 6. Repository and implementation boundary

- Reviewed the RES v0.2.1 specification and final handoff.
- Inspected repository data metadata, split code, replay placeholder, configuration, decision log and preregistration.
- Confirmed the raw dataset is absent from both the repository tree and current project-file search.
- No Python implementation was written.
- No tests were run.
- No architecture, frozen choice, decision-log entry or preregistration value was modified.
- PR #2 was verified as **OPEN** and **UNMERGED**; it was not closed, merged or modified by this review.

**CDX is not authorised.** Implementation remains blocked until the empirical FD001 preflight is completed, the researcher approves the required decisions and role allocation, the preregistration is locked, and ENG confirms that the evidence meets the approved criteria.

---

## 7. Final ENG conclusion

The v0.2.1 mathematical corrections are sufficient for the five statistical/methodological findings. Reference-action stratification is explicit; predictor shift and four-outcome forecasts have independent validation procedures; request value respects feasibility; and the positive-weight bootstrap has a fixed family, common persistent-engine multipliers and defined conditional inference scope.

The remaining issue is not another specification rewrite. It is the missing empirical evidence needed to establish whether FD001 can support the proposed independent validation and learned decision deviations.

**Final verdict: NOT READY — SUBSTANTIVE BLOCKER REMAINS.**

**Next action:** obtain the raw FD001 dataset and prepare a candidate four-role manifest for researcher review; then execute the prescribed support/backoff/fallback and \(D_{shift}\) preflight. Preserve PR #2 as open and unmerged. Do not authorise CDX.
