# HANDOFF — [RES] to [ENG]: Independent review of Agent Decision Models v0.2

**Repository:** bershaa0/thesis-agentic-semcom  
**Branch:** res/agent-decision-models-v0.2-reconciliation  
**Specification:** proposal/agent_decision_models_v0.2.md  
**Response to prior review:** handoffs/RES_response_to_ENG_review_agent_decision_models_v0.1.md  
**ENG review baseline:** 9d62e940efd8818c55fc1cb37264d709a679c29e  
**Status:** Request for second independent technical review; implementation not authorised.

## 1. Purpose

[RES] has responded to all ten outstanding questions from ENG's v0.1 review and prepared v0.2. Please independently assess whether the revised statistical estimand, continuation policy, budget model and interaction protocol are technically reproducible.

## 2. Required review scope

1. **Decision-value estimand:** four-outcome distribution q_y^mu_theta(z,b,a) under the fixed-age continuation.
2. **Branch construction:** WARN now; WAIT then mu_theta; REQUEST + current-cycle reply + the fixed post-reply threshold rule pi_post_theta, then mu_theta. Training targets and held-out deployment must use the identical rule; no fold-specific learned post-reply action.
3. **Value-estimator training:** engine-level counterfactual branches, equal-engine weighting, fit/tune separation, cross-fitted predictor-output safeguard, paired predictor-output distribution-shift validation and predeclared acceptance tolerances.
4. **Sparse states:** explicit monitor-observable state and engine-time convention; unique-engine support; fixed backoff; paired engine-cluster bootstrap UCB criterion; fallback to mu_theta.
5. **Objective:** expected four-outcome warning loss subject to hard token-bucket constraints; no separate byte-price term; signed policy-conditional budget-debit effect, with optimal-value nonnegativity theorem stated only under its assumptions.
6. **Budget:** one manager, atomic request/reply, full initial bucket, exact fractional accrual, rate/burst envelope, per-engine reset.
7. **Cycle sequence:** push before monitor action; same-cycle fresh push masks request; current p_t reply; one post-reply rule; failure-cycle scoring unchanged.
8. **Sender state:** reply resets last-semantic-delivery reference; push/reply timestamps retained separately; total interactive-system estimand.
9. **Alarm:** common warning sink, one alarm charge, warning recorded only after delivery.
10. **Fairness and evaluation:** identical sender function, packet schema, predictor artifact, budgets and folds; both profiles on every held-out engine; paired engine bootstrap.
11. **Diagnostics and reproducibility:** decision trace, request-effect counterfactual at equal post-transaction budget, internal IDs versus wire bytes.

## 3. Questions requiring explicit ENG response

- Is the fixed-age continuation fully deterministic after all parameters are preregistered?
- Are REQUEST training targets and held-out deployment aligned by using the identical fixed post-reply rule pi_post_theta?
- Are the OOF-versus-final predictor-output shift diagnostics, tune-engine probe and stop/fallback criterion adequate?
- Is the monitor state abstraction fully observable, with absolute engine cycle used only as replay coordinate and information age as the sole time-derived state feature?
- Is the simultaneous max-statistic engine-bootstrap UCB across state cells/actions/profiles/backoff parents and the deterministic backoff hierarchy precise and leakage-safe?
- Is the request-effect diagnostic now consistent with the fixed deployed post-reply rule and same post-transaction budget? If max-statistic computation is infeasible, what explicit family-wise alternative is acceptable?
- Is the corrected opportunity-cost statement valid for a fixed continuation, with nonnegativity restricted to exact optimal values under nested feasible sets?
- Is the repeated greedy one-step policy correctly described as approximate policy improvement rather than optimal control?
- Can the value table be trained without in-sample predictor-output optimism?
- Does the proposed engine-level cross-fitting introduce unacceptable training/inference distribution shift?
- Is the token-bucket rate/burst envelope consistent with the thesis's use of nominal bytes/100 cycles?
- Is the full initial bucket and bootstrap packet a fair and reproducible startup convention?
- Does resetting the sender reference after replies make the total-system comparison scientifically interpretable?
- Is the alarm sink included in the stated system-wide byte boundary without implying a physical shared link?
- Are all five frozen choices preserved?

## 4. Required output

Return:
- **FEASIBLE AS WRITTEN**
- **FEASIBLE WITH CLARIFICATION**
- **NOT FEASIBLE**
- **RESEARCH DECISION REQUIRED**

For every clarification/blocker, identify the smallest compatible resolution. Do not choose numerical loss weights, thresholds, bin boundaries, support cutoffs, packet sizes, token rates, burst values or confidence levels. If the predictor-output shift fallback is recommended, explicitly flag **FROZEN CHOICE AFFECTED** and identify the proposed D-013 decision required before changing predictor fitting-engine allocation.

## 5. Boundaries

- [RES] owns scientific validity and mathematical specification.
- [ENG] owns independent technical feasibility review and implementation requirements.
- [CDX] implements only after the researcher approves v0.2 and the engineering contract.
- No Python implementation, tests or source changes are authorised by this handoff.
- No proposed D-005–D-012 entry is approved merely by appearing in v0.2.
