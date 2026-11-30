# Agent Decision Models v0.2 — Scientific Reconciliation

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Specification owner:** [RES] Research & Methodology  
**Engineering review basis:** [ENG] review commit 9d62e940efd8818c55fc1cb37264d709a679c29e  
**Status:** Revised scientific draft — requires independent [ENG] review and researcher approval  
**Version:** 0.2  
**Historical predecessor:** proposal/agent_decision_models_v0.1.md (preserved unchanged)

---

## 0. Purpose, status and precedence

This document resolves the ten research questions returned by [ENG] after its independent review of v0.1. It defines a reproducible statistical target for the monitor's decision-value estimator, the reference continuation policy, request value, shared-budget semantics, same-cycle protocol, information asymmetry and experimental estimands.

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

Within each outer engine-level fold:

1. Preserve the existing outer held-out engine set. No held-out engine enters predictor fitting, value-estimator fitting, bin selection, smoothing, threshold tuning, uncertainty selection or fallback selection.
2. Preserve engine-level splitting before all feature/window generation. Within the outer development set, retain the declared predictor-fit and tune partitions.
3. Fit the final fold predictor \(f^{full}\) on the permitted predictor-fit engines. Generate out-of-engine/cross-fitted risk outputs for value-estimator training: for each predictor-fit engine, use a predictor trained without that engine's fold.
4. Generate monitor-observable histories and WARN/WAIT/REQUEST branches. Every REQUEST branch uses the fixed \(\pi^{post}_\theta\) from Section 4.5, never a cross-fitted learned post-reply policy.
5. Estimate the conditional four-outcome distributions with equal-engine weighting. Use tune engines only for state-bin selection, smoothing/backoff, support and uncertainty settings, reference-policy parameters, and predeclared validation diagnostics.
6. Freeze the predictor artifact, state abstraction, continuation, post-reply rule, estimator and policies before held-out replay.

#### Predictor-output distribution-shift validation

Cross-fitted risk outputs used to train the value estimator are produced by predictors trained on fewer engines than \(f^{full}\), which is deployed on held-out engines. This is a potential covariate/distribution shift in the semantic state input and must be measured, not assumed negligible.

Use the independent inner tune engines as an out-of-sample probe. For each tune engine, generate:
- \(p^{full}_{e,t}\) from \(f^{full}\), trained on all permitted predictor-fit engines; and
- \(p^{cf}_{e,t}\) from the fold predictor assigned by the same deterministic fold-assignment rule used to generate training OOF predictions.

Compare the OOF training-output distribution with \(p^{full}\) on tune engines, and compare \(p^{cf}\) with \(p^{full}\) on the same tune engine-cycle rows. Report engine-weighted means, standard deviations and quantiles; KS and Wasserstein-1 distances; changes in preregistered warning-threshold crossing rates; and calibration/Brier summaries against the offline 30-cycle target on tune engines. Obtain uncertainty intervals by resampling engines, not cycle rows. Predefine practical acceptance tolerances in the preregistration; do not choose them after viewing outer held-out results. Do not recalibrate or alter the frozen predictor using held-out data.

If the shift exceeds the preregistered tolerance, do not silently proceed with the cross-fitted-input value estimator. Return to [RES] to consider an engine-disjoint predictor-fit/value-estimator arrangement in which one frozen predictor artifact is trained on a predictor-fit subset and generates both value-estimator training inputs on separate engines and held-out inputs. **FROZEN CHOICE AFFECTED — conditional fallback only:** this arrangement changes the predictor's fitting-engine allocation and therefore the fitted predictor artifact. It must not be adopted without researcher approval and a proposed DECISIONS.md entry (proposed D-013: approve the predictor-fit/value-fit engine allocation for train/deployment distribution alignment, recording the reduced predictor-fit sample and its consequences). It does not change the predictor family, target, features, outer engine-level split-before-windowing rule or common predictor across policies. The primary v0.2 procedure does not invoke this fallback and does not change the frozen predictor.

For a state/action cell \(c,a\), use engine-clustered weighting so a long trajectory does not count as many independent engines:

\[
\widehat q_y(c,a)=
\frac{1}{|E_{c,a}|}
\sum_{e\in E_{c,a}}
\frac{1}{N_{e,c,a}}
\sum_{t\in T_{e,c,a}}
\mathbf 1\{Y^{a,\pi^{post}_\theta,\mu_\theta}_{e,t}=y\},
\]

where \(E(c,a)\) is the set of engines with at least one sample in the cell and \(N(e,c,a)\) is the number of such states for engine \(e\). Each engine has equal total weight within the cell. The four estimated outcome probabilities sum to one; any smoothing must preserve normalisation and be fitted without held-out outcomes.

### 4.8 Sparse states, uncertainty and fallback

A table must never return zero loss or an arbitrary action for an unsupported state. The reference action \(a_\mu(z,b)=\mu_\theta(z,b)\) is always the fallback.

For each state cell \(c\) and candidate action \(a\neq a_\mu\), define the per-engine paired loss difference:

\[
D_{e,c,a}=
\frac{1}{N_{e,c,a}}
\sum_{t\in T_{e,c,a}}
\left[
\ell_\theta(Y^{a,\pi^{post}_\theta,\mu_\theta}_{e,t})
-
\ell_\theta(Y^{a_\mu,\pi^{post}_\theta,\mu_\theta}_{e,t})
\right].
\]

The cell-level estimate is the equal-engine mean
\(\widehat\Delta_{c,a}=|E_{c,a}|^{-1}\sum_eD_{e,c,a}\).
Construct simultaneous one-sided \(1-\alpha\) upper confidence bounds by a paired cluster bootstrap: resample engine IDs with replacement, retain all rows and all action branches for each sampled engine, and recompute every \(\widehat\Delta_{c,a}\) for all preregistered state cells, feasible candidate actions, urgency profiles and backoff parents. For bootstrap replicate \(b\), calculate the maximum one-sided estimation error \(M^{(b)}=\max_{c,a,\theta}(\widehat\Delta_{c,a,\theta}-\Delta^{(b)}_{c,a,\theta})\). Let \(q_{1-\alpha}\) be the \(1-\alpha\) percentile of \(M^{(b)}\), and define \(UCB^{sim}_{1-\alpha}(\Delta_{c,a,\theta})=\widehat\Delta_{c,a,\theta}+q_{1-\alpha}\). This max-statistic adjustment accounts for selecting among actions, state cells, profiles and backoff levels. The bootstrap seed and number of replicates \(B_{boot}\) are preregistered. If ENG finds the simultaneous procedure computationally infeasible, it must propose a specified family-wise alternative before approval; unadjusted per-cell intervals are not an acceptable silent substitute.

A state/action cell supports a deviation from the reference only when both conditions hold:

\[
|E_{c,a}|\geq n_{\min}
\quad\text{and}\quad
UCB^{sim}_{1-\alpha}(\Delta_{c,a,\theta})<0.
\]

Thus a candidate action is selected only when there are enough independent engines and its paired expected-loss improvement over the reference is statistically supported. No separate cycle-row support threshold is used.

If the exact cell fails, apply this fixed backoff order, recomputing support and the paired confidence bound at each parent:
1. Remove the received-risk-change bin.
2. Merge the nearest adjacent information-age bin(s), expanding symmetrically; if equally near, include the lower-index bin first.
3. Merge the nearest adjacent received-risk bin(s), using the same deterministic tie rule.
4. Coarsen budget-balance bins only within the same action-feasibility class.

Never merge across urgency profiles, the no-message indicator, last-delivery type or action-feasibility class. If no parent cell meets both conditions, execute \(a_\mu\). If multiple candidate actions qualify at the first qualifying level, select the one with the lowest estimated expected loss; resolve numerical ties using the preregistered immediate-byte and action-priority rule.

Record for every lookup the exact/pooled cell, unique-engine support, cycle-row count, paired estimate, simultaneous bootstrap upper bound, pooling level, fallback indicator and estimator version. The values of \(n_{\min}\), \(\alpha\), \(B_{boot}\), bin boundaries and smoothing strength are preregistration parameters, not engineering defaults.

Evaluate four-outcome probability estimates on tune engines using a proper multiclass score (for example, engine-weighted multiclass Brier score) and outcome-wise calibration summaries. Do not select or recalibrate the estimator on outer held-out outcomes.

---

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
3. Fixed-age reference continuation mu_theta, including warning threshold, request-age threshold and post-reply warning rule.
4. Decision-value state variables, bin boundaries and state-generation policies.
5. Counterfactual branch construction for WARN, WAIT and REQUEST.
6. Predictor-output generation and cross-fit procedure; distribution-shift metrics, engine-clustered uncertainty and predeclared acceptance tolerances; fallback if tolerance is exceeded.
7. Estimator fit/tune partition; state abstraction and explicit exclusion of absolute engine time/lifetime; smoothing; backoff order; n_min, alpha, bootstrap replicates, simultaneous paired-loss UCB criterion and reference fallback.
8. Calibration diagnostics and any acceptance criteria.
9. Edge delta_E,H_E, bootstrap report, pending-trigger coalescing and reply-reset convention.
10. Packet schema and actual application-byte costs.
11. Token rate grid, burst cap, full initial balance B0=K, exact fractional accrual and per-engine reset.
12. Bootstrap packet convention and policy-specific startup cost.
13. Alarm sink and inclusion in the system-wide application communication budget.
14. Same-cycle push/request mask and exact event ordering.
15. Deterministic tie tolerance and priority.
16. Both-profile paired evaluation on every held-out engine.
17. Seeds, engine folds, bootstrap repetitions and all analysis choices.
18. Request-effect diagnostic denominator and same-post-transaction-budget counterfactual.
19. Any deviation after locking, with reason and version history.
20. The post-reply rule is fixed and identical in REQUEST target generation and held-out deployment; no fold-specific learned post-reply action is permitted.
21. Predictor-output distribution-shift diagnostics and practical acceptance tolerances.
22. Engine ID and cycle index are grouping/replay coordinates only; only information age enters the primary value-estimator time state.

No numerical values are invented or locked by this document.

---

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

- **Proposed D-005 — Primary objective:** expected four-outcome warning loss minimisation subject to one shared token-bucket rate/burst constraint; no separate lambda_B byte-price term in the primary objective.
- **Proposed D-006 — Decision-value estimator:** estimate four-outcome distributions for WARN/WAIT/REQUEST branches under the fixed-age continuation; REQUEST target generation and deployment must use the identical fixed post-reply threshold rule. Use only monitor-observable semantic states and development-engine counterfactual replay. The estimator is downstream policy evaluation, not a second raw-sensor prognostic predictor.
- **Proposed D-007 — Redundant request rule:** mask REQUEST after a current-cycle push has delivered the current p_t.
- **Proposed D-008 — Sender reference and estimand:** a successful reply resets the last-semantic-delivery reference; fixed-age versus decision-aware is interpreted as the total interactive-system effect, with sender-push changes reported as mediators.
- **Proposed D-009 — Alarm boundary:** alarms are directed to a common logical warning sink and included once in the system-wide application-byte budget.
- **Proposed D-010 — Token-bucket semantics:** nominal bytes/100 cycles are the refill rate, with a burst allowance; initialise each engine at full burst capacity and use exact fractional accrual.
- **Proposed D-011 — Pending push:** coalesce triggers; a successful push or reply clears the pending flag; use the latest current risk when a pending push becomes affordable.
- **Proposed D-012 — Profiles and ties:** evaluate both urgency profiles on every held-out engine as paired replays and use a preregistered deterministic tie rule.
- **Proposed D-013 — Conditional predictor/value split fallback:** only if the preregistered OOF-versus-final predictor-output shift check fails, approve a disjoint predictor-fit/value-estimator-fit engine allocation and document the reduced predictor-fit sample. This would affect the frozen predictor fitting allocation and is not approved or activated by v0.2.

These proposals do not change the five frozen methodological choices listed in Section 0.2 under the primary procedure. The conditional predictor/value-engine-disjoint fallback in Section 4.7 would change the predictor fitting-engine allocation: **FROZEN CHOICE AFFECTED** if invoked, requiring researcher approval and proposed D-013 before adoption. None of D-005–D-012 is approved merely by appearing here.

---

## 17. Approval and implementation boundary

V0.2 is ready for a second [ENG] review, not for implementation.

[ENG] should independently review:
- statistical target and fixed-age continuation;
- decision-value table training, support and uncertainty;
- predictor-output cross-fitting feasibility;
- hard-budget-only objective and token-bucket envelope;
- same-cycle request mask and post-reply rule;
- sender-reference reset and total-system estimand;
- alarm sink/accounting boundary;
- full-bucket initialisation and bootstrap packet;
- pending-trigger lifecycle;
- profile pairing and tie-breaking.

After [ENG] review, [RES] resolves remaining scientific issues and the researcher approves the decisions. Only then may [CDX] implement the approved contract.

**Status:** Draft v0.2; independent [ENG] review pending; no implementation authorised.
