# Agentic Semantic Communication for Early Degradation Warnings in Industrial IoT: A Budgeted Push–Pull Study on NASA C-MAPSS

*MSc Thesis Proposal.*

## 1. Summary

This thesis studies a two-agent monitoring system in which an edge agent observes a degrading turbofan engine and a remote monitoring agent decides when to warn. Both agents can initiate communication: the edge can volunteer an update (push), and the monitor can request fresh evidence (pull). Every update, request, reply and alarm consumes a real byte allowance.

The thesis answers one question:

> **When does it pay for a remote monitor to ask an engine for fresh information before issuing a degradation warning?**

The experiment uses NASA's C-MAPSS FD001 turbofan dataset, a single frozen risk predictor, semantic risk messages, and a strong edge-only baseline. The predictor is held fixed so that any difference in outcomes is attributable to the communication policy rather than to prediction quality.

## 2. Background and Motivation

Industrial monitoring systems often separate where data is sensed from where decisions are made. Bandwidth, energy and latency limits mean that not every observation can be transmitted. Two ideas address this: sending *meaning* rather than raw data (semantic communication), and letting the communication decision depend on the *goal* of the receiver (goal-oriented communication).

In predictive maintenance, a useful warning is different from an accurate prediction. A warning that arrives too early wastes maintenance resources, and one that arrives too late is operationally useless. The timing of the first warning is therefore the quantity that matters, and communication policy directly shapes it.

## 3. Problem Statement

A remote monitor must issue an early warning for a degrading engine. The edge agent sees all local sensors and can estimate degradation risk. The monitor sees only what it has received, how old that information is, and how many bytes remain in its allowance.

The closest prior work is the integrated push–pull framework of Agheli, Pappas, Popovski and Kountouris (2025), who gave both sender and receiver control over communication and showed that combining the two can outperform either alone in their model. The two-agent architecture and the general benefit of push–pull therefore have prior art, and this thesis does not claim them.

The open question this thesis targets is narrower and harder to satisfy: **whether the benefit of receiver-initiated queries survives on noisy degradation trajectories, against a strong edge-only warning policy, when every request and reply consumes real bytes.**

## 4. Research Questions and Hypotheses

**Primary question.** When does a receiver-initiated request improve the proportion of engines warned in time, after accounting for bytes spent in both directions?

Supporting questions:

1. **RQ1.** How much timely-warning performance is already available from simple senders (periodic reporting, one-way event reporting, and an edge-issued alarm)?
2. **RQ2.** Does a decision-aware request policy outperform a fixed-age request policy at equal byte cost, or does any refresh mechanism work equally well?
3. **RQ3.** If the monitor holds information the edge lacks (for example, a different warning-urgency profile), does dialogue then earn its cost?
4. **RQ4.** What fraction of the agent's requests actually change its immediate decision?

Hypotheses (each can be falsified):

- **H1.** When both agents share one warning objective and the edge can afford one alarm packet, receiver queries do or do not change the share of timely warnings relative to an edge-issued alarm.
- **H2.** When the monitor holds a warning objective the edge does not know, decision-aware requests do or do not change timely warnings per byte relative to edge-only policies.
- **H3.** Decision-aware and fixed-age requests do or do not differ in timely warnings at matched byte budgets.

A negligible gain under H1, or the finding that a single configuration message lets the edge match the monitor, is a valid and informative result.

## 5. Literature and Research Gap

The review covers four bodies of work: turbofan prognostics and alarm policies, industrial event-triggered sensing, goal-oriented push–pull communication, and agentic industrial monitoring.

| Study | Contribution | Relevance to this thesis |
| --- | --- | --- |
| Saxena and Goebel (2008), NASA C-MAPSS | Simulated multiengine degradation data. FD001: 100 training and 100 test engines, one operating condition, high-pressure compressor degradation. | Tractable benchmark with a clear failure endpoint. Conclusions stay specific to simulated degradation in this setting. |
| Ramasso and Saxena (2014) | Review of prognostic approaches developed on C-MAPSS. | Prediction on C-MAPSS is mature. An established predictor is used, and effort goes to the communication experiment. |
| de Pater, Reijns and Mitici (2022) | Alarm-based maintenance scheduling for aircraft engines from imperfect remaining-useful-life predictions. | Accurate prediction and useful warning differ. Motivates scoring when the first warning arrives. |
| Gutierrez-Rojas et al. (2022) | Compared periodic, threshold and send-on-delta acquisition for fault detection on the Tennessee Eastman Process. | A well-tuned one-way sender can be highly competitive, so a strong edge-only baseline is required. |
| Stamatakis et al. (2024) | Semantics-aware active fault detection where a monitor pays to probe an IoT device using freshness and uncertainty. | "Request when the last packet is old" is an important comparator. |
| Agheli et al. (2025) | Integrated push–pull updates with sender and receiver control. | Closest communications paper. Provides the mechanism and the prior art to cite. |
| Almheiri et al. (2025) | Edge-AI turbofan prognostics with a CatBoost predictor on a Jetson device. | Precedent for edge-side health estimation. A software replay suffices here. |
| Fernández-Miguel et al. (2025) | Agentic predictive maintenance in ceramic manufacturing. | Agentic maintenance systems exist. This thesis isolates the value of letting the monitor act. |
| Charalambous et al. (2026) | Overview of goal-oriented communication in multi-agent systems. | Supplies vocabulary: semantic content is the meaning of the risk estimate, the goal is a timely warning under a byte constraint. |
| Nguyen et al. (2026), *Agentic4PDM* (preprint) | Agents choose follow-up measurements to resolve ambiguous evidence. | Agency through choosing the next observation. Treated as preprint evidence. |

**Research gap.** The reviewed literature establishes that remote monitors can request useful information, that event-triggered sensing can save transmissions, and that imperfect turbofan forecasts can support maintenance alarms. What remains unresolved in the sources located is how much additional timely-warning performance a receiver-initiated query buys on C-MAPSS FD001 after accounting for bytes in both directions, and compared with a sender that can recognize an alarming condition locally.

This is a targeted review of the closest evidence found. It supports the proposed comparison but is not an exhaustive worldwide novelty claim.

## 6. Why This Belongs in IT/IoT

The engine supplies the application and the data. The research object is the **distributed information system**: the edge and the monitor know different things, each can initiate communication, and sending a message changes what the other can decide. A stronger engine predictor would be a different contribution. In this experiment the predictor is fixed.

## 7. System Design

| Component | Specification |
| --- | --- |
| Edge agent | Observes local sensors, estimates degradation risk, and decides whether to volunteer an update. |
| Monitoring agent | Sees received messages, their age and its remaining budget. Chooses to warn, wait or request. |
| Semantic message | A compact estimate with a defined meaning, such as the probability of failure within the next 30 cycles, plus an identifier and measurement time. |
| Implementation | Software replay, one numerical risk model, two stateful agents, and a reproducible message log. |

### 7.1 The monitoring agent

At cycle *t*, the monitor holds the last received risk estimate, its age, recent message history, the active warning objective and the remaining allowance. It has three actions:

1. **Warn now.** Issue the first warning and record its time.
2. **Wait.** Keep the budget and reconsider at the next cycle.
3. **Request.** Spend bytes to obtain a fresh estimate, update its state, and reconsider.

**Decision policy.** Training engines are used to estimate how risk changes after a report of a given level and age. For each monitor state, the expected loss of warning now, waiting one cycle, or buying an update and then choosing is estimated, and the lowest-loss feasible action is selected. A lookup table or short-horizon calculation suffices. Estimates are learned on development engines, and decision costs are fixed before the final test. An age-only request rule is included as a comparator. This draws on active probing and goal-oriented update research.

**Demonstrable behavior.** Two engines may both have gone eight cycles without a message. For one, the last estimate was low and fresh information is unlikely to change the decision, so the monitor waits. For the other, the last estimate was near the warning boundary and past trajectories diverged there, so the monitor requests an update. The same message age leads to different actions, with an observable reason. This trace is a core thesis deliverable.

**Terminology note.** "Agentic" here means goal-directed software agents with local observations, state and a choice of actions. A language-model planner is unnecessary for this question. If the programme defines agentic AI as requiring an LLM, the terminology must be agreed with the supervisor before title registration.

## 8. Experimental Protocol

### 8.1 Data and splits

FD001 official training trajectories run to failure, while official test trajectories stop earlier and provide only the remaining useful life at the final observed cycle. A test engine that ends 45 cycles before failure never exposes a proposed 5–30-cycle warning window. Scoring it as a missed warning would penalize unseen data, and inventing the missing readings would create a different experiment.

| Decision | Protocol |
| --- | --- |
| Primary evaluation | Complete run-to-failure trajectories from the official training file. Split by **engine ID** before creating windows. Grouped outer cross-validation over the 100 engines gives one held-out outcome per engine. Separate engines inside each training fold are reserved for threshold and policy tuning. |
| Official test file | Secondary check on risk estimates at observed endpoints. For partial replays, report which portions of the warning window were observed and the eligible denominator. |
| Local predictor | One gradient-boosted tree classifier using trailing sensor means, slopes and current values, predicting failure within 30 cycles. Scaling, feature selection and calibration use development engines only. The predictor is frozen across all communication policies. |
| Leakage control | True remaining life and final lifetime may construct labels offline but are never visible to either agent. No percentage-of-lifetime features and no centered rolling windows. A cycle-count-only predictor is included as a sanity check on what the sensors add. |

### 8.2 Warning outcome definition

Lead time is the failure cycle minus the first warning cycle. Each engine falls into exactly one category:

- **Premature:** lead time above 30 cycles.
- **Timely:** lead time from 5 through 30 cycles.
- **Late:** lead time from 0 through 4 cycles.
- **Missed:** no warning issued.

The 5–30-cycle window is an experimental utility definition, not an operational maintenance requirement supplied by NASA. The comparison is repeated with an alternative window fixed before inspecting results.

### 8.3 Communication constraint

Each method receives the same allowance per fixed number of observed cycles, under the same burst rule. Budgets are never allocated from an engine's eventual lifetime. Serialized update, request, reply, alarm and configuration bytes are all counted. The thesis states explicitly whether totals represent application bytes or network traffic.

### 8.4 Experimental settings

1. **Reference setting (shared objective).** Both agents know one warning objective, and the edge has enough reserved bytes to send its first alarm. Tests whether receiver queries buy anything beyond that.
2. **Information-asymmetry setting.** Two predeclared warning-urgency profiles are run, with the active profile known only to the monitor. These are labeled as simulated operating assumptions.
3. **Fairness check.** A competing policy may send the profile to the edge once. If one short configuration message lets the edge issue equally good warnings, that is the cheaper design. The message is charged to its budget.

### 8.5 Policies compared

| Policy | Question it answers |
| --- | --- |
| Full reporting (risk packet every cycle) | How good are the fixed predictor and warning policy with unrestricted fresh evidence? |
| Periodic reporting (every *k* cycles) | What does regular sampling achieve for the same allowance? |
| One-way event reporting (push on sufficient change, tuned silence limit) | Can a well-designed sender avoid most traffic alone? |
| Edge-issued alarm (first local warning sent directly) | Is there any practical reason for the monitor to ask questions in the shared-objective setting? |
| Fixed-age push–pull (request after tuned silence) | Does the agent choose useful requests, or does any refresh work? |
| **Proposed decision-aware push–pull** | What is the incremental value of requesting evidence when it is expected to change the warning decision? |

Corresponding messages use the **same packet encoding** across policies, so differences cannot be confused with changes in message content. A separate raw-versus-risk comparison may be added to quantify the effect of semantic encoding.

### 8.6 Metrics and statistics

- **Primary:** number and proportion of engines with timely warnings at each byte allowance, with premature, late and missed counts reported separately.
- **Main figure:** timely warnings versus actual bytes per 100 engine cycles, one point per policy per allowance, with the other outcome counts alongside.
- **Agent diagnostic:** the fraction of requests that changed the monitor's immediate decision.
- **Statistics:** every policy is replayed on the same engines. Counts are reported with percentages, paired differences in timely warnings, and uncertainty intervals resampled by **engine**. Overlapping windows from one engine still yield one first-warning outcome.

## 9. Expected Contributions

1. A budgeted, byte-accurate evaluation of push–pull communication on noisy degradation trajectories, scored on first-warning timing.
2. A strong edge-only baseline suite that tests whether dialogue is needed at all.
3. A characterization of the conditions (shared versus asymmetric objectives, budget level) under which receiver initiative earns its cost, or evidence that a simple edge policy captures nearly all the benefit.
4. A small, inspectable decision-aware monitoring agent with traceable behavior.
5. A reproducible replay package and message log.

## 10. Risks and Mitigations

| Risk | Mitigation |
| --- | --- |
| The predictor gives weak warning lead time even with full reporting. | Checkpoint after the full-reporting reference. Fix the detector before building agents. |
| Receiver queries add nothing in the shared-objective setting. | Treated as a valid result under H1. The asymmetry setting tests when this changes. |
| Results are specific to simulated FD001. | Conclusions are stated as specific to this benchmark and degradation mode. |
| The 5–30-cycle window is arbitrary. | Alternative window fixed in advance and reported as sensitivity analysis. |
| "Agentic" is interpreted as requiring an LLM. | Agree terminology with the supervisor before title registration. |
| Hardware latency claims are expected. | Out of scope. Software replay only. Edge-AI precedent is cited instead. |

## 11. Scope

**In scope:** FD001, one frozen risk predictor, two stateful agents, byte-accounted software replay.

**Out of scope:** improving the engine predictor, other C-MAPSS subsets, hardware deployment, and language-model planners.

## 12. Work Plan

| Phase | Deliverable | Decision enabled |
| --- | --- | --- |
| 1 | FD001 loader, engine-level split, first-warning scorer, cycle-count sanity check | Can a complete engine be replayed and scored correctly? |
| 2 | Frozen risk predictor and full-reporting reference | Does the predictor give useful lead time with unrestricted communication? |
| 3 | Packet format, byte accounting, periodic reporting, event reporting, edge-issued alarms | How much is available from a simple sender? |
| 4 | Monitoring agent (warn, wait, request) and fixed-age comparator | Can cases be shown where a request changes a decision, and where waiting is preferable? |
| 5 | Locked budget comparisons, urgency-profile experiment, window sensitivity | Under which conditions does receiver initiative earn its cost? |
| 6 | Paired analysis, figures, reproducibility package, thesis writing, defense preparation | Can another researcher reproduce the principal table from the saved configuration? |

## 13. References

- Agheli, Pappas, Popovski and Kountouris (2025). Integrated push–pull updating for goal-oriented communication. IEEE.
- Almheiri et al. (2025). Edge AI for turbofan prognostics with a real-time emulator and CatBoost predictor. PHM Society Asia-Pacific.
- Charalambous et al. (2026). Toward goal-oriented communication in multi-agent systems: an overview. Aalto University.
- de Pater, Reijns and Mitici (2022). Alarm-based predictive maintenance scheduling for aircraft engines. TU Delft.
- Fernández-Miguel et al. (2025). Agentic predictive maintenance in ceramic manufacturing. *Applied Sciences*, 15(21).
- Gutierrez-Rojas et al. (2022). Improving fault detection in industrial processes by event-driven data acquisition. FIREMAN project.
- Nguyen et al. (2026). *Agentic4PDM*. arXiv preprint.
- Ramasso and Saxena (2014). Review of prognostics approaches on the C-MAPSS dataset. PHM Society.
- Saxena and Goebel (2008). C-MAPSS turbofan engine degradation simulation data set. NASA Open Data Portal.
- Saxena. Prognostics tutorial on performance metrics. PHM Society, 2010.
- Stamatakis et al. (2024). Semantics-aware active fault detection in IoT. IEEE.

*Bibliographic details should be verified against the original sources before submission.*
