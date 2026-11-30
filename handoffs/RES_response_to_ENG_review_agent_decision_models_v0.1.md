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

**ENG concern:** The value of WAIT and REQUEST is underdetermined unless the continuation policy is fixed. ENG recommends estimating four-outcome distributions and applying the profile loss vector.

**RES answer: accepted, with the following formal definition.**

Use the fixed-age push–pull comparator mu_theta as the reference continuation policy. For each monitor-observable state z, budget b and first action a in {WARN, WAIT, REQUEST}, estimate:

\[
q_y^{\mu_\theta}(z,b,a)
=
P(Y^{a,\mu_\theta}=y\mid z,b),
\quad y\in\{P,T,L,M\}.
\]

Then calculate:

\[
Q_\theta^{\mu_\theta}(z,b,a)
=
\sum_y q_y^{\mu_\theta}(z,b,a)\ell_\theta(y).
\]

The estimator therefore stores/estimates the four outcome probabilities, not only a scalar expected loss. This permits one empirical outcome model to be evaluated under different simulated urgency profiles.

**Continuation convention:**

- WARN: issue the warning now; terminal outcome is scored.
- WAIT: wait this cycle, then follow mu_theta from the next cycle.
- REQUEST: acquire current-cycle p_t, apply nu_theta once (the lower estimated-loss WARN/WAIT choice using the updated semantic state and post-transaction budget), then follow mu_theta from the next cycle.

The fixed-age continuation includes the same edge sender policy and preregistered warning/request thresholds. It is fixed before held-out evaluation.

The decision-aware policy repeatedly chooses a one-step action using these Q values. This is a rollout/one-step policy-improvement heuristic, not exact POMDP optimisation. No optimality guarantee is claimed; its value is assessed by held-out replay.

**Training procedure:**

1. Preserve the existing outer engine-level folds.
2. Use development engines only to generate monitor-observable states.
3. Generate WARN and WAIT branches on the same observed engine trajectory under mu_theta.
4. Fit WARN/WAIT outcome values, then use engine-grouped cross-fitting to select nu_theta for REQUEST branches; the request branch receives current-cycle p_t, applies nu_theta once, then follows mu_theta from the next cycle.
5. Use the offline failure cycle only to assign each branch's terminal outcome.
6. Estimate outcome frequencies with equal-engine weighting within each state/action cell.
7. Use tune engines for state bins, smoothing, support thresholds and fallback selection.
8. Freeze the estimator before held-out replay.

The state key may contain received risk, message age, received-risk changes, profile, budget state and action feasibility. It may not contain raw sensors, untransmitted risk values, true RUL, future sensor values or held-out labels.

For request branches, the current p_t is known to the offline branch generator because the edge has observed the current sensor row. At runtime, the monitor sees it only after the request/reply. Fit WARN/WAIT values first; use engine-grouped cross-fitting of those values to select nu_theta for each development request branch; then estimate REQUEST outcome distributions by direct branch replay. This avoids a separate conditional reply-distribution predictor and avoids using an engine's own outcome to choose its post-reply action.

**Additional safeguard:** development risk outputs used to train the value estimator should be out-of-engine predictions from the same frozen predictor specification, preferably by engine-grouped cross-fitting. [ENG] must assess computational feasibility and the training/evaluation risk-output distribution shift. The outer predictor used for held-out evaluation remains fixed and identical across policies.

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

### R3. Sparse/unseen states and uncertainty

**RES answer: use engine-level support, hierarchical backoff and a reference-policy fallback.**

Required procedure:

1. Count unique contributing engines for every state/action cell; cycle rows alone are not support.
2. Estimate uncertainty by resampling engines.
3. Use a fixed backoff hierarchy:
   - exact cell;
   - remove received-risk-change bin;
   - coarsen adjacent age bins;
   - coarsen adjacent risk bins;
   - coarsen budget only within the same action-feasibility class.
4. Preserve no-message state and urgency profile.
5. If support/uncertainty remains unacceptable, use the fixed-age reference action mu_theta.
6. Record support, pooling level, uncertainty and fallback use.

Use engine-clustered confidence intervals for the four outcome probabilities and derived expected loss. Use a cell only when unique-engine support and uncertainty width meet preregistered criteria; otherwise back off to a supported parent cell, and if none qualifies, execute mu_theta. The confidence level, minimum engine support, smoothing and maximum uncertainty width must be tuned on development engines and preregistered.

Use engine-weighted multiclass Brier score and outcome-wise calibration summaries on tune engines. Do not calibrate on held-out outcomes.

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

### 3.2 Predictor-output optimism in value-table training

If the value estimator is trained on risk estimates produced in-sample by a predictor fitted on those same engines, its semantic-state distribution may be overoptimistic. V0.2 recommends engine-grouped out-of-engine predictions for value-table training, followed by the fold predictor fitted on all development engines for held-out policy evaluation. [ENG] must review the computational and distribution-alignment implications.

### 3.3 Same-cycle request/reply is an idealised simulation assumption

The request returns the current p_t computed before the monitor's decision. This is causal in a sequential software replay, but assumes zero latency and reliable delivery. It is not evidence of physical network feasibility.

### 3.4 Counterfactual replay assumes communication does not alter degradation

All action branches reuse the same recorded sensor trajectory because the communication policy does not alter the engine's physical evolution in this experiment. This assumption must be stated in the thesis and limits causal claims to the simulated communication system.

### 3.5 Decision-value estimator is approximate

The state abstraction is partially informative and may be sparse. The fixed-age continuation gives a well-defined reference value but does not solve the full POMDP. V0.2 therefore calls the decision-aware policy a one-step rollout/policy-improvement heuristic and evaluates its actual performance on held-out engines.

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
| E10–E12 semantic value estimator/offline labels | Accepted with fixed-age continuation and four-outcome distribution |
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

None of these proposals changes the frozen predictor, warning windows, engine-level split-before-windowing, application-byte accounting principle or common packet encoding.

---

## 6. Required second [ENG] review

Please independently review proposal/agent_decision_models_v0.2.md and return:

1. Whether the q_y^mu_theta(z,b,a) estimand and fixed-age continuation are reproducible.
2. Whether the compound REQUEST branch and post-reply reference rule are internally consistent.
3. Whether engine-grouped cross-fitting for value-table training is feasible and how to manage predictor-output distribution shift.
4. Whether the proposed support, backoff and uncertainty contracts can be implemented without tuning on held-out engines.
5. Whether the hard-budget-only objective and token-bucket rate/burst interpretation are correctly represented.
6. Whether full-bucket initialisation, bootstrap update and burst-cap feasibility are coherent across policies.
7. Whether reply-reset mediation and the total-system estimand are measurable.
8. Whether the warning-sink budget boundary is technically unambiguous.
9. Whether the pending-trigger and same-cycle request mask are deterministic.
10. Whether profile pairing, tie-breaking, traces and scorer integration are sufficiently specified.

Classify each item as:
- FEASIBLE AS WRITTEN;
- FEASIBLE WITH CLARIFICATION;
- NOT FEASIBLE; or
- RESEARCH DECISION REQUIRED.

Do not implement code or choose numerical parameters. The researcher must approve the revised specification and proposed decisions before [CDX] receives implementation authority.
