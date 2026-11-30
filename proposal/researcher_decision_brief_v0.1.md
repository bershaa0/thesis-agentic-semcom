# [RES] Researcher Decision Brief — Agent Decision Models v0.1

**Date:** 2026-11-30  
**For:** Researcher decision on proposed D-005 through D-015; D-009 approved  
**Current specification:** `proposal/agent_decision_models_v0.2.2.md`  
**Historical baseline:** `proposal/agent_decision_models_v0.2.1.md` (preserved unchanged)  
**ENG audit:** `handoffs/ENG_FD001_feasibility_preflight.md` on `eng/fd001-empirical-preflight`  
**Status:** D-009 APPROVED BY RESEARCHER; ALL OTHER PROPOSALS PENDING

---

## 1. Executive summary

ENG has verified the actual FD001 files: the training cohort contains **100 unique engines and 20,631 rows**, with 26 numeric columns and no reported missing/non-finite values, duplicate engine-cycle keys or cycle gaps. The existing seed-42, five-fold split is reproducible. Each fold has:

\[
|D_{test}|=20,\quad |D_{tune}|=20,\quad
|D_{pred}|+|D_{shift}|=60.
\]

The raw-data integrity and split-arithmetic questions are resolved. The policy-dependent gates are not: predictor/OOF streams, replay, state/action bins, reference-policy parameters, support thresholds and acceptance tolerances are not yet available or locked. Thus action support, \(|\mathcal J|\), joint occupancy, backoff/fallback rates, four-outcome validation and bootstrap-gate precision remain **unknown/not generated**, not zero.

**RES recommendations:** accept D-005–D-012 and D-015 in principle; approve D-014's independent-validation principle but defer its numeric allocation until predictor and validation minima are justified; keep D-013 dormant and conditional. These recommendations are not approvals.

Source: [ENG FD001 empirical feasibility preflight](https://github.com/bershaa0/thesis-agentic-semcom/blob/eng/fd001-empirical-preflight/handoffs/ENG_FD001_feasibility_preflight.md).

## 2. Decisions D-005 through D-012

All are proposals in v0.2.1 and are absent from the current decision log.

| Decision | What is being decided and why it matters | RES position | Consequence of approval / rejection | Numerical or protocol items still required |
|---|---|---|---|---|
| **D-005 — Primary objective** | Minimise expected four-outcome warning loss subject to one shared token-bucket constraint; no separate byte-price term. The budget is already represented in balance and action feasibility, so a separate byte penalty may double-count communication cost and requires an arbitrary exchange rate. | **Accept**, if the research question is warning performance under a declared communication envelope. Report bytes/budget use as secondary outcomes. | Approval makes communication a hard rate/burst constraint, not a second scalar penalty. Rejection requires a justified alternative objective before implementation; the earlier provisional scalarised expression must not silently prevail. | Four-outcome loss weights/normalisation; profile settings; token rate/cap and packet costs. No byte-price coefficient if accepted. |
| **D-006 — Decision-value estimator** | Estimate four-outcome distributions for WARN/WAIT/REQUEST under the fixed-age continuation. REQUEST training targets and deployment must use the same fixed post-reply rule; use monitor-observable states and development-engine counterfactual replay. This keeps the training estimand aligned with runtime behaviour and prevents future-information leakage. | **Accept.** Describe the policy as repeated one-step improvement, not globally optimal POMDP control. | Approval fixes branch targets and continuation consistency. Rejection requires a replacement action-value estimand, continuation and post-request rule. | Four-class loss weights; fixed-age warning/request thresholds; post-reply rule; state bins/support; branch construction and estimator tuning. |
| **D-007 — Redundant request rule** | Mask REQUEST after a current-cycle push has already delivered the current \(p_t\). Otherwise the request/reply may purchase information already received. | **Accept.** | Approval prevents same-cycle redundant communication. Rejection requires a defensible definition of what additional information the request obtains. | No threshold; lock successful-push definition and exact event order. |
| **D-008 — Sender reference and estimand** | A successful reply resets the sender's last-semantic-delivery reference. Fixed-age versus decision-aware estimates the total interactive-system effect; sender-push changes are reported as mediators. | **Accept**, with the total effect clearly distinguished from descriptive mediator analysis. | Approval aligns sender state with delivered information and includes induced push changes in the total effect. Rejection requires another reset convention and revised estimand. | Edge-sender parameters and exact reply/reset/event semantics. |
| **D-009 — Communication accounting** | Include edge-monitor messages and warning-alarm delivery to a common logical sink in one system-wide application-byte budget; charge each alarm exactly once and report alarm bytes separately. | **APPROVED by researcher (2026-11-30).** | The accounting boundary is binding across policies. It does not represent physical network traffic, latency or energy. | Alarm packet schema, serialized byte size and delivery-success convention remain to be preregistered; no numerical cost was approved. |
| **D-010 — Token-bucket semantics** | Treat \(G\) as the refill allowance in bytes per 100 observed cycles, with burst cap \(K\), full initial bucket and exact fractional accrual. This is a rate-plus-burst envelope, not a strict rolling 100-cycle cap. | **Accept** if rate-plus-burst is the intended constraint. Do not describe it as a rolling-window maximum. | Approval fixes refill, cap, initial balance and per-engine reset. Rejection requires a different budget mechanism and changes the simulation contract. | Allowance grid \(G\), cap \(K\), packet costs \(c_U,c_Q,c_R,c_A,c_C\), exact accrual convention and check that \(K\) can fund each enabled packet/transaction. |
| **D-011 — Pending push** | Coalesce repeated triggers into one pending push; a successful push or reply clears it; when affordable, send the latest current risk. This avoids stale queues under budget scarcity. | **Accept.** | Approval fixes pending-state transitions and latest-value behaviour. Rejection requires another queue discipline and its byte/freshness consequences. | Sender trigger parameters, pending-state transitions, event ordering and definition of latest current risk. |
| **D-012 — Profiles and ties** | Evaluate both urgency profiles on every held-out engine as paired replays and use a deterministic tie rule. Pairing controls engine difficulty; deterministic ties make action choice reproducible. | **Accept.** | Approval supports paired profile contrasts and reproducible action selection. Rejection risks profile/sample confounding or implementation-dependent ties. | Profile A/B settings and weights; numerical tie tolerance and action-priority order. |

## 3. D-013 — Conditional predictor/value split fallback

**Decision.** Only if the independent predictor/state-shift gate fails may the researcher consider a separate engine-disjoint predictor-fit/value-estimator-fit arrangement, documenting the reduced predictor-training sample.

**Why it matters.** This changes which engines fit the predictor and which support value estimation. It changes the fitted predictor artifact and data-flow allocation; it is not a harmless tuning adjustment.

**RES position.** Keep D-013 **conditional, dormant and unapproved**. A failed or inconclusive gate returns to RES/researcher. It does not automatically activate D-013.

**FROZEN CHOICE AFFECTED if invoked.**

Explicit researcher approval is required before changing predictor fitting-engine allocation or refitting under that allocation. ENG and CDX cannot activate it independently.

- **If approved:** a separate fallback design, engine manifest, OOF mapping, training counts and validation plan must be specified.
- **If rejected:** retain the primary design; if its independent gate does not pass, learned deviations do not proceed to \(D_{test}\).
- **Numerical items:** predictor-fit/value-fit counts and IDs, inner OOF folds/training sizes, support minimums and any revised validation requirements.

## 4. D-014 — Independent \(D_{shift}\) partition and allocation

### Decision and rationale

Approve or reject a distinct, engine-disjoint \(D_{shift}\) role within each outer fold:

- \(D_{pred}\): fit the frozen predictor and generate engine-level OOF predictions/branch targets for value-estimator training.
- \(D_{shift}\): one-time independent validation of predictor/state occupancy and four-outcome value estimation.

The existing \(D_{test}=20\) and \(D_{tune}=20\) roles remain unchanged. The residual pool must satisfy:

\[
|D_{pred}|+|D_{shift}|=60.
\]

Both roles must be non-empty, but that arithmetic minimum is not a scientifically adequate sample-size rule.

### Allocation trade-off

| Strategy | Benefit | Cost / risk | Defensible only when |
|---|---|---|---|
| **Predictor-priority** — larger \(D_{pred}\), smaller \(D_{shift}\) | More engines for full predictor, OOF predictors and value-estimator training/support. | Fewer independent validation clusters; wider simultaneous bounds and greater risk of an inconclusive gate. | Predictor adequacy is the binding concern and \(D_{shift}\) still meets a justified precision minimum. |
| **Validation-priority** — smaller \(D_{pred}\), larger \(D_{shift}\) | More independent engines for occupancy, Brier, calibration and fallback validation. | Weaker full/OOF predictor training and potentially less state/action support for value estimation. | Predictor/OOF adequacy is already defensible at the smaller \(D_{pred}\) size. |
| **Intermediate compromise** | Shares the limited cohort between both purposes. | “Balanced” is not automatically optimal; both roles may remain underpowered. | Both roles independently meet predeclared minima and the compromise has a stated rationale. |

With \(K_{inner}\) approximately balanced OOF folds, each OOF predictor trains on roughly:

\[
|D_{pred}|\left(1-\frac{1}{K_{inner}}\right)
\]

engines; exact counts depend on the frozen engine manifest. The full predictor uses all \(D_{pred}\) engines. Thus shrinking \(D_{pred}\) also shrinks the OOF training samples. Conversely, a small \(D_{shift}\) weakens the independent simultaneous max-\(t\) gate. The raw audit cannot determine which role is the binding constraint.

### RES recommendation — approve the principle, defer the number

First establish, before opening \(D_{shift}\):

- \(n_{pred,min}\): minimum predictor-fit cohort supporting acceptable predictor/OOF adequacy and development branch support.
- \(n_{shift,min}\): minimum independent validation cohort supporting the preregistered precision and simultaneous gate.

An admissible allocation \(x=|D_{pred}|\) must satisfy:

\[
n_{pred,min}\leq x\leq60-n_{shift,min},
\qquad |D_{shift}|=60-x.
\]

This is a decision rule, not a selected allocation. ENG's audit supplies neither minimum; no numeric split is justified yet. If the interval is empty, the four-role design cannot meet both requirements within 60 engines. Return to the researcher; do not relax tolerances, merge \(D_{shift}\) with tuning or use test engines.

**Approval consequence:** fixes the independent-role principle; exact counts and engine IDs remain pending.  
**Rejection consequence:** v0.2.1's four-role validation cannot proceed; the researcher must explicitly choose another valid design.  
**Still required:** per-fold counts/IDs; \(K_{inner}\); exact OOF training sizes; \(n_{pred,min}\), \(n_{shift,min}\); precision/confidence rationale; deterministic role-manifest procedure.

Across outer folds, engines rotate roles. Do not treat the five fold appearances as five independent copies; pooled uncertainty must cluster by persistent engine ID.

## 5. D-015 — Reference-action-stratified simultaneous inference

**Decision.** Approve paired comparisons indexed by:

\[
(k,\theta,c,r,a),
\]

where \(r\) is the actual fixed-age reference action at the exact monitor state/balance and \(a\) is a feasible alternative. The exact feasible-action signature is preserved in each cell/parent. Candidates in one \((k,\theta,c,r)\) stratum use the same matched rows and engines. The finite family includes folds, profiles, cells/parents, reference actions and alternatives; positive engine multipliers are shared by persistent engine ID.

**Why it matters.** WARN, WAIT and REQUEST are different baselines. Pooling states with different actual reference actions can compare an alternative against the wrong baseline; pooling different feasible-action sets can compare different row populations. Stratification preserves the paired counterfactual estimand. The simultaneous bound addresses selection across many candidate comparisons.

**RES recommendation.** Accept. The loss of support within smaller strata is preferable to invalid pooled comparisons.

- **If approved:** comparisons are correctly matched and multiplicity-aware; the larger family may reduce the number of supported deviations and increase fallback to the fixed-age reference. Bounds remain conditional on frozen predictor/OOF artifacts, tuning and state/continuation choices—not full-pipeline predictor-refitting uncertainty.
- **If rejected:** another method must preserve the same actual comparator and feasible matched population. Simply pooling reference actions/feasibility sets is not recommended.
- **Still required:** \(n_{min}\); finite state grid and parent rules; feasibility signature; \(B_{boot}\), \(\alpha\), RNG algorithm/version and seed; multiplier and inverse-ECDF conventions; numerical precision; invalid-replicate rule; deterministic tie tolerance/priority. The actual \(\mathcal J\) and its size remain unknown until replay exists.

## 6. Outstanding preregistration checklist

The current `experiments/PREREG.md` still has blanks/placeholders for the alternative window, packet sizes, allowance grid, burst cap, profiles, decision costs, seeds and bootstrap repetitions. Complete the following before any \(D_{shift}\) inspection or final held-out run.

### Objective, outcomes and reference policy
- [ ] Record researcher disposition for D-005–D-008, D-010–D-012 and D-015. D-009 is already approved and recorded.
- [ ] Four-outcome loss weights/normalisation for profiles A/B, including positive missed-warning penalty.
- [ ] Shared versus profile-specific warning threshold.
- [ ] Fixed-age continuation \(\mu_\theta\): warning threshold, request-age threshold and post-reply rule.
- [ ] Confirm primary [5,30] window; specify whether/how alternative [10,40] is used.
- [ ] Counterfactual branch construction for WARN, WAIT and REQUEST.

### Roles, predictor and shift validation
- [ ] D-014 disposition; justify \(n_{pred,min}\) and \(n_{shift,min}\).
- [ ] Per-fold \(D_{pred}/D_{shift}\) counts and exact IDs; retain 20 \(D_{test}\), 20 \(D_{tune}\), 60 residual engines.
- [ ] Inner OOF fold count/assignment; exact training-engine counts for every OOF predictor and \(f^{full}\); \(D_{shift}\) \(p^{cf}\) mapping.
- [ ] Predictor/state variables; finite state grid, bins, boundaries and state-generation policy.
- [ ] Exact feasible-action signature; ensure parents preserve it.
- [ ] Shift metrics: per-engine and aggregate TV/\(D^{max}\), marginal-risk and threshold-crossing differences; practical tolerances.
- [ ] One-time \(D_{shift}\) rule and no-retuning/no-tolerance-relaxation protocol.

### Value estimator, support and fallback
- [ ] Value-estimator specification/training/tuning; frozen \(D_{pred}\)-only action/profile climatology baseline.
- [ ] D-015 disposition; \(n_{min}\); finite family \(\mathcal J\); reference-action strata and parent-generation/deduplication rules.
- [ ] Fixed reliability bins, unique-engine support per bin and minimum supported-bin mass.
- [ ] Brier non-inferiority, classwise calibration-in-the-large, reliability-gap and supported-mass tolerances.
- [ ] Maximum exact/pooled/backoff reliance and overall/eligible-state unsupported-fallback rates.
- [ ] Empty-cell/branch, zero-decision-point engine, unsupported-state and undefined-metric reporting; no fabricated scores or discarded invalid validation replicates.

### Bootstrap and inference
- [ ] Validation metric family; engine-clustered simultaneous max-\(t\), confidence level, repetitions, standard-error/quantile conventions and inconclusive-gate rule.
- [ ] Action-value bootstrap: positive exponential weights, \(B_{boot}\), \(\alpha\), RNG algorithm/version/seed, inverse-ECDF quantile, numerical precision and invalid-replicate rule.
- [ ] One multiplier per persistent engine ID across folds/comparisons; cycle rows are not independent units.
- [ ] State conditional inference scope and exclusion of full predictor-refitting/retuning uncertainty.

### Sender, packet, budget and evaluation
- [ ] Edge-sender parameters; pending-trigger coalescing and reply-reset convention.
- [ ] Packet schema and actual application-byte costs for update, request, reply, alarm and configuration.
- [ ] Token allowance/refill grid \(G\), burst cap \(K\), full initial balance, exact fractional accrual, per-engine reset and \(K\)-feasibility check.
- [ ] Bootstrap packet convention and policy-specific startup cost.
- [x] D-009 accounting boundary approved: common logical sink, once-only alarm charging and separate alarm-byte reporting.
- [ ] Finalise alarm packet schema and numerical application-byte size; these were not set by D-009.
- [ ] Same-cycle push/request mask and exact event order.
- [ ] Deterministic tie tolerance and action priority.
- [ ] Both urgency profiles paired on every held-out engine.
- [ ] Request-effect diagnostic denominator and same-post-transaction-budget counterfactual.
- [ ] Engine ID/cycle index remain grouping/replay coordinates; only monitor-observable information age enters the primary value-estimator time state.
- [ ] Record every post-lock deviation with reason and version history.

**Already specified/frozen and not to be reopened here:** seed 42, five outer folds, tune fraction 0.25, primary [5,30] window, 30-cycle predictor target, engine-level split-before-windowing, application-level byte accounting and common packet encoding. The alternative [10,40] window, inner OOF folds and the numerical packet/budget/profile settings remain unresolved. If D-005 is approved, do not fill a separate byte-price coefficient.

## 7. Researcher disposition — completion required

| Decision | RES recommendation | Researcher decision |
|---|---|---|
| D-005 | Accept constrained warning-loss objective | Pending |
| D-006 | Accept four-outcome estimator under fixed continuation | Pending |
| D-007 | Accept same-cycle redundant-request mask | Pending |
| D-008 | Accept reply reset and total interactive-system estimand | Pending |
| D-009 | Approved: common logical sink, once-only alarm charge and separate alarm-byte reporting | **Approved by researcher (2026-11-30)** |
| D-010 | Accept rate-plus-burst token bucket | Pending |
| D-011 | Accept coalesced pending push/latest-risk rule | Pending |
| D-012 | Accept paired profiles and deterministic ties | Pending |
| D-013 | Keep conditional/dormant; frozen choice affected if invoked | Pending |
| D-014 | Approve independent validation principle; defer numeric allocation | Pending |
| D-015 | Accept reference-action-stratified simultaneous inference | Pending |

## 8. Final RES position

The raw-data audit supports moving to researcher-level decisions; it does not demonstrate adequate policy-dependent support or a passing validation gate. D-014 is the immediate design decision: approve the distinct validation role only with a defensible process for setting both predictor and validation minima. No numeric allocation can be selected from the audit alone.

D-009 is approved and recorded in `context/02_DECISIONS.md`. Its accounting boundary is now reflected in `proposal/agent_decision_models_v0.2.2.md`; the alarm packet schema and numerical size remain open. D-015 remains recommended because it compares each candidate with the actual reference action on the same feasible matched population, accepting the trade-off of smaller strata and potentially more fallback. D-013 remains a separate contingency and, if invoked, **FROZEN CHOICE AFFECTED**.

This brief records D-009 but does not approve any other decision. `context/02_DECISIONS.md` has been updated only for D-009; `experiments/PREREG.md` remains unchanged and unlocked. The historical v0.2.1 specification is preserved. No agents are implemented; CDX remains blocked pending the remaining researcher decisions, completed preregistration, policy-dependent evidence and ENG confirmation.
