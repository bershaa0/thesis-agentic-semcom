# Agent Decision Models v0.3.0 — Adopted A1+B1 Finite-FD001 Normative Specification

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Specification owner:** [RES] Research & Methodology  
**Engineering review basis:** [ENG] review commit 9d62e940efd8818c55fc1cb37264d709a679c29e  
**Status:** v0.2.4 minimal successor — ENG-001 bootstrap upper-bound sign corrected; ENG-002 Section 17.6 approval/status record corrected; all other methodology, numerical placeholders and implementation boundaries unchanged  
**Version:** 0.2.4  
**Historical baselines:** proposal/agent_decision_models_v0.1.md, proposal/agent_decision_models_v0.2.md, proposal/agent_decision_models_v0.2.1.md, proposal/agent_decision_models_v0.2.2.md and proposal/agent_decision_models_v0.2.3.md (all preserved unchanged)

---

## 0. Purpose, status and precedence

**Status: AUTHORITATIVE NORMATIVE SPECIFICATION v0.3.0 — A1+B1 ADOPTED; execution readiness INCONCLUSIVE.**  
**Adoption date:** 2026-12-02.  
**Adoption authority:** exact researcher statement recorded in handoffs/researcher_A1_B1_formal_adoption_authorization.md.  
**Adopted source:** proposal/phase3a_A1_B1_finite_benchmark_specification_v0.1.md at commit 2d905619cd71c1b373d14ddaf7c4a331be87c6aa.  
**J4:** documentation-only normative integration, authorized by the researcher. It does not authorize implementation, tests, experiments, data access, allocation, numerical activation, PREREG lock, merges or Phase 3B.

### 0.1 Authority and precedence

This v0.3.0 document is the single authoritative operative research specification. It carries forward all unaffected provisions of v0.2.4, incorporates the approved R3–R5 clauses from v0.2.6 subject to the adopted A1+B1 consequences below, and normatively integrates A1a–c, B1, C and D. If any earlier document or checklist conflicts with v0.3.0, this document controls.

- v0.1–v0.2.6, the A1+B1 proposal, J1–J3 package/matrices and prior decision records are preserved as historical source records, not parallel operative specifications.
- The v0.2.5 D-015 bootstrap-sign correction remains historically correct for the former bootstrap procedure. B1 replaces that deployed eligibility procedure; no bootstrap UCB or critical value is used for D-015 deployment.
- v0.2.6 §1 R1 was a proposal and is superseded by adopted A1b/D. v0.2.6 §2 R2's provisional UCB/precision screen is superseded by A1a. v0.2.6 §§3–5 R3/R4/R5 clarifications are incorporated in Sections 4.7.4, 4.7.6, 6 and 13 as bounded by C.
- The former J1/J3 population-inference and precision requirements are replaced by A1c/A1b. J2 structural gates, mandatory measurement/reporting and P4 one-time/no-retry protections are retained subject to C/D.
- Any carried-forward reference in prior P2/P4, planning or release checklists to population skill certification, population precision, deployed bootstrap eligibility, statistical familywise protection, outcome-derived cross-fold critical values or original all-pass demoted diagnostic thresholds is superseded for the adopted A1+B1 procedure only. Unaffected structural, measurement, support, matching, role-isolation and release requirements remain binding.
- Historical decision-log entries and approval statements remain unchanged as history. Their operative interpretation is amended only by the appended approved decision addenda in context/02_DECISIONS.md.

### 0.2 Researcher adoption (verbatim)

> I formally adopt the A1+B1 finite-FD001 methodology at commit 2d905619cd71c1b373d14ddaf7c4a331be87c6aa, covering A1a–c, B1, C, D and corrected E–G. I authorize J4 bounded normative integration by RES, including exact decision-log and unlocked PREREG amendments. I accept the withdrawal of population skill certification and statistical familywise guarantees. Preserve all unaffected approved decisions, frozen architecture, support and matching, mandatory reporting, protected fold-local roles, immutable manifest, one-time validation, no retry and separate final clearance. Execution readiness remains INCONCLUSIVE. No numerical activation, implementation, tests, allocation, real-data access, PREREG lock, merges or Phase 3B authorization.

### 0.3 Frozen choices and boundaries

Preserve D-001–D-012, including the frozen gradient-boosted sensor predictor, existing target and warning windows, engine-level splitting before window generation, application-byte accounting, common packet encoding, shared rate-plus-burst token bucket, exactly-once alarm accounting, same-cycle protocol, reply reset, fixed post-reply continuation and paired profiles. Preserve 20 \(D_{test}\), 20 \(D_{tune}\), and 60 residual engines per outer fold. D-013 remains dormant and unapproved. No numerical parameter is selected or activated here.

### 0.4 Claim boundary

A1/B1 supports claims only about the specified observed FD001 cohorts and frozen fold-specific systems. It does not certify population skill, statistical familywise coverage, unseen-engine superiority, refitted-system improvement, practical industrial benefit or causal maintenance benefit. B1's arithmetic robustness is limited to the observed matched contributing engines. Empirical skill, allocation feasibility, implementation readiness and final evaluation clearance remain unestablished.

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

where ell_B > ell_A > 0 and m_B > m_A > 0. The premature component may be used as a common scale normalisation when the relative profile weights are eventually specified; this convention does not approve any relative loss weight. Profile B is intended to place greater relative weight on late and missed outcomes than profile A, but the numerical ratios and all profile settings remain unselected and must be justified and preregistered. The ordering is a design definition, not an empirical finding.

The warning-loss function is the monitor's internal decision objective. It does not replace the thesis's primary reporting: timely counts/rates, premature/late/missed counts, and actual application bytes per 100 observed cycles.

### 2.1 Approved constrained objective (D-005)

The primary decision objective is to minimise expected four-outcome warning loss subject to the one shared system-wide token-bucket communication constraint. At each decision point, only actions feasible under the current shared balance and approved protocol are available. The primary objective contains no separate byte-price coefficient:

\[
\min_{\pi\in\Pi_{\mathrm{feasible}}}
\mathbb E[\ell_\theta(Y^\pi)].
\]

The feasible policy set is determined by the shared token-bucket accrual, burst cap and packet-commitment rules. Bytes, alarm bytes and budget use remain separately reported communication outcomes; they are not multiplied by an additional price and added to warning loss. Numerical loss weights, profile settings, token allowance, burst cap and packet costs remain open for preregistration.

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

The approved D-011 sender-state rule coalesces repeated triggers into one pending flag; it never queues stale risk snapshots. When the pending update becomes affordable, the edge transmits the latest current-cycle risk. A successful push or reply clears the pending flag. The following candidate send-on-delta / maximum-silence trigger remains parameterised:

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

A successful push clears the pending flag and updates r_ref,tau_ref,tau_push. A successful reply also clears the pending flag and updates r_ref,tau_ref,tau_reply, because the monitor has received the current semantic estimate. This reply-reset behaviour is approved under D-008. The reply does not change tau_push.

Repeated triggers coalesce into one pending update. A warning or terminal engine state deactivates the sender.

The parameters delta_E,H_E, initial report and remaining sender settings are development-selected and preregistered; D-011 approves the coalescing/latest-risk state transitions, not their numerical settings. The edge uses the same sender function and parameters in fixed-age and decision-aware variants.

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

This is compatible with the frozen-predictor constraint and is explicitly approved under D-006. The frozen sensor-based prognostic predictor remains the sole raw-sensor predictor and continues to produce \(p_t\). The separate downstream decision-value estimator uses only monitor-observable information to estimate four terminal warning outcomes for feasible actions under the fixed continuation. It does not replace, retrain, recalibrate or alter the frozen sensor predictor.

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

D-014 approves the distinct, engine-disjoint \(D_{shift}\) validation principle only. No allocation between \(D_{pred}\) and \(D_{shift}\) is selected or approved in this specification. The numerical allocation must be evidence-derived using the development-only procedures in Sections 4.9 and 14, then returned for researcher confirmation before preregistration is locked. Do not reduce \(D_{shift}\), merge it into \(D_{tune}\), or relabel reused tuning engines as independent validation merely to make the gate pass.

#### 4.7.2 Predictor fitting, direct-size evidence and OOF value-estimator training

### A1a — R2 direct-size developmental evidence
For every predeclared actual required inner-OOF training size in each fold/candidate schedule, score the corresponding fitted predictor on its authorized unseen development cohort, with same eligible rows and frozen split-training-only equal-engine binary event-frequency climatology. Target y_et=1{F_e-t<=30}; B_e=mean_t(p_et-y_et)^2, B0_e=mean_t(c-y_et)^2, D_e=B_e-B0_e in [-1,1]. Compute mean D_e equally over all required distinct evaluation engines. Require complete valid pairing and strictly negative observed mean at every required actual size (and every required fit/evaluation instance in the declared schedule); zero or positive fails that screen. No missing-engine deletion, interpolation, extrapolation, monotone-size assumption or inference from repeated fits/cycles. Freeze each candidate model/comparator before its evaluation; use common unseen cohorts where already specified. Repeats describe variation, not added independent support. Report every attempted size/instance, counts, fit/class/branch support, absolute Brier and comparator, paired engine dispersion, stability, log loss, signed/absolute CIL, weighted AP/prevalence, missingness and failures. Candidate selection makes evidence provisional; no population, practical adequacy or actual full-fit skill claim. Replace simultaneous direct-size UCB and associated error budgets/precision requirements, not the direct-size evidence requirement. No new hard practical score margin.

### A1b — R1/D-014 prospective support and allocation
Preserve five outer folds, fixed 20 test/20 tune/60 residual per fold, persistent IDs, mutually exclusive roles within fold, exact reserve/exclusion ledger and protected IDs. Predeclare fold-local reserve, legal candidate manifests/schedules and deterministic order/stop before pilot access. All inspected development engines must remain on the authorized predictor side of the final manifest; no inspected validation engine. Require actual training sizes, nonempty inner groups, feasible fits, class/branch support and A1a for every required size; derive necessary predictor count from these, not simply a scalar p>=minimum. For each required pilot evaluation cohort and each final shift cohort require prospective meaningful coverage and bounded single-engine influence. With m distinct complete paired scores, each has weight 1/m; replacing one score by any other in [-1,1] changes the mean by at most 2/m. Predeclare and independently justify an acceptable replacement sensitivity eta in (0,2), separately where scientific purposes differ; require 2/m<=eta, hence m>=ceil(2/eta). This is a fixed-score arithmetic sensitivity, NOT sensitivity to refitting/OOF regeneration, a CI, power, or required observed margin. Justify eta by the maximum change in reported Brier contrast interpretable for this benchmark, not available capacity or desired pass; document cohort coverage (distinct trajectories, eligible rows and target/class representation needed for meaningful comparison), fit/branch/diagnostic applicability and original unique-engine support requirements. No one-engine cohort or arbitrary numerical threshold. Actual coverage checks and definitions predeclared before access; prospective plan must justify achievable support without assuming favorable counts. For D-015 retain original n_min, justify it prospectively by meaningful distinct-engine representation of matched state/branch strata, single-engine weight 1/n and vulnerability to accidental unanimity; may use independently justified maximum equal-engine weight to derive a necessary count, not a population guarantee or a substitute for matching. No numerical eta, n_min or coverage thresholds chosen here. No post-outcome relaxation. Mandatory diagnostics need an applicability/measurement/support plan, not guaranteed every diagnostic value.
Replace P_plan population precision by S_plan: PASS iff all prospective cohort influence/coverage requirements justified and met in planned counts, actual A1a pilot evidence and fit feasibility established, original support rules and diagnostic plan specified, legal reserve/roles and fold-local B1 construction path verified. p_k+m_k=60; necessary minima alone insufficient. For common untouched holdout H, q nonempty inner groups and smallest g, if largest required fit p-g must be evidenced inside reserve<=p, H<=g<=floor(p/q); qH+m<=60 necessary for that schedule only. Repeats do not increase H. No direct full-fit evidence before allocation; do not impute it. Select first admissible candidate in precommitted order independently per fold, no global empirical ranking; a terminal aggregate stop may prevent experiment, never cause reassignment. Restricted search failure/missing rationale => INCONCLUSIVE; INFEASIBLE only if necessary contradiction or certified exclusion of all lawful candidates under justified requirements. ENG verifies evidence; researcher confirms exact counts/IDs/hash irreversibly before final fitting and any shift access; no actual allocation here. Confirmation provisional regarding skill, not permission to change manifest.

### D — protected flow and irreversible order
Each fold artifact, local candidate order/selection, manifest inputs, fits, comparator, state tuning, supported family, eligibility, hashes and replay decisions must be functions only of its authorized local streams and precommitted outcome-free constants. No foreign summaries/counts/thresholds/PASS bits or human-mediated feedback, even if hidden behind custodian. Seal role-specific access, reserve membership, local evidence and one-way terminal release; record lineage, permissions, immutable hashes and audit logs. Terminal aggregate stop only suppresses study, never alters any local fit/count/decision or permits retry. No global selection based on foreign outcomes. Distinguish local independence of access from probabilistic independence.
Future sequence: separate formal adoption and settings/technical authority; ENG synthetic-only verification and operational custodian audit; separate lawful pilot release; A1a/S_plan evidence; ENG verifies; researcher immutable exact manifest confirmation; separately authorized final fit on D_pred, OOF branch construction and permitted D_tune calibration; freeze all artifacts/comparators/policies/estimator/rules/settings/reporting family; ENG clearance and separate PREREG lock; one authorized D_shift opening; valid essential/structural PASS plus separate ENG/researcher D_test clearance; frozen paired final evaluation. Invalid accessed run or failed/inconclusive essential/structural gate stops before test; no refit/retune/rebin/reallocation/alternative search/reopening/retry/scope/support/tolerance changes or validation tuning. Final outcomes four categories, loss and bytes for every prespecified baseline/learned policy, both profiles and budgets, equality and unfavorable results; one held-out contribution per persistent ID per configuration. No cherry-picked best profile/budget.

Operational sequence for each fold:
1. Preserve engine-level split-before-windowing and all protected roles.
2. Conduct only separately authorized development-pilot work for A1a/S_plan; do not inspect \(D_{shift}\) or \(D_{test}\).
3. ENG verifies the development evidence and proposed lawful fold-local allocation. The researcher confirms exact counts, IDs, reserve/exclusions and manifest hash irreversibly before final fitting or any \(D_{shift}\) access.
4. Fit \(f^{full}\) only on the confirmed \(D_{pred}\); generate deterministic engine-level OOF predictions excluding each scored engine and all its rows/windows.
5. Train the value estimator and branch targets from \(D_{pred}\) OOF data only. Use \(D_{tune}\) only for permitted calibration/tuning, then freeze predictor, comparator, estimator, state grid, continuation, post-reply rule, backoff, policy, settings and reporting family.
6. Obtain separate ENG clearance and researcher authorization for one-time \(D_{shift}\) opening. Run once; do not refit, retune, rebin, reallocate, retry or use \(D_{shift}\) for selection.
7. Only after A1c and all structural/mandatory-reporting requirements pass, obtain separate ENG and researcher \(D_{test}\) clearance and execute the frozen paired evaluation.

No step in this specification itself releases data or authorizes execution.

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

and calculate aggregate distances:

\[
TV_{\pi,\theta}
=\frac12\sum_{c\in\mathcal C}
|\bar P_{cf,\pi,\theta}(c)-\bar P_{full,\pi,\theta}(c)|,
\]

\[
D^{max}_{\pi,\theta}
=\max_{c\in\mathcal C}
|\bar P_{cf,\pi,\theta}(c)-\bar P_{full,\pi,\theta}(c)|.
\]

This reports both average within-engine movement and aggregate distribution movement; one must not substitute for the other. Cells absent from one stream remain in \(\mathcal C\) with occupancy zero.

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

For every predeclared required scoring component, freeze \(E_{req}\) before observing feasibility/support. Define \(E_{score}=\{e\in E_{req}:N_{scored,e}>0\}\) and \(E_{zero}=E_{req}\setminus E_{score}\). Report engine identities/counts and distinguish no decision points, no feasible branch, unsupported feasible forecast and invalid scoring. Do not change required scope post hoc.

Each normalized four-class vector contributes four forecast-row/class entries. \(N_{scored,e}\) counts entries; \(N_{supported,e}\) counts entries whose own class-specific probability bin meets the original-sample, preregistered unique-engine minimum. This is not row support or an all-four-classes conjunction. Apply the same class-specific convention to CE and freeze original supported bins for conditional recomputation; do not reclassify bins using multiplier weights. An empty supported-bin family makes CE undefined, not zero.

When \(E_{score}\) is nonempty, define:
\[
C_{mass,score}=\frac{1}{|E_{score}|}\sum_{e\in E_{score}}\frac{N_{supported,e}}{N_{scored,e}}.
\]
If \(E_{zero}\) is empty, this is the required-cohort \(C_{mass}\). If any required engine has zero scored entries, the required diagnostic is INCONCLUSIVE: do not claim a required-cohort value or PASS; report \(C_{mass,score}\) descriptively if defined, with counts, coverage and reasons. If \(E_{score}\) is empty, \(C_{mass}\) is undefined. No invented zero ratio, silent omission or retrospective conditional eligibility. Unsupported occupancy/fallback remain separate; preserve the original no-decision stop.

The Brier score, classwise CIL, CE, supported-bin mass, unsupported-bin mass and all original diagnostics remain mandatory measurements/reporting. Under adopted C, legitimate diagnostic unavailability is reported with its reason and does not independently fail the revised essential gate when structural integrity and mandatory reporting remain valid. No hard acceptance tolerance is imposed on these demoted diagnostics. A proper score alone does not establish calibration, and a calibration summary alone does not establish useful discrimination. The Brier score is the primary proper score; classwise calibration and reliability are complementary diagnostics.

All scores are engine-weighted and accompanied by engine-clustered uncertainty. The acceptance tolerances for \(\Delta BS\), each classwise \(CIL_y\), the classwise reliability gap \(CE\), and the supported calibration-bin mass must be preregistered before \(D_{shift}\). A proper score alone does not establish calibration, and a calibration summary alone does not establish useful discrimination.

### R4 diagnostic availability and reporting consequence

For each required component report \(E_{req}\), \(E_{score}\), \(E_{zero}\), per-class/bin counts, coverage and reason. A genuinely infeasible required branch or unsupported forecast yielding zero scored entries makes that diagnostic unavailable/inconclusive; report scored-only mass descriptively if defined. Empty scored cohort is undefined. Do not fabricate ratios, silently omit engines or change the required scope. Under adopted C, such diagnostic-only unavailability does not independently fail the essential gate if all structural checks and mandatory reporting pass. Invalid scoring, corrupted forecasts, missing essential instrumentation, leakage or failed required replay remain structural stops.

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

Keep reference-no-improvement separate from unsupported fallback: it means there was adequate original-sample support but no candidate satisfied the B1 strict empirical eligibility rule (all contributing engine differences strictly negative, \(W_i<0\)). No-feasible-deviation is also separate and is not evidence of estimator failure.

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

#### 4.7.6 A1c finite-cohort independent validation and J2 structural gate

### A1c — J1/J3 actual frozen full-fit validation
Replace P1 full-fit population target and P3 entirety (including Hoeffding, alpha shares, planning effect/radius, sampling assumptions and coverage certificate) with this finite-cohort rule and A1b. For each k=1..5, score every manifest D_shift,k engine once using actual frozen full-fit probability and D_pred,k-only frozen equal-engine binary climatology, A1a formula on identical eligible rows, complete finite valid probabilities and nonzero denominators. Let DeltaHat_k=mean_e D_e,k. Essential family is exactly five distinct fold predictor contrasts, not duplicated per policy/profile. PASS iff every valid DeltaHat_k<0 and all essential support and structural/measurement requirements below pass. Any zero or positive valid mean fails directional skill; no significance test, tolerance or minimum practical margin. Missing/invalid essential score, pairing, support or artifact => no PASS (structural FAIL or INCONCLUSIVE according to established cause). Report all five means/signs, magnitudes, cohort counts, absolute scores, engine dispersion and comparator; small negative may pass. Fold-local independent validation means protected role isolation, not a statistical independence assertion. No population inference or pooled substitute. D_test remains sealed.

### C — J2 and §§4.7.3–4.7.6 measurement and structural boundary
Carry forward pinned P2 in full except references to old essential inference and D-015 UCB now mean A1c and B1. Future validation PASS requires all five A1c signs, all structural checks, valid B1 construction/deployment and mandatory measurement/reporting completion. Predeclare required replay, policy/profile/stream/configuration, cohort and component applicability before access. Preserve provenance/hash binding of exact immutable manifest, causal features/targets, OOF/full predictor/comparator, configurations, lawful roles/access/no feedback, complete aligned essential scores, nonzero decision points in every required replay, correct branch/estimator/instrumentation, fixed continuation/post-reply, exact signatures/matching/family, deterministic events, four-outcome scorer, common application-byte encoding/accounting, exact budget and feasible actions, truthful diagnostic attempts and one-time ledger. Invalid/unresolved required structure stops; no reference-only bypass.
All original §4.7.3–.5 and PREREG §6 measures/applicability mandatory: paired per-engine TV/max-cell and aggregate TV/max, designated marginal risk/threshold differences, KS/Wasserstein/received-risk-change, four-outcome paired/absolute Brier, four classwise CIL, CE and supported class-bin mass, overall/eligible-only unsupported fallback, exact/pooled/backoff/five statuses, max-engine summaries, counts/rows/support/reasons, R3 IB/OC/NV and decision-change diagnostics, paired p_cf/p_full lineage, original reporting strata and all warning outcomes/loss/bytes. No hard tolerances on demoted metrics; report unfavorable results. Retain R3 complete-support V0 and term-specific diagnostics, same post-transaction budget and full transaction denominator, no additional deployment gate; replace only its textual references to UCB eligibility by B1.
R4: retain E_req/E_score/E_zero, four class-bin entries per vector, original unique-engine bin support and empty CE undefined. Legitimate infeasible branch or unsupported forecast with zero scored engine makes required diagnostic unavailable/inconclusive; report scored-only mass if defined, counts/coverage/reason; empty scored cohort undefined. No invented ratio or silent removal. R5: for demoted optional uncertainty, legitimate undefined denominator, inadequate support, zero/undefined scale, invalid replicate or unjustified law => no interval; report valid point value and reason. No discarded replicates/components, clipping or epsilon scales. If separately justified optional R5 interval used retain corrected original-minus-replicate sign, fixed sample SD and validity rules; no new inferential claim under A1/B1. These diagnostic-only unavailability consequences do not independently fail future gate if structure and mandatory reporting valid. Missing essential instrumentation, corruption, leakage, invalid forecasts/scores, failed required replay remain structural stops, not legitimate diagnostic missingness. No change to current binding strict R4/R5 until adoption.
Valid reference-only policy may proceed only after A1c/structural PASS and separate ENG/researcher final clearance; invalid or missing B1 implementation never reference-only. No learned-agent advantage claim merely from valid construction.

### R5 optional uncertainty diagnostics (not an essential acceptance gate)

For any separately justified optional interval on a demoted diagnostic, orient the complete predeclared family as upper-bound constraints \(g_j\leq\tau_j\), including \(g_{mass}=-C_{mass}\), \(\tau_{mass}=-\kappa_{mass}\). For positive fixed component scales:
\[
M^{(b)}=\max_{j\in G}\frac{\widehat g_j-g_j^{*(b)}}{\widehat\sigma_j}.
\]
Use the sample standard deviation over all \(B\) prescribed valid replicates, \(B\geq2\), fixed for every replicate of that component:
\[
\bar g_j^*=B^{-1}\sum_{b=1}^{B}g_j^{*(b)},\quad
\widehat\sigma_j=\sqrt{(B-1)^{-1}\sum_{b=1}^{B}(g_j^{*(b)}-\bar g_j^*)^2}.
\]
Retain the inverse empirical-CDF quantile at \(1-\alpha\) and \(UCB_j=\widehat g_j+q_{1-\alpha}\widehat\sigma_j\). The mass lower bound is \(-UCB_{mass}\); no additional sign flip. Preserve shared strictly positive Exp(1) weights per persistent engine ID across all components, folds, paired streams, policies/profiles, and recompute actual paired statistics with their proper denominators. No separate fold-occurrence resampling.

This optional procedure requires a separately justified target, sampling law, multiplicity, joint consistency/quantile regularity, positive scales and preregistered RNG, \(\alpha\), \(B\), quantile and validity rules. It is not D-015 deployed eligibility and supplies no A1/B1 population or familywise guarantee. Undefined denominator, inadequate support, zero/undefined scale, any invalid replicate or missing joint justification means no interval; report valid point estimate and reason. Never discard invalid replicates/components, clip values or invent epsilon scales. Legitimate diagnostic-only unavailability does not independently fail the adopted essential gate; structural invalidity still stops.

The essential A1c gate is not based on bootstrap intervals, confidence bounds, population precision or statistical familywise coverage.

### 4.8 Sparse states, reference-action-stratified fold-local empirical robustness and fallback

A table must never return zero loss or an arbitrary action for an unsupported state. The fixed-age reference action \(a_\mu(z,b)=\mu_\theta(z,b)\) is the fallback and is feasible by definition.

#### 4.8.1 Exact reference-action and feasibility stratum

Let \(x^M_{e,t}\) be the exact, unbinned monitor-observable state, \(g(x^M_{e,t})\) its exact finite cell key, and:

\[
r_{e,t}=a_\mu(x^M_{e,t},B_{e,t})
\]

the actual row-specific reference action evaluated on the exact state and exact balance.

The cell's action-feasibility component \(\mathcal F(c)\) is the exact feasible-action signature. Every backoff parent must preserve that signature. This ensures that candidate actions compared within a cell/parent are feasible on the same decision-row population.

Define the reference-action stratum \(s=(k,\theta,c,r)\), where \(k\) is outer fold, \(\theta\) urgency profile, \(c\) exact cell or unique generated parent, and \(r\in\{WARN,WAIT,REQUEST\}\) is the actual reference action. A candidate \(a\) must satisfy \(a\in\mathcal F(c)\setminus\{r\}\). The complete comparison identifier is \(\iota=(s,a)=(k,\theta,c,r,a)\).

For each engine and reference-action stratum, define the common matched row set:

\[
T_{e,s}=
\left\{t:
g(x^M_{e,t})\in c,\;
r_{e,t}=r,\;
\mathcal F_{e,t}=\mathcal F(c)
\right\}.
\]

All candidate actions \(a\in\mathcal F(c)\setminus\{r\}\) in the same stratum \(s\) use this same row set. If the feasibility signature is not constant in a proposed cell/parent, that cell/parent must be split by exact feasible-action signature before family construction; do not compare candidates on different row populations.

Let \(N_{e,s}=|T_{e,s}|\) and \(E_s=\{e:N_{e,s}>0\}\). Because the exact feasible-action signature is part of \(c\), \(E_s\) and the matched row set are common to every feasible candidate \(a\ne r\) in this reference-action stratum. Define the per-engine paired loss difference for \(\iota=(s,a)\):

\[
D_{e,\iota}=
\frac{1}{N_{e,s}}
\sum_{t\in T_{e,s}}
\left[
\ell_\theta(Y^{a,\pi^{post}_\theta,\mu_\theta}_{e,t})
-\ell_\theta(Y^{r,\pi^{post}_\theta,\mu_\theta}_{e,t})
\right].
\]

Both potential branches begin at the same row/state. The reference branch is the actual row-specific reference action \(r\), not a pooled or representative cell action. REQUEST uses the same fixed post-reply rule \(\pi^{post}_\theta\) in training and deployment. Equal-engine weighting gives:

\[
\widehat\Delta_\iota
=\frac{1}{|E_s|}\sum_{e\in E_s}D_{e,\iota}.
\]

Thus all candidate deviations in a given stratum \(s=(k,\theta,c,r)\) are compared with the same reference action on the same matched engine/row population. Different reference actions are never pooled into one candidate estimate. Report the number of state rows in each reference-action stratum and all same-as-reference/other-stratum rows excluded from that comparison.

#### 4.8.2 Complete fold-local comparison family

Use only the development \(D_{pred,k}\) OOF branch rows to construct the paired comparison family in fold \(k\). \(D_{tune,k}\) is for permitted calibration/tuning only; \(D_{shift,k}\) is reserved for one-time independent validation; \(D_{test,k}\) remains sealed until separate final clearance.

Before evaluating eligibility:
1. Include every exact cell in the preregistered finite Cartesian grid.
2. For every exact cell, generate every intermediate parent under the deterministic backoff hierarchy: remove received-risk-change first; then add adjacent information-age bins one at a time (nearest first, lower-index first on ties); then adjacent received-risk bins using the same rule; then adjacent budget bins one at a time, only within the same exact feasible-action signature.
3. Preserve urgency profile, no-message indicator, last-delivery type and exact feasible-action signature in every parent.
4. Deduplicate identical parent sets by their sorted exact-cell IDs. Create one comparison per unique parent set, retaining each root cell's ordered lookup path to that shared parent.
5. For every fold, profile, exact cell/unique parent and actual reference action \(r\), include every feasible candidate \(a\in\mathcal F(c)\setminus\{r\}\) with at least one matched row and at least \(n_{min}\) unique contributing engines.

The complete family is \(\mathcal J_k\), containing exactly the supported comparisons for fold \(k\). Its membership depends only on the preregistered grid/backoff hierarchy, local \(D_{pred,k}\) state rows, actual reference actions, exact feasible-action signatures and original-sample unique-engine support. It must not depend on observed loss differences, candidate ranking or eligibility. Comparisons with no matched rows or fewer than \(n_{min}\) unique engines are unsupported and are not inserted. The union across folds is reporting scope only and is never a deployment input. If \(\mathcal J_k\) is empty, no learned deviation is supported and the monitor uses its feasible actual reference action; a valid empty family is reference-only operation, not a structural failure.

#### 4.8.3 Strict observed-engine eligibility (B1)

For each supported matched comparison \(i\in\mathcal J_k\), define:
\[
W_i=\max_{e\in E_i}D_{e,i}.
\]
A learned deviation is eligible if and only if:
\[
\boxed{W_i<0.}
\]
Since
\[
\sup_{\substack{w_e\geq0\\\sum_{e\in E_i}w_e=1}}\sum_{e\in E_i}w_eD_{e,i}
=\max_{e\in E_i}D_{e,i},
\]
\(W_i<0\) means the matched branch-loss difference is strictly negative under every nonnegative reweighting of the observed contributing engines. This is an exact arithmetic property of these observed contrasts, including after selection. It is not a statistical confidence bound, not a bootstrap, not a familywise guarantee, and not a claim about unseen engines, cycles, refitted artifacts or closed-loop outcomes. It is not equivalent to the previous UCB rule.

Every contributing engine's finite paired contrast is required. Any positive, zero or signed-zero value vetoes the deviation, even if the equal-engine mean is negative. No rounding or ranking tolerance may turn a nonnegative or unresolved sign into an improvement. The arithmetic convention must be reproducible and preregistered; an unresolved sign cannot qualify, and invalid required arithmetic is a structural stop. Do not delete outliers/engines or make family membership loss-dependent.

Unsupported comparisons are not assigned \(W_i=0\), infinity or invented loss; no candidate is eligible from an unsupported cell. Broken matching, a missing required feasible branch/engine, invalid loss, malformed family or signature is structural invalidity, never an unsupported label.

#### 4.8.4 Selection, ranking and feasible reference fallback

At runtime compute the exact reference action \(r=a_\mu(x^M,B)\), exact state cell and deterministic parent path. At each lookup level consider only comparisons in the same actual reference-action stratum, with the same matched rows and exact feasible-action signature. At the first lookup level with one or more eligible candidates, select the candidate with the most negative equal-engine mean \(\widehat\Delta_i\), not the smallest \(W_i\). Apply the existing immediate-byte/action-priority deterministic tie rule; ranking tolerance affects ranking ties only, never the strict \(W_i<0\) eligibility sign. Do not rank across parents or reference-action strata.

If no candidate qualifies at the exact cell, follow the frozen parent sequence. If no exact or parent comparison qualifies, execute the feasible actual reference action, including REQUEST where that is the reference and is feasible. Distinguish:
- no-feasible-deviation: no feasible action differs from the reference;
- unsupported-reference-fallback: no supported feasible non-reference comparison exists at any exact/parent level;
- reference-no-improvement: supported feasible alternatives exist, but none satisfies \(W_i<0\).

Retain the five mutually exclusive lookup statuses, including exact-deviation and pooled-deviation with parent level. Report family/support counts, matched/omitted rows, parent identity, actual reference \(r\), candidate, \(\widehat\Delta_i\), \(W_i\), negative/zero/positive engine counts, eligibility, selected action and fallback reason. No obsolete UCB is reported. No smoothing may create support or override this rule. A valid empty family or no eligible deviation is valid reference-only construction, not automatic scientific PASS. Invalid construction stops.

### 4.9 FD001 finite-benchmark support, allocation and preflight

### A1b — R1/D-014 prospective support and allocation
Preserve five outer folds, fixed 20 test/20 tune/60 residual per fold, persistent IDs, mutually exclusive roles within fold, exact reserve/exclusion ledger and protected IDs. Predeclare fold-local reserve, legal candidate manifests/schedules and deterministic order/stop before pilot access. All inspected development engines must remain on the authorized predictor side of the final manifest; no inspected validation engine. Require actual training sizes, nonempty inner groups, feasible fits, class/branch support and A1a for every required size; derive necessary predictor count from these, not simply a scalar p>=minimum. For each required pilot evaluation cohort and each final shift cohort require prospective meaningful coverage and bounded single-engine influence. With m distinct complete paired scores, each has weight 1/m; replacing one score by any other in [-1,1] changes the mean by at most 2/m. Predeclare and independently justify an acceptable replacement sensitivity eta in (0,2), separately where scientific purposes differ; require 2/m<=eta, hence m>=ceil(2/eta). This is a fixed-score arithmetic sensitivity, NOT sensitivity to refitting/OOF regeneration, a CI, power, or required observed margin. Justify eta by the maximum change in reported Brier contrast interpretable for this benchmark, not available capacity or desired pass; document cohort coverage (distinct trajectories, eligible rows and target/class representation needed for meaningful comparison), fit/branch/diagnostic applicability and original unique-engine support requirements. No one-engine cohort or arbitrary numerical threshold. Actual coverage checks and definitions predeclared before access; prospective plan must justify achievable support without assuming favorable counts. For D-015 retain original n_min, justify it prospectively by meaningful distinct-engine representation of matched state/branch strata, single-engine weight 1/n and vulnerability to accidental unanimity; may use independently justified maximum equal-engine weight to derive a necessary count, not a population guarantee or a substitute for matching. No numerical eta, n_min or coverage thresholds chosen here. No post-outcome relaxation. Mandatory diagnostics need an applicability/measurement/support plan, not guaranteed every diagnostic value.
Replace P_plan population precision by S_plan: PASS iff all prospective cohort influence/coverage requirements justified and met in planned counts, actual A1a pilot evidence and fit feasibility established, original support rules and diagnostic plan specified, legal reserve/roles and fold-local B1 construction path verified. p_k+m_k=60; necessary minima alone insufficient. For common untouched holdout H, q nonempty inner groups and smallest g, if largest required fit p-g must be evidenced inside reserve<=p, H<=g<=floor(p/q); qH+m<=60 necessary for that schedule only. Repeats do not increase H. No direct full-fit evidence before allocation; do not impute it. Select first admissible candidate in precommitted order independently per fold, no global empirical ranking; a terminal aggregate stop may prevent experiment, never cause reassignment. Restricted search failure/missing rationale => INCONCLUSIVE; INFEASIBLE only if necessary contradiction or certified exclusion of all lawful candidates under justified requirements. ENG verifies evidence; researcher confirms exact counts/IDs/hash irreversibly before final fitting and any shift access; no actual allocation here. Confirmation provisional regarding skill, not permission to change manifest.

### D — protected flow and irreversible order
Each fold artifact, local candidate order/selection, manifest inputs, fits, comparator, state tuning, supported family, eligibility, hashes and replay decisions must be functions only of its authorized local streams and precommitted outcome-free constants. No foreign summaries/counts/thresholds/PASS bits or human-mediated feedback, even if hidden behind custodian. Seal role-specific access, reserve membership, local evidence and one-way terminal release; record lineage, permissions, immutable hashes and audit logs. Terminal aggregate stop only suppresses study, never alters any local fit/count/decision or permits retry. No global selection based on foreign outcomes. Distinguish local independence of access from probabilistic independence.
Future sequence: separate formal adoption and settings/technical authority; ENG synthetic-only verification and operational custodian audit; separate lawful pilot release; A1a/S_plan evidence; ENG verifies; researcher immutable exact manifest confirmation; separately authorized final fit on D_pred, OOF branch construction and permitted D_tune calibration; freeze all artifacts/comparators/policies/estimator/rules/settings/reporting family; ENG clearance and separate PREREG lock; one authorized D_shift opening; valid essential/structural PASS plus separate ENG/researcher D_test clearance; frozen paired final evaluation. Invalid accessed run or failed/inconclusive essential/structural gate stops before test; no refit/retune/rebin/reallocation/alternative search/reopening/retry/scope/support/tolerance changes or validation tuning. Final outcomes four categories, loss and bytes for every prespecified baseline/learned policy, both profiles and budgets, equality and unfavorable results; one held-out contribution per persistent ID per configuration. No cherry-picked best profile/budget.

The existing repository structure remains five engine-grouped outer folds. Per fold retain 20 \(D_{test}\), 20 \(D_{tune}\), and 60 residual engines for \(D_{pred}+D_{shift}\). No allocation or engine IDs are selected here. The raw-data integrity audit (100 engines, 20,631 rows) establishes structural cohort counts only; it does not establish policy-dependent support, occupancy, fallback, validation success or an admissible split.

Before any pilot release, prospectively define required actual training sizes, evaluation cohort coverage, \(\eta\) by cohort purpose, original unique-engine support \(n_{min}\), class/bin support, legal reserve and exclusion ledger, deterministic candidate manifests/order/stop, and diagnostic applicability. Report all required counts, actual rows/engines, fit/class/branch support, zero-score engines, exact family sizes, parent/backoff usage, fallback status rates and limitations. No allocation is inferred from structural counts alone.

For each fold, \(p_k+m_k=60\), where \(p_k=|D_{pred,k}|\) and \(m_k=|D_{shift,k}|\). Necessary minima alone do not establish admissibility. For a common untouched holdout \(H\), \(q\) nonempty inner groups and smallest group \(g\), where the largest required fit size \(p-g\) must be evidenced inside reserve \(\leq p\), require \(H\leq g\leq\lfloor p/q\rfloor\); \(qH+m\leq60\) is necessary for that schedule only. Repeated folds/fits do not increase the number of independent evaluation engines.

S_plan is PASS only if the prospective cohort coverage and single-engine influence requirements are justified and met in planned counts; actual A1a pilot evidence and fit feasibility are established; original support rules and diagnostic plan are specified; legal reserve/roles and fold-local B1 construction path are verified. Restricted search failure or missing rationale is INCONCLUSIVE. INFEASIBLE is reserved for a necessary contradiction or certified exclusion of every lawful candidate under justified requirements. ENG verifies; the researcher confirms exact counts, IDs and manifest hash irreversibly before final fitting or any \(D_{shift}\) access.

No policy-dependent support preflight or empirical validation is claimed by this document. Do not weaken requirements, change partitions post hoc, borrow \(D_{tune}\)/\(D_{test}\), count cycles as independent, or use validation outcomes for allocation/selection.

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

The monitor first identifies the fixed-age reference action \(a_\mu=\mu_\theta(z_t,B_t)\). It may deviate only to a supported feasible candidate satisfying B1 (\(W_i<0\)). At the first qualifying lookup level, select the candidate with the most negative matched equal-engine mean under Section 4.8.4, applying the existing deterministic tie rule in Section 11. If no exact or parent comparison qualifies, execute the feasible actual reference \(a_\mu\) under Section 4.8.4.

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

### 6.1 Support-aware request-value diagnostics (adopted R3)

The population diagnostic estimand remains \(V_0(z,b)=\min_{a\in\mathcal A_0(z,b)}Q_\theta(z,b,a)\), where \(\mathcal A_0\) contains every feasible no-request WARN/WAIT action. Do not redefine it as a supported-subset minimum.

For diagnostics, require genuine support for every required action forecast, including its own reference forecast, on identical matched rows/engines at one qualifying exact cell or common deterministic parent, actual reference-action stratum and exact feasibility signature. Use the first support-qualified lookup level under the existing hierarchy; do not mix parents/strata or infer support from feasible execution.

- If all feasible no-request actions are supported, compute complete \(\widehat V_0\).
- If two actions are feasible and exactly one is supported, full \(\widehat V_0\) is unavailable. A separately labelled supported-subset minimum may be reported, but must not be substituted for \(V_0\); such substitution can overstate apparent request benefit.
- If no feasible no-request action is supported, \(V_0\) is undefined. Do not use zero, infinity or an invented forecast.
- If the actual reference is REQUEST and alternatives are unsupported, deployment may execute the feasible reference REQUEST; that does not supply \(V_0\).
- If REQUEST is infeasible, mask it and report no finite request value. For a feasible REQUEST, report only diagnostics with complete requisite common paired support.

\(IB=V_0-V_{free}\) requires \(V_0\) and \(V_{free}\); \(OC=V_{paid}-V_{free}\) requires paired paid/free branches with the same fresh risk, post-reply rule and continuation and debit-only change; \(NV=V_0-V_{paid}\) requires \(V_0\) and \(V_{paid}\). Assert \(NV=IB-OC\) only when all terms are defined on the identical common population. Do not mix populations to reconstruct the identity. All are diagnostics only; no extra NV gate is added. \(OC\) remains signed and is never clipped.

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
B_t^{post}=B_t^{pre}-\sum_j c_j n_{j,t}
=B_t^{pre}-(c_U n_{U,t}+c_Q n_{Q,t}+c_R n_{R,t}+c_A n_{A,t}+c_C n_{C,t}).
\]

Here each \(n_{j,t}\) is the number of successfully committed logical application-packet events of type \(j\) in cycle \(t\). In particular, each successful warning-alarm delivery contributes exactly one \(c_A\) debit and one alarm ledger event. The alarm is not also charged as an edge-monitor hop.

Under researcher-approved D-009, the shared system-wide budget includes the edge-monitor messages (risk pushes/updates, requests and replies), warning-alarm delivery to the common logical sink, and any declared configuration message. Alarm delivery is a separate message category even though it is included in the same total budget.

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

If the intended interpretation is a strict maximum of G bytes in every 100-cycle window, a token bucket is not sufficient; a rolling-window budget would be a different mechanism and must be approved explicitly. D-010 approves retaining this rate-plus-burst token-bucket architecture and describing G accurately as the refill rate, not as a strict rolling-window cap.

### 7.3 Initialisation and exact accrual

D-010 approves a full-bucket initial state for each engine:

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
- each successful alarm delivery has exactly one alarm debit and one alarm ledger record;
- alarm bytes are not counted again as edge-monitor traffic;
- per-kind bytes sum to total bytes;
- per-direction bytes sum to total bytes;
- the balance is reconstructible from initial state, refill and committed events;
- each engine starts from the same approved initial state.

For every policy, engine, profile and allowance, report the byte ledger by message category: risk push/update, request, reply, alarm, and configuration (if used). Alarm bytes must be reported separately from push, request and reply bytes. The total is the sum of these mutually exclusive categories:

\[
C_{total}=C_{push}+C_{request}+C_{reply}+C_{alarm}+C_{config}.
\]

Also report total system-wide application bytes and the existing actual-bytes-per-100-observed-cycles metric. Do not combine alarm bytes into the push/request/reply subtotals.

Internal trace IDs and event sequence numbers are simulation metadata, not extra serialized payload fields. If a correlation field is required in the actual packet payload, it must be part of the common request/reply schema and included in the preregistered application-byte cost. The common packet encoding across policies remains unchanged.

---

## 8. Alarm boundary and warning semantics

The logical destination for a warning is a common abstract **warning sink** (operator/maintenance endpoint).

- Monitor-led policies: monitor -> warning sink.
- Edge-issued-alarm baseline: edge -> warning sink.

**Researcher-approved D-009 accounting boundary.** The shared budget includes both edge-monitor messages and warning-alarm delivery to this common logical sink. Every successful alarm delivery is charged exactly once as one alarm packet event, irrespective of whether the edge or monitor originates it. It is not additionally counted as an edge-monitor transfer or as a second physical hop.

Alarm bytes remain a distinct ledger/reporting category. For every policy and engine, report push/update, request, reply and alarm bytes separately (and configuration bytes separately when applicable), alongside their system-wide total. The total budget therefore covers the complete declared application-level monitoring communication boundary without obscuring the contribution of alarm delivery.

The first warning is recorded only after the alarm packet is successfully committed/delivered to the logical sink. Selecting WARN without sufficient tokens is not a warning event. If the alarm is unaffordable, the policy must choose another feasible action (normally WAIT); the engine may consequently be scored MISSED.

This is application-level serialized-byte accounting only. It does not estimate physical network traffic, route/hop overhead, latency, packet loss, scheduling, energy consumption or power. The common logical sink is an accounting endpoint, not a claim that all messages traverse one physical link.

---

## 9. Same-cycle coordination protocol

The replay is a single-threaded deterministic software simulation with reliable in-process delivery and zero physical latency. Same-cycle request/reply is causal only because the edge has already observed X_t and computed p_t before the monitor requests it.

For each observed cycle:

1. Initialise cycle event counter and perform exactly one token refill/cap.
2. Edge observes current X_t and computes p_t=f(phi,k)(X_<=t).
3. Edge updates its private state and evaluates its push trigger.
4. If PUSH is selected and affordable, commit/deliver the common risk packet. The monitor now observes current-cycle p_t.
5. Monitor updates its received-message state and evaluates WARN/WAIT/REQUEST.
6. If WARN is selected and alarm is affordable, commit/deliver one alarm packet to the common logical sink, debit c_A once and append one alarm ledger event; then record the first warning and make the scored warning state absorbing.
7. If REQUEST is selected, atomically reserve/debit c_Q+c_R, record request and reply separately, deliver the request, and return the already-computed current-cycle p_t.
8. The reply updates the monitor state and the edge's semantic-delivery reference; it clears a pending push trigger.
9. Apply \(\pi^{post}_\\theta\) exactly once using the updated monitor state and post-transaction budget. If it selects WARN and the alarm is affordable, commit/deliver one alarm packet to the common logical sink, debit c_A once and append one alarm ledger event; then record the first warning. Otherwise WAIT.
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

This yields paired within-engine profile comparisons and avoids confounding profile effects with engine difficulty, as approved under D-012. The deterministic tie rule in Section 11 is also approved; its numerical tolerance remains open.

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

D-012 approves deterministic tie-breaking. The numerical tie tolerance remains an unlocked preregistration parameter. This tie-break does not add a continuous byte-price penalty; it operates only when estimated warning losses are tied.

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

Report paired per-engine differences in timely-warning indicators and the full four-outcome distribution. Retain paired profile A and B reporting on each engine. Statistical bootstrap intervals are optional only under a separately justified inferential target, sampling law and multiplicity scope; if justified and used, resample persistent engine clusters, not cycles, retaining both profile runs together. No population confidence claim is supplied by A1/B1. Report realized finite-benchmark differences regardless of interval availability.

Full reporting is an information-rich reference. If it exceeds a constrained token rate, report its actual cost; do not call it budget-matched.

---

## 13. Request-effect diagnostic — adopted R3

For each completed request/reply, at the pre-reply state and the same post-transaction budget \(b^-=b-c_Q-c_R\), recompute exact WARN/WAIT feasibility and the actual reference stratum appropriate to that state/budget. Do not reuse incomparable pre-debit estimates. The post-choice is the actual fixed deployed post-reply rule.

For the pre-choice require genuine common support as defined in Section 6: both no-request actions supported means choose the lower estimated loss with existing ties; exactly one supported means choose the best supported action and label partial support; neither supported means use the existing fixed warning-threshold/no-message/affordability WARN/WAIT fallback, never REQUEST. If the common-support interface is unavailable, mark the diagnostic action unavailable; absence of instrumentation is not evidence that neither action is supported. Do not fabricate a loss. Distinguish this diagnostic fallback from deployment reference fallback.

Define \(D_t=\mathbf1[a^{pre}_t\ne a^{post}_t]\) only when both choices are defined. Preserve denominator \(R\), all completed transactions; report transitions and full/partial/threshold-fallback/unavailable counts and coverage. If \(|R|=0\), report N/A. If any completed diagnostic action is unavailable, the full rate is unresolved; a labelled complete-case descriptive rate may be reported with its own denominator, never as the full rate. Infeasible requests are not in the denominator. This measures immediate decision change, not guaranteed outcome improvement.

Technical dependency: accepted matched support supplies paired contrasts, not full common-parent action-forecast support, free-reply or diagnostic-budget lookup. Implementation must establish these without modifying B1; if unavailable, retain diagnostic-unavailable status. Methodological adoption is not implementation clearance.

## 14. Preregistration requirements

Before any authorized pilot or final held-out access, the preregistration must specify all relevant items below. A blank value remains unresolved; no value is activated by this specification.

1. Four-outcome loss weights and normalisation for profiles A and B, including a positive missed-warning penalty.
2. Whether the warning threshold is profile-specific or shared.
3. Fixed-age continuation \(\mu_\theta\), including warning threshold, request-age threshold and post-reply warning rule.
4. State variables, exact feasible-action signature, bin boundaries and state-generation policy.
5. Counterfactual branch construction for WARN, WAIT and REQUEST.
6. Fold-local candidate manifests/schedules, inner OOF groups, legal reserve and exclusion ledger, deterministic candidate order/stop, exact \(D_{pred}/D_{shift}\) allocation and IDs only after A1b evidence and irreversible researcher confirmation; preserve 20 \(D_{tune}\) and 20 \(D_{test}\) engines per fold.
7. Predictor-output and joint occupancy measures; per-engine and aggregate TV/\(D^{max}\); marginal-risk, threshold-crossing, KS/Wasserstein and received-risk-change reporting; diagnostic applicability and coverage. No hard acceptance tolerances on demoted metrics.
8. Four-outcome multiclass Brier, frozen action/profile climatology baseline, classwise CIL, fixed reliability bins, supported-bin mass, \(E_{req}/E_{score}/E_{zero}\), CE and diagnostic unavailability conventions. Mandatory reporting; no demoted diagnostic tolerance as an essential gate.
9. Lookup/backoff hierarchy, exact reference-action stratification, original unique-engine support \(n_{min}\), complete fold-local family, parent deduplication, fallback statuses, strict sign arithmetic and deterministic rank ties.
10. A1b cohort coverage definitions, \(\eta\) by required cohort purpose, the \(2/m\leq\eta\) influence condition, support/branch/class requirements, S_plan evidence, legal reserve and fold-local allocation feasibility. No population precision/power or error budget.
11. Complete fold-local action-value family \(\mathcal J_k\), actual reference actions, exact matched rows/engines, \(W_i=\max_eD_{e,i}\), strict \(W_i<0\), mean-based ranking, parent hierarchy, fallback and invalidity rules. No deployed shared weights, bootstrap eligibility, global critical values, quantiles or inferential eligibility parameters.
12. Observed-cohort claim scope for A1 and observed-engine arithmetic claim scope for B1. No population confidence, statistical familywise guarantee, unseen-engine or refitted-system claim. Optional diagnostic intervals only if separately justified by target, law and multiplicity; then record all applicable RNG, confidence, scale, quantile and validity settings.
13. Edge sender parameters, semantic startup/bootstrap packet, pending-trigger coalescing and reply-reset convention.
14. Packet schema and actual application-byte costs.
15. Token rate grid, burst cap, full initial balance, exact fractional accrual and per-engine reset.
16. Semantic startup/bootstrap packet convention and policy-specific startup cost; this is a communication-accounting item, not D-015 bootstrap inference.
17. D-009 common alarm sink and once-only system-wide accounting boundary; numerical alarm packet schema/size and category-specific byte reporting remain open.
18. Same-cycle push/request mask and exact event order.
19. Deterministic tie tolerance and priority; ranking tolerance never changes B1 strict sign eligibility.
20. Both-profile paired evaluation on every held-out engine.
21. Request-effect diagnostic denominator, common-support conditions and same-post-transaction-budget counterfactual.
22. Engine ID and cycle index are grouping/replay coordinates only; only monitor-observable information age enters the primary value-estimator time state.
23. Any deviation after lock, with reason and version history.

### 14.1 D-014 staged finite-benchmark support and allocation gate

Apply A1a–A1b and S_plan exactly as specified in Sections 4.7.2 and 4.9. Do not derive a population precision or power minimum. Justify \(\eta\), meaningful cohort coverage, original support and all legal candidate schedules prospectively. Preserve \(p_k+m_k=60\), protected 20 \(D_{tune}\)/20 \(D_{test}\) roles, engine-disjoint \(D_{pred}\)/\(D_{shift}\), deterministic fold-local selection, exact reserve/exclusions and immutable manifest confirmation. Necessary counts alone are insufficient. If no admissible candidate exists, report INFEASIBLE only under the A1b rule; restricted search failure or missing rationale is INCONCLUSIVE. No post-outcome relaxation or reassignment.

The residual 60-engine pool is not divided until actual direct-size evidence, fit feasibility, justified cohort influence/coverage and the B1 construction path have been reviewed by ENG and the researcher has confirmed exact counts, IDs and hash. No numerical value or allocation is selected here.

## 15. Assumptions and limitations

1. Communication actions do not change the observed engine degradation trajectory. This permits offline counterfactual replay on the same recorded sensor trajectory.
2. Same-cycle request/reply is immediate and reliable in the software simulation. Physical latency, packet loss, network scheduling and energy are not modelled.
3. The fixed-age continuation is a reference policy for one-step action-value estimation, not a claim of optimal behaviour.
4. The monitor state abstraction is only partially informative. The decision-value estimator may be misspecified or poorly supported; uncertainty safeguards and held-out evaluation are therefore essential.
5. Urgency profiles are simulated preferences, not empirically elicited maintenance-operator utilities.
6. The budget is an application-level rate/burst envelope, not a physical network-throughput or energy model.
7. Findings are specific to FD001's simulated degradation setting unless separately validated.

---

## 16. Researcher decisions and approval boundary

The following dispositions were explicitly given by the researcher on 2026-11-30 and are recorded in context/02_DECISIONS.md. They approve methodological principles, not numerical calibration, a locked preregistration or software implementation.

- **D-005 — APPROVED:** minimise expected four-outcome warning loss subject to one shared system-wide communication budget. No separate byte-price penalty or byte-price coefficient is included.
- **D-006 — APPROVED:** use the four-outcome decision-value estimator over monitor-observable information and the fixed post-reply continuation. It is a downstream action-outcome estimator and must not replace, retrain, recalibrate or alter the frozen sensor predictor.
- **D-007 — APPROVED:** mask REQUEST after a successful current-cycle push has delivered the current \(p_t\).
- **D-008 — APPROVED:** a successful reply resets the sender's semantic-delivery reference. The fixed-age versus decision-aware comparison estimates the total interactive-system effect; sender-push changes are reported as mediators, not conditioned away.
- **D-009 — ALREADY APPROVED:** preserve the existing decision-log entry. The common logical warning sink, once-only alarm charging and separate alarm-byte reporting remain binding; alarm packet schema and size remain open.
- **D-010 — APPROVED:** use the rate-plus-burst token bucket, full initial balance per engine and exact fractional accrual. \(G\) is a refill rate, not a strict rolling-window cap.
- **D-011 — APPROVED:** coalesce pending pushes; a successful push or reply clears the pending flag; transmit the latest current risk when affordable.
- **D-012 — APPROVED:** evaluate both urgency profiles on paired engines and use deterministic tie-breaking.
- **D-013 — NOT ACTIVATED; DORMANT AND UNAPPROVED:** retain only as a conditional fallback. It must not be activated by a failed/inconclusive gate or by ENG/CDX. Any future activation requires a separate researcher approval and explicit **FROZEN CHOICE AFFECTED** assessment because it changes predictor-fit engine allocation and the fitted predictor artifact.
- **D-014 — ADOPTED A1b AMENDMENT:** retain the distinct engine-disjoint \(D_{shift}\), 20/20/60 fold structure and protected roles. Allocation admissibility now follows A1a–A1b and S_plan: observed direct-size evidence, prospectively justified cohort coverage and single-engine influence, original support, deterministic local selection and immutable manifest confirmation. Population precision and a preallocation full-fit claim are withdrawn. Numerical counts and IDs remain open.
- **D-015 — ADOPTED B1 AMENDMENT:** preserve reference-action-stratified matched comparisons, exact feasibility signatures, matched rows/engines, original support, complete fold-local family, hierarchy, mean ranking, deterministic ties and feasible reference fallback. Deployed eligibility is strictly \(W_i=\max_eD_{e,i}<0\). No deployed bootstrap, statistical familywise guarantee or cross-fold outcome-derived critical value.

### 16.1 Numerical calibration remains open

No numerical values are approved or locked for four-outcome loss weights; predictor/validation engine minimums; the \(D_{pred}/D_{shift}\) allocation; state bins or support thresholds; validation tolerances; bootstrap repetitions, confidence levels or seeds; packet sizes; token allowance or burst cap; sender thresholds; urgency-profile settings; or tie tolerance. D-009's alarm packet size also remains open. D-005 excludes a separate byte-price coefficient.

The existing 20-engine outer-test and 20-engine tuning roles per fold are preserved. The residual 60-engine pool is not divided until the development-only learning-curve and independent-validation precision evidence has been assessed and an admissible allocation is returned for researcher confirmation.

### 16.2 Formal adoption and normative precedence

The researcher formally adopted A1a–c, B1, C, D and corrected E–G on 2026-12-02 at source commit \(2d905619cd71c1b373d14ddaf7c4a331be87c6aa\), and authorized J4 normative integration. The exact statement is preserved in the adoption record and Section 0.2. This adoption changes methodology but does not approve numerical settings, allocation, implementation, real-data access, PREREG lock or execution.

The original D-014 and D-015 entries remain unedited historical entries in the append-only decision log. Their operative meaning is supplemented by the approved A1b/D-014 and B1/D-015 addenda. The former population precision and simultaneous inference requirements are withdrawn for this adopted method. D-013 remains dormant and unapproved.

## 17. Historical reconciliation of ENG's five-correction review (non-operative)

This section preserves the v0.2.4 five-correction reconciliation as a historical record only. Its prior statistical-bootstrap D-015 procedure is not operative under adopted B1. The underlying architectural clarifications—REQUEST target/deployment alignment, predictor-output diagnostics, state abstraction, actual reference-action stratification and signed opportunity-cost interpretation—remain carried forward where unaffected by A1+B1.

## 18. Approval and implementation boundary

A1+B1 is formally adopted and normatively integrated in v0.3.0. This is documentation authorization only. Execution readiness remains INCONCLUSIVE. Numerical settings, cohort support evidence, legal allocation, exact engine IDs, synthetic implementation authorization, development-pilot access, immutable manifest confirmation, final fitting, one-time \(D_{shift}\) release, PREREG lock and final \(D_{test}\) clearance are separate gates and remain pending. [CDX] is not authorized by this document. D-013 remains dormant and unapproved. Phase 3B is NOT AUTHORIZED.

No population skill certification, statistical familywise guarantee, population precision criterion or deployed D-015 bootstrap eligibility survives as an operative requirement. Optional diagnostic intervals are not an essential acceptance gate and require separate justification. All unaffected approved decisions and frozen choices remain binding.

## 19. Historical version and correction record

v0.2.4, the v0.2.5 erratum, the v0.2.6 erratum, the J1–J3 packages and the A1+B1 proposal remain preserved unchanged as historical sources. Their superseded clauses are not independent operative requirements where v0.3.0 expressly replaces them. v0.3.0 is the single authoritative specification.

**Final J4 status:** documentation integration complete. No numerical activation, implementation, tests, experiments, allocation, real-data access, PREREG lock, merges or Phase 3B authorization. Execution readiness remains INCONCLUSIVE.
