# [RES] Handoff to ENG — Researcher Approvals D-005 to D-015 / v0.2.3

**Date:** 2026-11-30  
**Branch:** \`res/agent-decision-models-v0.2-reconciliation\`  
**Current specification:** \`proposal/agent_decision_models_v0.2.3.md\`  
**Decision log:** \`context/02_DECISIONS.md\`  
**Researcher brief:** \`proposal/researcher_decision_brief_v0.1.md\`  
**Preregistration:** \`experiments/PREREG.md\` — UNLOCKED WORKING DRAFT  
**Requested role:** consistency verification only

## 1. Researcher dispositions recorded

The researcher explicitly approved D-005–D-012 and D-015. D-009 was already approved; its existing decision-log entry was preserved unchanged.

- **D-005:** constrained expected four-outcome warning-loss minimisation under one shared communication budget; no separate byte-price penalty.
- **D-006:** four-outcome downstream decision-value estimator uses monitor-observable information and fixed post-reply continuation; it does not replace or alter the frozen sensor predictor.
- **D-007:** mask REQUEST after a successful current-cycle push has delivered current \(p_t\).
- **D-008:** successful reply resets semantic-delivery reference; primary comparison is total interactive-system effect; sender-push changes are mediators.
- **D-009:** retain existing approval for common logical warning sink, once-only alarm charging and separate alarm-byte reporting.
- **D-010:** rate-plus-burst token bucket, full initial balance per engine and exact fractional accrual; not a rolling-window cap.
- **D-011:** coalesce pending pushes; successful push/reply clears pending; transmit latest current risk when affordable.
- **D-012:** both profiles paired on every held-out engine; deterministic tie-breaking.
- **D-015:** reference-action-stratified paired comparisons, exact feasible-action signatures, complete finite family and shared positive engine-cluster multipliers with simultaneous max-statistic inference.

**D-013:** explicitly NOT ACTIVATED; dormant and unapproved. No failed/inconclusive gate may activate it. Any future activation requires separate researcher approval and an explicit **FROZEN CHOICE AFFECTED** assessment.

**D-014:** principle approved only. A distinct engine-disjoint \(D_{shift}\) validation role is required. No numerical allocation or engine IDs are approved.

## 2. D-014 allocation evidence rule

Preserve the current per-fold structure: 20 \(D_{test}\), 20 \(D_{tune}\), and 60 residual engines for \(D_{pred}+D_{shift}\).

Before proposing an allocation:

1. Derive \(n_{pred,min}\) from development-only engine-grouped learning curves for the unchanged frozen sensor predictor, including predictor/OOF adequacy, stability and training-size implications.
2. Derive \(n_{shift,min}\) from a development-only design-stage independent-validation precision analysis for the validation metrics and simultaneous family. Account for engine clustering, metric dependence and the intended precision/confidence targets. Use development-only pilot variance/covariance evidence or conservative design calculations.
3. Do not use final \(D_{shift}\) or \(D_{test}\) outcomes to select either minimum.
4. Assess whether an integer allocation exists satisfying:
   \[
   n_{pred,min}\leq |D_{pred}|\leq60-n_{shift,min},
   \quad |D_{shift}|=60-|D_{pred}|.
   \]
5. Return proposed counts and exact engine-role IDs for researcher confirmation. If no admissible allocation exists, report infeasibility; do not invent a split or weaken requirements.

## 3. ENG verification requested

Please verify, without selecting parameters or changing implementation:

1. The v0.2.3 mathematical objective, decision rules and Section 16 dispositions accurately implement D-005–D-012 and D-015.
2. D-005 fully supersedes the earlier provisional separate byte-price term; no byte-price coefficient remains in the primary objective.
3. D-006 is clearly a downstream action-outcome estimator and leaves the frozen raw-sensor predictor unchanged.
4. D-007, D-008 and D-011 agree with the same-cycle event sequence, sender reference reset, pending-trigger clearing and latest-risk transmission.
5. D-009 alarm delivery is included exactly once and reported separately; no physical network/latency/energy claim is implied.
6. D-010 is a rate-plus-burst envelope with full initial balance and exact accrual, not a strict rolling-window cap.
7. D-012 paired profile evaluation and deterministic tie logic are consistent; numerical tie tolerance remains open.
8. D-014's distinct \(D_{shift}\) role is engine-disjoint and the minimum-derivation procedure is development-only, leakage-safe and consistent with the 20/20/60 structure.
9. D-015 comparisons use the actual row-specific reference action, exact feasibility signatures, matched rows and engine-clustered simultaneous inference.
10. D-013 remains dormant/unapproved; D-001–D-004 and all frozen choices remain unchanged.
11. \`context/02_DECISIONS.md\`, v0.2.3, the updated researcher brief and unlocked \`experiments/PREREG.md\` are mutually consistent.

Classify any finding as **implementation-blocking** or **non-blocking clarification** and identify the exact section/file. Do not choose loss weights, minima, allocations, bins, tolerances, bootstrap settings, packet sizes, token allowance/cap, sender/profile settings or tie tolerance.

## 4. Explicit boundary

This handoff is not approval of numerical calibration, the final locked preregistration, final held-out evaluation or software implementation. No Python code or architecture change is requested. CDX remains blocked. D-013 must not be activated.
