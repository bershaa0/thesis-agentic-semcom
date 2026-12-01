# [ENG] Engineering Review — Agent Decision Models v0.1

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Specification reviewed:** proposal/agent_decision_models_v0.1.md  
**Architecture reviewed:** proposal/multi_agent_system_spec.md  
**Handoff received:** handoffs/RES_to_ENG_agent_decision_models_v0.1.md  
**Reviewer:** [ENG] Engineering & Experiments  
**Implementation authority:** [CDX] Codex, after approval only  
**Review baseline:** main at 26f3bfcfbfd9d0fc5332ad3088415923e096de5a  
**Review date:** 2026-11-30  
**Status:** Engineering review completed; RES/researcher decisions outstanding; implementation not authorised.

---

## 1. Executive engineering assessment

### 1.1 Overall conclusion

The proposed two-agent push–pull replay is **implementable in principle**, and its main event sequence can be represented in a deterministic, cycle-by-cycle software replay without exposing future observations or true RUL to either runtime agent.

However, the current repository does not yet implement the agent architecture. The only substantive runtime components are a basic packet dataclass, a byte ledger, a token bucket, the first-warning scorer and engine-level splitting. The predictor, monitor, policies and replay engine are still placeholders. There is no message serializer, transaction manager, decision-value estimator or decision trace implementation.

The specification is therefore **not ready for implementation as written**. There are several resolvable engineering details, but four material questions must return to [RES] and the researcher:

1. What exactly is the estimand and continuation-policy convention used to train the decision-value table?
2. What is the approved relationship between the shared hard budget and the earlier byte-price term in multi_agent_system_spec.md?
3. Does a request reply reset the edge sender's push reference state, and is that interaction part of the treatment being evaluated?
4. What is the alarm endpoint and communication path, and is that path inside the shared budget?

The development-only decision-value table is not inherently incompatible with the frozen-predictor design. It can be a monitor-side action-value estimator over semantic histories, rather than a second raw-sensor prognostic model. But the current proposal does not yet define enough of its training target, continuation policy, validation, sparse-state fallback or uncertainty treatment to produce a reproducible estimator.

The shared budget can also be implemented, but the existing ByteLedger and TokenBucket are independent objects. They do not currently provide atomic request/reply reservation, single-source accounting, transaction identifiers, or a proof that every charged packet corresponds to a budget debit exactly once.

### 1.2 Repository verification and scope

The repository HEAD was independently checked through the Git reference and is:

- Branch: main
- HEAD: 26f3bfcfbfd9d0fc5332ad3088415923e096de5a
- The reported RES commit 26f3bfc is correct.
- The connected GitHub account has repository push permission.

The following requested documents were inspected: the v0.1 decision model, the earlier multi-agent architecture, the RES-to-ENG handoff, context files 00–02, default.yaml and PREREG.md.

The following implementation and test files were inspected: messages.py, agent.py, policies.py, replay.py, scoring.py, predictor.py, data.py, test_budget.py, test_scoring.py and test_splits.py.

This is a source-level review. The repository test suite was not executed in this review environment. Eight test functions are present across the three inspected test modules; their existence is not evidence that the current branch passes them.

### 1.3 Current implementation inventory

| Component | Current repository state | Engineering assessment |
|---|---|---|
| Packet representation | Packet dataclass with kind, engine_id, cycle and optional risk | Partial; no direction, IDs, serializer or delivery metadata |
| Byte ledger | Per-kind byte totals and observed-cycle counter | Partial; no transaction linkage or budget enforcement |
| Token bucket | Refill, cap, affordability check and single spend | Partial; no initial-balance configuration or atomic multi-packet transaction |
| Edge agent | No implementation | Not implemented |
| Monitor agent | decide(state) raises NotImplementedError | Not implemented |
| Policy layer | Base Policy.step placeholder | Not implemented |
| Replay engine | replay_engine signature only; raises NotImplementedError | Not implemented |
| Predictor | Feature/predictor function stubs | Not implemented |
| First-warning scorer | Four outcomes and boundary handling | Implemented |
| Engine-level folds | Deterministic grouped engine splitting | Implemented |
| Decision-value table | Mathematical description only | Not implemented |
| Common packet encoding | Not present as a serializer | Not implemented |
| Decision/event trace | Described in proposal, no implementation | Not implemented |

The current default configuration contains placeholder packet sizes and a budget grid. Those values must not be treated as approved or scientifically justified parameters.

---

## 2. Classification summary

Each finding below has exactly one primary classification.

- **FEASIBLE AS WRITTEN** — implementable without clarification.
- **FEASIBLE WITH CLARIFICATION** — implementable after the specified contract is fixed.
- **NOT FEASIBLE** — the current formulation cannot be implemented as stated; the smallest compatible alternative is given.
- **RESEARCH DECISION REQUIRED** — the question changes the scientific estimand, experimental treatment or preregistered protocol and must return to [RES].

| ID | Component / finding | Classification |
|---|---|---|
| E01 | One shared token bucket per engine replay | FEASIBLE WITH CLARIFICATION |
| E02 | Refill and burst-cap mechanics | FEASIBLE WITH CLARIFICATION |
| E03 | Atomic request/reply reservation and exactly-once accounting | FEASIBLE WITH CLARIFICATION |
| E04 | Current ledger/bucket implementation as a complete budget manager | NOT FEASIBLE |
| E05 | Same-cycle push → monitor → request/reply → re-evaluation | FEASIBLE WITH CLARIFICATION |
| E06 | Current-cycle reply using p_t already computed from X_t | FEASIBLE AS WRITTEN |
| E07 | Request after a same-cycle fresh push | RESEARCH DECISION REQUIRED |
| E08 | Four-outcome first-warning classification, including lead time zero | FEASIBLE AS WRITTEN |
| E09 | Alarm endpoint, route and budget membership | RESEARCH DECISION REQUIRED |
| E10 | Development-only decision-value table as a semantic action-value layer | FEASIBLE WITH CLARIFICATION |
| E11 | Current decision-value table specification as a reproducible estimator | NOT FEASIBLE |
| E12 | Use of true RUL/failure time as development-only offline labels | FEASIBLE AS WRITTEN |
| E13 | Sparse/unseen-state fallback and uncertainty policy | RESEARCH DECISION REQUIRED |
| E14 | Fixed-age versus decision-aware fairness controls | FEASIBLE WITH CLARIFICATION |
| E15 | Request replies resetting sender push state in that comparison | RESEARCH DECISION REQUIRED |
| E16 | Existing agent interfaces and replay architecture | NOT FEASIBLE |
| E17 | First-warning scorer integration | FEASIBLE WITH CLARIFICATION |
| E18 | Minimum event logging and reproducibility trace | FEASIBLE WITH CLARIFICATION |
| E19 | Initial state, first report and pending push semantics | FEASIBLE WITH CLARIFICATION |
| E20 | Failure-cycle termination and warning handling | FEASIBLE WITH CLARIFICATION |
| E21 | Existing source-level test coverage as validation of v0.1 agents | NOT FEASIBLE |
| E22 | Constrained expected-loss objective versus prior byte-price objective | RESEARCH DECISION REQUIRED |

Detailed findings follow.

---

## 3. Review of the eight technical areas

## A. Decision-value estimation

### A1. Can the proposed table estimate WARN, WAIT and REQUEST consequences?

**Classification: FEASIBLE WITH CLARIFICATION.**

A development-only table can estimate action values, but not merely by storing average losses against a few risk/age bins without a defined target-generation procedure.

At runtime, the monitor is allowed to condition its decision on variables it actually observes:

- latest delivered risk estimate, or an explicit no-message state;
- measurement timestamp of that estimate;
- age of the latest estimate;
- recent changes among received risk estimates;
- monitor action and message history, to the extent declared in the state abstraction;
- active urgency profile;
- current shared-budget state and relevant feasibility information.

It must not use raw sensors, untransmitted edge risk values, true RUL, eventual failure cycle, future observations or held-out labels.

The table's outputs must be sufficient to evaluate the expected terminal warning loss of each feasible action. The proposal currently uses qP, qT and qL for WARN, a continuation value for WAIT, and an expectation over the fresh reply for REQUEST. The table therefore needs a defined mapping from the monitor-observable state to these action values, not just a generic risk-to-warning threshold.

### A2. Development-only training data and target construction

A defensible training procedure is possible using the development engines and the already-frozen predictor:

1. Split engines first, using the existing outer engine folds.
2. Fit the single frozen sensor predictor using only the permitted training engines in that fold.
3. Generate its cycle-by-cycle risk outputs for development trajectories. The same fitted predictor and outputs are then used for every communication policy in that fold.
4. Replay development trajectories to construct monitor-observable histories, including states with no received message, stale messages, recent risk changes and different budget levels.
5. For each sampled state, generate offline counterfactual branches for WARN, WAIT and REQUEST.
6. For WARN, the eventual first-warning category is directly determined by warning cycle and the offline failure cycle under the unchanged scoring window.
7. For WAIT and REQUEST, continue the branch under a **fixed, declared continuation policy** until the first warning or failure. For REQUEST, the branch receives the current-cycle p_t as the reply before continuation.
8. Convert each branch's terminal outcome to the four-outcome loss or, preferably as an engineering representation, retain the four-outcome frequencies and apply the approved profile loss vector when making the decision.
9. Fit/select the table using training engines only. Use tune engines for any declared smoothing, binning or policy selection. Do not use the outer held-out engines for any fitting, calibration or fallback selection.

The use of the development trajectory to generate counterfactual labels is offline supervision. It does not mean that the runtime monitor receives the failure cycle or future trajectory.

The continuation policy is essential. The value of WAIT or REQUEST is not uniquely defined by the immediate action alone; it depends on what the monitor does later. Without a fixed continuation policy or a fully specified finite-horizon dynamic-programming procedure, the target values are underdetermined.

The specification says the table targets eventual four-outcome losses under candidate actions followed by a fixed declared continuation policy, but it does not identify that policy, its parameters or whether the same continuation is used for all branches. This must be resolved before implementation.

### A3. REQUEST value and reply distribution

The pre-request value Q_request requires an expectation over the reply that would be returned from the current edge observation. There are two technically possible ways to estimate it:

- Directly estimate Q_request from development-engine request branches, using the monitor-observable pre-request state as the table key. This avoids creating a separate model of the reply distribution.
- Estimate the conditional distribution of the current reply risk given the monitor history, then evaluate the post-reply action values over that distribution.

The first approach is the smaller and cleaner implementation. It makes the decision-value table an action-value estimator rather than a second model of edge risk. At runtime, after a real request, the actual p_t reply is observed and the monitor evaluates WARN versus WAIT from the updated semantic state.

The second approach introduces an additional conditional prediction component and additional calibration requirements. It is not necessary for v0.1 unless [RES] has a specific scientific reason to model the reply distribution explicitly.

The table must not be trained with future sensor values as input features. Offline counterfactual construction may use the known development trajectory to generate targets, but the state key must contain only monitor-observable information available at the corresponding decision point.

### A4. Does this violate the frozen-predictor architecture?

**Classification: FEASIBLE WITH CLARIFICATION.**

Not necessarily. There is an important distinction:

- The frozen predictor estimates sensor-based failure risk at the edge from trailing sensor features.
- The monitor-side decision-value estimator maps received semantic histories and resource state to expected consequences of actions.

The latter is a policy/value or outcome-calibration layer, not a second raw-sensor prognostic model, provided that it:
- receives only monitor-observable semantic state;
- does not receive raw sensor features;
- does not replace, retrain or recalibrate the frozen predictor using held-out data;
- is fitted only on development engines;
- is fixed before the corresponding held-out replay.

However, it is still a learned statistical estimator that predicts action consequences. If the approved research meaning of “one frozen predictor” excludes all learned downstream value estimators, that is a scientific-scope question and must return to [RES]. The current documents explicitly prohibit a second raw-sensor prognostic model, but they do not fully define whether a semantic action-value model is permitted. The researcher should approve that distinction explicitly.

### A5. Sparse states, uncertainty and unseen states

The current proposal acknowledges sparse cells but does not define the response. A table must not silently return zero loss, choose an arbitrary action or extrapolate from an unsupported state.

Minimum requirements:

- Record support count for every state/action/profile estimate.
- Record the number of distinct development engines contributing to each estimate, not just the number of cycle rows. Cycles from the same engine are correlated and are not independent experimental units.
- Report uncertainty for estimated action values. Resampling or uncertainty calculation should respect engine-level clustering.
- Define a deterministic hierarchy for sparse cells, such as a preregistered coarser parent state or fixed smoothing rule.
- Define an explicit unsupported-state behaviour when no acceptable parent estimate exists.
- Record whether a selected value is exact-cell, pooled, smoothed or fallback.
- Do not use held-out outcomes to decide which bins to merge or which fallback is best.

The precise minimum support, bin boundaries, smoothing method, uncertainty threshold and unsupported-state action are not engineering defaults. They change the monitor's policy and must be fixed by [RES]/the researcher.

**Classification: RESEARCH DECISION REQUIRED** for the sparse/unseen-state policy and its preregistered numerical settings.

### A6. Estimator interface requirements

The estimator should expose a deterministic interface conceptually equivalent to:

- Input: monitor-observable state, profile identifier, budget state and action-feasibility mask.
- Output: Q_WARN, Q_WAIT and Q_REQUEST estimates; uncertainty/support metadata; state-bin identifier; estimator version.
- Post-reply input: updated monitor-observable state containing the received current-cycle risk estimate.
- Post-reply output: Q_WARN and Q_WAIT only; REQUEST is disabled for the remainder of that cycle.

The estimator must be read-only at held-out runtime. It must not update parameters from held-out engine outcomes.

---

## B. Shared communication budget

### B1. One shared token bucket per engine

**Classification: FEASIBLE WITH CLARIFICATION.**

The mathematical design is straightforward: instantiate one budget manager for each engine replay, shared by both agents and all message types. Do not create an edge bucket and a monitor bucket. Reset the manager independently for each engine using the same approved initial state.

The existing replay signature accepts one ledger and one bucket, which is directionally compatible, but there is no manager ensuring that all policies use the same instances or that both objects remain synchronised.

### B2. What currently exists

In messages.py:

- ByteLedger tracks bytes by kind and an observed-cycle counter.
- TokenBucket accrues rate/100 on tick, caps at burst_cap, checks affordability and spends one supplied amount.
- ByteLedger.charge(kind) increments a message-kind total independently of TokenBucket.spend(nbytes).
- Packet has no direction, unique message ID or transaction ID.

This is a useful scaffold, not a complete shared budget implementation.

### B3. Atomic request/reply transaction

**Classification: FEASIBLE WITH CLARIFICATION.**

The current implementation does not support atomic reservation. It only supports one spend amount at a time. The request and reply must be treated as one all-or-nothing transaction for feasibility:

1. Determine the configured request and reply sizes from the common message schema.
2. Calculate the combined reservation cost.
3. Check affordability against the current shared balance.
4. If unaffordable, commit neither packet and do not deliver a reply.
5. If affordable, commit the combined budget debit exactly once.
6. Record one request packet and one reply packet separately in the byte ledger, each exactly once.
7. Associate both records with one transaction ID and the same request/reply correlation ID.
8. Update the agents' state only after the transaction has been successfully committed and the reply delivered.

The manager should validate packet types and costs before committing. A failure during validation must leave both the balance and ledger unchanged. The in-process, zero-latency replay should not create a state where the request is charged but the reply is silently omitted.

This is an atomic software transaction, not a claim about physical network delivery. Packet loss and physical transmission failure remain out of scope. An unexpected internal exception should fail the replay loudly rather than silently produce partial accounting.

### B4. Refill, burst and no-negative-balance invariants

The proposed refill order is implementable: at the beginning of each observed cycle, accrue the per-cycle allowance and cap the result at B_max, then process that cycle's communication events.

The implementation contract must enforce:

- Exactly one refill per observed cycle.
- No refill based on eventual lifetime or future cycle count.
- One shared balance across push, request, reply, alarm and configuration traffic.
- Balance never below zero and never above the burst cap.
- A packet or transaction is committed only if its full cost is affordable.
- A request/reply pair is tested against its combined cost.
- The ledger and bucket use the same packet-cost source.
- The ledger total equals the sum of all committed packet costs.
- The balance recurrence can be reconstructed from initial balance, refill events, cap events and committed packet debits.
- Each engine starts with the same preregistered initial state; no balance carries between engines.

The current TokenBucket uses floating-point levels. The proposal leaves fractional-token handling open. Because application packets have integer byte costs while the accrual rate can be fractional, this must be resolved. Exact rational accounting or another preregistered deterministic convention is preferable to ad hoc rounding. Do not silently round tokens in the implementation.

### B5. Initial balance and first-cycle accounting

The current TokenBucket constructor hardcodes level = 0.0. There is no configurable B0 argument. The draft identifies B0 and first-cycle refill ordering as unresolved. These are not cosmetic details: they determine whether the first push, request/reply or alarm can be sent.

The default configuration currently does not specify B0. The value and the order “initialise → first-cycle refill → first action” must be approved and used identically across all policies.

### B6. Budget manager recommendation

Use a single SharedBudgetManager that owns both the token balance and byte ledger. Agents must not call TokenBucket.spend and ByteLedger.charge independently.

Required conceptual operations:

- begin_cycle(engine_id, cycle): perform one refill and return the resulting balance;
- can_commit(packet_or_transaction): return feasibility without changing state;
- commit_packet(packet): atomically debit and ledger one packet;
- commit_transaction(request, reply): atomically debit combined cost and ledger both packet records;
- snapshot(): return balance, cumulative debits, per-kind totals and cycle count.

No application-byte definition or packet size is changed by this recommendation. The manager consumes sizes from the approved common packet schema/configuration.

---

## C. Same-cycle request/reply

### C1. Is the sequence implementable without look-ahead?

**Classification: FEASIBLE WITH CLARIFICATION.**

Yes, under the stated software-replay assumption of immediate, reliable in-process delivery and zero physical latency.

The sequence is causal if p_t is computed from X_t before the monitor makes its request decision. The request reply must contain that same current-cycle p_t, not p_(t+1), a future sensor vector or a risk estimate computed from future observations.

The edge already has p_t after its perception step. The monitor does not see p_t unless a push or reply is delivered. A request causes the edge to reveal the current value; this is a legitimate same-cycle information acquisition in the declared simulation boundary.

### C2. Exact required ordering

For one cycle t:

1. Start cycle and refill the shared bucket once.
2. Edge receives only current X_t and permitted trailing history.
3. Frozen predictor computes p_t.
4. Edge updates its local state and evaluates the push trigger.
5. If a push is selected and affordable, commit and deliver the push; update monitor history.
6. Monitor evaluates its current state, including any delivered push and post-push balance.
7. If WARN is selected and affordable, commit/deliver the alarm and record the first warning.
8. If REQUEST is selected, atomically reserve and charge request plus reply; deliver request to edge; edge returns current p_t; deliver reply; update monitor state.
9. Monitor evaluates WARN versus WAIT exactly once using the post-reply state and remaining balance.
10. If WARN is selected and affordable, commit/deliver alarm and record the first warning. Otherwise WAIT.
11. After the cycle's actions, if this was the failure cycle and no warning was delivered, record MISSED and terminate. Otherwise advance to t+1.

A monitor cannot make an initial decision and then request, receive a reply and recursively request again. At most one request/reply transaction is allowed per monitor decision step, and there is exactly one post-reply WARN/WAIT decision.

### C3. Same-cycle push and request redundancy

If a fresh risk push has already been delivered in cycle t, the monitor has current-cycle p_t. A request in the same cycle would return the same information and consume additional bytes without adding information.

The value estimator should normally assign no positive information value to such a request, but relying on an estimated value to prevent a redundant transaction is weaker than an explicit protocol rule.

The specification itself asks whether REQUEST should be disabled after a same-cycle fresh push. This changes the feasible action set and request count; it is therefore not silently resolved here.

**Classification: RESEARCH DECISION REQUIRED.** [RES] should decide whether REQUEST is explicitly masked after a current-cycle push. If not masked, the decision trace must expose that redundant requests were technically available.

### C4. Race conditions and state-update order

There is no inherent concurrency race in a sequential deterministic replay. The implementation must nevertheless define event sequence numbers and ensure:

- The push is committed before the monitor evaluates the cycle.
- The request is committed before the reply is delivered.
- The reply uses p_t already computed at edge perception.
- The monitor updates its received history before post-reply evaluation.
- The alarm is committed before the warning event is recorded as delivered.
- A first warning makes the scored warning state absorbing.
- No agent action is processed after terminal failure.

The request/reply is a synchronous function call in this simulation. It must not be represented as a future-cycle message queue unless the study is redesigned to include latency.

---

## D. Warning and alarm semantics

### D1. First-warning scoring

**Classification: FEASIBLE AS WRITTEN.**

scoring.py already defines PREMATURE, TIMELY, LATE and MISSED. Its boundaries match the v0.1 mathematical definition:

- lead > 30: premature;
- lead 5–30 inclusive: timely;
- lead 0–4 inclusive: late;
- no warning: missed.

A warning at the failure cycle has lead zero and is classified as LATE. A warning after the failure cycle raises ValueError. These semantics must not be changed.

The first-warning cycle is the only cycle passed to the existing scorer. Later warnings do not replace the first warning. The replay should stop after the failure-cycle decision/terminal check.

### D2. Warning origin and destination

**Classification: RESEARCH DECISION REQUIRED.**

The architecture states:
- monitor-led policy: monitor originates the alarm;
- edge-issued-alarm baseline: edge originates the alarm.

The destination is not sufficiently defined. It may be an operator/maintenance endpoint, an alarm sink, or an agent endpoint. The monitor should not be described as sending an alarm to the edge unless that is actually the intended protocol.

This matters because the alarm is said to consume the shared edge-monitor budget, while an operational alarm may travel to an external endpoint. The system boundary and direction must be explicit.

[RES] must define:
- sender for each policy;
- receiver/endpoint for each policy;
- whether the alarm uses the same abstract budgeted communication channel;
- whether it is charged once as an alarm packet;
- whether the warning is considered issued only after successful alarm delivery.

The smallest consistent software model is to represent the alarm as an explicitly directed packet from the warning origin to a declared warning endpoint, charge it once against the shared system budget if the approved boundary includes it, and record the first warning only after successful delivery. This is a technical representation, not a decision about the study's network boundary.

### D3. Alarm affordability

If WARN requires an alarm packet, WARN is not feasible when the alarm cannot be funded. The monitor must not record a warning event merely because its policy selected WARN. The action decision and successful warning delivery are separate events.

If the alarm is unaffordable, the monitor must take the best remaining feasible action, normally WAIT, and the engine may ultimately be MISSED. This makes the shared budget directly relevant to the outcome.

The same rule applies to the edge-issued-alarm baseline. The alarm packet must be charged using the same approved message schema and size.

---

## E. Agent interfaces and data contracts

### E1. Current interface problem

**Classification: NOT FEASIBLE.**

The current code does not define implementable agent interfaces:
- MonitorAgent.decide is a stub.
- Policy.step is a stub and combines monitor action with an ambiguous optional push decision.
- replay_engine accepts a single policy rather than explicit edge and monitor agents.
- Packet has no direction or unique identity.
- No serializer/decoder exists.
- Ledger and bucket are passed separately and can diverge.

The smallest compatible alternative is to separate the two autonomous agents, the shared budget manager, the packet codec, the replay orchestrator and the evaluator.

### E2. Proposed architecture

The following modules are recommended. These are interface-level recommendations only; no code is written by this review.

| Component | Responsibility |
|---|---|
| FrozenPredictor | Compute p_t from current sensor data and permitted trailing features; immutable during all policy replays |
| EdgeAgent | Own edge-local state; evaluate PUSH/WAIT/RESPOND; never receive true RUL or hidden monitor profile |
| MonitorAgent | Own monitor-local state; evaluate WARN/WAIT/REQUEST using received semantic history, profile and budget |
| DecisionValueEstimator | Return expected action values and support/uncertainty metadata from monitor-observable state |
| MessageCodec | Encode/decode the common packet schema; one canonical representation and size rule |
| SharedBudgetManager | Own one bucket and one ledger; enforce atomic packet/transaction commits |
| ReplayEngine | Orchestrate deterministic per-cycle events and maintain the causal boundary |
| FirstWarningEvaluator | Record the first delivered warning and classify one outcome per engine |
| DecisionTrace | Persist machine-readable agent decisions, message events, budget events and estimator diagnostics |

### E3. Edge-agent contract

**Input fields**

- engine_id and current cycle t;
- current sensor vector X_t;
- current predictor output p_t;
- any valid request delivered in this cycle;
- current shared-budget snapshot;
- edge-local state.

**Private state**

- latest current risk p_t;
- last successful push risk and push measurement cycle;
- last successful reply risk and reply measurement cycle, if the approved sender-state convention distinguishes them;
- pending push trigger;
- prior local trigger state;
- local message/action history;
- current cycle and engine identity.

The distinction between last push and last reply is important because the current RES draft updates p_last and tau on a reply. Whether this should affect subsequent push scheduling is a research decision discussed under fairness.

**Output**

- selected edge action: PUSH, WAIT or RESPOND;
- zero or one packet proposal;
- machine-readable reason code;
- updated edge state only after the corresponding communication event succeeds.

The edge must not receive monitor urgency profile in the asymmetric setting. It must not infer the hidden profile from request timing.

### E4. Monitor-agent contract

**Input fields**

- engine_id and current cycle t;
- delivered message history only;
- latest received risk and measurement timestamp, or explicit empty state;
- age and recent received-risk changes;
- active monitor profile;
- current shared-budget snapshot;
- monitor-local first-warning state;
- decision-value estimator interface.

**Private state**

- latest delivered p_rx and its measurement cycle;
- message history and sequence;
- age and received-risk change summaries;
- profile;
- prior monitor actions and request history;
- first-warning-issued flag;
- budget snapshot.

**Output**

- initial action: WARN, WAIT or REQUEST;
- if REQUEST: a single request transaction proposal;
- after a successful reply: exactly one post-reply WARN or WAIT;
- estimated Q values for all feasible actions;
- selected action and reason code.

The monitor must never receive the current p_t before a push or reply is delivered.

### E5. Shared budget and packet contract

A packet record must contain at least:

- message_id;
- transaction_id, nullable for non-transaction packets;
- engine_id;
- measurement_cycle;
- event/delivery_cycle;
- message kind;
- sender and recipient;
- payload fields defined by the common schema;
- application-byte cost;
- event sequence number.

A request and its reply must have a shared transaction/correlation identifier. The byte cost must be determined by the common codec/schema, not independently invented by each policy.

The current Packet dataclass lacks most of these fields. Adding metadata must not change the agreed application-byte definition or introduce different encodings by policy.

### E6. Replay-engine contract

The replay engine should accept:

- one engine trajectory;
- the fold-fitted frozen predictor;
- one edge agent;
- one monitor agent or declared baseline policy adapter;
- one shared budget manager;
- one message codec;
- one first-warning evaluator;
- one decision trace;
- immutable run configuration and random seed, if any stochastic estimator component is approved.

It should return:

- first warning cycle or None;
- terminal outcome;
- message records and byte totals by kind and direction;
- per-cycle budget snapshots;
- edge and monitor decision traces;
- estimator support/uncertainty diagnostics;
- run metadata sufficient to identify the fold, predictor artifact and policy configuration.

### E7. First-warning evaluator contract

The evaluator accepts only a successfully delivered warning event and its cycle, plus the offline failure cycle when finalising the engine outcome. The failure cycle must not be passed to either agent.

It returns the unchanged Outcome classification and one outcome record per engine.

---

## F. Experimental fairness

### F1. Frozen predictor

**Classification: FEASIBLE WITH CLARIFICATION.**

The source architecture requires one frozen predictor, but predictor.py is still a stub. The implementation must fit one predictor per outer fold using only the appropriate development engines, freeze it, compute risk outputs and reuse those exact outputs across all policies in that fold.

The predictor must not be refitted separately for fixed-age and decision-aware variants. Predictor artifact/configuration hashes and risk-output identity checks should be recorded.

### F2. Fixed-age versus decision-aware sender policy

**Classification: FEASIBLE WITH CLARIFICATION.**

The same edge sender policy function, parameters, initial state convention and packet encoding must be used for both variants. The same engine folds, budget rate, burst cap, initial balance, event order and warning profile must also be used. The monitor's request-selection rule is the intended treatment difference.

However, the RES draft states that a successful request reply updates p_last and tau and resets the sender's age/discrepancy reference. If fixed-age and decision-aware monitors request at different times, the edge's later push triggers may then diverge, even though the sender code and thresholds are identical.

This is not necessarily a software bug. It is a post-treatment interaction: different monitor requests change the edge's information-delivery history, which then changes the sender's subsequent push behaviour. But it means the comparison does not vary only the monitor's request-selection function in the narrow sense.

### F3. Sender-state confounding / mediation

**Classification: RESEARCH DECISION REQUIRED.**

[RES] must decide which estimand is intended:

- **Interactive-system effect:** a request reply legitimately updates the edge's last-transmitted reference and can suppress or alter later pushes. The monitor policy changes the whole subsequent interaction. Report this as part of the total system effect.
- **Monitor-request effect with push schedule isolated:** edge push scheduling is based on a separate last-push reference; replies update monitor information but do not reset the sender's push clock/reference. This more strictly isolates the monitor request rule but differs from the current section 3.4 sender-state description.

Do not silently choose between these. If the first is selected, report the mediated sender-push changes as a diagnostic. If the second is selected, amend the edge state definition before implementation.

### F4. Packet encoding and folds

The same packet schema and byte-size source must be used across all policies. The current repository does not yet contain a serializer, so identical encoding cannot currently be verified.

data.py implements deterministic engine-level folds and splits before any feature-window construction is delegated to the predictor. This is a sound existing control. The agent-value table must use the same fold boundaries and must not be fitted on the outer held-out engines.

Additional confounders to guard against:

- different initial token balances or refill order;
- different first-report conventions;
- different handling of a push trigger that cannot be funded;
- different alarm endpoints or accounting;
- different post-reply state updates;
- different tie-breaking;
- different decision-value table versions or state bins;
- tuning thresholds or smoothing on held-out engines;
- using different predictor outputs because of separate fits or preprocessing;
- counting cycle rows as independent table-training samples.

---

## G. Reproducibility and diagnostics

### G1. Required decision records

**Classification: FEASIBLE WITH CLARIFICATION.**

The RES specification correctly requires numerical decision traces rather than human-readable explanations alone. The following minimum fields are required.

**Every edge decision**
- run, fold, engine and cycle identifiers;
- current p_t;
- sender-local state used by the trigger;
- pending-trigger status;
- budget before and after the decision;
- action candidates and affordability;
- selected action and reason code;
- packet/transaction IDs and bytes, if any.

**Every monitor decision**
- run, fold, engine and cycle identifiers;
- latest received risk, measurement timestamp and age;
- recent received-risk history/features;
- active urgency profile;
- budget before decision;
- feasible action mask;
- Q_WARN, Q_WAIT and Q_REQUEST, including unavailable-action reason;
- estimator state-bin ID, training artifact/version, support count and uncertainty;
- selected action, tie-break result and reason code.

**Every message event**
- message ID and transaction/correlation ID;
- sender, recipient and message kind;
- measurement cycle and delivery/event cycle;
- payload metadata;
- application-byte cost;
- budget before/after;
- success/failure status;
- event sequence number.

**Every terminal engine record**
- failure cycle in the offline evaluator only;
- first warning cycle or None;
- four-outcome classification;
- total bytes and per-kind/per-direction bytes;
- observed-cycle count and bytes per 100 observed cycles;
- predictor, estimator, policy and configuration hashes.

### G2. Budget invariants

The following assertions should be tested on every replay:

1. 0 ≤ balance ≤ burst cap at all event boundaries.
2. Balance equals the deterministic refill/cap/debit recurrence.
3. Each committed packet appears exactly once in the ledger.
4. Each ledger packet has exactly one corresponding budget debit.
5. Each completed request transaction has one request and one reply record.
6. Request/reply combined reservation is either fully committed or not committed.
7. No packet is charged by both an agent and the replay manager.
8. Per-engine ledger cycle count equals the number of observed cycles.
9. Per-engine balance and ledger are reset before the next engine.
10. Sum of per-kind bytes equals total bytes.
11. Sum of direction-specific bytes equals total bytes.
12. No communication event occurs after terminal failure.

### G3. Request-effect diagnostic

The decision-change diagnostic must preserve the proposed same-cycle, same-profile and same-post-transaction-budget counterfactual.

For every completed request, record:
- pre-reply monitor state;
- post-reply state;
- the same post-transaction budget used for both counterfactual evaluations;
- pre-reply WARN/WAIT choice at that budget;
- post-reply WARN/WAIT choice at that same budget;
- direction of change;
- whether the request was feasible and completed.

The denominator must be completed request/reply transactions. Infeasible attempts must be reported separately and must not be silently included as successful requests.

The diagnostic indicates immediate decision change, not guaranteed outcome improvement. It must be interpreted alongside warning outcomes and bytes.

### G4. Deterministic replay

Every decision must be reproducible from:
- exact fold and engine;
- predictor artifact;
- policy and estimator artifacts;
- configuration and preregistration version;
- initial agent and budget states;
- packet schema version;
- deterministic tie-breaking;
- random seed, if stochastic procedures are approved;
- ordered event trace.

A replay verifier should be able to reconstruct the selected action from the recorded state and Q values, and reconstruct the budget balance from the event ledger.

---

## H. Failure handling and boundary conditions

### H1. Insufficient budget

**Classification: FEASIBLE WITH CLARIFICATION.**

- Unaffordable PUSH: do not send or charge; retain the pending trigger if that is the approved convention.
- Unaffordable REQUEST/REPLY pair: do not commit either packet; monitor continues with WARN/WAIT if an initial decision is still available, or WAIT if no information exists.
- Unaffordable WARN alarm: do not record a warning; the monitor must choose another feasible action.
- WAIT: always feasible and consumes no message bytes.

Every denied action must have a reason code such as insufficient_budget, redundant_current_cycle_update, no_message_state or terminal_engine.

### H2. Initialisation and first-cycle reporting

The monitor may begin with no received risk estimate. This must be represented explicitly, not as p_rx = 0. A missing estimate is not equivalent to zero predicted risk.

The edge's first-report trigger is specified as true when no previous report exists, but the current bucket starts at zero in code and the first-cycle refill order is not approved. The initial reporting convention must state whether the first push is attempted before or after the first refill and what happens if it is unaffordable.

It must also state whether a monitor with no received report may request the current-cycle estimate. This affects the initial action set and communication usage.

### H3. Pending push triggers

If a push trigger fires but is unaffordable, the trigger remains pending according to the current draft. The implementation must specify whether:
- a later successful push clears it;
- a successful request reply also clears it;
- a new trigger replaces or coexists with the pending trigger;
- the trigger remains pending after a warning or terminal failure.

A reply may deliver the same current risk that the pending push would have delivered. The pending state should not cause an unnecessary duplicate push without an explicit rule.

These are feasible to implement once [RES] fixes the intended semantics.

### H4. Missing or malformed messages

The proposed replay excludes packet loss and physical latency. Therefore a missing reply after a successfully committed request should be treated as an internal protocol error, not as a routine stochastic outcome.

Malformed packet kind, wrong engine/cycle, duplicate message ID, unmatched reply or invalid payload must fail validation before the monitor state is updated. The replay must not silently treat an invalid reply as fresh information.

If the research later introduces packet loss, the budget and transaction model must be revisited; that extension is outside v0.1.

### H5. Failure-cycle termination

**Classification: FEASIBLE WITH CLARIFICATION.**

The scorer already allows a warning at the failure cycle and classifies it as LATE. The replay must therefore process the observed failure-cycle row and permit the policy's current-cycle actions before terminalising the engine.

If the monitor waits through that final decision, and no warning has been delivered by the end of the failure cycle, classify MISSED. Do not advance to a fictitious next cycle. Never deliver a warning after failure.

This preserves scoring.py exactly.

### H6. Empty or sparse decision-value state

An empty monitor state and an unsupported sparse state must have explicit estimator outcomes. The estimator must not fabricate a risk value or return a zero expected loss. The fallback action is a research decision and must be preregistered.

---

## 4. Proposed software architecture and exact per-cycle execution contract

This section consolidates the implementation requirements. It does not authorise coding before approval.

### 4.1 Architecture

The replay should be a single-threaded deterministic orchestrator. The agents make decisions; the replay owns sequencing, message delivery and budget commitment. The agents must not independently debit the bucket or mutate the ledger.

The SharedBudgetManager is the only component authorised to commit communication costs. The MessageCodec is the only source of packet encoding/size. The FirstWarningEvaluator is the only component that records the scored first-warning cycle.

### 4.2 Exact cycle state transition

For each observed engine cycle:

1. **Cycle start:** increment observed-cycle accounting and apply one token refill/cap operation using the approved convention.
2. **Edge observation:** expose current X_t to the edge and compute p_t with the fold-frozen predictor.
3. **Edge decision:** evaluate the sender trigger using only edge-local state and current p_t. If PUSH is selected and affordable, the budget manager commits and delivers the packet. If not affordable, log denial and retain pending status as approved.
4. **Monitor update:** process delivered messages in event order; update latest received risk, timestamp, age and history.
5. **Monitor pre-request decision:** evaluate WARN, WAIT and REQUEST using the current monitor state and shared balance.
6. **Direct WARN branch:** if WARN is selected, attempt to commit the alarm packet. Record the first warning only after successful delivery. The first-warning state then becomes absorbing.
7. **REQUEST branch:** if REQUEST is selected and remains feasible, atomically commit request and reply costs, deliver the request, obtain current-cycle p_t from the edge, deliver the reply and update both agent states according to the approved sender-state convention.
8. **Post-reply decision:** evaluate WARN and WAIT once using the updated monitor state and remaining balance. No second request is permitted in the same cycle.
9. **Post-reply WARN branch:** if selected and affordable, commit/deliver the alarm and record the first warning.
10. **Terminal check:** after all permitted current-cycle actions, if this is the failure cycle and no warning has been delivered, record MISSED and stop. Otherwise continue to the next observed cycle.

The edge-issued-alarm baseline uses a separate policy path. It must not accidentally run the monitor request loop.

### 4.3 Important ordering constraint

A successful push is charged before monitor action selection. It therefore reduces the same-cycle budget available for a request or alarm. A request/reply is charged before the post-reply warning decision. The post-reply alarm must be affordable from the remaining balance.

This ordering is part of the experiment, not an implementation detail that CDX may reorder for convenience.

---

## 5. Required unit and integration tests

The current tests cover only elementary ledger/bucket behaviour, scorer boundaries and engine folds. The following test coverage is required before an experimental replay is accepted.

### 5.1 Budget-manager unit tests

1. Initial balance is set to the approved B0.
2. Refill occurs exactly once per observed cycle.
3. Burst cap is never exceeded.
4. Fractional accrual follows the approved deterministic convention.
5. Exact-cost packet is affordable.
6. One-byte-over-budget packet is unaffordable.
7. No spend can create a negative balance.
8. Invalid packet sizes/configuration are rejected.
9. Atomic request/reply succeeds when combined cost is affordable.
10. Atomic request/reply fails without any debit when combined cost is unaffordable.
11. Successful transaction creates exactly one request and one reply ledger record.
12. A transaction cannot be committed twice.
13. Ledger and bucket totals reconcile after mixed traffic.
14. Separate engines receive independent reset states.

### 5.2 Message and codec tests

1. Every supported message kind encodes and decodes consistently.
2. Same message type has the same encoding and application-byte size across policies.
3. Direction, sender, recipient, engine and cycle are validated.
4. Request/reply correlation IDs match.
5. Duplicate message IDs are rejected.
6. Invalid or missing payload fields are rejected.
7. No raw sensor vector is present in semantic packets.
8. Risk values and measurement timestamps survive round-trip encoding.

### 5.3 Agent unit tests

**Edge**
- no previous report triggers the approved initial-report behaviour;
- delta trigger fires at the approved boundary;
- maximum-silence trigger fires at the approved boundary;
- unaffordable push remains pending;
- successful push clears the appropriate pending state;
- request produces current-cycle p_t;
- hidden monitor profile is unavailable in the asymmetric condition;
- reply updates only the state fields approved by RES.

**Monitor**
- no-message state is represented distinctly;
- received risk and measurement timestamp update correctly;
- age is calculated from measurement time, not delivery order alone;
- WARN requires affordable alarm;
- REQUEST requires affordable combined request/reply;
- WAIT is always feasible;
- post-reply decision set excludes REQUEST;
- deterministic tie-breaking is applied;
- first warning is absorbing.

**Decision-value estimator**
- exact supported state returns reproducible values;
- sparse state follows the preregistered pooling rule;
- unseen state follows the approved fallback;
- support and uncertainty are returned;
- no runtime RUL/failure-cycle field is accepted;
- estimator is immutable during held-out replay;
- profile loss is applied consistently;
- the same estimator artifact is used across policies within the fold.

### 5.4 Replay integration tests

1. Push delivered before monitor decision.
2. Push debit reduces same-cycle request/alarm feasibility.
3. Request and reply are committed atomically.
4. Reply contains current p_t, not future p_(t+1).
5. Monitor re-evaluates exactly once after reply.
6. No recursive same-cycle request.
7. Same-cycle push/request rule matches the approved protocol.
8. Alarm is charged before the warning event is recorded.
9. First warning remains unchanged after later alarms.
10. Failure-cycle warning is classified LATE.
11. No warning by failure is classified MISSED.
12. No action/message occurs after failure.
13. Unaffordable actions do not alter balance or agent message history.
14. Pending push behaviour matches the approved rule.
15. Each engine starts with the same budget state.
16. Replay is deterministic for fixed data, artifacts and configuration.

### 5.5 Fairness and leakage tests

1. Predictor artifact hash is identical across policies within each fold.
2. Predictor risk-output arrays are identical across policies.
3. Packet schema/encoding hash is identical across policies.
4. Fixed-age and decision-aware variants use the same engine IDs and folds.
5. Budget configuration and initial state are identical.
6. Edge sender policy parameters and code version are identical.
7. Any sender-state divergence caused by request replies is explicitly measured and reported.
8. Decision-value estimator training engine IDs exclude held-out engines.
9. No held-out RUL/failure cycle is passed to either agent.
10. No future sensor row is visible at cycle t.
11. Engine-level rather than cycle-level resampling is used for uncertainty.
12. The request-effect diagnostic uses the same post-transaction budget for pre- and post-reply counterfactual decisions.

---

## 6. Exact existing files and future modification points

No source files were modified during this review. After RES/researcher approval, the likely implementation touchpoints are:

| Existing path | Future work required |
|---|---|
| src/thesis_lab/messages.py | Extend Packet metadata; implement/coordinate codec contract; replace independent accounting calls with manager-owned commits |
| src/thesis_lab/agent.py | Implement MonitorAgent state, action evaluation, post-reply decision and trace output; add or import DecisionValueEstimator |
| src/thesis_lab/policies.py | Separate sender policies and monitor policies; define fixed-age and decision-aware request selection; retain common interfaces |
| src/thesis_lab/replay.py | Implement deterministic cycle orchestration, event order, transaction delivery, failure termination and first-warning integration |
| src/thesis_lab/scoring.py | Preserve current semantics; add integration adapter only if required, without changing outcome definitions |
| src/thesis_lab/predictor.py | Implement the already-planned frozen predictor; expose current-cycle p_t; no policy-specific refit |
| src/thesis_lab/data.py | Preserve engine-level split-before-windowing; expose development engine trajectories to table target generation without leaking labels into runtime |
| tests/test_budget.py | Expand to transaction, reset, refill and accounting invariants |
| tests/test_scoring.py | Retain existing boundaries and add replay-level failure-cycle tests |
| New tests | Add agent, estimator, codec, replay, fairness and leakage test modules |
| configs/default.yaml | Only after approved values are selected; do not treat current placeholders as final |
| experiments/PREREG.md | Researcher-owned update only after approval; not changed by this review |

The following files were intentionally not changed: proposal/agent_decision_models_v0.1.md, proposal/multi_agent_system_spec.md, experiments/PREREG.md, context/02_DECISIONS.md and all Python source/tests.

---

## 7. Outstanding questions for [RES]

The following questions must be answered before CDX receives an implementation-ready specification.

### R1. Decision-value estimator target

What is the exact fixed continuation policy used to label WAIT and REQUEST branches on development engines? Is the table estimating terminal outcome probabilities, expected profile-specific loss, or both?

**Recommendation for consideration:** estimate the four-outcome distribution for each action branch and apply the approved profile loss vector at runtime. This separates empirical outcome estimation from simulated urgency preferences. This is a proposal for [RES], not an approved choice.

### R2. Meaning of the single-predictor constraint

Does the project permit a development-only monitor-side action-value estimator trained on semantic histories, provided it never sees raw sensors and does not alter the frozen edge predictor?

### R3. Sparse/unseen state behaviour

What minimum support, engine-level support criterion, smoothing/backoff hierarchy, uncertainty rule and unsupported-state fallback should be preregistered?

### R4. Budget objective reconciliation

The v0.1 decision model proposes expected warning-loss minimisation subject to a hard shared budget and explicitly omits a separate byte-price term. The earlier multi_agent_system_spec.md includes lambda_B times byte cost in its scalarised objective.

Both can be coded, but they represent different objective formulations. A hard budget already constrains resource use; a separate byte price adds an additional resource preference and may double-count the same opportunity cost unless explicitly interpreted as a distinct objective.

Which formulation is approved? This must return to [RES]/researcher approval; ENG does not choose it.

### R5. Same-cycle push followed by request

Should REQUEST be removed from the feasible action set after a current-cycle risk push has already been delivered?

### R6. Request reply and sender state

Should a reply reset the edge's push reference state, as section 3.4 currently says? If yes, the fixed-age versus decision-aware comparison measures the total interactive-system effect, including downstream sender-push changes. If no, the sender state must distinguish last push from last reply.

### R7. Alarm route and budget

Who receives a monitor-originated alarm and an edge-originated alarm? Are both routed over the same abstract budgeted link? Is the first warning recorded only after delivery?

### R8. Initialisation

What are the initial token balance, first-cycle refill order, first-report convention and no-message monitor behaviour? May the monitor request before receiving any push?

### R9. Pending trigger

Does a successful request reply clear a pending edge push trigger? Does a warning or failure clear it? How is a repeated trigger represented?

### R10. Tie-breaking and profile assignment

What deterministic tie-break is used when action values are equal? Are both urgency profiles evaluated on every held-out engine for paired comparison, or is profile assignment different?

These questions must be resolved before preregistration. ENG has not selected any numerical loss weights, urgency values, sender thresholds, packet sizes, budget settings or tie-break rules.

---

## 8. Final implementation-readiness assessment

### 8.1 What is technically feasible

- The two-agent architecture can be implemented as a deterministic software replay.
- The same-cycle request/reply is causal if it returns the current p_t computed from X_t.
- One shared per-engine token bucket is straightforward to implement.
- Atomic request/reply accounting is straightforward with a single manager owning both ledger and balance.
- The current four-outcome scorer is compatible with the proposed warning semantics.
- True RUL/failure cycle can be used as development-only offline labels without exposing it to runtime agents.
- A semantic-history decision-value estimator can coexist with one frozen raw-sensor predictor, subject to explicit approval of the estimator's scope.
- Fairness controls can be enforced through shared artifacts, configuration hashes and integration tests.

### 8.2 What is not feasible as currently written

- The current code cannot execute the proposed agent interaction: agent, policy and replay implementations are placeholders.
- The current ledger and token bucket do not jointly enforce atomic transactions or exactly-once accounting.
- The current decision-value table description is not yet a reproducible estimator specification.
- The current repository has no common packet encoder/decoder.
- The current test suite does not validate agent decisions, replay sequencing, request/reply transactions, fairness or estimator leakage.

### 8.3 What must be clarified by engineering specification

- Exact agent and replay interfaces.
- Shared manager ownership and transaction API.
- Refill, cap, initial state and fractional-token convention.
- Empty monitor state and first-report handling.
- Pending push-trigger lifecycle.
- Synchronous reply validation and error handling.
- Machine-readable decision and event trace.
- Failure-cycle event ordering, preserving the existing scorer.

### 8.4 What must return to RES/researcher

- Decision-value estimator target and continuation policy.
- Whether the value estimator is within the approved one-predictor scope.
- Sparse/unseen-state fallback and uncertainty policy.
- Hard-budget-only versus hard-budget-plus-byte-price objective.
- Same-cycle push/request feasibility.
- Whether replies reset sender push state and therefore alter the treatment estimand.
- Alarm destination and budget boundary.
- Initialisation and first-report convention where they affect the experimental treatment.
- Tie-breaking and remaining preregistration choices.

### 8.5 What CDX will need after approval

Once [RES] resolves the outstanding scientific questions and the researcher approves the revised specification, [CDX] should implement in this order:

1. **SharedBudgetManager and packet contract** — one balance, one ledger, common packet-size source, atomic request/reply transaction and invariant checks.
2. **Frozen predictor interface** — compute one p_t per observed cycle and reuse the same predictor artifact across policies.
3. **Decision-value estimator** — development-only target generation, fixed state abstraction, support/uncertainty outputs, approved sparse-state fallback and immutable held-out inference.
4. **EdgeAgent and MonitorAgent** — explicit state, observations, actions, feasibility and machine-readable reasons.
5. **MessageCodec** — identical encoding and application-byte accounting across policies.
6. **ReplayEngine** — exact event order, same-cycle reply, one post-reply decision, alarm delivery and failure-cycle termination.
7. **Policy adapters** — full reporting, fixed-age push–pull, decision-aware push–pull and edge-alarm baseline using common components.
8. **DecisionTrace and diagnostics** — reproducible decision records, transaction logs, accounting invariants and request-effect counterfactual.
9. **Unit/integration/fairness/leakage tests** — all required tests above must pass before final held-out evaluation.

CDX must not independently choose any unresolved scientific parameter or change the frozen predictor, outcome windows, engine splitting, application-byte accounting or common packet encoding.

### 8.6 Final verdict

**NOT READY FOR IMPLEMENTATION.**

The architecture is technically promising and can be implemented without changing the frozen data/predictor/scoring design. But implementation should not begin until the action-value estimator is fully specified, the budget transaction contract is approved, and the sender-state and alarm semantics are resolved.

This is a conditional engineering path forward, not blanket approval of the v0.1 mathematical specification.

**[ENG] review completed. Awaiting [RES] responses and researcher approval.**
