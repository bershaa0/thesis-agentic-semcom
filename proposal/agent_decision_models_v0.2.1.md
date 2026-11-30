# Agent Decision Models v0.2.1 — Final Bounded Scientific Reconciliation

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Specification owner:** [RES] Research & Methodology  
**Engineering review basis:** [ENG] review commit 9d62e940efd8818c55fc1cb37264d709a679c29e  
**Status:** v0.2.1 bounded RES reconciliation — ENG review and researcher approval pending; implementation not authorised  
**Version:** 0.2.1  
**Historical baselines:** proposal/agent_decision_models_v0.1.md and proposal/agent_decision_models_v0.2.md (both preserved unchanged)

---

## 0. Purpose, status and precedence

This document preserves the prior v0.2 design and resolves the bounded findings in [ENG]'s final implementation-readiness review. It also incorporates the bounded clarifications in ENG's independent review of those five corrections (review commit b2d4e5dc46e01d963272af799abf9cfc7cb96a3f): joint state-cell occupancy and independent shift validation; and a finite-family positive-weight simultaneous paired cluster bootstrap with explicit handling of reference-action variation.

It is a research specification, not an implementation authorisation. [ENG] must review the revised mathematical and protocol details. The researcher must approve the specification and proposed decisions before [CDX] implements anything.

### 0.1 Historical preservation

Versions 0.1 and 0.2 remain historical records and are not to be overwritten. Version 0.2.1 is a bounded correction proposal, not evidence that the researcher has approved the changes.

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

#### 4.7.1 Engine-disjoint roles within each outer fold

Within each outer engine-level fold, split engine IDs before feature/window generation into four mutually exclusive roles:

- \(D_{pred}\): predictor-fit engines. Fit the fold's \(f^{full}\) artifact here and generate engine-level OOF/cross-fitted predictions for decision-value estimation.
- \(D_{tune}\): tuning engines. Use only for selecting state bins, smoothing/backoff settings, reference-policy parameters, warning/request thresholds, support settings and other declared tuning choices.
- \(D_{shift}\): independent predictor/state-shift and four-outcome value-estimator validation engines. Never use them for fitting, tuning, bin selection, backoff selection, threshold selection or acceptance-tolerance selection.
- \(D_{test}\): outer held-out evaluation engines. Do not inspect their outcomes or diagnostics until the entire procedure is frozen.

All four roles are engine-disjoint within each outer fold. Under repeated outer CV, an engine may occupy a different role in another fold; this does not relax within-fold separation. All pooled uncertainty calculations must cluster by persistent engine ID, not by fold-role occurrence.

The current repository configuration has 100 FD001 training engines, five outer folds and tune_fraction 0.25. Under the current grouped-fold routine this implies, per fold, 20 outer-test engines and 80 outer-development engines; the existing tuning fraction corresponds to 20 \(D_{tune}\) engines and a remaining 60-engine development-training pool. The four-role design requires that 60-engine pool to be divided between \(D_{pred}\) and \(D_{shift}\):

\[
|D_{pred,k}|+|D_{shift,k}|=60,\quad
|D_{tune,k}|=20,\quad
|D_{test,k}|=20.
\]

No allocation between \(D_{pred}\) and \(D_{shift}\) is selected in this specification. It must be proposed only after the feasibility preflight in Section 4.9 and approved by the researcher. Do not reduce \(D_{shift}\), merge it into \(D_{tune}\), or relabel reused tuning engines as independent validation merely to make the gate pass.

#### 4.7.2 Predictor fitting and OOF value-estimator training

1. Preserve the existing outer held-out engine set and engine-level split-before-windowing.
2. Fit \(f^{full}\) using only \(D_{pred}\).
3. Generate OOF training predictions for every \(D_{pred}\) engine using a deterministic inner engine-fold assignment. The predictor producing an engine's OOF stream must exclude that engine and all rows/windows belonging to it. Record the exact unique engine IDs and training-engine count for every OOF predictor artifact.
4. Fit the decision-value estimator and generate its counterfactual branch targets using only OOF semantic histories and branch outcomes from \(D_{pred}\). Do not use in-sample predictions from \(f^{full}\) as substitutes for OOF training predictions.
5. Use \(D_{tune}\) only for the preregistered tuning tasks. Freeze the predictor artifact(s), value estimator, state abstraction, continuation, post-reply rule, backoff hierarchy, action-selection rule and all acceptance tolerances before opening \(D_{shift}\).
6. Run the independent validation once on \(D_{shift}\). Only if every primary validation criterion in Section 4.7.6 passes may the learned decision-aware deviations proceed to \(D_{test}\).
7. Evaluate the final frozen procedure on \(D_{test}\) using the common predictor artifact and unchanged first-warning scorer.

The fold-to-\(p^{cf}\) mapping for \(D_{shift}\) must be deterministic and use the same predictor training-size convention as the OOF models. The \(p^{cf}\)-versus-\(p^{full}\) comparison is paired on identical \(D_{shift}\) sensor rows. The OOF training-output versus \(p^{full}\)-validation comparison is descriptive only because it also changes the engine cohort.

#### 4.7.3 Predictor-output and joint state-cell distribution shift

For every \(e\in D_{shift}\), generate two risk streams on the same observed sensor rows:

- \(p^{full}_{e,t}\), from \(f^{full}\), fitted on all \(D_{pred}\);
- \(p^{cf}_{e,t}\), from the deterministically assigned fold predictor, trained with the same engine-count convention used for OOF training predictions.

The primary predictor-fit-size diagnostic is the paired \(p^{cf}\)-versus-\(p^{full}\) comparison on identical engines and cycles. Report marginal risk summaries, KS and Wasserstein-1 distances, threshold-crossing differences and received-risk-change distributions. The predictor threshold(s) must be selected on \(D_{tune}\), frozen, and then applied unchanged to \(D_{shift}\).

For the full finite state grid \(\mathcal C\), retain every structural stratum:

\[
c=(m,b_r(r),b_a(a),b_\Delta(\Delta r),d,b_B(B),
\theta,\mathcal F),
\]

where \(\mathcal F\) is the exact feasible-action signature (the set/bitmask of actions feasible at that decision point), not a broad label that can combine different feasible-action sets. Parent-cell construction must preserve this signature.

For each policy/profile pair, replay \(p^{cf}\) and \(p^{full}\) on the same \(D_{shift}\) sensor trajectory, with identical sender function, packet schema/costs, initial budget, refill, event order and frozen policy parameters. Evaluate both the fixed-age reference \(\mu_\theta\) and the frozen decision-aware policy \(\pi^{DA}_\theta\). Do not refit or retune between streams.

Let \(n_{e,s,\pi,\theta}(c)\) be the number of monitor decision points in cell \(c\), and \(N_{e,s,\pi,\theta}\) the total decision points for that engine/replay. Define the within-engine occupancy:

\[
P_{e,s,\pi,\theta}(c)=
\frac{n_{e,s,\pi,\theta}(c)}{N_{e,s,\pi,\theta}}.
\]

If \(N_{e,s,\pi,\theta}=0\) for any required engine/policy/profile replay, that replay is invalid for the gate; do not omit the engine or assign it a zero occupancy vector. The gate is inconclusive/fails until the replay protocol is corrected without changing the research design.

Define per-engine paired distances:

\[
d^{TV}_{e,\pi,\theta}
=\frac12\sum_{c\in\mathcal C}
|P_{e,cf,\pi,\theta}(c)-P_{e,full,\pi,\theta}(c)|,
\]

\[
d^{max}_{e,\pi,\theta}
=\max_{c\in\mathcal C}
|P_{e,cf,\pi,\theta}(c)-P_{e,full,\pi,\theta}(c)|.
\]

Report the equal-engine means of these distances and the maximum observed per-engine distance. Also define equal-engine aggregate occupancy:

\[
\bar P_{s,\pi,\theta}(c)
=\frac{1}{|D_{shift}|}\sum_{e\in D_{shift}}P_{e,s,\pi,\theta}(c),
\]

and report aggregate \(TV_{\pi,\theta}\) and \(D^{max}_{\pi,\theta}\) from \(\bar P_{cf}\) versus \(\bar P_{full}\). This reports both average within-engine movement and aggregate distribution movement; one must not substitute for the other. Cells absent from one stream remain in \(\mathcal C\) with occupancy zero.

#### 4.7.4 Four-outcome value-estimator validation

The outcome classes are \(y\in\{P,T,L,M\}\): premature, timely, late and missed. The value estimator returns a normalised four-class probability vector \(\widehat q_{i,y}^{a,\theta}\) for each supported \(D_{shift}\) monitor state \(i\), feasible candidate branch \(a\), and profile \(\theta\).

The primary independent validation stream is \(p^{full}\), because it is the predictor stream used by the frozen deployed policy. The \(p^{cf}\) stream may be scored as a secondary diagnostic. For each \(D_{shift}\) state/action branch, obtain the actual counterfactual first-warning outcome \(Y_i^a\) by replaying the same frozen branch definition, fixed post-reply rule and continuation used in training. This is offline validation only; the true outcome is never exposed to either runtime agent.

Use the multiclass Brier score as the primary proper scoring rule:

\[
BS_{e,a,\theta,s}
=\frac{1}{N_{e,a,\theta,s}}
\sum_{i\in(e,a,\theta,s)}
\sum_{y\in\{P,T,L,M\}}
\left(\widehat q_{i,y}^{a,\theta}
-\mathbf 1\{Y_i^a=y\}\right)^2.
\]

Average rows within engine first, then engines equally. The set of scored branches must be defined by the frozen support/backoff rule. Do not score unsupported states as if the fallback were a calibrated four-class forecast; report their occupancy and fallback separately.

For context, construct a fixed action/profile-specific climatology forecast \(\widehat q^{base}_{y,a,\theta}\) using only \(D_{pred}\) OOF branch outcomes. Freeze it before \(D_{shift}\). On the same supported \(D_{shift}\) branch rows, calculate the paired Brier difference:

\[
\Delta BS_{a,\theta}
=\overline{BS}^{model}_{a,\theta,full}
-\overline{BS}^{base}_{a,\theta,full}.
\]

Also report classwise calibration-in-the-large for every outcome class:

\[
CIL_{y,a,\theta}
=\left|
\overline{\widehat q}_{y,a,\theta,full}
-\overline{\mathbf 1\{Y_i^a=y\}}_{a,\theta,full}
\right|.
\]

Report classwise reliability summaries using probability bins fixed before \(D_{shift}\) is opened (they may be selected on \(D_{tune}\), then frozen). Empty/under-supported bins must be identified, not hidden. For class \(y\) and fixed probability bin \(b\), compute the equal-engine mean forecast \(\bar q_{y,b}\) and equal-engine observed frequency \(\bar o_{y,b}\) over engines with observations in that bin. A bin is supported only if its preregistered unique-engine minimum is met. Define the classwise reliability gap as:

\[
CE=\max_{y,b\in\mathcal B_{supported}}|\bar q_{y,b}-\bar o_{y,b}|.
\]

Define supported-bin mass as the equal-engine proportion of scored forecasts falling in supported bins. Report unsupported-bin mass separately; do not treat empty bins as perfectly calibrated. The Brier score is the primary proper score; classwise calibration and reliability are complementary diagnostics.

All scores are engine-weighted and accompanied by engine-clustered uncertainty. The acceptance tolerances for \(\Delta BS\), each classwise \(CIL_y\), and the supported calibration-bin mass must be preregistered before \(D_{shift}\). A proper score alone does not establish calibration, and a calibration summary alone does not establish useful discrimination.

#### 4.7.5 Lookup, backoff and fallback diagnostics

Apply the frozen estimator and deterministic backoff rule to every decision state in both paired \(p^{cf}\) and \(p^{full}\) replays. Record exactly one mutually exclusive status:

- exact-deviation;
- pooled-deviation, with parent level;
- reference-no-improvement;
- unsupported-reference-fallback;
- no-feasible-deviation.

For each fold, policy, profile and predictor stream, report:

1. unique-engine support \(n_{eng}(k,\theta,c,r,a)\) and matched row count for every exact-cell/parent/reference-action/candidate-action comparison;
2. number of supported comparisons and total finite-family size \(|\mathcal J|\);
3. lookup proportions resolved at exact cells and at every backoff level;
4. equal-engine rates for all five statuses;
5. unsupported-state occupancy among decision points at which at least one feasible non-reference action exists;
6. overall unsupported-reference-fallback rate among all decision points;
7. same-as-reference rows excluded from matched comparisons;
8. engines with zero decision points or zero support for a required profile/action.

Keep reference-no-improvement separate from unsupported fallback: it means there was adequate original-sample support but no candidate passed the simultaneous improvement rule. No-feasible-deviation is also separate and is not evidence of estimator failure.

For engine \(e\), let \(N_e\) be its decision points, \(N^{eligible}_e\) the points with at least one feasible non-reference action, and \(N^{unsup}_e\) the points assigned unsupported-reference-fallback. Define:

\[
R^{all}_{fb,e}=N^{unsup}_e/N_e,\qquad
R^{eligible}_{unsup,e}=
\begin{cases}
N^{unsup}_e/N^{eligible}_e,&N^{eligible}_e>0,\\
\text{not applicable},&N^{eligible}_e=0.
\end{cases}
\]

If \(N^{eligible}_e=0\), report the engine's no-feasible-deviation rate; do not treat it as unsupported. Report the equal-engine mean and the maximum observed engine-specific rate for both fallback measures.

#### 4.7.6 Predeclared independent validation acceptance gate

Before \(D_{shift}\) is opened, preregister (i) every primary validation metric, (ii) its practically meaningful tolerance, (iii) the engine-clustered uncertainty procedure, (iv) the minimum independent-engine support needed to calculate that procedure, and (v) the rule for an inconclusive/underpowered gate. Tolerances must be justified by the maximum acceptable decision-relevant distribution/calibration error, not chosen or relaxed after inspecting \(D_{shift}\).

For every preregistered policy/profile, the gate passes only if all of the following hold:

1. Simultaneous one-sided upper confidence bounds for equal-engine mean per-engine \(d^{TV}\) and \(d^{max}\), and for aggregate \(TV\) and \(D^{max}\), are no greater than their preregistered tolerances.
2. The corresponding bounds for the designated marginal-risk and warning-threshold-crossing absolute differences are within their preregistered tolerances.
3. The upper bound for each action/profile Brier difference \(\Delta BS_{a,\theta}\) is within its preregistered non-inferiority margin relative to the frozen \(D_{pred}\) climatology baseline.
4. The upper bounds for the four classwise calibration-in-the-large gaps and the classwise reliability summary are within their preregistered tolerances; the supported calibration-bin mass is at least its preregistered minimum.
5. The upper bounds for both \(R^{all}_{fb}\) and \(R^{eligible}_{unsup}\) are no greater than their preregistered maximum fallback tolerances. The exact/pooled lookup shares and each backoff-level share are reported; any maximum permissible pooled/backoff reliance must also be preregistered.
6. Every required replay has nonzero decision points, the independent \(D_{shift}\) engine-count requirement is met, and the validation uncertainty procedure is numerically defined.

Let \(g_m\) index the finite set of primary validation metrics across all preregistered policies, profiles, predictor streams, state-occupancy distances, risk/threshold shifts, Brier differences, calibration gaps and fallback rates. Use an engine-clustered paired multiplier bootstrap. In replicate \(b\), draw one strictly positive exponential multiplier per persistent engine ID and reuse it across all paired streams, policies, profiles and metrics. Let \(\widehat\sigma_m\) be the bootstrap standard deviation of metric \(m\). Form the simultaneous studentized maximum:

\[
M^{(b)}=\max_m\frac{g_m^{*(b)}-\widehat g_m}{\widehat\sigma_m}.
\]

Let \(q_{1-\alpha}\) be the preregistered inverse-empirical-CDF \(1-\alpha\) quantile of \(M^{(b)}\). For each upper-bounded metric, calculate:

\[
UCB_m=\widehat g_m+q_{1-\alpha}\widehat\sigma_m.
\]

For the supported-bin-mass lower-bound requirement, calculate:

\[
LCB_{mass}=\widehat g_{mass}-q_{1-\alpha}\widehat\sigma_{mass}.
\]

Use this same simultaneous family for all primary gate metrics, so the declared confidence level applies jointly rather than separately to each metric. Define the standard-error and empirical-quantile conventions in the preregistration. If a metric has zero/undefined bootstrap standard error, an invalid replicate occurs, or the minimum independent-engine requirement is not met, the gate is inconclusive and therefore does not pass. Metrics with zero unique-engine support or no scored branch are not assigned a fabricated value. 

\(D_{tune}\) diagnostics are tuning results only. They may guide the frozen model/policy choices but cannot establish independent acceptance. \(D_{shift}\) is one-time validation: no refitting, retuning, bin changes, backoff changes, threshold changes or tolerance relaxation are permitted after examining it. If the gate fails or is inconclusive, do not proceed to \(D_{test}\) with learned deviations. Return to [RES]/the researcher for a separately approved design; do not reuse \(D_{shift}\) as tuning data.

If the shift gate fails, an engine-disjoint predictor-fit/value-estimator-fit arrangement may be considered only under D-013. **FROZEN CHOICE AFFECTED — conditional fallback only:** it changes predictor fitting-engine allocation and fitted predictor artifact. It is not activated automatically and requires explicit researcher approval before any adoption. The primary procedure above does not invoke it.

### 4.8 Sparse states, reference-action-stratified simultaneous uncertainty and fallback

A table must never return zero loss or an arbitrary action for an unsupported state. The fixed-age reference action \(a_\mu(z,b)=\mu_\theta(z,b)\) is the fallback and is feasible by definition.

#### 4.8.1 Exact reference-action and feasibility stratum

Let \(x^M_{e,t}\) be the exact, unbinned monitor-observable state, \(g(x^M_{e,t})\) its exact finite cell key, and:

\[
r_{e,t}=a_\mu(x^M_{e,t},B_{e,t})
\]

the actual row-specific reference action evaluated on the exact state and exact balance.

The cell's action-feasibility component \(\mathcal F(c)\) is the exact feasible-action signature. Every backoff parent must preserve that signature. This ensures that candidate actions compared within a cell/parent are feasible on the same decision-row population.

The comparison index is:

\[
j=(k,\theta,c,r,a),
\]

where \(k\) is outer fold, \(\theta\) urgency profile, \(c\) exact cell or unique generated parent, \(r\in\{WARN,WAIT,REQUEST\}\) the actual reference action, and \(a\in\mathcal F(c)\setminus\{r\}\) a candidate deviation.

For each engine and reference-action stratum, define the common matched row set:

\[
T_{e,k,\theta,c,r}=
\left\{t:
g(x^M_{e,t})\in c,\;
r_{e,t}=r,\;
\mathcal F_{e,t}=\mathcal F(c)
\right\}.
\]

All candidate actions \(a\in\mathcal F(c)\setminus\{r\}\) in the same \((k,\theta,c,r)\) stratum use this same row set. If the feasibility signature is not constant in a proposed cell/parent, that cell/parent must be split by exact feasible-action signature before family construction; do not compare candidates on different row populations.

Let \(N_{e,j}=|T_{e,k,\theta,c,r}|\) and \(E_j=\{e:N_{e,j}>0\}\). Because the exact feasible-action signature is part of \(c\), \(E_j\) and the matched row set are common to every feasible candidate \(a\ne r\) in this reference-action stratum. Define the per-engine paired loss difference:cientific Reconciliation

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Specification owner:** [RES] Research & Methodology  
**Engineering review basis:** [ENG] review commit 9d62e940efd8818c55fc1cb37264d709a679c29e  
**Status:** v0.2.1 bounded RES reconciliation — ENG review and researcher approval pending; implementation not authorised  
**Version:** 0.2.1  
**Historical baselines:** proposal/agent_decision_models_v0.1.md and proposal/agent_decision_models_v0.2.md (both preserved unchanged)

---

## 0. Purpose, status and precedence

This document preserves the prior v0.2 design and resolves the bounded findings in [ENG]'s final implementation-readiness review. It also incorporates the bounded clarifications in ENG's independent review of those five corrections (review commit b2d4e5dc46e01d963272af799abf9cfc7cb96a3f): joint state-cell occupancy and independent shift validation; and a finite-family positive-weight simultaneous paired cluster bootstrap with explicit handling of reference-action variation.

It is a research specification, not an implementation authorisation. [ENG] must review the revised mathematical and protocol details. The researcher must approve the specification and proposed decisions before [CDX] implements anything.

### 0.1 Historical preservation

Versions 0.1 and 0.2 remain historical records and are not to be overwritten. Version 0.2.1 is a bounded correction proposal, not evidence that the researcher has approved the changes.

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

#### 4.7.1 Engine-disjoint roles within each outer fold

Within each outer engine-level fold, split engine IDs before feature/window generation into four mutually exclusive roles:

- \(D_{pred}\): predictor-fit engines. Fit the fold's \(f^{full}\) artifact here and generate engine-level OOF/cross-fitted predictions for decision-value estimation.
- \(D_{tune}\): tuning engines. Use only for selecting state bins, smoothing/backoff settings, reference-policy parameters, warning/request thresholds, support settings and other declared tuning choices.
- \(D_{shift}\): independent predictor/state-shift and four-outcome value-estimator validation engines. Never use them for fitting, tuning, bin selection, backoff selection, threshold selection or acceptance-tolerance selection.
- \(D_{test}\): outer held-out evaluation engines. Do not inspect their outcomes or diagnostics until the entire procedure is frozen.

All four roles are engine-disjoint within each outer fold. Under repeated outer CV, an engine may occupy a different role in another fold; this does not relax within-fold separation. All pooled uncertainty calculations must cluster by persistent engine ID, not by fold-role occurrence.

The current repository configuration has 100 FD001 training engines, five outer folds and tune_fraction 0.25. Under the current grouped-fold routine this implies, per fold, 20 outer-test engines and 80 outer-development engines; the existing tuning fraction corresponds to 20 \(D_{tune}\) engines and a remaining 60-engine development-training pool. The four-role design requires that 60-engine pool to be divided between \(D_{pred}\) and \(D_{shift}\):

\[
|D_{pred,k}|+|D_{shift,k}|=60,\quad
|D_{tune,k}|=20,\quad
|D_{test,k}|=20.
\]

No allocation between \(D_{pred}\) and \(D_{shift}\) is selected in this specification. It must be proposed only after the feasibility preflight in Section 4.9 and approved by the researcher. Do not reduce \(D_{shift}\), merge it into \(D_{tune}\), or relabel reused tuning engines as independent validation merely to make the gate pass.

#### 4.7.2 Predictor fitting and OOF value-estimator training

1. Preserve the existing outer held-out engine set and engine-level split-before-windowing.
2. Fit \(f^{full}\) using only \(D_{pred}\).
3. Generate OOF training predictions for every \(D_{pred}\) engine using a deterministic inner engine-fold assignment. The predictor producing an engine's OOF stream must exclude that engine and all rows/windows belonging to it. Record the exact unique engine IDs and training-engine count for every OOF predictor artifact.
4. Fit the decision-value estimator and generate its counterfactual branch targets using only OOF semantic histories and branch outcomes from \(D_{pred}\). Do not use in-sample predictions from \(f^{full}\) as substitutes for OOF training predictions.
5. Use \(D_{tune}\) only for the preregistered tuning tasks. Freeze the predictor artifact(s), value estimator, state abstraction, continuation, post-reply rule, backoff hierarchy, action-selection rule and all acceptance tolerances before opening \(D_{shift}\).
6. Run the independent validation once on \(D_{shift}\). Only if every primary validation criterion in Section 4.7.6 passes may the learned decision-aware deviations proceed to \(D_{test}\).
7. Evaluate the final frozen procedure on \(D_{test}\) using the common predictor artifact and unchanged first-warning scorer.

The fold-to-\(p^{cf}\) mapping for \(D_{shift}\) must be deterministic and use the same predictor training-size convention as the OOF models. The \(p^{cf}\)-versus-\(p^{full}\) comparison is paired on identical \(D_{shift}\) sensor rows. The OOF training-output versus \(p^{full}\)-validation comparison is descriptive only because it also changes the engine cohort.

#### 4.7.3 Predictor-output and joint state-cell distribution shift

For every \(e\in D_{shift}\), generate two risk streams on the same observed sensor rows:

- \(p^{full}_{e,t}\), from \(f^{full}\), fitted on all \(D_{pred}\);
- \(p^{cf}_{e,t}\), from the deterministically assigned fold predictor, trained with the same engine-count convention used for OOF training predictions.

The primary predictor-fit-size diagnostic is the paired \(p^{cf}\)-versus-\(p^{full}\) comparison on identical engines and cycles. Report marginal risk summaries, KS and Wasserstein-1 distances, threshold-crossing differences and received-risk-change distributions. The predictor threshold(s) must be selected on \(D_{tune}\), frozen, and then applied unchanged to \(D_{shift}\).

For the full finite state grid \(\mathcal C\), retain every structural stratum:

\[
c=(m,b_r(r),b_a(a),b_\Delta(\Delta r),d,b_B(B),
\theta,\mathcal F),
\]

where \(\mathcal F\) is the exact feasible-action signature (the set/bitmask of actions feasible at that decision point), not a broad label that can combine different feasible-action sets. Parent-cell construction must preserve this signature.

For each policy/profile pair, replay \(p^{cf}\) and \(p^{full}\) on the same \(D_{shift}\) sensor trajectory, with identical sender function, packet schema/costs, initial budget, refill, event order and frozen policy parameters. Evaluate both the fixed-age reference \(\mu_\theta\) and the frozen decision-aware policy \(\pi^{DA}_\theta\). Do not refit or retune between streams.

Let \(n_{e,s,\pi,\theta}(c)\) be the number of monitor decision points in cell \(c\), and \(N_{e,s,\pi,\theta}\) the total decision points for that engine/replay. Define the within-engine occupancy:

\[
P_{e,s,\pi,\theta}(c)=
\frac{n_{e,s,\pi,\theta}(c)}{N_{e,s,\pi,\theta}}.
\]

If \(N_{e,s,\pi,\theta}=0\) for any required engine/policy/profile replay, that replay is invalid for the gate; do not omit the engine or assign it a zero occupancy vector. The gate is inconclusive/fails until the replay protocol is corrected without changing the research design.

Define per-engine paired distances:

\[
d^{TV}_{e,\pi,\theta}
=\frac12\sum_{c\in\mathcal C}
|P_{e,cf,\pi,\theta}(c)-P_{e,full,\pi,\theta}(c)|,
\]

\[
d^{max}_{e,\pi,\theta}
=\max_{c\in\mathcal C}
|P_{e,cf,\pi,\theta}(c)-P_{e,full,\pi,\theta}(c)|.
\]

Report the equal-engine means of these distances and the maximum observed per-engine distance. Also define equal-engine aggregate occupancy:

\[
\bar P_{s,\pi,\theta}(c)
=\frac{1}{|D_{shift}|}\sum_{e\in D_{shift}}P_{e,s,\pi,\theta}(c),
\]

and report aggregate \(TV_{\pi,\theta}\) and \(D^{max}_{\pi,\theta}\) from \(\bar P_{cf}\) versus \(\bar P_{full}\). This reports both average within-engine movement and aggregate distribution movement; one must not substitute for the other. Cells absent from one stream remain in \(\mathcal C\) with occupancy zero.

#### 4.7.4 Four-outcome value-estimator validation

The outcome classes are \(y\in\{P,T,L,M\}\): premature, timely, late and missed. The value estimator returns a normalised four-class probability vector \(\widehat q_{i,y}^{a,\theta}\) for each supported \(D_{shift}\) monitor state \(i\), feasible candidate branch \(a\), and profile \(\theta\).

The primary independent validation stream is \(p^{full}\), because it is the predictor stream used by the frozen deployed policy. The \(p^{cf}\) stream may be scored as a secondary diagnostic. For each \(D_{shift}\) state/action branch, obtain the actual counterfactual first-warning outcome \(Y_i^a\) by replaying the same frozen branch definition, fixed post-reply rule and continuation used in training. This is offline validation only; the true outcome is never exposed to either runtime agent.

Use the multiclass Brier score as the primary proper scoring rule:

\[
BS_{e,a,\theta,s}
=\frac{1}{N_{e,a,\theta,s}}
\sum_{i\in(e,a,\theta,s)}
\sum_{y\in\{P,T,L,M\}}
\left(\widehat q_{i,y}^{a,\theta}
-\mathbf 1\{Y_i^a=y\}\right)^2.
\]

Average rows within engine first, then engines equally. The set of scored branches must be defined by the frozen support/backoff rule. Do not score unsupported states as if the fallback were a calibrated four-class forecast; report their occupancy and fallback separately.

For context, construct a fixed action/profile-specific climatology forecast \(\widehat q^{base}_{y,a,\theta}\) using only \(D_{pred}\) OOF branch outcomes. Freeze it before \(D_{shift}\). On the same supported \(D_{shift}\) branch rows, calculate the paired Brier difference:

\[
\Delta BS_{a,\theta}
=\overline{BS}^{model}_{a,\theta,full}
-\overline{BS}^{base}_{a,\theta,full}.
\]

Also report classwise calibration-in-the-large for every outcome class:

\[
CIL_{y,a,\theta}
=\left|
\overline{\widehat q}_{y,a,\theta,full}
-\overline{\mathbf 1\{Y_i^a=y\}}_{a,\theta,full}
\right|.
\]

Report classwise reliability summaries using probability bins fixed before \(D_{shift}\) is opened (they may be selected on \(D_{tune}\), then frozen). Empty/under-supported bins must be identified, not hidden. For class \(y\) and fixed probability bin \(b\), compute the equal-engine mean forecast \(\bar q_{y,b}\) and equal-engine observed frequency \(\bar o_{y,b}\) over engines with observations in that bin. A bin is supported only if its preregistered unique-engine minimum is met. Define the classwise reliability gap as:

\[
CE=\max_{y,b\in\mathcal B_{supported}}|\bar q_{y,b}-\bar o_{y,b}|.
\]

Define supported-bin mass as the equal-engine proportion of scored forecasts falling in supported bins. Report unsupported-bin mass separately; do not treat empty bins as perfectly calibrated. The Brier score is the primary proper score; classwise calibration and reliability are complementary diagnostics.

All scores are engine-weighted and accompanied by engine-clustered uncertainty. The acceptance tolerances for \(\Delta BS\), each classwise \(CIL_y\), and the supported calibration-bin mass must be preregistered before \(D_{shift}\). A proper score alone does not establish calibration, and a calibration summary alone does not establish useful discrimination.

#### 4.7.5 Lookup, backoff and fallback diagnostics

Apply the frozen estimator and deterministic backoff rule to every decision state in both paired \(p^{cf}\) and \(p^{full}\) replays. Record exactly one mutually exclusive status:

- exact-deviation;
- pooled-deviation, with parent level;
- reference-no-improvement;
- unsupported-reference-fallback;
- no-feasible-deviation.

For each fold, policy, profile and predictor stream, report:

1. unique-engine support \(n_{eng}(k,\theta,c,r,a)\) and matched row count for every exact-cell/parent/reference-action/candidate-action comparison;
2. number of supported comparisons and total finite-family size \(|\mathcal J|\);
3. lookup proportions resolved at exact cells and at every backoff level;
4. equal-engine rates for all five statuses;
5. unsupported-state occupancy among decision points at which at least one feasible non-reference action exists;
6. overall unsupported-reference-fallback rate among all decision points;
7. same-as-reference rows excluded from matched comparisons;
8. engines with zero decision points or zero support for a required profile/action.

Keep reference-no-improvement separate from unsupported fallback: it means there was adequate original-sample support but no candidate passed the simultaneous improvement rule. No-feasible-deviation is also separate and is not evidence of estimator failure.

For engine \(e\), let \(N_e\) be its decision points, \(N^{eligible}_e\) the points with at least one feasible non-reference action, and \(N^{unsup}_e\) the points assigned unsupported-reference-fallback. Define:

\[
R^{all}_{fb,e}=N^{unsup}_e/N_e,\qquad
R^{eligible}_{unsup,e}=
\begin{cases}
N^{unsup}_e/N^{eligible}_e,&N^{eligible}_e>0,\\
\text{not applicable},&N^{eligible}_e=0.
\end{cases}
\]

If \(N^{eligible}_e=0\), report the engine's no-feasible-deviation rate; do not treat it as unsupported. Report the equal-engine mean and the maximum observed engine-specific rate for both fallback measures.

#### 4.7.6 Predeclared independent validation acceptance gate

Before \(D_{shift}\) is opened, preregister (i) every primary validation metric, (ii) its practically meaningful tolerance, (iii) the engine-clustered uncertainty procedure, (iv) the minimum independent-engine support needed to calculate that procedure, and (v) the rule for an inconclusive/underpowered gate. Tolerances must be justified by the maximum acceptable decision-relevant distribution/calibration error, not chosen or relaxed after inspecting \(D_{shift}\).

For every preregistered policy/profile, the gate passes only if all of the following hold:

1. Simultaneous one-sided upper confidence bounds for equal-engine mean per-engine \(d^{TV}\) and \(d^{max}\), and for aggregate \(TV\) and \(D^{max}\), are no greater than their preregistered tolerances.
2. The corresponding bounds for the designated marginal-risk and warning-threshold-crossing absolute differences are within their preregistered tolerances.
3. The upper bound for each action/profile Brier difference \(\Delta BS_{a,\theta}\) is within its preregistered non-inferiority margin relative to the frozen \(D_{pred}\) climatology baseline.
4. The upper bounds for the four classwise calibration-in-the-large gaps and the classwise reliability summary are within their preregistered tolerances; the supported calibration-bin mass is at least its preregistered minimum.
5. The upper bounds for both \(R^{all}_{fb}\) and \(R^{eligible}_{unsup}\) are no greater than their preregistered maximum fallback tolerances. The exact/pooled lookup shares and each backoff-level share are reported; any maximum permissible pooled/backoff reliance must also be preregistered.
6. Every required replay has nonzero decision points, the independent \(D_{shift}\) engine-count requirement is met, and the validation uncertainty procedure is numerically defined.

Let \(g_m\) index the finite set of primary validation metrics across all preregistered policies, profiles, predictor streams, state-occupancy distances, risk/threshold shifts, Brier differences, calibration gaps and fallback rates. Use an engine-clustered paired multiplier bootstrap. In replicate \(b\), draw one strictly positive exponential multiplier per persistent engine ID and reuse it across all paired streams, policies, profiles and metrics. Let \(\widehat\sigma_m\) be the bootstrap standard deviation of metric \(m\). Form the simultaneous studentized maximum:

\[
M^{(b)}=\max_m\frac{g_m^{*(b)}-\widehat g_m}{\widehat\sigma_m}.
\]

Let \(q_{1-\alpha}\) be the preregistered inverse-empirical-CDF \(1-\alpha\) quantile of \(M^{(b)}\). For each upper-bounded metric, calculate:

\[
UCB_m=\widehat g_m+q_{1-\alpha}\widehat\sigma_m.
\]

For the supported-bin-mass lower-bound requirement, calculate:

\[
LCB_{mass}=\widehat g_{mass}-q_{1-\alpha}\widehat\sigma_{mass}.
\]

Use this same simultaneous family for all primary gate metrics, so the declared confidence level applies jointly rather than separately to each metric. Define the standard-error and empirical-quantile conventions in the preregistration. If a metric has zero/undefined bootstrap standard error, an invalid replicate occurs, or the minimum independent-engine requirement is not met, the gate is inconclusive and therefore does not pass. Metrics with zero unique-engine support or no scored branch are not assigned a fabricated value. 

\(D_{tune}\) diagnostics are tuning results only. They may guide the frozen model/policy choices but cannot establish independent acceptance. \(D_{shift}\) is one-time validation: no refitting, retuning, bin changes, backoff changes, threshold changes or tolerance relaxation are permitted after examining it. If the gate fails or is inconclusive, do not proceed to \(D_{test}\) with learned deviations. Return to [RES]/the researcher for a separately approved design; do not reuse \(D_{shift}\) as tuning data.

If the shift gate fails, an engine-disjoint predictor-fit/value-estimator-fit arrangement may be considered only under D-013. **FROZEN CHOICE AFFECTED — conditional fallback only:** it changes predictor fitting-engine allocation and fitted predictor artifact. It is not activated automatically and requires explicit researcher approval before any adoption. The primary procedure above does not invoke it.

### 4.8 Sparse states, reference-action-stratified simultaneous uncertainty and fallback

A table must never return zero loss or an arbitrary action for an unsupported state. The fixed-age reference action \(a_\mu(z,b)=\mu_\theta(z,b)\) is the fallback and is feasible by definition.

#### 4.8.1 Exact reference-action and feasibility stratum

Let \(x^M_{e,t}\) be the exact, unbinned monitor-observable state, \(g(x^M_{e,t})\) its exact finite cell key, and:

\[
r_{e,t}=a_\mu(x^M_{e,t},B_{e,t})
\]

the actual row-specific reference action evaluated on the exact state and exact balance.

The cell's action-feasibility component \(\mathcal F(c)\) is the exact feasible-action signature. Every backoff parent must preserve that signature. This ensures that candidate actions compared within a cell/parent are feasible on the same decision-row population.

The comparison index is:

\[
j=(k,\theta,c,r,a),
\]

where \(k\) is outer fold, \(\theta\) urgency profile, \(c\) exact cell or unique generated parent, \(r\in\{WARN,WAIT,REQUEST\}\) the actual reference action, and \(a\in\mathcal F(c)\setminus\{r\}\) a candidate deviation.

For each engine and reference-action stratum, define the common matched row set:

\[
T_{e,k,\theta,c,r}=
\left\{t:
g(x^M_{e,t})\in c,\;
r_{e,t}=r,\;
\mathcal F_{e,t}=\mathcal F(c)
\right\}.
\]

All candidate actions \(a\in\mathcal F(c)\setminus\{r\}\) in the same \((k,\theta,c,r)\) stratum use this same row set. If the feasibility signature is not constant in a proposed cell/parent, that cell/parent must be split by exact feasible-action signature before family construction; do not compare candidates on different row populations.

Let \(N_{e,j}=|T_{e,k,\theta,c,r}|\), \(E_j=\{e:N_{e,j}>0\}\), and define:

\[
D_{e,j,a}=
\frac{1}{N_{e,j}}
\sum_{t\in T_{e,k,\theta,c,r}}
\left[
\ell_\theta(Y^{a,\pi^{post}_\theta,\mu_\theta}_{e,t})
-\ell_\theta(Y^{r,\pi^{post}_\theta,\mu_\theta}_{e,t})
\right].
\]

Both potential branches begin at the same row/state. The reference branch is the actual row-specific reference action \(r\), not a pooled or representative cell action. REQUEST uses the same fixed post-reply rule \(\pi^{post}_\theta\) in training and deployment. Equal-engine weighting gives:

\[
\widehat\Delta_{k,\theta,c,r,a}
=\frac{1}{|E_j|}\sum_{e\in E_j}D_{e,j,a}.
\]

Thus all candidate deviations in a given \((k,\theta,c,r)\) stratum are compared with the same reference action on the same matched engine/row population. Different reference actions are never pooled into one candidate estimate. Report the number of state rows in each reference-action stratum and all same-as-reference/other-stratum rows excluded from that comparison.

#### 4.8.2 Complete finite family

Use only the development \(D_{pred}\) OOF branch rows to construct the paired comparison family. \(D_{tune}\) is for tuning; \(D_{shift}\) is reserved for independent validation; \(D_{test}\) is untouched until final evaluation.

Before drawing bootstrap weights:

1. Include every exact cell in the preregistered finite Cartesian grid.
2. For every exact cell, generate every intermediate parent under the deterministic backoff hierarchy: remove received-risk-change first; then add adjacent information-age bins one at a time (nearest first, lower-index first on ties); then adjacent received-risk bins using the same rule; then adjacent budget bins one at a time, only within the same exact feasible-action signature.
3. Preserve urgency profile, no-message indicator, last-delivery type and exact feasible-action signature in every parent.
4. Deduplicate identical parent sets by their sorted exact-cell IDs. Create one statistical comparison per unique parent set, while retaining each root cell's ordered lookup path to that shared parent.
5. For every outer fold, profile, exact cell/unique parent and reference action \(r\), include every candidate \(a\in\mathcal F(c)\setminus\{r\}\) with at least one matched row and at least \(n_{\min}\) unique contributing engines.

The complete family is:

\[
\mathcal J=
\left\{(k,\theta,c,r,a):
|E_{k,\theta,c,r,a}|\geq n_{\min},
\ T_{e,k,\theta,c,r}\neq\varnothing
\text{ for at least one }e
\right\}.
\]

Family membership depends only on the preregistered grid/backoff hierarchy, observed \(D_{pred}\) state rows, actual reference actions, exact feasible-action signatures and original-sample unique-engine support. It must not depend on observed loss differences, candidate ranking, bootstrap weights or bootstrap results. Comparisons with no matched rows or fewer than \(n_{\min}\) unique engines are unsupported and are not inserted into \(\mathcal J\). If \(\mathcal J\) is empty, no learned deviation is supported and the monitor uses \(a_\mu\) throughout.

#### 4.8.3 Positive-weight simultaneous paired engine bootstrap

For each replicate \(b=1,\ldots,B_{boot}\), draw one strictly positive exponential multiplier per distinct persistent engine ID:

\[
W_e^{(b)}\sim\operatorname{Exp}(1),\qquad W_e^{(b)}>0.
\]

Reuse the same \(W_e^{(b)}\) in every comparison in which engine \(e\) contributes, across folds, profiles, cells, parents, reference actions and candidate actions. For each \(j=(k,\theta,c,r)\) and candidate \(a\in\mathcal F(c)\setminus\{r\}\), use the common engine set \(E_j\):
\[
\widehat\Delta_{j,a}^{*(b)}
=
\frac{\sum_{e\in E_{j,a}}W_e^{(b)}D_{e,j,a}}
{\sum_{e\in E_{j,a}}W_e^{(b)}}.
\]

The same engine multiplier preserves candidate/reference pairing and cross-comparison dependence. Because every original contributing engine has a strictly positive weight, every comparison admitted to \(\mathcal J\) remains defined in every replicate. Comparisons with no original support or fewer than \(n_{\min}\) engines are excluded before resampling and fall back; they are not assigned an artificial bootstrap estimate. No undefined replicate is discarded. If any generated weight or estimate is invalid, fail the bootstrap run and report the failure.

The original-sample \(n_{\min}\) rule is applied once when constructing \(\mathcal J\), not reapplied to bootstrap replicates. Weight concentration does not change the original unique-engine support count.

For every replicate, calculate the one-sided maximum estimation error over the same fixed family:

\[
M^{(b)}=\max_{j,a\in\mathcal J}
\left(\widehat\Delta_{j,a}-\widehat\Delta_{j,a}^{*(b)}\right).
\]

Define the empirical quantile reproducibly by the inverse empirical CDF:

\[
q_{1-\alpha}
=\inf\left\{x:
\frac{1}{B_{boot}}\sum_{b=1}^{B_{boot}}
\mathbf 1(M^{(b)}\leq x)\geq1-\alpha
\right\}.
\]

The simultaneous upper confidence bound is:

\[
UCB^{sim}_{1-\alpha}(\Delta_{j,a})
=\widehat\Delta_{j,a}+q_{1-\alpha}.
\]

A deviation is statistically eligible only if it belongs to \(\mathcal J\) and \(UCB^{sim}_{1-\alpha}(\Delta_{j,a})<0\). The family-wise statement is nominally asymptotic under independent engine clusters and the regularity conditions for the positive-weight multiplier bootstrap. It is not an exact finite-sample guarantee.

**Conditional inference scope.** These bounds are conditional on the fitted predictor artifacts and OOF predictions, the frozen value-estimator/state grid, tuning choices, branch-generation procedure, reference and post-reply rules, continuation policy, fold assignments and fixed comparison family. They quantify engine-cluster sampling variability in the paired branch contrasts conditional on those frozen objects. They do not include uncertainty from refitting the sensor predictor, regenerating OOF predictions under a new fit, retuning bins/backoff/policies, changing partitions, or selecting a different continuation. Do not describe them as full-pipeline uncertainty.

For reproducibility, preregister the RNG algorithm/version, seed, exponential-weight generation convention, \(B_{boot}\), \(\alpha\), inverse-ECDF quantile convention, numerical precision and invalid-replicate rule. Use one multiplier per persistent engine ID across the entire family, including when that engine appears in different roles across repeated outer folds.

#### 4.8.4 Selection within the same reference-action stratum

At a runtime state, compute the exact reference action \(r=a_\mu(x^M,B)\), the exact state cell and its deterministic parent path. At each lookup level, consider only comparisons with that same \((k,\theta,c,r)\) and candidate actions feasible under the preserved exact feasible-action signature.

If one or more candidates have simultaneous \(UCB^{sim}<0\) at the first qualifying lookup level, select the candidate with the most negative paired estimate \(\widehat\Delta_{k,\theta,c,r,a}\). These candidate estimates share the same reference-action stratum and matched row population. Resolve numerical ties using the preregistered immediate-byte/action-priority rule. Do not rank candidates across different \(r\) strata or across different cells/parents.

If no candidate qualifies at the exact cell, follow the frozen parent sequence. If no exact or parent comparison qualifies, execute \(a_\mu\) and record exactly one reason:
- unsupported-reference-fallback: no feasible non-reference comparison at any exact/parent level reaches \(n_{\min}\);
- reference-no-improvement: at least one comparison has adequate original support, but none has simultaneous \(UCB<0\);
- no-feasible-deviation: no feasible action differs from the reference.

Report exact/pooled lookup level, parent identity, \(r\), candidate action, unique-engine support, matched rows, omitted rows, paired estimate, simultaneous UCB, selected action and fallback reason. Smoothing cannot create support or override this rule.

### 4.9 FD001 partition and action-support feasibility preflight

The repository's data/README.md records the canonical FD001 training cohort as 100 run-to-failure engines and 20,631 rows. The raw train_FD001.txt is not committed to the repository. The current configs/default.yaml and src/thesis_lab/data.py specify five outer engine folds, a 0.25 tune fraction, and the existing three-role grouped split.

The structural count implied by the current configuration is:

| Role/pool, per outer fold | Unique engines | Status |
|---|---:|---|
| Total FD001 training cohort | 100 | Repository metadata |
| Outer \(D_{test}\) | 20 | Implied by five equal outer folds |
| Outer development pool | 80 | 100 minus 20 |
| Existing \(D_{tune}\) | 20 | 0.25 of the 80-engine development pool |
| Remaining development-training pool | 60 | Existing train pool; must be split into \(D_{pred}\) and \(D_{shift}\) |
| \(D_{pred}\) | Not specified | Researcher-approved allocation required |
| \(D_{shift}\) | Not specified | Researcher-approved allocation required |

Thus, if the existing five-fold and tune-fraction settings are retained:

\[
|D_{pred,k}|+|D_{shift,k}|=60,\quad
|D_{tune,k}|=20,\quad
|D_{test,k}|=20.
\]

The predictor-fit sample size is \(|D_{pred,k}|\); each OOF predictor has fewer training engines according to the deterministic inner-fold assignment. Neither the \(D_{pred}/D_{shift}\) allocation nor the inner OOF fold count is specified in the current repository. This document does not choose them.

**Empirical preflight status: NOT EXECUTED.** The repository contains neither the raw FD001 training file nor a proposed four-role engine allocation, frozen state-bin/tuning values, nor replay outputs. Therefore exact unique-engine support per \((k,\theta,c,r,a)\), the number of comparisons in \(\mathcal J\), parent/backoff usage, four-outcome validation scores and unsupported-reference-fallback rates cannot be calculated from the current repository. No empirical rates or support counts are invented here.

Before the researcher locks the allocation and before implementation approval, the preflight report must be generated from the actual FD001 training file and a deterministic proposed fold/role manifest. For every outer fold and every policy/profile/predictor stream, report:

1. exact engine IDs and unique-engine counts in \(D_{pred},D_{tune},D_{shift},D_{test}\), verifying no within-fold overlap and one outer-test assignment per engine;
2. \(|D_{pred}|\), \(|D_{shift}|\), each OOF predictor's exact training-engine count, and the full predictor's training-engine count;
3. decision-point counts and unique-engine support for every exact cell and every unique parent, stratified by actual reference action and candidate action;
4. the number of supported comparisons and \(|\mathcal J|\), including the support-count distribution and proportion excluded for \(n_{eng}<n_{\min}\);
5. exact-cell, each backoff-level and reference-fallback usage proportions;
6. exact-deviation, pooled-deviation, reference-no-improvement, unsupported-reference-fallback and no-feasible-deviation rates, both overall and conditional on a feasible non-reference action;
7. four-outcome Brier/calibration coverage, empty/under-supported calibration bins, and independent \(D_{shift}\) precision for the acceptance metrics;
8. the number of zero-decision-point or zero-support engines and any invalid/undefined bootstrap metrics.

Report engine counts as independent units. Cycle rows are not independent replicates and must not be used to inflate support. Apply the same deterministic role manifest to all policy comparisons within a fold. Across outer folds, an engine may rotate roles, but any pooled resampling must use the persistent engine ID as the cluster.

If the preflight cannot meet the preregistered minimum independent-engine support, if \(\mathcal J\) is empty or too small to support the intended learned deviations, if unsupported/fallback rates exceed the preregistered limits, or if the \(D_{shift}\) gate is underpowered/inconclusive, do not weaken thresholds, change the partitions post hoc, merge \(D_{tune}\) with \(D_{shift}\), or count cycles as independent. Return to the researcher with the actual results and limitations. D-013 is the only proposed conditional route that changes predictor/value-engine allocation; it remains unapproved and, if invoked, **FROZEN CHOICE AFFECTED**.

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

The request decision must compare a feasible request transaction with the best feasible action that does not request information at the current decision state and budget.

Define the feasible no-request action set:

\[
\mathcal A_0(z,b)=\{WARN,WAIT\}\cap\mathcal F(z,b),
\]

where \(\mathcal F(z,b)\) is the exact current feasible-action set after the same-cycle push rule and budget checks. WAIT is always feasible before terminal failure. WARN is feasible only when the alarm packet can be committed from the current balance. REQUEST is excluded from \(\mathcal A_0\) by definition.

The no-request baseline value is:

\[
V_0(z,b)=
\min_{a\in\mathcal A_0(z,b)}
Q_\theta(z,b,a).
\]

Thus, if WARN is unaffordable, it is not included in the minimum; \(V_0\) is the feasible WAIT value. This baseline is evaluated at the current balance and incurs no request/reply debit.

A request is feasible only if the engine is nonterminal, no current-cycle push has already delivered the current \(p_t\), and:

\[
b\geq c_Q+c_R.
\]

For a feasible request, let \(z^+\) be the post-reply monitor state and \(b^-=b-c_Q-c_R\). The free-reply and paid-reply branches use the same fixed post-reply rule \(\pi^{post}_\theta\) and the same continuation \(\mu_\theta\):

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
\mathcal L_\theta(z^+,b^-;\pi^{post}_\theta,\mu_\theta)
\right].
\]

Estimate both branches by paired replay from the same development-engine state and same actual current-cycle \(p_t\); only the request/reply debit differs. \(V_{paid}=Q_\theta(z,b,REQUEST)\) under the declared REQUEST branch.

Define the policy-conditional information benefit, budget-debit effect and net request value:

\[
IB^{ref}(z,b)=V_0(z,b)-V_{free}(z,b),
\]

\[
OC^{ref}(z,b)=V_{paid}(z,b)-V_{free}(z,b),
\]

\[
NV^{ref}(z,b)=IB^{ref}(z,b)-OC^{ref}(z,b)
=V_0(z,b)-Q_\theta(z,b,REQUEST).
\]

The request is considered by the monitor only when it is feasible. Its value is compared against feasible WARN/WAIT values using the same state, profile, branch continuation and budget accounting. The budget opportunity cost is represented by the lower post-transaction balance and its effect on future action feasibility; no separate byte-price term is added.

\(OC^{ref}\) is a policy-conditional debit effect and may be signed under a fixed, potentially non-optimal post-reply/continuation policy. Do not impose nonnegativity or clip negative estimates. The nonnegativity theorem applies only to exact optimal value over nested feasible-policy sets where extra tokens can be ignored; it does not automatically apply to this fixed-policy quantity.

If REQUEST is infeasible, do not calculate or compare a finite request value; mask REQUEST from the action set. The no-request baseline remains the minimum over feasible WARN/WAIT actions.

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

Before any final held-out run, experiments/PREREG.md must specify:

1. Four-outcome loss weights and normalisation for profiles A and B, including a positive missed-warning penalty.
2. Whether the warning threshold is profile-specific or shared.
3. Fixed-age continuation \(\mu_\theta\), including warning threshold, request-age threshold and post-reply warning rule.
4. State variables, exact feasible-action signature, bin boundaries and state-generation policy.
5. Counterfactual branch construction for WARN, WAIT and REQUEST.
6. Outer-fold engine allocation to \(D_{pred},D_{tune},D_{shift},D_{test}\), exact engine IDs per fold, inner OOF fold assignment and predictor training-engine counts.
7. Predictor-output and joint occupancy metrics; per-engine and aggregate TV/\(D^{max}\); marginal-risk and threshold-crossing differences; and their practical tolerances.
8. Four-outcome validation: multiclass Brier score, frozen action/profile climatology baseline, classwise calibration-in-the-large, fixed reliability bins, supported-bin coverage and all acceptance tolerances.
9. Lookup/backoff hierarchy, exact reference-action stratification, unique-engine support \(n_{\min}\), family enumeration, fallback status definitions and maximum permitted fallback/backoff rates.
10. \(D_{shift}\) independent-engine minimum, engine-clustered simultaneous max-\(t\) procedure for validation metrics, confidence level, bootstrap repetitions, standard-error and quantile conventions, and rule for an inconclusive gate.
11. Paired action-value family \(\mathcal J\) over folds, profiles, cells/parents, reference actions and candidate actions; positive exponential engine weights; \(B_{boot}\), \(\alpha\), inverse-ECDF quantile convention, RNG algorithm/version, seed, numerical precision and invalid-replicate rule.
12. Conditional scope of bootstrap inference and explicit exclusion of full predictor-refitting/retuning uncertainty.
13. Edge sender parameters, bootstrap report, pending-trigger coalescing and reply-reset convention.
14. Packet schema and actual application-byte costs.
15. Token rate grid, burst cap, full initial balance, exact fractional accrual and per-engine reset.
16. Bootstrap packet convention and policy-specific startup cost.
17. Alarm sink and inclusion in the system-wide application-byte budget.
18. Same-cycle push/request mask and exact event order.
19. Deterministic tie tolerance and priority.
20. Both-profile paired evaluation on every held-out engine.
21. Request-effect diagnostic denominator and same-post-transaction-budget counterfactual.
22. Engine ID and cycle index are grouping/replay coordinates only; only monitor-observable information age enters the primary value-estimator time state.
23. Any deviation after locking, with reason and version history.

All validation tolerances and minimum support requirements must be justified before \(D_{shift}\) is opened. They must not be selected or relaxed to obtain a passing result. This document selects no numerical thresholds and does not edit/unlock the preregistration.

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

The following entries are proposals for explicit researcher approval. They must not be appended to context/02_DECISIONS.md until the researcher approves them.

- **Proposed D-005 — Primary objective:** minimise expected four-outcome warning loss subject to one shared token-bucket rate/burst constraint; no separate byte-price term in the primary objective.
- **Proposed D-006 — Decision-value estimator:** estimate four-outcome distributions for WARN/WAIT/REQUEST branches under the fixed-age continuation; REQUEST target generation and deployment use the identical fixed post-reply threshold rule; use only monitor-observable semantic states and development-engine counterfactual replay.
- **Proposed D-007 — Redundant request rule:** mask REQUEST after a current-cycle push has delivered the current \(p_t\).
- **Proposed D-008 — Sender reference and estimand:** a successful reply resets the last-semantic-delivery reference; fixed-age versus decision-aware is interpreted as the total interactive-system effect, with sender-push changes reported as mediators.
- **Proposed D-009 — Alarm boundary:** alarms are directed to a common logical warning sink and included once in the system-wide application-byte budget.
- **Proposed D-010 — Token-bucket semantics:** nominal bytes/100 cycles are the refill rate with a burst allowance; initialise each engine at full burst capacity and use exact fractional accrual.
- **Proposed D-011 — Pending push:** coalesce triggers; a successful push or reply clears the pending flag; use the latest current risk when a pending push becomes affordable.
- **Proposed D-012 — Profiles and ties:** evaluate both urgency profiles on every held-out engine as paired replays and use a preregistered deterministic tie rule.
- **Proposed D-013 — Conditional predictor/value split fallback:** only if the independent predictor/state-shift validation gate fails, consider a disjoint predictor-fit/value-estimator-fit engine allocation and document the reduced predictor-fit sample. **Conditional and unapproved. FROZEN CHOICE AFFECTED if invoked**, because it changes predictor fitting-engine allocation and fitted predictor artifact. It is not activated by this specification.
- **Proposed D-014 — Independent shift-validation partition:** within each existing outer fold, retain the outer test and tuning roles and reserve a distinct engine-disjoint \(D_{shift}\) partition, separate from \(D_{pred}\), for one-time predictor/state-occupancy and four-outcome value-estimator validation. The \(D_{pred}/D_{shift}\) allocation must be based on the FD001 feasibility preflight and explicitly approved; no numerical allocation is selected here. \(D_{shift}\) is not used for fitting, tuning or retuning.
- **Proposed D-015 — Reference-action-stratified simultaneous uncertainty:** define candidate/reference paired comparisons by \((k,\theta,c,r,a)\), where \(r\) is the actual reference action on the exact monitor state and \(a\) is a feasible alternative; preserve exact feasible-action signatures; enumerate the complete finite family across folds, profiles, exact cells and unique parents; and use shared positive engine-cluster multipliers with a simultaneous max-statistic upper bound. Bounds are conditional on frozen fitted artifacts and tuning choices, not full-pipeline uncertainty.

D-005 through D-015 are proposals only. The five frozen methodological choices in Section 0.2 remain unchanged under the primary procedure. If D-013 is invoked, **FROZEN CHOICE AFFECTED** and explicit researcher approval are required before changing predictor fitting-engine allocation. ENG technical review is not researcher approval.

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

This v0.2.1 document is submitted for the bounded final [ENG] review described in the accompanying handoff. The researcher retains authority over D-013, D-014, D-015, all other proposed decisions and the preregistration. [CDX] remains blocked until the empirical FD001 feasibility preflight is complete, the required decisions and preregistration are approved, and ENG confirms the corrected specification.

**Status:** v0.2.1 bounded reconciliation; empirical FD001 preflight and researcher approvals pending; no implementation authorised.

## 19. v0.2.1 bounded reconciliation and final status

This v0.2.1 document preserves v0.2 as the historical baseline and makes only the bounded corrections requested in ENG's final review:

1. paired action-value comparisons and action selection are stratified by the actual row-specific reference action, and that dimension is included in the simultaneous family;
2. predictor/state-shift acceptance is expressed as preregistered simultaneous upper-bound criteria for paired joint occupancy, marginal-risk movement, threshold crossing, unsupported occupancy and fallback/backoff rates;
3. four-outcome forecasts are independently evaluated on \(D_{shift}\) with a multiclass Brier score, a frozen climatology comparison, classwise calibration-in-the-large and fixed-bin reliability diagnostics;
4. \(V_0\) is the minimum over feasible no-request actions only, with explicit request feasibility;
5. bootstrap family construction, empty-cell handling, conditional inference and reproducibility conventions are explicit;
6. the FD001 preflight reports the structural engine-count implications of the current five-fold/tune configuration and specifies the empirical support/fallback report required before allocation approval.

No architecture, predictor, warning window, engine-level split-before-windowing principle, byte-accounting boundary or packet-encoding choice is changed. Historical v0.1 and v0.2 remain unchanged. The decision log and preregistration remain unchanged.

**FD001 preflight limitation:** the repository does not contain the raw FD001 training file, the four-way \(D_{pred}/D_{tune}/D_{shift}/D_{test}\) engine manifest, frozen state-bin/support settings or replay outputs. The structural counts are known (100 engines; 5 outer folds; 20 test engines and 80 development engines per fold; existing 0.25 tuning fraction implies 20 tune engines and 60 engines remaining for \(D_{pred}+D_{shift}\)), but the predictor/shift split, action support, \(|\mathcal J|\), backoff usage and unsupported-state/fallback rates cannot yet be empirically calculated. No such rates are invented.

**Final status: NOT READY — SUBSTANTIVE BLOCKER REMAINS.** The mathematical corrections are specified, but the actual FD001 partition/action-support preflight is required to establish whether the proposed independent validation and learned deviations are supportable. The researcher must approve D-014/D-015 and the preregistration after seeing that preflight. D-013 remains conditional and unapproved. [CDX] implementation remains blocked.

