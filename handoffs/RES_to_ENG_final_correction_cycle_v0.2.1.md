# [RES] Final Bounded Handoff to ENG — Agent Decision Models v0.2.1

**Specification:** proposal/agent_decision_models_v0.2.1.md  
**ENG review answered:** handoffs/ENG_final_implementation_readiness_review_v0.2.md  
**RES response:** handoffs/RES_response_to_ENG_final_review.md  
**Branch:** res/agent-decision-models-v0.2-reconciliation  
**Status:** Submitted for bounded ENG review; not implementation-ready while empirical FD001 preflight is outstanding.

---

## 1. Review scope

Please review only the six areas raised in ENG's final v0.2 review:

1. reference-action stratification;
2. predictor-shift validation and acceptance criteria;
3. four-outcome estimator validation;
4. feasible no-request baseline and request value;
5. conditional bootstrap inference, finite family, empty-cell handling and reproducibility;
6. FD001 partition/action-support/backoff/fallback feasibility preflight.

The previously accepted architecture, event sequence, token-bucket semantics, packet accounting, fixed predictor, warning windows and engine-level split-before-windowing are out of scope for reopening. Reopen an accepted architectural decision only if you identify a substantive contradiction that invalidates the methodology or prevents implementation.

## 2. Required ENG classifications

For each of the six areas, classify:
- FEASIBLE AS WRITTEN;
- FEASIBLE WITH CLARIFICATION;
- NOT FEASIBLE;
- RESEARCHER DECISION REQUIRED.

For any newly discovered issue, separately classify its severity:
- **A. Implementation-blocking:** a substantive mathematical/technical error or missing condition that invalidates the method or prevents implementation.
- **B. Non-blocking improvement:** useful clarification, trace or diagnostic that does not invalidate the method or prevent implementation. Record B items for future work; do not trigger another correction cycle for them.

A new correction cycle is justified only by a substantive A issue. Do not reopen accepted architectural choices for stylistic preference or optional improvements.

## 3. Six-area review checklist

### 3.1 Reference-action stratification
Verify that \(r=a_\mu(x^M,B)\) is computed on the exact state and balance; the matched set conditions on \(r\); exact feasible-action signatures are preserved by parent construction; all candidates in a \((k,\theta,c,r)\) stratum share the same rows/engines; and the simultaneous family and runtime selection include \(r\).

### 3.2 Predictor-shift validation
Verify the paired \(p^{cf}/p^{full}\) replays on identical \(D_{shift}\) trajectories, per-engine and aggregate occupancy distances, shared engine-cluster max-\(t\) gate, preregistered tolerances, no-retuning rule, and explicit unsupported/fallback/backoff criteria. Confirm that \(D_{tune}\) is tuning only and cannot establish independent acceptance.

### 3.3 Four-outcome estimator
Verify that Brier scoring uses all four outcomes (premature, timely, late, missed), that the baseline forecast is frozen using \(D_{pred}\) only, that calibration summaries are evaluated once on \(D_{shift}\), and that unsupported states are not assigned fabricated forecasts/scores.

### 3.4 Request value
Verify \(V_0\) is the minimum over feasible WARN/WAIT only; REQUEST is excluded from that baseline and is evaluated only when the full transaction is feasible and not redundant after a same-cycle push.

### 3.5 Bootstrap inference
Verify the \((k,\theta,c,r,a)\) family, fixed membership independent of loss differences/bootstrap outcomes, positive engine multipliers shared by persistent engine ID, no undefined replicate deletion, inverse-ECDF quantile convention, conditional inference scope and deterministic fallback.

### 3.6 FD001 feasibility
The current repository supports only the structural count: 100 engines, five outer folds, 20 outer-test engines, 80 development engines, 20 tuning engines under the existing 0.25 tune fraction, and 60 remaining engines to divide between \(D_{pred}\) and \(D_{shift}\). The actual \(D_{pred}/D_{shift}\) allocation is intentionally not selected.

The repository does not contain raw train_FD001.txt or replay-derived action-support/backoff/fallback outputs. Therefore do not treat the absence of empirical counts as a pass. Confirm the preflight report required by Section 4.9 and identify this as an implementation blocker until actual data and an approved role manifest are available.

## 4. Research approval boundaries

- D-013 remains conditional and unapproved. If invoked, **FROZEN CHOICE AFFECTED**; obtain explicit researcher approval before changing predictor fitting-engine allocation.
- D-014 and D-015 are proposed and unapproved; ENG may assess feasibility but cannot approve them.
- D-005 through D-012 remain proposed unless separately approved.
- No frozen decision or preregistration value may be changed by this handoff.

## 5. Expected output

Publish an ENG response that:
1. classifies all six areas;
2. distinguishes implementation blockers (A) from non-blocking improvements (B);
3. confirms whether the mathematical corrections are sufficient;
4. states whether the FD001 preflight is complete and whether it demonstrates adequate independent-engine support;
5. recommends either final researcher approval or continued hold, with evidence.

If only B improvements remain and the empirical preflight/approval gates pass, recommend final researcher approval. If an A issue remains, explain the smallest compatible correction. Do not create another correction cycle for B items.

## 6. Implementation boundary

No Python implementation is authorised. [CDX] remains blocked until the researcher approves the decisions/specification, the preregistration is approved and ENG confirms the required feasibility evidence. PR #2 must remain open and unmerged.
