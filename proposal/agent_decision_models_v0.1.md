# Agent Decision Models v0.1

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Owner:** [RES] Research & Methodology  
**Reviewer:** [ENG] Engineering & Experiments  
**Implementation authority:** [CDX] Codex  
**Status:** DRAFT — submitted for [ENG] technical review; not approved for implementation  
**Version date:** 2026-11-30

## 0. Purpose and approval boundary

This document formalises the decision objectives and policies of the two autonomous agents specified in \`proposal/multi_agent_system_spec.md\`.

It is a mathematical specification, not an implementation design. It does not authorise Python changes, lock preregistration values or amend the decision log. [ENG] must review feasibility and identify implementation ambiguities. [RES] must resolve scientific issues. The researcher must approve the resulting specification before [CDX] implements it.

**Reconciliation note:** The earlier `proposal/multi_agent_system_spec.md` contains a provisional scalarised action objective with an added `lambda_B * bytes` term. This draft proposes a different primary formulation: minimise expected four-outcome warning loss subject to the shared token-bucket constraint, with byte opportunity cost represented through the remaining budget state. This is a proposed refinement, not an approved change. Until D-005 is approved, do not treat this draft as authority to remove or implement either formulation. [ENG] must review the modelling and feasibility implications and return the issue to [RES]/the researcher.


### Frozen choices preserved

This document does not change:

1. The single frozen gradient-boosted predictor and its 30-cycle failure-risk target.
2. The primary first-warning outcome window [5, 30] cycles; the existing sensitivity window remains provisional until preregistered.
3. Engine-level splitting before window generation.
4. Application-level byte accounting, including both communication directions.
5. Identical packet encoding across communication policies.

The primary evaluation remains per engine, with paired policy comparisons and uncertainty resampling by engine. True RUL and eventual failure time remain offline labels only; they are never agent observations.

## 1. Modelling assumptions and notation

Let \(e\) index engines and \(t\) index observed engine cycles.

| Symbol | Definition |
|---|---|
| \(X_{e,t}\) | Sensor vector observed at the edge at cycle \(t\) |
| \(F_e\) | Eventual failure cycle; offline label only |
| \(R_{e,t}=F_e-t\) | True remaining cycles; latent to both agents |
| \(f_\phi\) | Frozen predictor, with parameters \(\phi\) fixed across policies |
| \(p_{e,t}=f_\phi(X_{e,1:t})\) | Estimated probability of failure within the next 30 cycles |
| \(M_{e,t}\) | Semantic risk message, if transmitted |
| \(H^E_{e,t}\) | Edge agent's local observation/action history |
| \(H^M_{e,t}\) | Monitor's received-message history |
| \(\theta\) | Warning-urgency profile known to the monitor |
| \(B_{e,t}\) | Available shared communication tokens |
| \(c_j\) | Application-byte size of message type \(j\) |

The predictor output is:

\[
p_{e,t}=P(R_{e,t}\leq 30\mid X_{e,1:t})
\]

This is an estimated risk, not the true RUL and not a complete distribution over failure time. The monitor must not interpret \(p_{e,t}\) as a probability of a timely warning specifically.

The semantic risk packet contains the existing agreed fields (engine identifier, measurement cycle and risk estimate). Its encoding is identical whenever that packet type is used by different policies. Exact byte sizes remain placeholders until justified and preregistered.

### 1.1 First-warning outcome

For policy \(\pi\), let \(T_e^\pi\) be the first warning cycle. Define lead time \(L_e^\pi=F_e-T_e^\pi\). The outcome \(Y_e^\pi\) is:

\[
Y_e^\pi =
\begin{cases}
P & T_e^\pi\text{ exists and }L_e^\pi>30\\
T & T_e^\pi\text{ exists and }5\leq L_e^\pi\leq30\\
L & T_e^\pi\text{ exists and }0\leq L_e^\pi\leq4\\
M & \text{no warning is issued by failure}
\end{cases}
\]

Here \(P,T,L,M\) denote premature, timely, late and missed. A warning at the failure cycle has lead time zero and is late. Once the first warning is issued, the scored warning state is absorbing; subsequent warnings do not replace the first warning.

## 2. Four-outcome warning loss

The monitor minimises expected terminal warning loss, subject to the shared communication constraint.

For urgency profile \(\theta\), define:

\[
\ell_\theta(y)=
\begin{cases}
c_P^\theta & y=P\\
0 & y=T\\
c_L^\theta & y=L\\
c_M^\theta & y=M
\end{cases}
\]

The timely outcome is assigned zero as a reference level. The other costs are positive relative penalties. They are not monetary values unless independently justified as such.

All four outcomes must be represented. In particular, missed warnings must carry an explicit positive penalty; they must never be treated as zero-cost merely because no warning packet was sent.

### 2.1 Urgency profiles

The information-asymmetry experiment uses two simulated profiles, not empirically established industrial preferences:

- Profile A: relatively more tolerant of late/missed outcomes, or relatively more concerned about premature warnings.
- Profile B: places greater relative weight on avoiding late and missed warnings.

A transparent parameterisation is:

\[
\theta_A=(c_P^A,c_L^A,c_M^A)=(1,\ell_A,m_A)
\]
\[
\theta_B=(c_P^B,c_L^B,c_M^B)=(1,\ell_B,m_B)
\]

with:

\[
\ell_B>\ell_A>0,\qquad m_B>m_A>0
\]

This normalises the premature-warning cost to one and varies the relative urgency attached to late and missed outcomes. The actual values must be justified and preregistered. The ordering is a definition of the simulated profiles, not an empirical claim about maintenance operators.

The loss profile changes action preferences; it does not change the frozen predictor, the outcome definitions or the data.

**Reporting rule:** this loss is the monitor's internal decision objective. It does not replace the thesis's primary reported metrics: timely-warning counts/rates, premature/late/missed counts, and actual bytes per 100 observed cycles. All four outcomes must be reported separately so conclusions are not hidden by the chosen loss weights.

## 3. Edge Intelligence Agent

### 3.1 Observations

At cycle \(t\), the edge may observe:

\[
O^E_t=(X_t,p_t,\mathcal R_t,B_t)
\]

where \(\mathcal R_t\) is any valid request received from the monitor and \(B_t\) is the shared token state. The edge also knows its local cycle clock and its own transmission history.

The edge must not observe true RUL, the eventual failure cycle, future sensor values, held-out outcomes or the monitor's private urgency profile in the asymmetric setting.

### 3.2 Private state

A sufficient sender-side state is:

\[
S^E_t=(p_t,\ p^{last}_t,\ \tau_t,\ a^E_t,\ q_t,\ B_t)
\]

where:

- \(p_t\): current frozen-predictor output;
- \(p^{last}_t\): last successfully transmitted risk estimate;
- \(\tau_t\): measurement cycle of that transmission;
- \(a^E_t=t-\tau_t\): age since the last transmitted estimate;
- \(q_t\): whether a trigger is pending because it could not previously be funded;
- \(B_t\): shared budget state.

The last transmission includes a push or a request reply. The edge's state is private; only transmitted packet fields become visible to the monitor.

### 3.3 Objective

The edge does not know the monitor's private urgency profile in the asymmetric condition. It therefore cannot optimise the monitor's profile-specific warning loss directly.

Its sender-side objective is to minimise voluntary push traffic while keeping its locally measurable semantic risk representation sufficiently fresh. Define the local discrepancy:

\[
d_t=\left|p_t-p^{last}_t\right|
\]

A formal constrained sender objective is:

\[
\min_{\pi_E^{push}}\;
\mathbb E\left[\sum_t c_U\,\mathbf 1\{A^E_t=U\}\right]
\]

subject to preregistered bounds on average semantic discrepancy and information age, for example:

\[
\mathbb E\left[\frac{1}{T_e}\sum_t d_t^2\right]\leq\varepsilon_E,
\qquad
a^E_t\leq H_E\quad\text{whenever a transmission is feasible.}
\]

This is a local freshness proxy, not a guarantee of warning quality. It uses only the edge's own predictor outputs and transmission history; it does not use RUL or the monitor's hidden profile.

### 3.4 Sender decision function

A transparent candidate policy family is send-on-delta with a maximum-silence safeguard:

\[
g_t =
\mathbf 1\left[
\text{no previous report}
\;\lor\;
|p_t-p^{last}_t|\geq\delta_E
\;\lor\;
t-\tau_t\geq H_E
\right]
\]

Then:

\[
A^E_t=
\begin{cases}
\text{PUSH} & g_t=1\text{ and }B_t\geq c_U\\
\text{WAIT} & \text{otherwise}
\end{cases}
\]

If the trigger fires but the packet is unaffordable, the trigger remains pending and the edge sends at the first later cycle when the packet is feasible. It must not pretend that the freshness bound was met while transmission was unaffordable.

On a valid, funded monitor request, the edge selects **RESPOND** and sends the current \(p_t\). The response is charged as a reply packet. The response updates \(p^{last}\) and \(\tau\), so it resets the sender's age/discrepancy reference. The edge does not infer the hidden urgency profile from request timing and does not change its push threshold based on request history in the primary asymmetry comparison.

The parameters \(\delta_E,H_E\), initial-report behaviour and any pending-trigger convention require development-only tuning and preregistration.

### 3.5 Edge-issued-alarm comparator

The edge-issued-alarm baseline is a separate policy, not an extra action in the proposed monitor-led push–pull policy. In the shared-objective setting, the edge may use the common profile and its local risk information to decide whether to issue an alarm. The exact local alarm rule must be specified and tuned on development engines. Its alarm packet uses the same alarm encoding and byte size as the corresponding alarm type in other policies.

## 4. Remote Monitoring Agent

### 4.1 Observations

The monitor observes:

\[
O^M_t=(\mathcal H^M_t,\ a_t,\theta,B_t)
\]

where \(\mathcal H^M_t\) contains only delivered semantic messages and their measurement timestamps, \(a_t\) is the age of the latest received estimate, \(\theta\) is the monitor's active warning profile, and \(B_t\) is the shared budget state.

The monitor does not observe raw sensor measurements, untransmitted edge risk estimates or true RUL.

### 4.2 Private state

A sufficient monitor state is:

\[
S^M_t=(p^{rx}_t,\tau^{rx}_t,a_t,\Delta p^{rx}_t,\mathcal H^M_t,\theta,B_t,w_t)
\]

where \(p^{rx}_t\) is the latest received risk, \(\tau^{rx}_t\) its measurement cycle, \(a_t=t-\tau^{rx}_t\), \(\Delta p^{rx}_t\) summarises changes between received risk estimates, and \(w_t\) records whether the first warning has already been issued.

### 4.3 Belief state and decision-value estimation

The monitor needs estimates of the consequences of WARN, WAIT and REQUEST. Let \(Z_t\) denote the latent degradation/future trajectory state, including hidden remaining life. The monitor may maintain a belief:

\[
b_t(z)=P(Z_t=z\mid \mathcal H^M_t,\theta,\mathcal D_{dev})
\]

where \(\mathcal D_{dev}\) is the permitted development-engine data. This is an internal statistical belief, not access to true RUL.

**Critical restriction:** the belief or action-value estimator may use only monitor-observable variables at runtime: received risk values, timestamps/age, received-message history, known profile and budget state. True RUL/failure time may be used only as offline labels on development engines. Held-out engine outcomes must never be used to fit, calibrate or tune it.

The simplest acceptable estimator is a development-only lookup/value table mapping a predeclared abstraction of semantic history (for example risk level, age, recent risk change and urgency profile) to expected action losses. It must not retrain the frozen sensor predictor or introduce a second raw-sensor prognostic model. Whether this table is sufficient, and how to avoid sparse cells, requires [ENG] review.

## 5. Monitor action values and decision rule

Let \(h_t\) denote the monitor-observable history and \(b\) the currently available shared tokens after any same-cycle edge push has been charged.

The monitor's actions are:

\[
\mathcal A^M_t=\{\text{WARN},\text{WAIT},\text{REQUEST}\}
\]

An action is available only if its communication requirements are feasible.

### 5.1 WARN now

If an alarm packet of size \(c_A\) is required and delivered over the budgeted link, WARN is feasible only when \(b\geq c_A\).

Let \(q^P_t,q^T_t,q^L_t\) be the monitor's estimated probabilities that warning now would be premature, timely or late. They are conditional on \(h_t\) and sum to one. For a warning now, missed probability is zero.

\[
Q_W^\theta(h_t,b)
=
c_P^\theta q^P_t
+c_L^\theta q^L_t
\]

The timely term is zero by normalisation. If WARN is infeasible, \(Q_W=+\infty\).

### 5.2 WAIT

WAIT sends no packet. The monitor retains its current information and reconsiders at the next observed cycle. Its action value is:

\[
Q_{wait,t}^\theta(h_t,b)
=
\mathbb E\left[
V_{t+1}^\theta(H^M_{t+1},B_{t+1})
\mid h_t,\text{WAIT}
\right]
\]

The expectation includes the possibility that the engine reaches failure without any warning. If the replay reaches the failure cycle and no warning has been issued, the terminal outcome is MISSED and incurs \(c_M^\theta\).

### 5.3 REQUEST and immediate re-evaluation

A request obtains the current edge risk estimate, not raw sensor data. In the proposed replay protocol the request/reply exchange is immediate within the same cycle; physical latency is outside scope.

Let \(c_Q\) and \(c_R\) be request and reply packet sizes. Define:

\[
b^- = b-c_Q-c_R
\]

A request is feasible only if \(b\geq c_Q+c_R\). The request and expected reply are reserved/charged as one feasible transaction, while the ledger records both packets separately and exactly once.

Let \(H^{M,+}_t\) be the monitor history after receiving the fresh reply. The monitor may then choose WARN or WAIT once; it may not issue a second request in the same cycle.

\[
Q_{req,t}^\theta(h_t,b)
=
\mathbb E_{M^R_t\mid h_t}
\left[
\min\left\{
Q_W^\theta(H^{M,+}_t,b^-),
Q_{wait,t}^\theta(H^{M,+}_t,b^-)
\right\}
\right]
\]

If the transaction is infeasible, \(Q_{req}=+\infty\). The expectation is over the reply that would be generated by the current edge observation, conditional on what the monitor currently knows.

### 5.4 Monitor decision

The decision-aware monitor selects:

\[
A^{M,*}_t
=
\arg\min_{a\in\{W,\;WAIT,\;REQ\}_{feasible}}
Q^\theta_{a,t}(h_t,b)
\]

where \(Q_W,Q_{wait},Q_{req}\) are as defined above. A deterministic tie-breaking rule must be preregistered because ties can affect communication and first-warning timing.

This is constrained expected-loss minimisation. There is **no additional \(\lambda_B\times\text{bytes}\) penalty in the primary formulation**: byte use is already constrained by the shared token bucket and affects future action feasibility. Adding a separate byte price would require a distinct interpretation and explicit justification; it should not be silently combined with the hard budget.

## 6. Expected value of requesting fresh information

The value of a request is not simply that a packet is old. It is the expected reduction in terminal warning loss from receiving fresh information, net of the opportunity cost of the tokens consumed.

Define the best no-request value at the current information state:

\[
V^0_t(h,b)=\min\{Q_W^\theta(h,b),Q_{wait,t}^\theta(h,b)\}
\]

Define the post-reply value if the information were free:

\[
V^{free}_t
=
\mathbb E\left[
\min\{Q_W^\theta(h^+,b),Q_{wait,t}^\theta(h^+,b)\}
\mid h
\right]
\]

The expected value of sample information (EVSI) is:

\[
EVSI_t=V^0_t(h,b)-V^{free}_t
\]

Define the opportunity cost of consuming the request and reply tokens:

\[
OC_t=
\mathbb E\left[
V^+_t(h^+,b^-)-V^+_t(h^+,b)
\mid h
\right]
\]

where \(V^+_t(h^+,b)=\min\{Q_W^\theta(h^+,b),Q_{wait,t}^\theta(h^+,b)\}\) and \(b^-=b-c_Q-c_R\).

The net value of requesting is therefore:

\[
NV_t=EVSI_t-OC_t
=V^0_t(h,b)-Q_{req,t}^\theta(h,b)
\]

A request is rational under this model only when it is feasible and \(NV_t>0\). The budget opportunity cost is captured by the lower post-request balance and its effect on future feasible actions; no second byte-price term is needed.

This formulation distinguishes:
- **Information benefit:** the fresh reply changes the expected decision value.
- **Resource opportunity cost:** spending tokens now may prevent a more valuable message later.
- **Net request value:** whether the expected warning-loss reduction justifies the transaction under the actual budget state.

## 7. Shared communication budget

The two agents share one token bucket per engine replay. The budget is shared between agents, not independently allocated to each. Separate engine replays start from the same preregistered initial bucket state; tokens are not pooled across engines.

Let:
- \(G\) be the allowance in bytes per 100 observed cycles;
- \(\rho=G/100\) be the token accrual per observed cycle;
- \(B_{\max}\) be the burst cap;
- \(B_t\) be the available tokens before the cycle's actions;
- \(B_0\) be the initial token level;
- \(c_U,c_Q,c_R,c_A,c_C\) be update, request, reply, alarm and configuration packet sizes.

At the start of each observed cycle:

\[
\bar B_t=\min(B_{\max},B_{t-1}+\rho)
\]

A message is feasible only if its full application-byte cost is available. After a feasible message or transaction:

\[
B_t=\bar B_t-\sum_j c_j n_{j,t}
\]

where \(n_{j,t}\) is the number of messages of type \(j\) sent in that cycle. No message is charged twice or omitted. Request/reply feasibility is checked atomically against \(c_Q+c_R\), then both packet charges are recorded.

The shared ledger counts all relevant messages in both directions: risk pushes, requests, replies, alarms and configuration. The same packet encoding and corresponding message-type byte size apply across policies.

The budget accrues from observed cycles only. It is never allocated using eventual engine lifetime. The realised communication metric remains actual bytes per 100 observed cycles.

The following token-bucket details are not yet locked: \(B_0\), exact refill ordering, fractional-token handling, and whether the initial report/configuration is sent before or during the first observed cycle. They must be common across policies and preregistered. Check that \(B_{\max}\geq c_Q+c_R\) if any request is to be feasible.

## 8. Per-cycle coordination sequence

The following sequence is the proposed deterministic event order for one engine replay:

1. **Cycle begins:** accrue tokens using the observed-cycle refill rule.
2. **Edge perception:** observe \(X_t\), compute \(p_t\) with the frozen predictor, and update private edge state. No true RUL is available.
3. **Edge push decision:** evaluate the predeclared sender trigger. If PUSH is selected and affordable, transmit and charge the risk packet. If not affordable, retain a pending trigger.
4. **Monitor perception:** deliver any push; update the received-message history, age, belief/value state and available budget.
5. **Monitor decision:** compare feasible WARN, WAIT and REQUEST action values.
6. **Request transaction (if selected):** reserve/charge request plus reply; deliver the request to the edge; edge responds with the current-cycle risk estimate; update both agents' local states and the monitor history.
7. **Post-reply decision:** if a reply was received, the monitor re-evaluates WARN versus WAIT once. No recursive request is allowed in the same cycle.
8. **Warning:** if WARN is selected and the alarm packet is affordable, charge it and record the first warning at cycle \(t\). The first-warning state becomes absorbing.
9. **Wait/termination:** if the monitor waits, advance to the next observed cycle. If the failure cycle is reached without a warning, record MISSED. A warning at the failure cycle is possible only if the replay's event ordering permits the final-cycle observation and decision; this must match the existing scorer.

A fresh push delivered at step 3 is visible before the monitor acts. A request should not be sent redundantly when a current-cycle update has already been delivered; whether to encode this as an explicit action-feasibility rule or rely on zero EVSI is for [ENG] to review.

The edge-issued-alarm baseline is a separate replay policy: it uses the edge's local observation and the shared objective (where applicable) to decide an alarm, and it does not run the monitor request loop.

## 9. Information asymmetry and fairness

### Setting 1 — Shared objective

Both agents know the same warning profile. The edge can use that profile in the separate edge-issued-alarm baseline. The push–pull comparison still uses the same sender policy across fixed-age and decision-aware monitor variants.

### Setting 2 — Private monitor objective

The monitor receives profile \(\theta_A\) or \(\theta_B\); the edge does not. The edge's push policy, thresholds and response behaviour are identical across profiles. It must not infer the profile from request timing or adapt its sender policy to the sequence of requests. The monitor can use its private profile when evaluating WARN, WAIT and REQUEST.

The profiles are simulated operating assumptions, not measured preferences of real maintenance operators. Preferably, both profiles are evaluated on the same held-out engines to support paired comparisons; this pairing is a proposed design choice for preregistration.

### Setting 3 — Charged configuration fairness check

A competing edge-side policy receives the active profile in one configuration message. The configuration packet is charged at its preregistered application-byte size. Only after successful delivery may the edge condition its policy on that profile. The message must not be provided free or through an uncharged side channel.

### Required isolation for fixed-age versus decision-aware push–pull

Keep all of the following identical:
- frozen predictor and risk outputs;
- edge push trigger and response policy;
- packet encodings and message sizes;
- warning loss profile and outcome windows;
- engine folds, budget rate, burst cap and initial token state;
- replay event ordering.

Vary only the monitor's request-selection rule (fixed-age versus decision-aware). This is necessary to attribute any difference to receiver-side decision logic.

Full reporting remains an information-rich reference. If it exceeds a constrained budget, report its actual cost; do not describe it as budget-matched.

## 10. Request-effect diagnostic

For each successfully completed request/reply transaction, compare the monitor's immediate choice between WARN and WAIT before and after the reply.

To isolate the information effect from the consumed tokens, evaluate both choices at the same post-transaction budget \(b^-\), at the same cycle and under the same urgency profile:

\[
D_t=
\mathbf 1\left[
\arg\min_{a\in\{W,WAIT\}}Q_a(h_t,b^-)
\neq
\arg\min_{a\in\{W,WAIT\}}Q_a(h_t^+,b^-)
\right]
\]

The diagnostic is:

\[
\text{Decision-change rate}
=
\frac{\sum_{t\in\mathcal R}D_t}{|\mathcal R|}
\]

where \(\mathcal R\) is the set of successfully completed request/reply transactions. Report attempted/infeasible requests separately if they occur.

Also report the direction of change (WAIT→WARN or WARN→WAIT). The metric measures immediate behavioural change, not necessarily an improvement in the eventual engine outcome. Its interpretation must be supported by the paired outcome and byte-cost results.

## 11. Estimation, validation and leakage controls

The expected action values must be estimated without changing the frozen predictor.

A defensible minimal approach is a development-only decision-value table:
- Inputs are a preregistered abstraction of monitor-observable semantic history, such as latest received risk, age, recent received-risk change, urgency profile and budget state.
- Targets are the eventual four-outcome losses under candidate actions followed by a fixed, declared continuation policy, generated by replaying development engines.
- The table is fitted/selected only inside the outer training portion of each engine-level fold. The held-out engines are used only for evaluation.
- The same estimator and state abstraction are used across policies and profiles, except for the declared profile-specific loss vector.
- Sparse-state handling, bin boundaries, smoothing and minimum support must be fixed before final evaluation.

The table is a decision-value/calibration layer over the frozen predictor's semantic outputs, not permission to train another raw-sensor prognostic model. If [ENG] believes even this layer conflicts with the approved "one predictor" scope, escalate to [RES] before implementation.

Leakage prohibitions remain:
- no true RUL/final lifetime/failure cycle as an agent feature;
- no future sensor values or centred windows;
- split by engine before generating windows or decision states;
- no fitting, calibration or policy tuning on held-out engines;
- no tuning after inspecting final held-out outcomes.

## 12. Preregistration requirements

The following must be fixed and justified in \`experiments/PREREG.md\` before final held-out experiments:

1. Four-outcome loss weights for each profile, including the explicit missed-warning penalty and normalisation.
2. Qualitative and numerical definition of urgency profiles A and B; profile assignment and whether both are run on every engine.
3. Decision-value estimator: state variables/bins, training data, smoothing/minimum support, continuation policy, and tie-breaking.
4. Edge sender policy family and parameters \(\delta_E,H_E\), including initial report and pending-trigger behaviour.
5. Packet schema and actual application-byte sizes for update, request, reply, alarm and configuration.
6. Budget grid, burst cap, initial token level, refill ordering, fractional-token convention and per-engine reset rule.
7. Atomic request/reply reservation rule and same-cycle event ordering.
8. Alarm origin, destination, direction and whether the alarm packet consumes the shared edge-monitor budget (the current architecture assumes it does).
9. Whether a request is disabled after a same-cycle fresh push.
10. Alternative warning window (the current [10, 40] value remains a placeholder).
11. Seeds, bootstrap repetitions, engine folds and tuning protocol.
12. The request-effect counterfactual and denominator definition.
13. Any deviations from this specification, with reasons.

No numerical values are invented or locked by this document.

## 13. Unresolved questions requiring [ENG] review

[ENG] should answer these before [CDX] implementation:

1. **Budget mechanics:** Can the existing ledger/token-bucket design reserve request and reply atomically while recording both packet charges exactly once? If not, specify the smallest compatible change.
2. **Event order:** Can replay enforce the same-cycle push → monitor decision → request/reply → one post-reply WARN/WAIT decision sequence without look-ahead?
3. **Predictor interface:** Does the current frozen predictor expose \(p_t\) at each observed cycle to the edge, with only transmitted values visible to the monitor?
4. **Decision-value estimation:** Can a compact development-only lookup/value table estimate WARN/WAIT/REQUEST values using monitor-observable state, without adding a second raw-sensor predictor? Identify sparsity and support risks.
5. **Alarm semantics:** Who receives the alarm in monitor-led and edge-issued policies? Is the alarm packet on the same budgeted link and charged identically?
6. **Initial state:** What initial token balance and first-report convention can be applied identically to every policy?
7. **Final-cycle semantics:** Does the replay expose the failure-cycle observation to the decision policy before the scorer records a missed warning? It must remain consistent with the existing first-warning scorer.
8. **Fair comparison:** Can fixed-age and decision-aware policies share exactly the same edge sender policy, packet encodings, folds, token-bucket settings and replay sequence?

[ENG] must distinguish technical blockers from recommendations. No implementation is authorised by this draft.

## 14. Proposed methodological decisions — not yet approved

The following are proposed for researcher approval after [ENG] review. They must not be appended to \`context/02_DECISIONS.md\` yet.

- **Proposed D-005:** Define the monitor's primary objective as minimising expected four-outcome warning loss subject to a shared token-bucket constraint. Do not add a separate byte-price penalty in the primary decision rule; the opportunity cost of bytes is represented by the reduced future feasible budget.
- **Proposed D-006:** Use a development-only decision-value/calibration layer over the frozen predictor's semantic outputs and monitor-observable history. It must not retrain or replace the frozen sensor predictor, and must not expose true RUL at runtime.
- **Proposed D-007:** Hold the edge sender policy fixed between fixed-age and decision-aware push–pull comparisons; vary only the monitor request-selection rule.

These are draft methodological proposals, not approved decisions.

## 15. Implementation handoff boundary

After [ENG] review and researcher approval, [CDX] may implement only the agreed requirements. Implementation must preserve the frozen predictor, warning windows, engine-level split-before-windowing, byte accounting and common packet encoding.

[CDX] must not choose loss weights, urgency profiles, sender thresholds, budget parameters, tie-breaking rules or event-order semantics independently. Those are research/preregistration decisions. Any ambiguity returns to [RES]/[ENG] rather than being silently resolved in code.

## 16. Acceptance criteria for v0.1

This specification is ready for approval only when:

- all four warning outcomes have explicit, nonzero penalties for premature, late and missed outcomes;
- the monitor's request value includes both information benefit and the opportunity cost of the request/reply tokens;
- the primary objective does not double-count byte cost;
- both agents' runtime observations exclude true RUL and future data;
- decision-value estimation is confined to development engines and uses monitor-observable inputs;
- fixed-age versus decision-aware comparisons differ only in monitor request selection;
- every message type and direction is charged exactly once under one shared budget;
- event ordering, alarm semantics and initial budget state are unambiguous;
- all numerical choices are preregistered before final held-out evaluation.

**Status at submission:** Draft prepared by [RES]. [ENG] review pending. [CDX] implementation not authorised.
