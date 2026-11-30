# Multi-Agent System Specification

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Version:** 0.1  
**Status:** Architecture specification. Numerical policy parameters and final protocol settings remain subject to preregistration.

## 1. Purpose and research boundary

This document operationalises the thesis supervisor's clarification that **Agentic AI means autonomous multi-agent systems**. The proposed system contains two goal-directed software agents: an edge intelligence agent and a remote monitoring agent. Each has local observations, an internal state, an objective, an action set and an autonomous decision policy.

An LLM planner, generative model or reinforcement-learning controller is not required. The agents may use deterministic rules, lookup tables or short-horizon expected-loss calculations. Their policies are fixed for each evaluation run; their internal states may evolve as the engine is observed.

The research question remains:

> Under what conditions does autonomous, goal-directed push–pull communication improve timely degradation warnings under constrained communication budgets, compared with edge-only and fixed-age communication policies?

The specification does not change the frozen predictor, prediction horizon, warning windows, engine-level splitting, application-byte accounting or common packet-encoding principle.

## 2. System boundary and information separation

The experiment is a discrete-cycle software replay of one complete run-to-failure engine at a time.

- The **edge agent** observes the current sensor measurements and can compute the current risk estimate using the single frozen predictor.
- The **monitoring agent** observes only semantic messages delivered to it, their measurement times, its message history, its warning objective and the available communication resource state.
- The monitoring agent does not directly observe raw sensor measurements or the edge agent's private state.
- The edge agent does not observe the monitor's private warning-urgency profile in the information-asymmetry setting.
- True RUL, final engine lifetime and the eventual failure cycle are available only to offline label construction and outcome scoring. They are never agent inputs.
- A shared communication ledger and token bucket enforce the system-wide allowance. There are not separate, independently replenished allowances for the two agents. Every transmitted packet in either direction is charged once.

The replay does not model physical hardware, network latency, packet loss or energy consumption. Results therefore concern application-level communication costs and warning outcomes, not deployed network performance.

## 3. Formal agent model

For agent \(i\), define:

\[
A_i=(O_i,S_i,G_i,\mathcal{A}_i,\pi_i,B_t)
\]

where:

- \(O_i\): information observable to the agent;
- \(S_i\): its internal state;
- \(G_i\): its operational objective;
- \(\mathcal{A}_i\): its available actions;
- \(\pi_i\): its decision policy;
- \(B_t\): the current shared communication-resource state.

The runtime enforces message delivery and budget constraints. It does not choose an agent's substantive action. Each agent selects its action from its own observation and state using its own policy.

The agents have complementary local objectives under a common system-level goal: obtain a useful warning while controlling communication expenditure.

## 4. Edge Intelligence Agent

### 4.1 Role

The edge agent is responsible for local sensing, risk estimation and sender-side communication decisions.

### 4.2 Observations

At cycle \(t\), its permitted observations are:

- current sensor vector \(x_t\);
- current risk estimate \(p_t=P(\text{failure within 30 cycles}\mid\text{permitted trailing features})\);
- incoming request messages;
- shared communication-resource feasibility and balance.

It must not observe true RUL, final lifetime, future sensor values or the held-out outcome.

### 4.3 Internal state

The edge state may contain:

- recent locally computed risk estimates;
- recent risk changes;
- last push cycle and last transmitted measurement time;
- request/reply history;
- current shared-budget state.

The state is local to the edge agent. It is not automatically exposed to the monitor.

### 4.4 Objective

The edge agent seeks to preserve useful, sufficiently fresh degradation information at the monitor while limiting outgoing communication expenditure.

In the information-asymmetry setting, the edge does not know the monitor's private urgency profile. It must not infer or learn that profile from request timing in the primary controlled comparison.

### 4.5 Actions

- **PUSH:** transmit a semantic risk update.
- **WAIT:** retain the current local state and continue observing.
- **RESPOND:** return a fresh semantic risk estimate after a valid monitor request, provided the communication transaction is feasible under the shared allowance.
- **ISSUE_ALARM:** available only in the separate edge-issued-alarm baseline; it is not an action of the proposed monitor-led push–pull policy.

### 4.6 Sender policy control

The edge-side push policy must be held identical when comparing fixed-age and decision-aware push–pull. This isolates the effect of the monitor's request-selection strategy.

The sender policy may use a predeclared risk-change trigger and/or maximum-silence rule. Its parameters are selected using permitted development engines and frozen before evaluation on the corresponding held-out engine. No online policy-parameter learning is performed on held-out engines.

## 5. Remote Monitoring Agent

### 5.1 Role

The monitoring agent is responsible for deciding when to warn, when to wait and when fresh information is worth requesting.

### 5.2 Observations

Its permitted observations are:

- latest received semantic risk estimate and its measurement cycle;
- age of the latest available information;
- received-message history;
- its active warning-urgency profile;
- current shared communication-resource state.

It does not observe raw sensor values or the edge agent's untransmitted risk estimates.

### 5.3 Internal state

The monitor state may contain:

- latest received risk estimate;
- age of that estimate;
- recent received risk history and message sequence;
- active warning-urgency profile;
- prior monitor actions and request history;
- current shared-budget state;
- whether a first warning has already been issued.

### 5.4 Objective

The monitor seeks to minimise expected warning loss and communication cost. Its warning objective is represented by a predeclared profile \(\theta_M\), which specifies the relative costs of premature, timely, late and missed outcomes.

The two urgency profiles in the information-asymmetry experiment are simulated operating assumptions. Their values and interpretation must be fixed before final evaluation.

### 5.5 Actions

- **WARN:** issue the first operational warning. The warning event and its alarm packet are recorded and charged under the common accounting rule.
- **WAIT:** retain the available information and reconsider at a later observed cycle.
- **REQUEST:** spend communication resources to request a fresh semantic risk estimate from the edge.

After a successful reply, the monitor updates its state and re-evaluates whether to warn or wait. It does not receive raw sensor data in response to a request.

### 5.6 Decision-aware policy

The decision-aware monitor selects the feasible action with the lowest estimated expected total loss:

\[
a_t^*=\arg\min_{a\in\mathcal{F}_t}
\left[
\mathbb{E}\{\ell_{\theta_M}(Y)\mid S_{M,t},a\}
+\lambda_B C_B(a)
\right]
\]

where:

- \(\mathcal{F}_t\) is the set of feasible actions under the current resource state;
- \(Y\) is the eventual first-warning outcome: premature, timely, late or missed;
- \(\ell_{\theta_M}\) is the predeclared outcome-loss function for the active urgency profile;
- \(C_B(a)\) is the application-byte cost attributable to the action;
- \(\lambda_B\) is the predeclared byte-cost weight.

For a request, the communication cost includes both the request and its reply. The value of requesting is evaluated through the expected post-reply decision, not merely through the probability that a packet is stale.

The loss weights, byte-cost weight, estimation method and any lookup-table discretisation are not numerically fixed in this document. They must be specified in the experiment preregistration. The loss function must account for all four scored outcomes; it must not omit missed warnings.

Expected outcome estimates and policy parameters may be learned or selected only using the permitted training/development engines within the evaluation protocol. Held-out engines are not used for fitting, calibration or policy tuning.

## 6. Interaction and message protocol

### 6.1 Semantic message meaning

The principal semantic payload represents the edge agent's estimated probability of failure within the frozen 30-cycle prediction horizon. A risk update identifies the engine and the cycle at which the estimate was computed.

The message communicates task-relevant risk information; it does not transmit the raw sensor vector.

### 6.2 Message types

| Message | Direction | Meaning | Accounting |
|---|---|---|---|
| Risk update / push | Edge to monitor | Current semantic risk estimate | Charge once |
| Request | Monitor to edge | Request for a fresh risk estimate | Charge once |
| Reply | Edge to monitor | Fresh semantic risk estimate | Charge once |
| Alarm | Warning origin to warning endpoint | Operational warning event | Charge once |
| Configuration | Monitor/controller to edge | Optional disclosure of the active objective profile in the fairness check | Charge once |

The exact serialized field layout and byte sizes are not established by this architecture document. Existing values in the default configuration are placeholders until justified and locked.

### 6.3 Shared resource rule

A single system-wide token bucket governs all communication. Pushes, requests, replies, alarms and configuration messages consume the same allowance and burst capacity. Both directions are included. A packet must never be omitted from the ledger or charged twice.

**Proposed feasibility rule for preregistration:** a monitor request should be considered feasible only when the shared resource can fund both the request and its expected reply. This prevents a request from being counted as a successful information acquisition when the reply cannot be paid for. The implementation must enforce this consistently.

A successful request–reply exchange is treated as an immediate software-replay interaction. Physical transmission delay is outside scope. The replay implementation must define and test the within-cycle event ordering before final experiments. At most one request–reply transaction should be processed per monitor decision step; after the reply, the monitor re-evaluates once.

### 6.4 Warning event

The scored warning is the first operational warning delivered by a policy. In monitor-led policies, the monitor originates the alarm. In the edge-issued-alarm baseline, the edge originates it. The same alarm-message definition and byte-accounting rule apply. The first-warning cycle is used by the existing per-engine scorer.

## 7. Experimental settings and controls

### Setting 1 — Shared objective

Both agents know the same warning objective. This tests whether receiver-initiated requests add value when the edge can act with the relevant objective information and can issue an alarm.

### Setting 2 — Information asymmetry

The monitor knows which of two predeclared urgency profiles is active; the edge does not. The edge-side push policy remains fixed and does not infer the hidden profile. This isolates the value of the monitor's private objective information and its ability to request fresh evidence.

### Setting 3 — Configuration fairness check

A competing edge-side policy receives the active profile through a configuration message. That message is charged. This tests whether one-time disclosure is sufficient to let an edge-only policy achieve comparable performance more cheaply than ongoing dialogue.

### Required controlled comparison

For fixed-age versus decision-aware push–pull:

- use the same frozen predictor;
- use the same edge-side sender policy;
- use the same packet encoding;
- use the same warning window and engine splits;
- use the same shared byte allowance and burst rule;
- vary only the monitor's request-selection policy.

This is necessary to attribute any performance difference to decision-aware request selection.

Full reporting is an information-rich predictive reference. If it exceeds the constrained budget grid, report its actual byte use as a reference rather than presenting it as a budget-matched competitor.

## 8. Decision trace and agent diagnostics

Every substantive agent decision must be logged with sufficient information to reproduce it.

For the edge agent, log:

- cycle and engine identifier;
- current risk estimate;
- relevant local state;
- available budget;
- selected action;
- message type and charged bytes, if any;
- machine-readable reason code.

For the monitor, log:

- cycle and engine identifier;
- latest received risk and information age;
- active urgency profile;
- available budget and feasible actions;
- estimated expected loss for each feasible action;
- selected action;
- request/reply costs, if applicable;
- machine-readable reason code.

Human-readable explanations may be generated from these recorded fields, but must not replace the underlying numerical trace.

### Request decision-change diagnostic

A request counts as having changed the immediate operational decision only if the monitor's post-reply choice between WARN and WAIT differs from a no-reply counterfactual evaluated at the same cycle, with the same urgency profile and the same post-transaction remaining budget. This controls for the fact that the request itself consumes bytes and isolates the decision effect of the returned information.

The exact implementation of this counterfactual must be tested before the diagnostic is reported.

## 9. Evaluation and leakage controls

The primary outcome remains one first-warning category per engine under the frozen primary window. Timely-warning counts and rates are reported with premature, late and missed outcomes and actual bytes per 100 observed cycles.

All policies are replayed on the same held-out engines. Paired differences and uncertainty intervals are calculated at engine level, with bootstrap resampling by engine. Overlapping windows are not independent experimental units.

The agents must never receive true RUL, final lifetime, future observations or the held-out failure cycle. Trailing-only features and engine-level splitting before window generation remain mandatory. Agent state may evolve during a held-out engine's replay, but policy parameters must not be fitted or tuned on that engine.

## 10. Parameters still requiring preregistration

The following are intentionally not invented or frozen by this document:

1. Numerical premature, late and missed outcome costs for each urgency profile.
2. Byte-cost weight used by the decision-aware monitor.
3. Exact definitions and values of the two urgency profiles.
4. Edge-side trigger, threshold and maximum-silence parameters.
5. Exact serialized packet schema and justified application-byte sizes.
6. Budget grid and burst-cap values.
7. Alternative warning window.
8. Random seeds and bootstrap repetition count.
9. Exact within-cycle event ordering and request/reply feasibility implementation.
10. The counterfactual implementation for the request decision-change diagnostic.

These must be resolved using the development protocol and locked in experiments/PREREG.md before final held-out evaluation. Placeholder values in configs/default.yaml are not evidence that these parameters have been justified.

## 11. Frozen-choice preservation

This specification does not authorise changes to:

- the single frozen gradient-boosted predictor and its 30-cycle target;
- the primary 5–30-cycle outcome window or the requirement to predeclare its sensitivity alternative;
- engine-level splitting before window generation;
- application-level byte accounting in both directions;
- identical packet encoding across policies;
- FD001 as the primary dataset and the existing treatment of censored official test trajectories.

Any proposed change to these choices requires an explicit warning and an approved decision-log entry before implementation.

## 12. Scope limitations

The study evaluates autonomous software agents in a controlled FD001 replay. It does not establish hardware feasibility, real network latency, energy savings, generalisation to other C-MAPSS subsets or industrial fleets, superiority of semantic packets over raw-sensor transmission, or superiority of LLM-based agents. Those claims require separate experiments.
