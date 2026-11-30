# Preregistration — UNLOCKED WORKING DRAFT

**Specification:** \`proposal/agent_decision_models_v0.2.3.md\`  
**Status:** PRINCIPLES APPROVED; NUMERICAL CALIBRATION OPEN; NOT LOCKED  
**Lock date:** ____________________  
**Lock commit/hash:** ____________________  
**Preregistration tag:** NOT CREATED

This file aligns the preregistration with the researcher's approved methodological decisions. Blank fields are intentionally unresolved. This draft is not final preregistration approval and does not authorise held-out evaluation or implementation.

## 1. Approved methodological principles

| Decision | Approved principle / status |
|---|---|
| D-005 | Minimise expected four-outcome warning loss subject to one shared system-wide communication budget. No separate byte-price penalty. |
| D-006 | Four-outcome decision-value estimator uses monitor-observable information and the fixed post-reply continuation. It does not replace or alter the frozen sensor predictor. |
| D-007 | Mask REQUEST after a successful current-cycle push has delivered current \(p_t\). |
| D-008 | Successful reply resets the sender's semantic-delivery reference. Primary fixed-age versus decision-aware contrast is the total interactive-system effect. |
| D-009 | Common logical warning sink; alarm delivery charged once and reported separately. Alarm schema and size remain open. |
| D-010 | Rate-plus-burst token bucket; full initial balance per engine; exact fractional accrual; not a rolling-window cap. |
| D-011 | Coalesce pending pushes; successful push/reply clears pending flag; send latest current risk when affordable. |
| D-012 | Both urgency profiles are paired on every held-out engine; deterministic tie-breaking. |
| D-013 | DORMANT / NOT APPROVED. No automatic activation. Separate researcher approval and FROZEN CHOICE AFFECTED assessment required for any future activation. |
| D-014 | Distinct engine-disjoint \(D_{shift}\) validation principle approved; exact allocation and minima deferred pending development-only evidence. |
| D-015 | Reference-action-stratified paired comparisons and simultaneous engine-clustered inference approved. Numerical inference settings remain open. |

## 2. Inherited frozen choices — do not reopen

- Dataset: NASA C-MAPSS FD001 training trajectories for primary development/evaluation; test file remains secondary only and is not scored as missed.
- One frozen gradient-boosted sensor predictor with the existing failure-within-30-cycles target.
- Primary first-warning outcome window: [5, 30] cycles. Any alternative sensitivity window remains to be specified before results.
- Engine-level partitioning before feature/window generation.
- Application-level serialized-byte accounting and common packet encoding across policies.
- Existing outer-fold structure: five engine-grouped folds; existing fold seed/configuration remains unchanged.
- Existing per-fold roles retained: 20 \(D_{test}\), 20 \(D_{tune}\), and 60 residual development engines to be allocated between \(D_{pred}\) and \(D_{shift}\).
- True RUL/failure cycle and future sensor values are offline labels/scoring information only, never runtime inputs.

The existing split/frozen settings are inherited from the project baseline; this document does not modify them.

## 3. Objective and four-outcome loss — D-005

**Approved objective:** minimise expected premature/timely/late/missed warning loss subject to the one shared system-wide communication budget and action-feasibility rules.

\[
\min_{\pi\in\Pi_{\mathrm{feasible}}}\mathbb E[\ell_\theta(Y^\pi)].
\]

There is **no separate byte-price coefficient**. Communication bytes and budget use are reported separately and are not added as a second price penalty.

- Premature loss weight: **TBD — unlocked**.
- Timely loss weight/reference normalisation: **TBD — unlocked**.
- Late loss weight: **TBD — unlocked**.
- Missed loss weight (must be positive): **TBD — unlocked**.
- Profile A relative weights/settings: **TBD — unlocked**.
- Profile B relative weights/settings: **TBD — unlocked**.
- Warning threshold: shared or profile-specific: **TBD — unlocked**.

The four-outcome probabilities are estimated first; profile-specific expected loss is derived from those probabilities and the preregistered weights.

## 4. Decision-value estimator and action protocol — D-006 to D-008

### 4.1 D-006 — downstream decision-value estimator

- Estimate the four terminal outcome probabilities for feasible WARN, WAIT and REQUEST branches.
- Use only monitor-observable semantic history, message age, profile and budget/action-feasibility state.
- Use the fixed-age continuation for branch targets.
- Use exactly the same fixed post-reply warning rule for REQUEST training targets and deployment.
- No raw sensor measurements, untransmitted edge risks, true RUL, future sensor values or absolute engine-lifetime features enter the runtime estimator.
- The frozen sensor predictor remains the sole raw-sensor prognostic predictor. The decision-value estimator is downstream and must not replace, retrain, recalibrate or alter it.

Numerical state bins, boundaries, support requirements, estimator settings and tuning choices: **TBD — unlocked**.

### 4.2 D-007 — same-cycle request mask

If a successful current-cycle push has already delivered the current \(p_t\), mask REQUEST for that decision. Preserve the deterministic event order and successful-delivery definition in the specification.

### 4.3 D-008 — reply reset and estimand

A successful reply resets the last-semantic-delivery reference and clears the pending push. The fixed-age versus decision-aware comparison estimates the total interactive-system effect, including reply-mediated changes in subsequent pushes. Report push changes as mediators; do not condition the primary contrast on them.

### 4.4 Fixed continuation and branch generation

- Fixed-age continuation \(\mu_\theta\): warning threshold, request-age threshold and post-reply rule: **TBD — unlocked**.
- Counterfactual branch generation for WARN, WAIT and REQUEST: follow v0.2.3; infeasible branches are masked, not assigned fictitious outcomes.
- The request-effect diagnostic uses the same post-transaction budget and the predeclared completed-transaction denominator.

## 5. Engine roles and D-014 allocation principle

Within each outer fold, preserve:

\[
|D_{test}|=20,\quad |D_{tune}|=20,\quad
|D_{pred}|+|D_{shift}|=60.
\]

- \(D_{pred}\): fit the frozen predictor and generate engine-level OOF predictions/branch targets for decision-value-estimator training.
- \(D_{shift}\): distinct engine-disjoint set used once for independent predictor/state-occupancy and four-outcome value-estimator validation. It is not used for fitting, tuning, bin/backoff selection, threshold selection or tolerance selection.
- Exact engine IDs, \(D_{pred}\) count, \(D_{shift}\) count and inner OOF fold assignment: **TBD — not approved**.

### 5.1 Derive the predictor minimum — development-only learning curves

Determine \(n_{pred,min}\) using development-only learning-curve evidence for the unchanged frozen sensor predictor:

1. Use engine-grouped development-only resampling/subsampling at candidate training-engine counts; do not split rows/windows from one engine across training and evaluation.
2. Evaluate predictor performance and stability with the existing target/features and development-only held-out/OOF engines.
3. Record the learning curve, uncertainty, OOF training sizes and implications for branch/action support.
4. Define the predictor-adequacy criterion and its tolerance before using the result to select a minimum.
5. Do not use outer \(D_{test}\) outcomes or alter the frozen predictor to improve the curve.

Candidate counts, resampling repetitions, predictor-adequacy criteria and uncertainty settings: **TBD — unlocked**.

### 5.2 Derive the independent-validation minimum — precision analysis

Determine \(n_{shift,min}\) by a justified design-stage precision analysis for the independent validation metrics and simultaneous acceptance gate:

1. Specify the validation metric family and the intended precision/confidence requirements before opening the final \(D_{shift}\) data.
2. Account for independent engine clusters, dependence among metrics and the size of the simultaneous family.
3. Use development-only pilot variance/covariance evidence from cross-fitting or conservative design-based bounds. Do not use final \(D_{shift}\) outcomes or \(D_{test}\) outcomes to choose the minimum.
4. Show how the proposed number of independent validation engines supports the required uncertainty/precision for joint occupancy, predictor shift, Brier/calibration and fallback/backoff gates.
5. Record assumptions, uncertainty and sensitivity of the resulting minimum. If precision cannot be justified, state that the minimum is unresolved; do not invent one.

Precision targets, confidence levels, pilot estimates, calculation method and resulting \(n_{shift,min}\): **TBD — unlocked**.

### 5.3 Allocation admissibility rule

Only after both minima are justified may an allocation be proposed:

\[
n_{pred,min}\leq |D_{pred}|\leq60-n_{shift,min},
\qquad |D_{shift}|=60-|D_{pred}|.
\]

No allocation is currently selected. Return an evidence-based allocation proposal and exact engine-role manifest for researcher confirmation. If no integer allocation exists within the 60-engine pool, report **infeasibility**. Do not invent a split, weaken tolerances, borrow tune/test engines or count cycles as independent units.

## 6. Independent validation and acceptance criteria

The one-time \(D_{shift}\) validation must follow v0.2.3 and include:

- Paired \(p^{cf}\) versus \(p^{full}\) predictor-output comparisons on identical sensor rows.
- Marginal risk, KS/Wasserstein, threshold-crossing and received-risk-change summaries.
- Full joint state-cell occupancy comparison, per-engine and aggregate TV and \(D^{max}\).
- Exact feasible-action signatures retained in cells and parent/backoff paths.
- Four-outcome multiclass Brier score against the frozen action/profile climatology baseline.
- Classwise calibration-in-the-large, fixed-bin reliability, supported-bin coverage and supported-bin mass.
- Unique-engine support by exact cell, parent, reference action and candidate action.
- Exact/pooled/backoff usage and unsupported-reference-fallback, reference-no-improvement and no-feasible-deviation rates.
- Explicit handling of zero-decision-point engines, empty/under-supported bins and undefined metrics; no invented scores and no discarding invalid validation replicates.

Validation metrics, tolerances, reliability bins, minimum support and maximum fallback/backoff rates: **TBD — unlocked**. Set and justify these before \(D_{shift}\) is opened. Do not retune or relax them after seeing validation results.

## 7. D-015 — paired simultaneous inference

Use reference-action-stratified comparisons indexed by:

\[
(k,\theta,c,r,a),
\]

where \(r\) is the actual row-specific reference action and \(a\) is a feasible candidate action. Preserve exact feasible-action signatures and compare candidates on the same matched rows and engines. Enumerate the finite family across folds, profiles, cells/parents, reference actions and candidate actions. Use shared positive engine-cluster multipliers by persistent engine ID and a simultaneous max-statistic upper bound.

- Unique-engine support \(n_{min}\): **TBD — unlocked**.
- Finite family \(\mathcal J\) and parent/deduplication rules: **TBD — unlocked**.
- Bootstrap repetitions \(B_{boot}\): **TBD — unlocked**.
- Confidence level / \(\alpha\): **TBD — unlocked**.
- RNG algorithm/version and bootstrap seed: **TBD — unlocked**.
- Multiplier-generation, inverse-ECDF quantile, numerical precision and invalid-replicate rules: **TBD — unlocked**.

Inference is conditional on frozen predictor/OOF artifacts, state grid, tuning, continuation and fixed comparison family; it is not full-pipeline predictor-refitting/retuning uncertainty.

## 8. Communication accounting and budget — D-009/D-010

### 8.1 D-009 approved accounting boundary

One shared system-wide application-byte budget includes edge-monitor push/update, request, reply, alarm delivery to the common logical warning sink, and declared configuration messages. Each successful alarm delivery is charged exactly once. Report alarm bytes separately from push/update, request and reply bytes, as well as in the total.

This is serialized application-byte accounting only. It is not physical network traffic, routing/hop overhead, latency, packet loss, scheduling, energy or power. Alarm packet schema and byte size remain **TBD — unlocked**.

### 8.2 D-010 approved token-bucket semantics

\[
B_t^{pre}=\min(K,B_{t-1}+\rho),\qquad \rho=G/100.
\]

Use a full initial balance \(B_0=K\) for each engine and exact fractional accrual. \(G\) is the rate/refill allowance; \(K\) permits bursts. This is not a strict rolling 100-cycle cap. The request/reply transaction is charged atomically; each committed packet is recorded once. Check that the selected burst cap can fund every enabled packet/transaction.

- Allowance/refill grid \(G\): **TBD — unlocked**.
- Burst cap \(K\): **TBD — unlocked**.
- Packet sizes \(c_U,c_Q,c_R,c_A,c_C\): **TBD — unlocked**.
- Per-engine reset and exact fixed-point/rational representation: preserve v0.2.3; implementation details to be verified by ENG.
- Report total system-wide bytes and push/update, request, reply, alarm and configuration bytes separately, including actual bytes per 100 observed cycles.

## 9. Sender, profiles and tie-breaking — D-011/D-012

- D-011 pending-trigger coalescing and latest-current-risk semantics are approved.
- D-008 reply reset and total-effect interpretation are approved.
- D-012 paired profile evaluation and deterministic tie-breaking are approved.
- Edge delta threshold, maximum silence, initial report, request-age threshold and other sender settings: **TBD — unlocked**.
- Profile A/B settings and warning thresholds: **TBD — unlocked**.
- Numerical tie tolerance: **TBD — unlocked**. Retain the deterministic tie procedure in v0.2.3; no byte-price penalty is introduced.

Both profiles must be evaluated on every held-out engine as paired replays. Preserve engine-level clustering for inference.

## 10. D-013 contingency

D-013 is **DORMANT / NOT APPROVED**. It is not activated by a failed or inconclusive \(D_{shift}\) gate. Any future proposal to activate it requires separate researcher approval, a documented **FROZEN CHOICE AFFECTED** assessment, and a new engine allocation/OOF/validation plan. No fallback allocation is specified here.

## 11. Reproducibility, deviations and lock conditions

- Record exact engine IDs and role membership for every outer fold.
- Record all predictor/OOF training-engine counts and fold mappings.
- Record the complete state grid, feasible-action signatures, lookup/backoff hierarchy and comparison-family manifest.
- Record all seeds and software/RNG versions relevant to the final runs; the bootstrap seed remains open.
- Record all metric definitions, tolerances, confidence/precision targets and invalid-run rules.
- Record every post-lock deviation with reason, impact and version history.

**This file remains UNLOCKED.** Do not fill the lock date/hash, create the \`prereg-locked\` tag, inspect final \(D_{shift}\) for tuning, run final held-out evaluation, or authorise implementation until the numerical parameters are justified, the D-014 allocation is confirmed (or infeasibility is documented), ENG has verified consistency, and the researcher explicitly approves the final preregistration.
