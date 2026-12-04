# [RES] Response to [ENG] Review — Agent Decision Models v0.1

**Repository:** bershaa0/thesis-agentic-semcom  
**ENG review commit:** 9d62e940efd8818c55fc1cb37264d709a679c29e  
**ENG review branch:** eng/agent-decision-models-v0.1-review  
**Reviewed document:** handoffs/ENG_review_agent_decision_models_v0.1.md  
**RES response:** [RES] Research & Methodology  
**Status:** Scientific reconciliation completed in draft v0.2; second [ENG] review required; no implementation authorised.

## 1. Executive response

The [ENG] review is accepted as a valid independent feasibility review. In particular, its criticism that v0.1 did not define a reproducible action-value estimand or fixed continuation policy is correct.

The principal resolution is to estimate **four-outcome terminal distributions** for candidate actions under a declared fixed-age continuation policy, then apply the monitor's profile-specific loss vector. This avoids conflating empirical outcome estimation with simulated maintenance preferences and avoids a separate model of the reply distribution.

V0.2 also:
- resolves the provisional hard-budget versus byte-price inconsistency in favour of a hard token-bucket rate/burst constraint only;
- explicitly defines a request as a compound request/reply followed by the fixed-age post-reply warning rule;
- masks a request after a current-cycle push has already delivered the same current risk;
- treats reply-induced sender changes as part of the total interactive-system effect;
- defines an abstract warning sink and a system-wide application-byte accounting boundary;
- proposes a full initial token bucket, exact fractional accrual and a first-cycle bootstrap report;
- defines pending-trigger, profile-pairing and deterministic tie conventions.

These are proposed methodological decisions, not approved decisions. No frozen choice is changed.

---

## 2. Answers to the ten outstanding research questions

### R1. Decision-value estimator target and continuation policy

**ENG concern:** WARN, WAIT and REQUEST require a reproducible terminal-outcome target and a fixed continuation convention.

**RES answer: accepted.** Estimate four-outcome distributions and apply the profile-specific loss vector:

\[
q_y^{\pi^{post}_\theta,\mu_\theta}(z,b,a)
=P(Y^{a,\pi^{post}_\theta,\mu_\theta}=y\mid z,b),
\qquad
Q_\theta(z,b,a)=\sum_yq_y(z,b,a)\ell_\theta(y).
\]

WARN and WAIT branches follow \(\mu_\theta\) after the first action. REQUEST receives the current-cycle \(p_t\), applies the fixed post-reply threshold rule \(\pi^{post}_\theta\) exactly once, then follows \(\mu_\theta\) from the next cycle.

**Correction to the previous v0.2 draft:** do not choose a fold-specific learned \(\nu_\theta=\arg\min(Q_{WARN},Q_{WAIT})\) when generating REQUEST labels. That creates a mismatch if the deployed post-reply rule is fitted on all development engines. Instead define one deterministic rule, shared by every training branch and held-out deployment:

\[
\pi^{post}_\theta(z^+,b^+)=
\begin{cases}
WARN,&r^+\geq\tau_\theta\text{ and alarm affordable},\\
WAIT,&\text{otherwise}.
\end{cases}
\]

This is the warning-threshold component of the fixed-age reference policy. It is not learned separately or changed across cross-fitting folds. The decision-aware monitor learns whether to REQUEST before receiving the reply; after a successful reply it uses this same fixed rule. Thus the counterfactual REQUEST target and deployed post-reply behaviour are identical by construction.

Training uses development-engine counterfactual replay, equal-engine weighting and the unchanged first-warning scorer. The offline failure cycle supplies the terminal label only; no future information enters the runtime state. No separate reply-distribution predictor is required.

The decision-aware monitor is a repeated one-step rollout relative to \(\mu_\theta\), not an exact POMDP solution. Held-out replay evaluates the actual deployed policy.

**Predictor safeguard:** value-estimator training may use engine-grouped out-of-engine risk predictions from the same frozen predictor specification, but the resulting predictor-output distribution shift must be validated as specified in the v0.2 Section 4.7. This is separate from the fixed post-reply rule; cross-fitting must not change \(\pi^{post}_\theta\).

### R2. Meaning of the single-predictor constraint

**RES answer: permit the downstream semantic action-value estimator, subject to an explicit scope distinction.**

The project retains one frozen **sensor-based prognostic predictor**:

\[
X_{\leq t}\longmapsto p_t.
\]

The monitor-side estimator is not another raw-sensor prognostic model. It maps semantic monitor histories and actions to terminal warning-outcome distributions under a declared continuation policy.

It:
- receives no raw sensor data;
- does not estimate RUL directly;
- does not alter or recalibrate the frozen predictor;
- is fitted only on development engines;
- is immutable during held-out replay.

This is compatible with the intended frozen-predictor control, provided “one predictor” means one sensor-based degradation predictor rather than prohibiting all downstream statistical decision models. V0.2 makes this distinction explicit. If the supervisor rejects this interpretation, implementation must stop and return to [RES].

### R3. Sparse/unseen states, uncertainty and engine-time representation

**RES answer: use a strictly monitor-observable state, engine-clustered support and a paired-loss upper-confidence-bound rule.**

The primary state contains: no-message indicator; latest delivered risk; age of that risk in observed cycles; change between the two latest delivered risks; last delivery type (bootstrap/push/reply); exact or binned shared balance; active profile; and action-feasibility mask.

The absolute engine cycle \(t\) is a replay coordinate only. It is used to order events, compute information age and score offline lead time, but is not a value-estimator feature. Engine ID is only a cluster/pairing key. Do not include total engine length, failure cycle, true RUL, \(t/F_e\), percentage lifetime elapsed or any future-derived variable. This is consistent with the proposal's exclusion of percentage-of-lifetime features.

For a state cell \(c\), candidate action \(a\) and fixed-age reference action \(a_\mu\), calculate the per-engine paired difference in terminal warning loss. Resample engine IDs with replacement, retaining all cycle rows and paired branches within each sampled engine. A deviation is eligible only when:
- unique contributing engines \(\geq n_{\min}\); and
- the one-sided \(1-\alpha\) cluster-bootstrap upper confidence bound for the paired loss difference \(Q(a)-Q(a_\mu)\) is strictly below zero.

If the exact cell fails, apply the fixed backoff order: remove risk-change bin; merge nearest information-age bins; merge nearest received-risk bins; then coarsen budget bins only within the same feasibility class. Preserve profile, no-message indicator, last-delivery type and feasibility class. If no parent passes both criteria, use \(a_\mu\). If multiple deviations pass, select the lowest estimated loss, then apply the preregistered tie rule.

The numerical \(n_{\min}\), \(\alpha\), bootstrap repetitions, bin boundaries and smoothing settings remain preregistration parameters. If ENG finds the max-statistic bootstrap computationally infeasible, it must propose an explicit family-wise alternative; unadjusted per-cell intervals are not acceptable. No cycle-row count substitutes for unique-engine support.

### R4. Hard budget versus separate byte-price term

**RES answer: hard token-bucket constraint only in the primary objective.**

The primary action rule is:

\[
\arg\min_{a\in\mathcal F_t}Q_\theta(z_t,B_t,a).
\]

There is no additional lambda_B times bytes term.

The request and reply costs are already reflected in:
- action feasibility;
- the reduced token balance;
- future message feasibility under the token-bucket recurrence.

A separate byte-price term would introduce an additional resource preference and may double-count the same resource opportunity cost. No monetary, energy or other independent per-byte disutility has been established.

The earlier lambda_B expression in multi_agent_system_spec.md was provisional and absent from the frozen decision log. V0.2 proposes resolving this inconsistency in favour of the hard-budget-only formulation. This is not a change to any of the five frozen choices, but it requires researcher approval.

### R5. Request after a same-cycle fresh push

**RES answer: REQUEST is masked.**

If the edge has delivered current-cycle p_t, the monitor already has the freshest available semantic risk estimate. A request would return the same value and incur additional bytes without information gain.

Therefore:

\[
\text{fresh push at }t\implies REQUEST\notin\mathcal F_t.
\]

This is an explicit protocol rule, not a learned preference. It is included in v0.2 and must be tested.

### R6. Does a reply reset the sender push reference?

**RES answer: yes; define the primary estimand as the total interactive-system effect.**

A successful reply delivers the current risk estimate to the monitor. The edge's next push should therefore be evaluated relative to the most recent successful semantic delivery, not only the most recent voluntary push.

Maintain separate diagnostic timestamps for last push and last reply, but update the sender's active freshness reference after either successful delivery.

This means different monitor request policies may cause different subsequent push schedules. That is a post-treatment mediator, not a different sender policy function.

The primary fixed-age versus decision-aware comparison estimates the total system effect of changing the monitor's request-selection policy, including downstream push suppression or changes. Report push counts/bytes and sender-reference resets as mechanism diagnostics. Do not condition the primary comparison on these post-treatment variables.

A controlled direct effect holding the realised push schedule fixed would be a separate experiment and is not proposed here.

### R7. Alarm endpoint and budget membership

**RES answer: define a common logical warning sink and include alarm bytes in the system-wide application budget.**

- Monitor-originated alarm: monitor -> warning sink.
- Edge-originated alarm: edge -> the same warning sink.

Charge the approved alarm packet once against the same system-wide application communication allowance. Record the first warning only after successful alarm delivery.

The budget is therefore a system-wide application-byte envelope, not a claim that the alarm packet traverses the physical edge-monitor link. Physical routing is outside scope.

This is consistent with the earlier architecture's inclusion of alarm packets and the existing alarm byte placeholder. [ENG] should verify that this boundary is technically represented consistently. If the researcher instead intends to measure only edge-monitor traffic, alarm bytes must be excluded for every policy and reported separately; that is an alternative accounting boundary requiring explicit approval.

### R8. Initialisation, first report and no-message state

**RES recommendation: full initial token bucket and a charged bootstrap update.**

\[
B_0=B_{\max}.
\]

At each cycle start, apply the normal refill/cap rule before messages. Because the initial bucket is full, the first refill creates no extra credit.

For monitor-based policies, send one bootstrap semantic risk update at the first observed cycle before the monitor's first decision. Charge it. The edge-issued-alarm baseline is edge-local and need not send this monitor bootstrap packet.

Require the burst cap to cover every enabled atomic message/transaction, especially:

\[
B_{\max}\geq c_{request}+c_{reply}.
\]

A no-message state is represented by a sentinel bottom, not by p=0. No request is permitted before the bootstrap event in the primary protocol. If configuration cannot fund the bootstrap packet, the configuration is invalid rather than silently switching to a request.

Initial balance, refill rate, burst cap and bootstrap packet cost remain preregistration parameters.

### R9. Pending push lifecycle

**RES answer: one coalesced pending flag.**

- An unaffordable push sets pending = true.
- Repeated triggers coalesce; they do not queue stale risk snapshots.
- When funding becomes available, transmit the latest current p_t.
- A successful push clears pending.
- A successful request reply also clears pending because it delivers current p_t.
- A warning or terminal engine state deactivates pending transmission.

This avoids duplicate push traffic after a reply and preserves the sender's local freshness objective.

### R10. Tie-breaking and profile assignment

**RES answer: deterministic lexicographic tie-break and paired profile evaluation.**

When action values tie within a preregistered numerical tolerance:

1. Prefer the action with lower immediate byte cost.
2. If costs also tie, fixed priority is WAIT, then WARN, then REQUEST.

This tie-break applies only to equal estimated warning loss; it is not a continuous byte-price penalty.

Run both urgency profiles on every held-out engine as paired replays. Use the same engine trajectory, predictor artifact, initial budget, edge policy, packet schema and event order. The edge never receives the active profile in the asymmetric condition. Resample engines as clusters and retain both profile runs together.

---

## 3. Additional scientific and methodological assumptions identified

### 3.1 Token bucket is a rate/burst envelope, not a strict rolling-window cap

With refill rate rho=G/100 and burst cap K, the token bucket permits:

\[
C_{u:u+n-1}\leq K+\rho n.
\]

Thus G is the nominal refill rate, not a strict maximum for every 100-cycle interval. Actual bytes per 100 observed cycles must be reported. If a strict rolling 100-cycle maximum is intended, the budget mechanism must change; v0.2 recommends retaining the existing token bucket and describing it accurately.

Use exact fractional accrual (for integer G, hundredths of a byte) rather than per-cycle rounding.

### 3.2 Predictor-output distribution-shift validation

Out-of-engine/cross-fitted risk predictions used to train the value estimator may come from predictors trained on fewer engines than the final fold predictor used at deployment. This can shift the distribution of semantic risk states.

Use the independent inner tune engines as an out-of-sample probe. On the same tune engine-cycle rows, compare:
- \(p^{full}\), produced by the final fold predictor trained on all permitted predictor-fit engines; and
- \(p^{cf}\), produced by the fold predictor assigned using the same deterministic fold rule as training OOF predictions.

Also compare the OOF training-output distribution with \(p^{full}\) on tune engines. Report engine-weighted mean, standard deviation and quantiles; KS and Wasserstein-1 distances; changes in warning-threshold crossing rates; and Brier/reliability summaries against the offline 30-cycle target. Use engine-clustered bootstrap intervals. Predefine practical tolerances before viewing outer held-out outcomes. Do not recalibrate the frozen predictor on held-out engines.

If the shift exceeds tolerance, stop and return to [RES]. A possible fallback is an engine-disjoint predictor-fit/value-estimator arrangement in which the same frozen predictor artifact generates both value-estimator training inputs on separate engines and held-out inputs. **FROZEN CHOICE AFFECTED — conditional fallback only:** this changes the predictor fitting-engine allocation and fitted artifact, so it requires researcher approval and proposed D-013 before adoption. It does not change predictor family, target, features, engine-level split-before-windowing or the requirement that all policies share one predictor artifact. The primary v0.2 procedure does not invoke this fallback.

### 3.3 Same-cycle request/reply is an idealised simulation assumption

The request returns the current p_t computed before the monitor's decision. This is causal in a sequential software replay, but assumes zero latency and reliable delivery. It is not evidence of physical network feasibility.

### 3.4 Counterfactual replay assumes communication does not alter degradation

All action branches reuse the same recorded sensor trajectory because the communication policy does not alter the engine's physical evolution in this experiment. This assumption must be stated in the thesis and limits causal claims to the simulated communication system.

### 3.5 Decision-value estimator is approximate

The state abstraction is partially informative and may be sparse. The fixed-age continuation gives a well-defined reference value but does not solve the full POMDP. V0.2 therefore calls the decision-aware policy a one-step rollout/policy-improvement heuristic and evaluates its actual performance on held-out engines.

### 3.6 Opportunity-cost sign correction

The policy-conditional debit effect (OC^{ref}=V_{paid}-V_{free}) is not guaranteed nonnegative under a fixed, potentially non-optimal continuation. A debit may suppress an unhelpful future communication action and reduce the loss under that fixed policy. The nonnegativity theorem applies only to the exact optimal value over nested feasible-policy sets when extra tokens can be ignored. Do not clip negative policy-conditional estimates; report signed estimates and engine-clustered uncertainty. The policy-conditional information benefit is likewise not automatically the canonical Bayesian EVSI.

---

## 4. ENG finding disposition

| ENG finding | RES disposition |
|---|---|
| E01–E03 shared bucket and atomic request/reply | Accepted; one manager owns balance and ledger, transaction commits both packets atomically |
| E04 current ledger/bucket insufficient | Accepted; implementation contract requires manager-level exactly-once invariants |
| E05–E06 same-cycle sequence/current p_t | Accepted; deterministic order and current-cycle reply specified |
| E07 request after same-cycle push | Resolved: mask REQUEST |
| E08 scorer boundaries | Preserved exactly |
| E09 alarm endpoint | Resolved provisionally: common warning sink, included in system-wide application budget |
| E10–E12 semantic value estimator/offline labels | Accepted with fixed-age continuation, fixed post-reply rule and four-outcome distribution |
| E11 estimator under-specified | Resolved in v0.2; branch target and continuation defined |
| E13 sparse states | Resolved provisionally with engine support, hierarchical backoff, cluster uncertainty and reference fallback |
| E14 fairness | Accepted; same sender function and common controls |
| E15 reply resets sender state | Resolved: yes; total interactive-system effect, report mediation |
| E16 interfaces/replay incomplete | Accepted as engineering work after approval; no implementation here |
| E17 scorer integration | Preserve current scorer; warning only after successful delivery |
| E18 decision trace | Accept all ENG trace fields; internal IDs remain out-of-band unless added to packet schema |
| E19 initialisation/pending push | Resolved provisionally: full bucket, bootstrap report, coalesced pending flag |
| E20 failure cycle | Process failure-cycle observation/actions, then MISSED if no warning; no next cycle |
| E21 current tests insufficient | Accepted; ENG's requested test suite is an implementation acceptance condition |
| E22 objective reconciliation | Resolved provisionally in favour of hard budget only; no lambda_B term |

---

## 5. Proposed additions to context/02_DECISIONS.md

**Do not append these entries yet.** They are proposed for researcher approval after the second ENG review.

### Proposed D-005 — Constrained warning-loss objective

Use expected four-outcome warning loss subject to one shared token-bucket rate/burst constraint. Do not add a separate byte-price term in the primary objective.

### Proposed D-006 — Decision-value estimator

Estimate four-outcome distributions for WARN/WAIT/REQUEST branches under a fixed-age reference continuation, using monitor-observable semantic state and development-only counterfactual replay. This is a downstream policy-value estimator, not a second raw-sensor prognostic predictor.

### Proposed D-007 — Redundant same-cycle request

Mask REQUEST when a current-cycle push has already delivered the current risk estimate.

### Proposed D-008 — Reply resets sender reference

A successful reply resets the edge's last-semantic-delivery reference. The fixed-age versus decision-aware comparison estimates the total interactive-system effect; sender-push changes are reported as mediators.

### Proposed D-009 — Alarm boundary

Route alarms to a common logical warning sink and include them once in the system-wide application-byte budget.

### Proposed D-010 — Token-bucket semantics

Treat nominal bytes/100 cycles as the refill rate under a rate/burst token bucket. Initialise each engine at full burst capacity and use exact fractional accrual.

### Proposed D-011 — Pending push lifecycle

Coalesce pending triggers; a successful push or reply clears the pending flag; transmit the latest current risk when funding becomes available.

### Proposed D-012 — Profile pairing and tie-breaking

Evaluate both urgency profiles on every held-out engine as paired replays and use a preregistered deterministic tie rule.

### Proposed D-013 — Conditional predictor/value split fallback

Only if the preregistered OOF-versus-final predictor-output shift check fails, approve a disjoint predictor-fit/value-estimator-fit engine allocation and document the reduced predictor-fit sample. This affects the frozen predictor fitting allocation and is not approved or activated by v0.2.

None of these proposals changes the frozen predictor, warning windows, engine-level split-before-windowing, application-byte accounting principle or common packet encoding.

---

## 6. Required second [ENG] review

Please independently review the corrected proposal/agent_decision_models_v0.2.md and classify each item:

1. Is the four-outcome action-value estimand reproducible under \(\mu_\theta\)?
2. Are REQUEST target generation and held-out deployment aligned by the identical fixed \(\pi^{post}_\theta\), with no fold-specific learned post-reply action?
3. Is the predictor-output shift diagnostic valid: OOF versus final predictor on independent tune engines, paired \(p^{cf}\) versus \(p^{full}\), engine-weighted distribution/calibration metrics and a preregistered stop/fallback rule?
4. Is the monitor state fully observable and appropriately restricted to semantic message state, information age, delivery type, budget, profile and feasibility?
5. Is absolute engine cycle correctly retained only as a replay coordinate, with engine ID only as a cluster key and no lifetime-derived feature?
6. Is the paired engine-cluster bootstrap rule implementable: \(n_{eng}\geq n_{\min}\) and one-sided \(UCB_{1-\alpha}(\Delta_a)<0\)?
7. Is the deterministic backoff order and preservation of profile/no-message/delivery-type/feasibility strata adequate?
8. Is the corrected distinction between policy-conditional \(OC^{ref}\) and optimal-value nonnegativity mathematically valid?
9. Are the free/paid reply branches matched on the same current-cycle \(p_t\), with only the budget debit differing?
10. Are the hard-budget-only objective and token-bucket rate/burst interpretation correctly represented?
11. Are full-bucket initialisation, bootstrap update and burst-cap feasibility coherent across policies?
12. Are reply-reset mediation and the total interactive-system estimand measurable?
13. Is the warning-sink budget boundary technically unambiguous?
14. Are pending-trigger handling and the same-cycle fresh-push request mask deterministic?
15. Are profile pairing, tie-breaking, traces and scorer integration sufficiently specified?

For each item return one classification:
- **FEASIBLE AS WRITTEN**
- **FEASIBLE WITH CLARIFICATION**
- **NOT FEASIBLE**
- **RESEARCH DECISION REQUIRED**

For every clarification/blocker, identify the smallest compatible resolution. Do not choose numerical loss weights, thresholds, bin boundaries, support cutoffs, packet sizes, token rates, burst values, bootstrap counts or confidence levels.

No code, tests or implementation are authorised by this handoff. [CDX] remains blocked until the researcher approves the scientific specification and ENG confirms the implementation contract.