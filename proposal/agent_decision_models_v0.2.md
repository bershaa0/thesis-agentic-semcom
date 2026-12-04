# Agent Decision Models v0.2 — Scientific Reconciliation

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Specification owner:** [RES] Research & Methodology  
**Engineering review basis:** [ENG] review commit 9d62e940efd8818c55fc1cb37264d709a679c29e  
**Status:** Consolidated v0.2 scientific specification — final [ENG] implementation-readiness review and researcher approval pending  
**Version:** 0.2  
**Historical predecessor:** proposal/agent_decision_models_v0.1.md (preserved unchanged)

---

## 0. Purpose, status and precedence

This document resolves the ten research questions returned by [ENG] after its independent review of v0.1 and the five targeted corrections. It also incorporates the bounded clarifications in ENG's independent review of those five corrections (review commit b2d4e5dc46e01d963272af799abf9cfc7cb96a3f): joint state-cell occupancy and independent shift validation; and a finite-family positive-weight simultaneous paired cluster bootstrap with explicit handling of reference-action variation.

It is a research specification, not an implementation authorisation. [ENG] must review the revised mathematical and protocol details. The researcher must approve the specification and proposed decisions before [CDX] implements anything.

### 0.1 Historical preservation

Version 0.1 remains the historical record of the initial mathematical proposal and is not to be overwritten. Version 0.2 is a proposed reconciliation, not evidence that the researcher has approved the changes.

### 0.2 Frozen choices preserved

No change is made to:

1. The single frozen gradient-boosted sensor-based predictor and its failure-within-30-cycles target.
2. The primary first-warning window [5, 30] cycles; the existing alternative [10, 40] remains a placeholder until preregistered.
3. Engine-level splitting before feature/window generation.
4. Application-level serialized-byte accounting, consistently applied to all relevant messages and directions.
5. Identical packet encoding across communication policies.

True RUL, eventual failure cycle and future sensor values remain unavailable to runtime agents. Offline outcome labels may use them only for development target construction and final scoring.

### 0.3 Reconciliation with the earlier architecture document

The earlier proposal/multi_agent_system_spec.md contains a provisional scalarised expression with a separate lambda_B times byte-cost term. V0.2 recommends a constrained expected-warning-loss objective with the shared token bucket represented in the state and action feasibility. This is a proposed resolution of a non-frozen inconsistency, not an approved change to the decision log. The researcher must approve it before the earlier architecture's provisional expression is treated as superseded for implementation.

---

## 1. Research object and notation

Let e index engines and t index observed engine cycles.

| Symbol | Definition |
|---|---|
| X(e,t) | Current sensor vector observed by the edge |
| F(e) | Eventual failure cycle; offline label only |
| R(e,t) = F(e) - t | True remaining cycles; latent to both agents |
| f(phi,k) | Frozen predictor fitted within outer fold k |
| p(e,t) = f(phi,k)(X(e,<=t)) | Estimated probability of failure within 30 cycles |
| M(e,t) | Semantic risk message, if delivered |
| H(E,e,t) | Edge-local observation and action history |
| H(M,e,t) | Monitor's delivered-message history |
| theta | Warning-urgency profile known to the monitor |
| B(e,t) | Shared token-bucket balance |
| c(j) | Application-byte cost of message type j |
| mu(theta) | Fixed-age reference continuation policy |
| Y(e,t,a,nu,mu) | Terminal first-warning outcome after action a at t, followed by the declared continuation |

The frozen predictor produces:

\[
p_{e,t}=P(R_{e,t}\leq30\mid X_{e,\leq t})
\]

This is a 30-cycle cumulative failure-risk estimate. It is not true RUL, does not identify a point estimate of remaining life, and does not directly provide the probability of a timely warning. The monitor-side estimator below must estimate action consequences from semantic histories; it must not replace or retrain the sensor-based predictor.

## 2. First-warning outcomes and warning loss

Let T(e,pi) be the first successfully delivered warning cycle under policy pi, and let L(e,pi) = F(e) - T(e,pi). The existing scorer's definitions remain unchanged:

\[
Y_e^\pi =
\begin{cases}
P & T_e^\pi\text{ exists and }L_e^\pi>30\\
T & T_e^\pi\text{ exists and }5\leq L_e^\pi\leq30\\
L & T_e^\pi\text{ exists and }0\leq L_e^\pi\leq4\\
M & \text{no warning is delivered by failure}
\end{cases}
\]

Here P,T,L,M denote premature, timely, late and missed. Lead time zero is late. The first successfully delivered warning is absorbing for scoring; later warnings cannot replace it.

For urgency profile theta, define:

\[
\ell_\theta(P)=c_P^\theta,\quad
\ell_\theta(T)=0,\quad
\ell_\theta(L)=c_L^\theta,\quad
\ell_\theta(M)=c_M^\theta
\]

with c_P, c_L and c_M all strictly positive. Timely warning is the zero reference loss. A missed warning has an explicit positive penalty and is never assigned zero merely because no alarm packet was sent.

The two profiles are simulated operating assumptions, not empirically measured maintenance preferences. A proposed contrast is:

\[
\theta_A=(1,\ell_A,m_A),\qquad
\theta_B=(1,\ell_B,m_B)
\]

where ell_B > ell_A > 0 and m_B > m_A > 0. The premature penalty is normalised to one; profile B places greater relative weight on late and missed outcomes. Numerical values must be justified and preregistered. The ordering is a design definition, not an empirical finding.

The warning-loss function is the monitor's internal decision objective. It does not replace the thesis's primary reporting: timely counts/rates, premature/late/missed counts, and actual application bytes per 100 observed cycles.

---

## 3. Edge Intelligence Agent

### 3.1 Observations and information boundary

At cycle t, the edge observes:

\[
O^E_t=(X_t,p_t,\mathcal R_t,B_t)
\]

where R_t contains any valid request delivered in the current cycle. The edge also knows its local clock and its own communication history.

The edge never observes true RUL, F(e), future sensor values, held-out outcomes or the monitor's private urgency profile in the asymmetric setting.

### 3.2 Private state

The sender state distinguishes the most recent semantic delivery from the most recent push:

\[
S^E_t=(p_t,r^{ref}_t,\tau^{ref}_t,\tau^{push}_t,\tau^{reply}_t,q_t,H^E_t,B_t)
\]

where:
- p_t is the current frozen-predictor output;
- r_ref and tau_ref are the risk value and cycle of the most recent successfully delivered semantic update, whether push or reply;
- tau_push is the cycle of the most recent successful push, for diagnostics;
- tau_reply is the cycle of the most recent successful reply, for diagnostics;
- q_t is one coalesced pending-push flag;
- H_E is local trigger and message history;
- B_t is the shared budget state.

The reference state r_ref,tau_ref is reset by either a successful push or a successful reply. The separate push/reply timestamps preserve diagnostics and allow the total interactive-system effect to be analysed.

### 3.3 Sender objective and push rule

The edge does not know the monitor's private profile and cannot optimise its profile-specific warning loss. Its local goal is to limit redundant transmissions while maintaining a sufficiently fresh semantic risk estimate at the monitor.

Define local discrepancy and age:

\[
d_t=|p_t-r^{ref}_t|,\qquad a^E_t=t-\tau^{ref}_t.
\]

A candidate deterministic send-on-delta / maximum-silence rule is:

\[
g_t=\mathbf 1\left[
\text{no semantic update has yet been delivered}
\;\lor\;
d_t\geq\delta_E
\;\lor\;
a^E_t\geq H_E
\;\lor\;
q_t=1
\right].
\]

If g_t=1 and a risk-update packet is affordable, the edge PUSHes the current p_t. If it is not affordable, it retains one pending flag and re-evaluates using the latest p_t on subsequent cycles. It does not queue obsolete risk snapshots.

A successful push clears the pending flag and updates r_ref,tau_ref,tau_push. A successful reply also clears the pending flag and updates r_ref,tau_ref,tau_reply, because the monitor has received the current semantic estimate. The reply does not change tau_push.

Repeated triggers coalesce into one pending update. A warning or terminal engine state deactivates the sender.

The parameters delta_E,H_E, initial report and pending-trigger behaviour are development-selected and preregistered. The edge uses the same sender function and parameters in fixed-age and decision-aware variants.

### 3.4 Response to requests

A valid, affordable request is answered with the current-cycle p_t already computed from X_t. It is not answered with p_(t+1), future sensor data or a value computed using future observations.

The edge does not infer the hidden monitor profile from request timing or adapt its sender thresholds to that profile in the primary asymmetry experiment.

---

## 4. Monitor state and decision-value estimator

### 4.1 Monitor observations

The monitor observes only:

\[
O^M_t=(H^M_t,r_t,\tau^r_t,a_t,\Delta r_t,\theta,B_t)
\]

where r_t is the latest delivered risk estimate (or an explicit no-message sentinel bottom), tau_r is its measurement cycle, a_t=t-tau_r, and Delta r_t summarises changes between received risk estimates.

The monitor does not observe raw sensor measurements, untransmitted edge risk estimates or true RUL.

### 4.2 State abstraction and engine-time representation

The primary value-estimator state contains only monitor-observable communication information:

\[
z_{e,t}=
(m_t,\ b_r(r_t),\ b_a(a_t),\ b_\Delta(\Delta r_t),\ d_t,\ b_B(B_t),\theta,\mathcal F_t)
\]

where:

- \(m_t\) is a no-message indicator;
- \(r_t\) is the most recently delivered risk estimate, defined only when \(m_t=0\);
- \(a_t=t-\tau_t^r\) is the age in observed cycles of that risk estimate;
- \(\Delta r_t\) is the change between the two most recent delivered risk estimates, when at least two exist;
- \(d_t\in\{\text{bootstrap},\text{push},\text{reply},\bot\}\) is the type of the latest successful semantic delivery;
- \(B_t\) is the exact shared token balance (or its preregistered bin);
- \(\theta\) is the monitor's active urgency profile;
- \(\mathcal F_t\) is the action-feasibility mask.

A missing risk estimate is represented by \(m_t=1\) and an explicit \(\bot\) value. It is never represented as risk zero. If fewer than two semantic estimates have been delivered, \(\Delta r_t=\bot\).

**Engine-time convention:** \(t\) is the integer observed cycle index and is retained as a replay coordinate for event ordering, message-age calculation and offline lead-time scoring. The primary value-estimator state does **not** include absolute engine cycle \(t\), engine ID, total engine length, failure cycle, \(t/F_e\), percentage of lifetime elapsed, or any estimate of remaining lifetime. The only time-derived state feature is the monitor-observable information age \(a_t\). Thus the estimator cannot exploit a cycle-count-only lifetime prior. Engine ID is used only to cluster samples, pair counterfactual branches and bootstrap uncertainty; it is not a model feature.

The bins \(b_r,b_a,b_\Delta,b_B\) and their boundaries are fixed using development/tune engines only. The no-message flag, profile, last-delivery type and action-feasibility class are never merged away during backoff. No raw sensor, untransmitted edge risk, true RUL, future sensor value or held-out outcome enters \(z_{e,t}\).

### 4.3 Meaning of the estimator

The monitor uses a **decision-value estimator**, not a second raw-sensor prognostic predictor.

- The frozen predictor f(phi,k) maps trailing sensor features to p_t at the edge.
- The decision-value estimator maps monitor-observable semantic histories, action and budget state to a distribution over terminal warning outcomes under a declared continuation policy.
- It receives no raw sensors and no true RUL at runtime.
- It does not retrain, recalibrate or replace f(phi,k).
- Its parameters are fitted on development engines and frozen before held-out replay.

This is compatible with a single frozen sensor-based prognostic predictor if that is the approved meaning of the frozen-predictor constraint. It does mean the system contains a separate downstream policy-evaluation estimator. If the supervisor/researcher intends “one predictor” to prohibit any learned downstream outcome/value estimator, this scope interpretation must be explicitly rejected before implementation.

### 4.4 Statistical estimand

Let \(z\) be a monitor-observable state, \(b\) the current shared budget and \(a\) a feasible first action. Define:

\[
q_y^{\pi^{post}_\theta,\mu_\theta}(z,b,a)
=
P\left(Y^{a,\pi^{post}_\theta,\mu_\theta}=y\mid z,b\right),
\quad y\in\{P,T,L,M\}.
\]

For WARN and WAIT, the branch follows the declared continuation \(\mu_\theta\) after the first action. For REQUEST, it receives the current-cycle reply, applies the **same fixed post-reply rule** \(\pi^{post}_\theta\) used by the deployed system exactly once, and follows \(\mu_\theta\) from the next cycle. The superscript \(\pi^{post}_\theta\) is inactive for WARN and WAIT branches.

The probability is over development/evaluation engines and their observed future sensor trajectories, conditional on the monitor state, first action, fixed post-reply rule (for REQUEST), and continuation. This is a counterfactual replay estimand: communication does not alter the recorded physical degradation trajectory. Future observations and failure time generate offline branch outcomes only; they are never runtime inputs or state features.

Estimate the four-outcome distribution first and derive profile-specific expected loss:

\[
Q^{\pi^{post}_\theta,\mu_\theta}_\theta(z,b,a)
=
\sum_{y\in\{P,T,L,M\}}
q_y^{\pi^{post}_\theta,\mu_\theta}(z,b,a)\ell_\theta(y).
\]

This separates empirical outcome estimation from simulated urgency preferences and retains the missed-warning probability explicitly.

### 4.5 Reference continuation and fixed post-reply policy

The reference continuation \(\mu_\theta\) is the fixed-age push–pull comparator, with the same sender function and preregistered thresholds used in the corresponding experiment.

Its monitor rule is:

1. If a delivered risk estimate meets the preregistered warning threshold \(\tau_\theta\) and the alarm is affordable, WARN.
2. Otherwise, if no fresh current-cycle push has arrived, information age is at least the preregistered request age \(H_R\), and the complete request/reply transaction is affordable, REQUEST.
3. Otherwise WAIT.
4. After a successful reply, apply the warning threshold once in the current cycle; do not issue another request in that cycle.
5. Continue the fixed-age rule at subsequent cycles.

Define the post-reply rule used by **both training branches and deployed decision-aware policy**:

\[
\pi^{post}_\theta(z^+,b^+)=
\begin{cases}
WARN,& r^+\geq\tau_\theta\ \text{and}\ c_A\leq b^+,\\
WAIT,&\text{otherwise}.
\end{cases}
\]

Here \(r^+\) is the just-delivered current-cycle risk estimate and \(b^+\) is the balance after the request/reply debit. REQUEST is disabled after the reply in that cycle. This rule is exactly the warning-threshold component of \(\mu_\theta\); it is deterministic once \(\tau_\theta\), alarm cost and budget are fixed.

**Important alignment choice:** \(\pi^{post}_\theta\) is not a fold-specific learned \(\arg\min(Q_{WARN},Q_{WAIT})\) rule. Cross-fitted value estimates must not choose different post-reply actions for training branches. The decision-aware monitor learns whether to REQUEST at the pre-request state; after a successful reply, it uses the same fixed \(\pi^{post}_\theta\) in training and deployment. This deliberately avoids training REQUEST outcomes under one post-reply policy and deploying another.

The warning threshold(s) and request age are selected on development/tune engines and frozen before held-out evaluation. Whether \(\tau_\theta\) is shared or profile-specific must be declared in preregistration; the proposed default remains profile-specific.

### 4.6 Counterfactual branch targets

For each development monitor state \(z_t\), feasible action \(a\), budget state \(b_t\) and engine \(e\), generate:

- **WARN:** attempt an alarm now; if delivered, score the first-warning outcome using the unchanged scorer and offline failure cycle.
- **WAIT:** take no communication/warning action this cycle, then follow \(\mu_\theta\) from the next cycle.
- **REQUEST:** atomically request and receive current-cycle \(p_t\); apply the fixed \(\pi^{post}_\theta\) exactly once in the same cycle; then follow \(\mu_\theta\) from the next cycle.

If a branch action is infeasible, mask it rather than assigning a fictitious outcome. For REQUEST, the branch generator may access the current \(p_t\) because the edge has observed the current sensor row; the monitor receives it only after the simulated request/reply. The branch state key contains only information the monitor would observe at that decision time.

The REQUEST branch must use exactly the same \(\pi^{post}_\theta\), warning threshold and affordability test as held-out deployment. Do not select its post-reply action using the branch engine's own outcome, a fold-specific value table or any future observation. This makes the action-value target reproducible and aligned with the deployed policy.

This is a one-step policy-improvement/rollout estimator relative to \(\mu_\theta\), not an exact solution of the partially observed optimal-control problem. The deployed decision-aware policy is evaluated by full held-out replay; no global optimality guarantee is claimed.

### 4.7 Estimation procedure, predictor-output validation and engine weighting

Within each outer engine-level fold, split engines before any feature/window generation into four mutually exclusive roles:

- \(D_{pred}\): predictor-fit engines. Fit \(f^{full}\) here and generate engine-level out-of-fold/cross-fitted predictions for value-estimator training.
- \(D_{tune}\): development tuning engines. Use only for selecting state bins, smoothing/backoff settings, reference-policy parameters, warning/request thresholds, support settings and other declared tuning choices.
- \(D_{shift}\): independent predictor/state-shift validation engines. Do not use for fitting either estimator, selecting bins, tuning thresholds, smoothing, backoff, acceptance tolerances or any other model/policy choice.
- \(D_{test}\): outer held-out evaluation engines. Do not inspect their outcomes or diagnostics until the complete procedure is frozen.

The partitions are engine-disjoint within each outer fold. \(D_{tune}\) and \(D_{shift}\) are both within that fold's outer development data; neither is part of that fold's \(D_{test}\). Under ordinary repeated outer CV, an engine may occupy a different role in another fold; this does not relax the within-fold separation, and pooled uncertainty must continue to cluster by engine ID. If the available engines cannot support a genuinely independent \(D_{shift}\) partition within a fold, do not relabel reused tuning engines as independent validation. Return to [RES] for a researcher-approved validation design; the shift gate cannot be declared passed without independent validation.

1. Preserve the outer held-out engine set and engine-level split-before-windowing.
2. Fit \(f^{full}\) on \(D_{pred}\). Generate OOF training predictions on \(D_{pred}\), with each engine's prediction produced by a predictor that excluded that engine's fold.
3. Fit the decision-value estimator and generate its counterfactual branches using only the OOF semantic histories from \(D_{pred}\). Use \(D_{tune}\) for the declared tuning tasks. The frozen predictor, value estimator, state abstraction, continuation, post-reply rule and policies are fixed before \(D_{shift}\) is examined.
4. After freezing those choices, run the predictor/state-shift validation once on \(D_{shift}\). Only if its preregistered acceptance gate passes may the procedure proceed to \(D_{test}\).
5. Evaluate the final policy on \(D_{test}\) using the common frozen predictor artifact and unchanged scorer.

#### Predictor-output and joint state-cell distribution-shift validation

Cross-fitted risk outputs used to train the value estimator are produced by predictors trained on fewer engines than \(f^{full}\). The relevant risk is not only a marginal shift in \(p\): a change in \(p\) can alter sender triggers, message ages, risk changes, budget trajectories, action feasibility and therefore the joint monitor-state distribution.

For every engine \(e\in D_{shift}\), generate two predictions on the same observed sensor rows:

- \(p^{full}_{e,t}\), from \(f^{full}\), trained on all \(D_{pred}\);
- \(p^{cf}_{e,t}\), from the fold predictor assigned by the same deterministic fold-assignment rule and predictor training-size convention used for OOF training predictions.

The paired \(p^{cf}\)-versus-\(p^{full}\) comparison on identical \(D_{shift}\) engine-cycle rows is the primary predictor-fit-size diagnostic. Also compare the OOF training-output distribution from \(D_{pred}\) with \(p^{full}\) on \(D_{shift}\), but label this second comparison descriptive: it combines predictor-fit-size and engine-cohort differences and is not a paired isolation of predictor shift.

Report, with engine-level weighting and engine-clustered uncertainty:

1. Marginal \(p\) summaries (mean, standard deviation and quantiles), KS and Wasserstein-1 distances for \(p^{cf}\) versus \(p^{full}\).
2. Calibration/Brier and reliability summaries against the offline 30-cycle target. Results calculated on \(D_{tune}\) are tuning diagnostics only; only the untouched \(D_{shift}\) results are independent validation.
3. Warning-threshold crossing-rate differences. The threshold(s) must be selected on \(D_{tune}\), frozen, and only then applied to \(D_{shift}\).
4. The received-risk-change distribution, including its preregistered bin occupancy.
5. The joint monitor-state occupancy distribution defined below.
6. Action-specific unique-engine support and decision-value-estimator lookup/fallback rates under both \(p^{cf}\) and \(p^{full}\).

**Joint state-cell occupancy.** Let \(\mathcal C\) be the finite Cartesian state grid formed by the frozen bins and structural strata in Section 4.2:

\[
c=(m,b_r(r),b_a(a),b_\Delta(\Delta r),d,b_B(B),\theta,\mathcal F).
\]

It includes the no-message indicator, received-risk bin, information-age bin, received-risk-change bin, last-delivery type, budget bin, urgency profile and action-feasibility class. No structural stratum is dropped for this diagnostic.

For each \(D_{shift}\) engine, replay \(p^{cf}\) and \(p^{full}\) separately through the same sender function and the same communication-policy configuration, using the same sensor trajectory, initial budget, refill, packet encoding/costs and event order. Run the fixed-age reference \(\mu_\theta\) and the frozen decision-aware policy separately; this detects both predictor-induced state movement and policy-state occupancy at the intended deployment rule. No parameters may be retuned between the paired replays.

Let \(n_{e,s,\pi,\theta}(c)\) be the number of monitor decision points in cell \(c\) for engine \(e\), prediction stream \(s\in\{cf,full\}\), policy \(\pi\in\{\mu_\theta,\pi^{DA}_\theta\}\) and profile \(\theta\), and \(N_{e,s,\pi,\theta}\) the total decision points for that engine/replay. Define equal-engine occupancy:

\[
\widehat P_{s,\pi,\theta}(c)=
\frac{1}{|D_{shift}|}
\sum_{e\in D_{shift}}
\frac{n_{e,s,\pi,\theta}(c)}{N_{e,s,\pi,\theta}}.
\]

For each policy/profile pair, report total-variation distance and maximum cellwise absolute difference:

\[
TV_{\pi,\theta}=
\frac12\sum_{c\in\mathcal C}
\left|\widehat P_{cf,\pi,\theta}(c)
-\widehat P_{full,\pi,\theta}(c)\right|,
\]

\[
D_{\max,\pi,\theta}=
\max_{c\in\mathcal C}
\left|\widehat P_{cf,\pi,\theta}(c)
-\widehat P_{full,\pi,\theta}(c)\right|.
\]

Also report the distribution of per-engine paired occupancy distances. Equal-engine weighting prevents long trajectories from dominating the comparison. Cells absent from one stream have occupancy zero in that stream; they are not deleted from \(\mathcal C\).

**Estimator lookup and unsupported-state diagnostics.** Apply the already-frozen decision-value table and backoff rule to every decision state in the paired \(p^{cf}\) and \(p^{full}\) replays. For each state, record one mutually exclusive status:

- exact-deviation: an action deviation is supported at the exact cell and selected;
- pooled-deviation: a deviation is supported at a generated parent, with the parent level recorded;
- reference-no-improvement: at least one exact/parent comparison has the preregistered unique-engine support, but no candidate has a simultaneous upper confidence bound below zero;
- unsupported-reference-fallback: no exact or generated parent comparison for any feasible non-reference action reaches \(n_{\min}\); execute \(a_\mu\);
- no-feasible-deviation: no feasible action differs from \(a_\mu\) at that state.

Report engine-weighted rates for all five statuses, the pooled-level distribution, the proportion of state occupancy in cells with no supported action comparison, and \(n_{eng}(c,a)\) for every candidate comparison. Do not combine reference-no-improvement with unsupported-reference-fallback: the former is evidence that no improvement is established; the latter is lack of support.

**Acceptance gate and separation from tuning.** Before \(D_{shift}\) is opened, preregister practical tolerances for the marginal risk metrics, calibration/Brier diagnostics, threshold-crossing differences, \(TV_{\pi,\theta}\), \(D_{\max,\pi,\theta}\), unsupported-reference-fallback rates and supported/pooled occupancy. The shift gate passes only if every designated primary metric meets its predeclared tolerance for every preregistered policy/profile and the unsupported-reference-fallback rate is below its predeclared maximum. No tolerance may be selected or relaxed after observing \(D_{shift}\).

\(D_{tune}\) summaries may be used to tune and diagnose, but must be labelled tuning results and cannot establish independent acceptance. \(D_{shift}\) is a one-time validation set: if the gate fails, do not retune on \(D_{shift}\), do not proceed to \(D_{test}\) with the learned decision-aware deviations, and return to [RES]. The fixed-age reference remains the non-learned fallback policy; this fallback is a protocol safeguard, not a claim that the reference is risk-free or empirically safer. A new validation set or a newly approved validation design is required after any material retuning.

If the shift gate fails, an engine-disjoint predictor-fit/value-estimator-fit arrangement may be considered. **FROZEN CHOICE AFFECTED — conditional fallback only:** that arrangement changes predictor fitting-engine allocation and the fitted predictor artifact. It is not activated automatically. It requires explicit researcher approval and proposed D-013 before adoption, including a documented allocation across \(D_{pred}\), value-estimator training engines, \(D_{tune}\), \(D_{shift}\) and \(D_{test}\), and the resulting predictor sample-size consequences. The primary procedure above does not invoke this fallback and does not change the frozen predictor.

For the decision-value outcome table, let \(T^{all}_{e,c,a}\) contain all decision rows in cell \(c\) on which candidate action \(a\) is feasible, and let \(N^{all}_{e,c,a}=|T^{all}_{e,c,a}|\). The equal-engine four-outcome estimate is:

\[
\widehat q_y(c,a)=
\frac{1}{|E^{all}_{c,a}|}
\sum_{e\in E^{all}_{c,a}}
\frac{1}{N^{all}_{e,c,a}}
\sum_{t\in T^{all}_{e,c,a}}
\mathbf 1\{Y^{a,\pi^{post}_\theta,\mu_\theta}_{e,t}=y\},
\]

where \(E^{all}_{c,a}\) contains engines with at least one feasible action row. The same branch convention applies: REQUEST receives the current-cycle reply and uses \(\pi^{post}_\theta\) once; WARN and WAIT follow \(\mu_\theta\) after the first action. The four probabilities are normalised to sum to one. This outcome-table estimate is distinct from the matched deviation-row set used for the paired support/UCB gate in Section 4.8.

For the occupancy replay, \(\pi^{DA}_\theta\) denotes the frozen decision-aware monitor assembled from the Section 5 rule and the already-fitted value table; it is not refitted separately for the \(p^{cf}\) and \(p^{full}\) streams.

Any probability smoothing is fixed on \(D_{tune}\), is applied identically across candidate/reference branches, and cannot create support, override the uncertainty gate or convert an unsupported state into a learned action.

### 4.8 Sparse states, simultaneous uncertainty and fallback

A table must never return zero loss or an arbitrary action for an unsupported state. The fixed-age reference action \(a_\mu(z,b)=\mu_\theta(z,b)\) is always the fallback and is feasible by definition.

#### Paired comparison when the reference action varies within a cell

Let \(x^M_{e,t}\) denote the exact, unbinned monitor-observable state at a decision point, and let \(g(x^M_{e,t})\) map it to its exact finite state cell. A parent cell is a specified union of exact cells. The reference rule \(a_\mu(x^M_{e,t},B_{e,t})\) is evaluated on the exact monitor state and exact current balance, not on the binned key.

Let \(j=(k,\theta,c,a)\) index an outer fold \(k\), urgency profile \(\theta\), exact or backoff cell \(c\), and candidate action \(a\in\{WARN,WAIT,REQUEST\}\). For each engine \(e\), define the matched row set:

\[
T_{e,j}=
\left\{t:
g(x^M_{e,t})\in c,\ 
a\in\mathcal F_{e,t},\
a\ne a_\mu(x^M_{e,t},B_{e,t})
\right\}.
\]

Only rows on which \(a\) is feasible and is an actual deviation from the row-specific reference action enter the comparison. If \(a=a_\mu\) on a row, that row is excluded from both sides of the paired comparison; it is not counted as evidence for or against a deviation. If the reference action differs across rows in the same binned cell, compare candidate \(a\) against the actual \(a_\mu(x^M_{e,t},B_{e,t})\) separately on each matched row.

Let \(N_{e,j}=|T_{e,j}|\), \(E_j=\{e:N_{e,j}>0\}\), and define the per-engine paired loss difference:

\[
D_{e,j}=
\frac{1}{N_{e,j}}
\sum_{t\in T_{e,j}}
\left[
\ell_\theta(Y^{a,\pi^{post}_\theta,\mu_\theta}_{e,t})
-
\ell_\theta(Y^{a_\mu(x^M_{e,t},B_{e,t}),\pi^{post}_\theta,\mu_\theta}_{e,t})
\right].
\]

The second term is the branch under the actual reference action on that same starting row. The REQUEST branch always uses the fixed \(\pi^{post}_\theta\) from Section 4.5. Equal-engine weighting gives:

\[
\widehat\Delta_j=
\frac{1}{|E_j|}
\sum_{e\in E_j}D_{e,j}.
\]

This estimand is the mean paired loss change on rows where candidate \(a\) would genuinely replace the reference action. Report the number of omitted same-as-reference rows as a diagnostic; do not silently include them as zero differences.

#### Complete finite comparison family

Before uncertainty calculation, construct a finite family from the preregistered state grid and deterministic backoff hierarchy:

1. Include every exact cell in the Cartesian product of the frozen bins and structural strata.
2. For every exact cell, generate every intermediate parent reachable by the lookup hierarchy: first remove the received-risk-change dimension; then add adjacent information-age bins one at a time in increasing distance (lower-index bin first on equal-distance ties); then add adjacent received-risk bins using the same rule; then add adjacent budget bins one at a time, only within the same action-feasibility class.
3. Preserve urgency profile, no-message indicator, last-delivery type and action-feasibility class in every parent. Deduplicate identical parent sets reached from multiple exact cells by their sorted set of exact-cell IDs; create one statistical comparison per unique parent set. For runtime lookup, retain each root cell's ordered path to that shared parent and use the earliest path occurrence for that root. This avoids duplicate tests without making the lookup order ambiguous.
4. Form \(\mathcal J\) from every tuple \(j=(k,\theta,c,a)\) over all preregistered outer folds, profiles, exact cells and unique generated parents for which at least one matched deviation row exists and \(|E_j|\geq n_{\min}\).

The family \(\mathcal J\) is fixed before bootstrap weights are drawn. Its membership depends only on the preregistered grid, observed state rows, action feasibility, row-specific reference actions and original-sample unique-engine support—not on observed loss differences or bootstrap results. Comparisons with \(|E_j|<n_{\min}\), no matched rows or no observations are not tested and are automatically ineligible; their lookup proceeds to the next parent. Let \(K=|\mathcal J|\). If \(K=0\), no deviation is supported anywhere and the policy uses \(a_\mu\) throughout.

#### Positive-weight simultaneous paired cluster bootstrap

Use a positive-weight engine-cluster bootstrap so no contributing cell can become empty in a replicate. For each replicate \(b=1,\ldots,B_{boot}\), draw one independent positive exponential multiplier per distinct engine ID:

\[
W_e^{(b)}\sim\operatorname{Exp}(1),\qquad W_e^{(b)}>0.
\]

Use the **same engine multiplier \(W_e^{(b)}\)** in every comparison \(j\) in which engine \(e\) contributes, across candidate actions, cells, parents, urgency profiles and outer folds. For each \(j\in\mathcal J\), compute:

\[
\widehat\Delta_j^{*(b)}=
\frac{\sum_{e\in E_j}W_e^{(b)}D_{e,j}}
{\sum_{e\in E_j}W_e^{(b)}}.
\]

This is a positive-weight Bayesian/cluster multiplier bootstrap (normalised exponential weights are Dirichlet weights at engine level). It preserves candidate/reference pairing within each engine and induces the shared engine-level dependence across the complete comparison family.

**Zero-observation rule.** Because every original contributing engine receives a strictly positive weight, every \(j\in\mathcal J\) remains defined in every replicate. No cell/replicate combination is discarded, imputed with a favourable value, or silently omitted. A comparison with no original contributing engine or fewer than \(n_{\min}\) unique engines is excluded from \(\mathcal J\) before resampling and is unsupported by definition. If a numerical implementation produces a zero/invalid weight or undefined estimate despite the positive-weight construction, the replicate is invalid and the bootstrap run fails validation; it must not be dropped. Use numerically stable weight normalisation.

The original-sample \(n_{\min}\) rule is applied once when constructing \(\mathcal J\). It is **not** reapplied to bootstrap replicates: positive weights preserve all \(|E_j|\) contributing engine IDs, and repeated or concentrated weight does not create a new support count.

For each replicate, form the maximum one-sided estimation error over the same fixed family:

\[
M^{(b)}=
\max_{j\in\mathcal J}
\left(\widehat\Delta_j-\widehat\Delta_j^{*(b)}\right).
\]

Let \(q_{1-\alpha}\) be the preregistered empirical \(1-\alpha\) quantile of \(M^{(b)}\). The simultaneous upper bound is:

\[
UCB^{sim}_{1-\alpha}(\Delta_j)=
\widehat\Delta_j+q_{1-\alpha}.
\]

The same positive engine weights and the maximum over the complete fixed family preserve the joint cluster dependence and account for selection over folds, profiles, candidate actions, exact cells and every generated backoff parent. No per-cell unadjusted interval may replace this family-wise bound. The bootstrap gives nominal **asymptotic** simultaneous coverage under independent engine clusters and the regularity conditions for the positive-weight cluster bootstrap; it is not an exact finite-sample theorem. If the available number of independent engines is inadequate for the bootstrap approximation, the affected comparison is treated as unsupported and falls back to \(a_\mu\); do not claim exact coverage or silently switch methods.

A candidate deviation is eligible only when:

\[
|E_j|\geq n_{\min}
\quad\text{and}\quad
UCB^{sim}_{1-\alpha}(\Delta_j)<0.
\]

Here the first condition is already enforced in \(\mathcal J\), but is repeated to make the decision rule explicit. A candidate is selected only when its paired expected-loss improvement is supported by the simultaneous upper bound. The bootstrap seed, \(B_{boot}\), \(\alpha\), \(n_{\min}\) and weight-generation convention are preregistered.

#### Deterministic backoff and unsupported-state action

At runtime, apply the exact-cell lookup and then the finite parent sequence in the order above. At each level, consider only candidate comparisons in \(\mathcal J\) that meet the simultaneous UCB rule. If one or more deviations qualify at the first qualifying level, select the action with the lowest paired estimated expected loss; resolve numerical ties using the preregistered immediate-byte and action-priority rule. Do not continue to a coarser parent after a qualifying action has been found.

If no exact or parent comparison qualifies, execute \(a_\mu\). Log the reason separately:
- unsupported-reference-fallback if no exact or parent comparison for any feasible non-reference action reaches \(n_{\min}\);
- reference-no-improvement if at least one comparison reaches \(n_{\min}\) but none has \(UCB^{sim}<0\);
- no-feasible-deviation if no feasible action differs from \(a_\mu\).

Never merge across urgency profile, no-message indicator, last-delivery type or action-feasibility class. A smoothed probability estimate cannot create support or override this fallback rule.

Record for every lookup the exact/pooled cell, parent identity and level, unique-engine support for each candidate, matched row count, same-as-reference rows omitted, paired estimate, simultaneous bootstrap upper bound, selected action, fallback reason and estimator version. Evaluate four-outcome probability estimates on \(D_{tune}\) for tuning diagnostics and on \(D_{shift}\) only for the independent, frozen validation gate. Do not use \(D_{test}\) outcomes for any estimator selection or calibration.

## 5. Monitor action values and decision rule

The monitor's available actions are:

\[
\mathcal A^M_t=\{WARN,WAIT,REQUEST\}
\]

with feasibility determined by the shared budget and current-cycle protocol.

For a feasible action \(a\), define:

\[
\widehat Q_\theta(z_t,B_t,a)
=
\sum_y \widehat q_y^{\pi^{post}_\theta,\mu_\theta}(z_t,B_t,a)\ell_\theta(y).
\]

The monitor first identifies the fixed-age reference action \(a_\mu=\mu_\theta(z_t,B_t)\). It may deviate to a candidate action only if that action passes the support and paired-bootstrap criterion in Section 4.8. Among qualifying deviations, choose the action with the lowest estimated expected loss; if none qualifies, execute \(a_\mu\). Apply the deterministic tie rule in Section 11.

This is repeated one-step improvement relative to the fixed-age continuation, not globally optimal POMDP control. The empirical held-out comparison determines whether it improves warning outcomes and communication efficiency.

### 5.1 WARN

WARN is feasible only if the alarm packet can be committed from the current shared balance. The first warning is recorded only after successful delivery to the declared warning sink. If the alarm cannot be funded, WARN is infeasible and no warning event is recorded.

### 5.2 WAIT

WAIT consumes no packet bytes and is always feasible before terminal engine failure. It advances replay to the next observed cycle, where agents update their permitted local observations.

### 5.3 REQUEST

REQUEST is feasible only if:
- no fresh current-cycle push has already delivered \(p_t\);
- the shared balance can fund the complete request and reply;
- the engine is not terminal.

After a successful request/reply, the monitor applies the fixed \(\pi^{post}_\theta\) rule from Section 4.5 exactly once in the same cycle, using the updated semantic state and post-transaction budget. It cannot issue another request in that cycle.

## 6. Expected benefit of requesting fresh information

Let the best feasible no-request value be:

\[
V_0(z,b)=\min\{Q_{WARN}(z,b),Q_{WAIT}(z,b)\}.
\]

For a feasible request, let \(r^+\) be the current-cycle risk estimate returned by the edge and \(z^+\) the updated monitor state. The free-reply and paid-reply branches use the **same fixed post-reply rule** \(\pi^{post}_\theta\) and the same continuation \(\mu_\theta\):

\[
V_{free}(z,b)=
\mathbb E_{r^+\mid z}
\left[
\mathcal L_\theta(z^+,b;\pi^{post}_\theta,\mu_\theta)
\right],
\]

\[
V_{paid}(z,b)=
\mathbb E_{r^+\mid z}
\left[
\mathcal L_\theta(z^+,b-c_Q-c_R;\pi^{post}_\theta,\mu_\theta)
\right].
\]

Here \(\mathcal L_\theta\) is the expected terminal warning loss under the stated post-reply rule and continuation. Estimate both branches by paired replay on the same development-engine state and same actual current-cycle \(p_t\); only the request/reply debit differs. \(V_{paid}=Q_{REQUEST}\) for the declared REQUEST branch.

For a transparent policy-conditional decomposition, define:

\[
IB^{ref}(z,b)=V_0(z,b)-V_{free}(z,b),
\]

\[
OC^{ref}(z,b)=V_{paid}(z,b)-V_{free}(z,b),
\]

\[
NV^{ref}(z,b)=IB^{ref}(z,b)-OC^{ref}(z,b)
=V_0(z,b)-Q_{REQUEST}(z,b).
\]

\(IB^{ref}\) is the information benefit relative to the best no-request action under this reference post-reply convention. It is not asserted to be the canonical Bayesian EVSI of an optimally adapting receiver. The deployed monitor chooses REQUEST only by comparing its estimated \(Q_{REQUEST}\) with feasible WARN/WAIT values and applying the Section 4.8 uncertainty safeguard.

**Opportunity-cost sign correction.** \(OC^{ref}\) is a policy-conditional budget-debit effect and is not guaranteed to be nonnegative when both branches follow a fixed, potentially non-optimal post-reply/continuation policy. A lower balance can change later actions under that fixed policy; in some trajectories it may suppress an unhelpful future request and reduce loss. Therefore do not impose \(OC^{ref}\geq0\), clip negative estimates, or interpret every negative estimate as an arithmetic error.

A nonnegativity theorem applies to a different quantity: if \(V^*(z,b)\) is the exact optimal expected loss over a nested feasible-policy set, extra tokens never remove feasible choices, and the decision-maker may ignore surplus tokens, then \(V^*(z,b-c)\geq V^*(z,b)\) for \(c\geq0\). The corresponding optimal-value opportunity cost is nonnegative. That theorem does **not** automatically apply to the fixed-policy \(OC^{ref}\) used here. Report its signed estimate and engine-clustered confidence interval; investigate negative values as possible policy interaction, finite-sample noise or estimator misspecification.

Likewise, a canonical EVSI is nonnegative only when the receiver can choose an optimal post-information action and can ignore the information. The policy-conditional \(IB^{ref}\) above is signed and may be negative.

**No separate byte-price penalty is included in the primary objective.** Request/reply costs are already reflected in \(B_t\), action feasibility and future token-bucket dynamics. Adding \(\lambda_B\) would define a different scalarised objective requiring separate justification and calibration.

---

## 7. Shared communication budget

### 7.1 Token-bucket definition

Let:
- G be the nominal allowance in bytes per 100 observed cycles;
- rho=G/100 be token accrual per observed cycle;
- K be the burst cap in bytes;
- B_t be the available balance;
- c_U,c_Q,c_R,c_A,c_C be update, request, reply, alarm and configuration packet costs.

At the start of each observed cycle:

\[
B_t^{pre}=\min(K,B_{t-1}+\rho).
\]

After each committed packet event:

\[
B_t^{post}=B_t^{pre}-\sum_j c_j n_{j,t}.
\]

A request/reply transaction is feasible only if:

\[
B_t^{pre/current}\geq c_Q+c_R.
\]

Both packets are committed atomically: either both are charged and delivered in the deterministic replay, or neither is charged/delivered. The ledger records one request and one reply separately, each exactly once, linked by an internal transaction identifier.

### 7.2 Mathematical interpretation

This token bucket is a **rate-plus-burst envelope**, not a strict cap on every rolling 100-cycle window. Over an interval of n observed cycles, cumulative committed bytes satisfy:

\[
C_{u:u+n-1}\leq K+\rho n
\]

assuming the starting balance is no greater than K. Thus the nominal G is the long-run refill rate, while K permits bursts. Actual bytes per 100 observed cycles remain an empirical reporting metric and may exceed G in a particular 100-cycle interval because of accumulated burst credit.

If the intended interpretation is a strict maximum of G bytes in every 100-cycle window, a token bucket is not sufficient; a rolling-window budget would be a different mechanism and must be approved explicitly. V0.2 recommends retaining the existing token-bucket architecture and describing G accurately as the refill rate.

### 7.3 Initialisation and exact accrual

The proposed initial state is a full bucket:

\[
B_0=K.
\]

At cycle 1, perform the normal refill/cap operation before any communication event; because the bucket is already full, no additional credit is created. This standard startup convention avoids an artificial cold-start period and is identical across policies.

Require:

\[
K\geq \max(c_U,\;c_Q+c_R,\;c_A,\;c_C)
\]

for every message/transaction type that is enabled in the relevant experiment. All values remain placeholders until preregistered.

Because packet costs are integer bytes while G/100 may be fractional, use exact rational/fixed-point token arithmetic. For integer G, a convenient exact unit is one-hundredth of a byte: accrue G units per observed cycle and debit 100c_j units per packet. Do not round fractional accrual at each cycle.

Each engine receives a fresh independent bucket with the same B_0,K,rho. No balance is carried across engines. Accrual is based only on observed cycles, never eventual engine lifetime.

### 7.4 Accounting invariants

The single SharedBudgetManager owns both the token balance and byte ledger. Agents propose actions; they do not debit the budget or charge the ledger independently.

Required invariants:
- 0 <= B_t <= K at every event boundary;
- each observed cycle causes exactly one refill;
- each committed packet has exactly one debit and one ledger record;
- every completed request transaction has one request and one reply record;
- request/reply is all-or-nothing;
- per-kind bytes sum to total bytes;
- per-direction bytes sum to total bytes;
- the balance is reconstructible from initial state, refill and committed events;
- each engine starts from the same approved initial state.

Internal trace IDs and event sequence numbers are simulation metadata, not extra serialized payload fields. If a correlation field is required in the actual packet payload, it must be part of the common request/reply schema and included in the preregistered application-byte cost. The common packet encoding across policies remains unchanged.

---

## 8. Alarm boundary and warning semantics

The logical destination for a warning is a common abstract **warning sink** (operator/maintenance endpoint).

- Monitor-led policies: monitor -> warning sink.
- Edge-issued-alarm baseline: edge -> warning sink.

V0.2 recommends treating the warning packet as part of the same **system-wide application communication budget**, and charging its approved alarm packet size exactly once. The shared budget therefore represents total application-level monitoring communication, not a claim that every packet traverses one physical edge-monitor link. Physical routing and network latency remain out of scope.

The first warning is recorded only after the alarm packet is successfully committed/delivered to the logical sink. Selecting WARN without sufficient tokens is not a warning event. If the alarm is unaffordable, the policy must choose another feasible action (normally WAIT); the engine may consequently be scored MISSED.

This resolves the alarm accounting boundary provisionally. If the researcher instead intends the budget to measure only edge-monitor traffic, alarm delivery must be excluded consistently from every policy and reported separately. That would be a different accounting boundary requiring explicit approval.

---

## 9. Same-cycle coordination protocol

The replay is a single-threaded deterministic software simulation with reliable in-process delivery and zero physical latency. Same-cycle request/reply is causal only because the edge has already observed X_t and computed p_t before the monitor requests it.

For each observed cycle:

1. Initialise cycle event counter and perform exactly one token refill/cap.
2. Edge observes current X_t and computes p_t=f(phi,k)(X_<=t).
3. Edge updates its private state and evaluates its push trigger.
4. If PUSH is selected and affordable, commit/deliver the common risk packet. The monitor now observes current-cycle p_t.
5. Monitor updates its received-message state and evaluates WARN/WAIT/REQUEST.
6. If WARN is selected and alarm is affordable, commit/deliver the alarm and record the first warning; the scored warning state becomes absorbing.
7. If REQUEST is selected, atomically reserve/debit c_Q+c_R, record request and reply separately, deliver the request, and return the already-computed current-cycle p_t.
8. The reply updates the monitor state and the edge's semantic-delivery reference; it clears a pending push trigger.
9. Apply \(\pi^{post}_\\theta\) exactly once using the updated monitor state and post-transaction budget. If it selects WARN and the alarm is affordable, commit/deliver the alarm and record the first warning. Otherwise WAIT.
10. No recursive request is allowed in the same cycle.
11. After all permitted actions on the failure-cycle row, if no warning has been delivered, record MISSED and terminate. Do not advance to a fictitious next cycle and do not deliver any message after terminal failure.

### 9.1 Same-cycle fresh push masks REQUEST

If a push has already delivered current-cycle p_t, REQUEST is removed from the monitor's feasible action set for that cycle. A request would return the same information and consume bytes without adding information. This is a protocol redundancy rule, not a learned preference.

### 9.2 First report and no-message state

For monitor-based policies, send one bootstrap semantic risk update at the first observed cycle, before the monitor's first decision. Its bytes are charged. The edge-alarm baseline is edge-local and need not send this monitor bootstrap packet. This policy-specific startup cost is part of the evaluated communication design and must be reported.

A no-message state is represented explicitly as bottom, never as risk zero. Given the proposed full initial bucket and the minimum burst-cap requirement, the bootstrap update should be affordable. A configuration that cannot fund the mandatory bootstrap packet is invalid. No monitor request is allowed before this bootstrap event in the primary protocol.

---

## 10. Information asymmetry and sender-state treatment

### 10.1 Shared-objective setting

Both agents know the same warning profile. The edge may use the common objective in the separate edge-issued-alarm comparator. The push–pull variants retain the same sender function and parameters.

### 10.2 Monitor-private profile setting

Run both urgency profiles on **every held-out engine**. For each engine, perform separate paired replays under profile A and profile B, with identical:
- predictor artifact and risk trajectory;
- engine data and fold;
- edge policy and initial edge state;
- initial token bucket, refill rate and burst cap;
- packet schema and byte costs;
- continuation policy and event order.

Only the monitor knows which profile is active. The edge's code and parameters do not receive the profile and do not infer it from request timing.

This yields paired within-engine profile comparisons and avoids confounding profile effects with engine difficulty.

### 10.3 Reply resets sender reference: total interactive-system estimand

A successful reply **does reset the edge's last-semantic-delivery reference**. The monitor has just received the current risk estimate, so a later push should be judged relative to that delivered information rather than an older push.

The fixed-age and decision-aware variants use the same edge sender function, thresholds and state-transition rules. Their realised push schedules may nevertheless diverge because their different request actions cause different replies and therefore different sender reference states.

This is a treatment-mediated interaction, not a violation of using the same sender policy function. The primary fixed-age versus decision-aware contrast is therefore the **total interactive-system effect** of changing the monitor's request-selection policy, including downstream changes in sender pushes. It is not a controlled direct effect holding the realised push schedule fixed.

Report push count/bytes, request/reply count/bytes, total bytes and sender-reference resets as mechanism diagnostics. Do not condition the primary policy comparison on these post-treatment variables. A separate experiment isolating the direct monitor effect would be a new research question and is not part of v0.2.

---

## 11. Tie-breaking, uncertainty and profile comparisons

The action-value minimisation is deterministic. If estimates are equal within a preregistered numerical tolerance epsilon_tie:

1. Prefer the feasible action with the lower immediate application-byte cost.
2. If immediate costs are also equal, use fixed priority WAIT, then WARN, then REQUEST.

The tie tolerance is preregistered. This tie-break does not add a continuous byte-price penalty; it operates only when estimated warning losses are tied.

Both urgency profiles are evaluated on every held-out engine. Statistical resampling is by engine, preserving the paired profile and policy outcomes for each sampled engine.

---

## 12. Experimental estimands and fairness

For policy pi, engine e, and nominal token refill rate G, define:
- Y(e,pi): first-warning category;
- I(e,pi)=1(Y(e,pi)=T): timely-warning indicator;
- C(e,pi): actual application bytes;
- N(e): observed engine cycles;
- C_100(e,pi)=100 C(e,pi)/N(e): actual bytes per 100 observed cycles.

The primary policy outcome remains the timely-warning count/rate at each configured token refill rate, accompanied by premature, late and missed counts. The main trade-off plot uses timely-warning rate against actual bytes per 100 observed cycles. Do not describe the nominal refill rate as a strict rolling-window cap.

Fixed-age versus decision-aware comparisons must share:
- the same fold-fitted frozen predictor and identical risk outputs;
- the same edge sender function and parameters;
- the same packet schema/encoding and packet costs;
- the same warning profile and outcome window;
- the same initial token state, refill, burst cap and event order;
- the same engine IDs and development/tune protocol.

The only policy-code difference is the monitor's request-selection rule. The realised sender schedule is allowed to change through the reply-mediated state transition; this is included in the total system effect and reported as a diagnostic.

Report paired per-engine differences in timely-warning indicators and the full four-outcome distribution. Bootstrap engines, not cycles. If profiles A and B are both run on each engine, resample engine clusters and retain both profile runs together.

Full reporting is an information-rich reference. If it exceeds a constrained token rate, report its actual cost; do not call it budget-matched.

---

## 13. Request-effect diagnostic

For each successfully completed request/reply transaction, calculate the pre-reply no-request choice and the actual deployed post-reply choice at the **same post-transaction budget** \(b^-=b-c_Q-c_R\), same cycle and same urgency profile.

Let \(a^{pre}_t\) be the pre-reply choice restricted to feasible WARN/WAIT at state \(z_t\) and budget \(b^-\): choose the lower estimated expected-loss action using the decision-value estimator and the paired-support rule in Section 4.8. If neither no-request action has a supported estimate, fall back to the fixed warning threshold applied to the latest delivered risk (WARN only if a message exists, the threshold is met and the alarm is affordable; otherwise WAIT). Let \(a^{post}_t=\pi^{post}_\theta(z_t^+,b^-)\) be the fixed deployed post-reply threshold rule after the actual reply.

\[
D_t=\mathbf 1[a^{pre}_t\neq a^{post}_t].
\]

The decision-change rate is:

\[
\frac{\sum_{t\in\mathcal R}D_t}{|\mathcal R|}
\]

where \(\mathcal R\) is the set of completed request/reply transactions. Report WAIT-to-WARN and WARN-to-WAIT separately. Infeasible requests are reported separately and are not in the denominator.

This diagnostic matches the deployed post-reply policy and compares the fresh-reply decision with the best supported no-request decision at equal post-transaction budget. It measures immediate decision change, not guaranteed outcome improvement. Interpret it alongside the four warning outcomes and actual bytes.

## 14. Preregistration requirements

Before final held-out runs, experiments/PREREG.md must specify:

1. Four-outcome loss weights and normalisation for profiles A and B, including positive missed-warning cost.
2. Whether the warning threshold is profile-specific or shared.
3. Fixed-age reference continuation \(\mu_\theta\), including warning threshold, request-age threshold and post-reply warning rule.
4. Decision-value state variables, bin boundaries and state-generation policies.
5. Counterfactual branch construction for WARN, WAIT and REQUEST.
6. Outer-fold engine allocation into \(D_{pred}\), \(D_{tune}\), \(D_{shift}\) and \(D_{test}\), with the independent validation role and no reuse of \(D_{shift}\) for tuning.
7. Predictor-output and joint state-cell distribution-shift metrics; warning-threshold crossing, calibration and action-specific support diagnostics; unsupported-reference-fallback acceptance tolerance; and predeclared validation gate.
8. Estimator fit/tune partition; state abstraction and explicit exclusion of absolute engine time/lifetime; smoothing; finite parent-cell enumeration and backoff order.
9. \(n_{\min}\), \(\alpha\), \(B_{boot}\), positive exponential engine-weight generation, the fixed comparison-family construction, simultaneous max-statistic UCB and reference fallback.
10. Calibration diagnostics and all practical acceptance criteria; distinguish tuning diagnostics on \(D_{tune}\) from independent validation on \(D_{shift}\).
11. Edge \(\delta_E,H_E\), bootstrap report, pending-trigger coalescing and reply-reset convention.
12. Packet schema and actual application-byte costs.
13. Token rate grid, burst cap, full initial balance \(B_0=K\), exact fractional accrual and per-engine reset.
14. Bootstrap packet convention and policy-specific startup cost.
15. Alarm sink and inclusion in the system-wide application communication budget.
16. Same-cycle push/request mask and exact event ordering.
17. Deterministic tie tolerance and priority.
18. Both-profile paired evaluation on every held-out engine.
19. Seeds, engine folds, bootstrap repetitions and all analysis choices.
20. Request-effect diagnostic denominator and same-post-transaction-budget counterfactual.
21. The post-reply rule is fixed and identical in REQUEST target generation and held-out deployment; no fold-specific learned post-reply action is permitted.
22. Engine ID and cycle index are grouping/replay coordinates only; only information age enters the primary value-estimator time state.
23. Any deviation after locking, with reason and version history.

No numerical values are invented or locked by this document. This specification lists what must be preregistered; it does not edit or unlock experiments/PREREG.md.

## 15. Assumptions and limitations

1. Communication actions do not change the observed engine degradation trajectory. This permits offline counterfactual replay on the same recorded sensor trajectory.
2. Same-cycle request/reply is immediate and reliable in the software simulation. Physical latency, packet loss, network scheduling and energy are not modelled.
3. The fixed-age continuation is a reference policy for one-step action-value estimation, not a claim of optimal behaviour.
4. The monitor state abstraction is only partially informative. The decision-value estimator may be misspecified or poorly supported; uncertainty safeguards and held-out evaluation are therefore essential.
5. Urgency profiles are simulated preferences, not empirically elicited maintenance-operator utilities.
6. The budget is an application-level rate/burst envelope, not a physical network-throughput or energy model.
7. Findings are specific to FD001's simulated degradation setting unless separately validated.

---

## 16. Proposed decisions — not approved

The following entries are proposals for the researcher. They must not be added to context/02_DECISIONS.md until explicitly approved.

- **Proposed D-005 — Primary objective:** expected four-outcome warning loss minimisation subject to one shared token-bucket rate/burst constraint; no separate \(\lambda_B\) byte-price term in the primary objective.
- **Proposed D-006 — Decision-value estimator:** estimate four-outcome distributions for WARN/WAIT/REQUEST branches under the fixed-age continuation; REQUEST target generation and deployment must use the identical fixed post-reply threshold rule. Use only monitor-observable semantic states and development-engine counterfactual replay.
- **Proposed D-007 — Redundant request rule:** mask REQUEST after a current-cycle push has delivered the current \(p_t\).
- **Proposed D-008 — Sender reference and estimand:** a successful reply resets the last-semantic-delivery reference; fixed-age versus decision-aware is interpreted as the total interactive-system effect, with sender-push changes reported as mediators.
- **Proposed D-009 — Alarm boundary:** alarms are directed to a common logical warning sink and included once in the system-wide application-byte budget.
- **Proposed D-010 — Token-bucket semantics:** nominal bytes/100 cycles are the refill rate, with a burst allowance; initialise each engine at full burst capacity and use exact fractional accrual.
- **Proposed D-011 — Pending push:** coalesce triggers; a successful push or reply clears the pending flag; use the latest current risk when a pending push becomes affordable.
- **Proposed D-012 — Profiles and ties:** evaluate both urgency profiles on every held-out engine as paired replays and use a preregistered deterministic tie rule.
- **Proposed D-013 — Conditional predictor/value split fallback:** only if the independent predictor/state-shift validation gate fails, consider a disjoint predictor-fit/value-estimator-fit engine allocation and document the reduced predictor-fit sample. This affects the frozen predictor fitting allocation and is not approved or activated by v0.2.
- **Proposed D-014 — Independent shift-validation partition:** within each outer development fold, reserve engine-disjoint \(D_{shift}\) engines that are not used for predictor/value fitting or tuning. Use them once for the preregistered predictor-output, joint state-occupancy and unsupported-state acceptance gate. This does not change the frozen predictor under the primary procedure; the partition allocation and adequacy require researcher approval.
- **Proposed D-015 — Finite-family simultaneous uncertainty:** use a fixed finite family of exact cells and every generated backoff parent, row-specific paired comparisons against the actual reference action, and a positive-weight engine-cluster bootstrap with a shared max-statistic UCB across folds, profiles and candidate actions. Unsupported comparisons fall back to the reference. This is a proposed inference rule, not an approved preregistration change.

The primary procedure preserves the five frozen methodological choices listed in Section 0.2. The conditional predictor/value-engine-disjoint fallback in Section 4.7 would change predictor fitting-engine allocation: **FROZEN CHOICE AFFECTED** if invoked, requiring explicit researcher approval and D-013 before adoption. None of D-005–D-015 is approved merely by appearing here.


## 17. Final reconciliation of ENG's five-correction review

ENG's independent review classifies corrections 1, 3 and 5 as **FEASIBLE AS WRITTEN**, corrections 2 and 4 as **FEASIBLE WITH CLARIFICATION**, and none as NOT FEASIBLE. The bounded clarifications are incorporated in Sections 4.7 and 4.8.

- **Correction 1 — REQUEST target/deployment alignment:** accepted as written; one fixed \(\pi^{post}_\theta\) is shared by branch generation, deployment and diagnostics.
- **Correction 2 — Predictor-output shift:** clarified with joint state-cell occupancy, action-specific support, lookup/fallback status rates, and a strictly separate \(D_{shift}\) validation partition. Tuning diagnostics on \(D_{tune}\) are not independent validation.
- **Correction 3 — State and engine time:** accepted as written; the state remains an approximation, not a sufficient POMDP belief state.
- **Correction 4 — Simultaneous paired bootstrap:** clarified with row-specific reference pairing, a fixed finite family including every generated parent, and positive engine-level exponential weights shared across the family. No bootstrap replicate can have an empty originally supported cell; no undefined replicate is discarded.
- **Correction 5 — Opportunity-cost sign:** accepted as written; policy-conditional debit effect remains signed, and nonnegativity is restricted to the exact optimal-value theorem under its assumptions.

**Mathematical justification versus empirical calibration.** The state-occupancy total-variation definition, row-matched paired loss contrast, positive-weight bootstrap construction and max-statistic family are mathematical definitions. Bootstrap simultaneous coverage is asymptotic under independent engine clusters and regularity conditions, not exact finite-sample coverage. The number of engines required, \(n_{\min}\), bins, \(\alpha\), \(B_{boot}\), predictor-shift tolerances, calibration tolerances and maximum unsupported-fallback rate are empirical/preregistration choices; no values are selected here.

**Unresolved assumptions and issues.**
1. FD001 may not contain enough independent engines to populate \(D_{pred},D_{tune},D_{shift},D_{test}\) and the finite comparison family with useful power. The partition sizes and support adequacy must be assessed before locking.
2. The monitor-state abstraction remains partially informative and is not guaranteed Markov-sufficient.
3. Positive-weight cluster bootstrap validity is asymptotic; small-sample performance must not be overstated.
4. Same-cycle request/reply remains a zero-latency, reliable-delivery simulation assumption.
5. Counterfactual replay assumes communication does not alter the physical degradation trajectory.
6. D-013 remains conditional and unapproved. D-014 and D-015 are proposals only. No preregistration or decision-log entry has been approved or changed.

The consolidated v0.2 is submitted to [ENG] for final implementation-readiness review. It is not implementation authorisation.

## 18. Approval and implementation boundary

V0.2 is submitted for final [ENG] implementation-readiness review. The review should verify the consolidated statistical definitions, data-flow partitions, finite comparison family, positive-weight bootstrap and deterministic unsupported-state fallback, in addition to the previously reviewed protocol and budget contracts.

After [ENG] confirms implementation readiness, the researcher must approve the specification and proposed decisions, and the required preregistration must be completed and approved. Only then may [CDX] implement the approved contract.

**Status:** Consolidated v0.2; final [ENG] implementation-readiness review and researcher approval pending; no implementation authorised.
