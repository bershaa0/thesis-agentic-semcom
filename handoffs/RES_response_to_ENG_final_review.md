# [RES] Response to ENG Final Implementation-Readiness Review — Agent Decision Models v0.2.1

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**ENG review:** handoffs/ENG_final_implementation_readiness_review_v0.2.md  
**Reviewed v0.2 commit:** 0f8c4bd4ad3b27c5604554aa2b171ae2cfe352bf  
**Consolidated specification:** proposal/agent_decision_models_v0.2.1.md  
**Historical baseline:** proposal/agent_decision_models_v0.2.md (preserved unchanged)  
**Status:** Bounded RES corrections published; empirical FD001 preflight and researcher approval remain pending.

---

## 1. Executive disposition

RES has incorporated the six bounded findings from ENG's final review without changing the architecture or any frozen methodological choice.

The mathematical/protocol clarifications are specified. The empirical FD001 support preflight is **not executed**, because the repository does not contain the raw FD001 training file, a four-role engine manifest, frozen state-grid/support parameters or replay outputs. The exact action support, comparison-family size, backoff usage and unsupported-state/fallback rates therefore remain unknown. RES does not invent these results.

**Final status: NOT READY — SUBSTANTIVE BLOCKER REMAINS.** The unresolved blocker is empirical feasibility evidence for the proposed four-role partition and learned decision deviations, not an identified mathematical impossibility.

## 2. Response to the six ENG findings

| # | ENG finding | RES resolution | Classification |
|---:|---|---|---|
| 1 | Reference-action stratification | Comparison index is now \(j=(k,\theta,c,r,a)\). Matched rows are conditioned on the exact row-specific reference action \(r=a_\mu(x^M,B)\), and on the exact feasible-action signature. All candidates in one \((k,\theta,c,r)\) stratum share the same matched population. Selection occurs only within that stratum. | FEASIBLE AS WRITTEN |
| 2 | Predictor-shift validation | Defines per-engine paired occupancy TV/\(D^{max}\), aggregate equal-engine occupancy distances, simultaneous uncertainty-aware acceptance, explicit unsupported occupancy and fallback/backoff-rate gates, and a no-retuning \(D_{shift}\) rule. Tolerances remain preregistration parameters. | FEASIBLE WITH CLARIFICATION |
| 3 | Four-outcome estimator validation | Adds an independent \(D_{shift}\) four-class validation of premature/timely/late/missed forecasts using multiclass Brier score, a frozen \(D_{pred}\) climatology comparison, classwise calibration-in-the-large, fixed-bin reliability and supported-bin coverage. | FEASIBLE WITH CLARIFICATION |
| 4 | Request value and feasibility | \(V_0\) is now the minimum over \(\{WARN,WAIT\}\cap\mathcal F(z,b)\). Unaffordable WARN is excluded; WAIT remains feasible before terminal failure; REQUEST is evaluated only if the full transaction is feasible and no current-cycle push already supplied the information. | FEASIBLE AS WRITTEN |
| 5 | Bootstrap inference and reproducibility | Expands the finite family to \((k,\theta,c,r,a)\), retains the fixed unique-engine support rule, uses shared positive engine multipliers, defines inverse-ECDF quantile convention, states conditional inference scope, and prohibits dropping undefined replicates. | FEASIBLE WITH CLARIFICATION |
| 6 | FD001 feasibility preflight | Structural counts are derived from the repository's existing five-fold/tune configuration. Actual action support, \(|\mathcal J|\), backoff and fallback rates cannot be calculated without raw data, an approved \(D_{pred}/D_{shift}\) allocation and replay outputs. | RESEARCHER DECISION REQUIRED; EMPIRICAL PREFLIGHT NOT EXECUTED |

No item is classified NOT FEASIBLE. Items 2, 3 and 5 are methodologically specified, but their acceptance results must be empirically established on the independent validation engines.

## 3. Mathematical corrections in v0.2.1

### 3.1 Actual reference-action stratum

The comparison index is:

\[
j=(k,\theta,c,r,a),
\]

where \(r\) is the actual fixed-age reference action on the exact monitor state and \(a\) is a feasible alternative. The matched set conditions on \(r_{e,t}=r\). The exact feasible-action signature is retained in cells and every parent. This gives all alternative candidates in one \((k,\theta,c,r)\) stratum the same row/engine population. Candidate estimates are not pooled or ranked across reference-action strata.

The simultaneous family and shared engine-weight bootstrap include \(r\). The original-sample \(n_{\min}\) support rule is applied before resampling. Positive weights preserve every originally contributing engine; no undefined replicate is discarded.

### 3.2 Predictor/state-shift gate

The independent gate now requires simultaneous one-sided upper bounds within preregistered tolerances for:
- equal-engine mean per-engine paired TV and maximum-cell distances;
- aggregate equal-engine occupancy TV and maximum-cell distances;
- designated marginal-risk and warning-threshold-crossing differences;
- four-outcome Brier non-inferiority relative to a frozen \(D_{pred}\) climatology forecast;
- classwise calibration-in-the-large and fixed-bin reliability gaps;
- overall and eligible-state unsupported-reference-fallback rates.

The supported-bin-mass lower-bound requirement is represented in the same max-\(t\) family as a sign-reversed upper-bound metric. Exact/pooled lookup shares and each backoff level are reported. Reference-no-improvement and no-feasible-deviation are not misclassified as unsupported.

All tolerances, confidence level, minimum independent-engine count, calibration-bin support and maximum fallback/backoff rates must be preregistered before \(D_{shift}\) is opened. An underpowered or undefined gate does not pass.

### 3.3 Four-outcome validation

The primary independent stream is \(p^{full}\), the frozen deployment predictor stream. The value estimator's four-class vector is scored against the offline counterfactual branch outcome on \(D_{shift}\). The multiclass Brier score is the primary proper score. A fixed action/profile-specific climatology forecast from \(D_{pred}\) supplies the frozen comparison baseline. Classwise calibration and fixed-bin reliability are complementary diagnostics; unsupported predictions are not assigned fabricated scores.

### 3.4 Feasible request baseline

\[
\mathcal A_0(z,b)=\{WARN,WAIT\}\cap\mathcal F(z,b),
\qquad
V_0(z,b)=\min_{a\in\mathcal A_0(z,b)}Q_\theta(z,b,a).
\]

REQUEST is not part of the no-request baseline. It is considered only when the transaction is feasible, including the same-cycle redundancy rule and \(b\ge c_Q+c_R\).

### 3.5 Conditional inference

The action-value simultaneous UCB is conditional on the fitted predictor artifacts, OOF predictions, frozen value estimator/state grid, tuning choices, branch-generation procedure, reference/post-reply rules, continuation, fold assignments and fixed family. It captures engine-cluster sampling variability in paired branch contrasts conditional on these objects; it does not capture full predictor refitting or retuning uncertainty.

The shift-validation max-\(t\) family uses persistent engine clusters and shared positive multipliers across paired streams/metrics. Both procedures are nominally asymptotic, not exact finite-sample guarantees.

## 4. FD001 structural preflight

Repository evidence:
- data/README.md: 100 run-to-failure FD001 training engines and 20,631 rows; raw data are not committed.
- configs/default.yaml: five outer folds and tune_fraction 0.25.
- src/thesis_lab/data.py: each outer fold holds out 20 engines; 80 remain for development; 20 of those are assigned to tuning, leaving 60 in the existing training pool.

Therefore, if the existing outer-fold and tuning settings are retained:

| Role, per outer fold | Engine count |
|---|---:|
| Total training cohort | 100 |
| \(D_{test}\) | 20 |
| Outer development | 80 |
| \(D_{tune}\) | 20 |
| \(D_{pred}+D_{shift}\) | 60 |
| \(D_{pred}\) | Not allocated |
| \(D_{shift}\) | Not allocated |

The 60-engine pool must be divided between \(D_{pred}\) and \(D_{shift}\). No allocation is selected here. The exact inner OOF predictor training size also depends on an inner-fold assignment not yet specified.

**Empirical preflight not executed:** no raw data file, four-role manifest, frozen state-grid/support values or replay outputs are present in the repository. Thus unique-engine action support, \(|\mathcal J|\), exact/pooled backoff rates, fallback rates and validation precision are unknown. They must be reported from the actual data before implementation approval. Cycles must not be counted as independent engines. Do not alter the partition or tolerances after seeing support results merely to obtain a pass.

## 5. Proposed decision-log entries — UNAPPROVED

These are proposed entries only. No entry has been appended to context/02_DECISIONS.md.

- **D-013 — Conditional predictor/value split fallback:** remains conditional and unapproved. If invoked, it changes predictor fitting-engine allocation and fitted predictor artifact: **FROZEN CHOICE AFFECTED**. Explicit researcher approval is required before activation.
- **D-014 — Independent shift-validation partition:** approve the principle of a distinct, engine-disjoint \(D_{shift}\) role within each outer development fold, separate from \(D_{pred}\) and \(D_{tune}\), used once for frozen predictor/state/value-estimator validation. The numerical \(D_{pred}/D_{shift}\) allocation is not selected here; it must follow the empirical preflight and receive researcher approval.
- **D-015 — Reference-action-stratified simultaneous uncertainty:** approve paired comparisons indexed by \((k,\theta,c,r,a)\), exact feasible-action signatures, complete finite-family enumeration and shared positive engine-cluster multipliers with a simultaneous max-statistic upper bound. Inference is conditional on frozen artifacts/tuning, not full-pipeline uncertainty.

D-005 through D-012 remain proposals unless separately approved. The five frozen methodological choices remain unchanged by the primary v0.2.1 procedure.

## 6. Preservation and implementation boundary

- Historical v0.1 and v0.2 are preserved unchanged.
- The frozen predictor, warning windows, engine-level split-before-windowing principle, application-byte accounting and common packet encoding are unchanged.
- context/02_DECISIONS.md is unchanged.
- experiments/PREREG.md is unchanged.
- No Python, implementation, tests or architecture changes were made.
- [CDX] is not authorised.

