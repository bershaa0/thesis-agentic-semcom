# [ENG] Independent Feasibility Review — Agent Decision Models v0.2

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Specification reviewed:** proposal/agent_decision_models_v0.2.md  
**RES handoff:** handoffs/RES_to_ENG_agent_decision_models_v0.2_review.md  
**RES response reviewed:** handoffs/RES_response_to_ENG_review_agent_decision_models_v0.1.md  
**Reviewer:** [ENG] Engineering & Experiments  
**Review date:** 2026-11-30  
**Review baseline:** res/agent-decision-models-v0.2-reconciliation at 5ddb218799f3dbb8ba377f48e13a4fc445833f77  
**Status:** Independent review completed; clarifications and researcher approval remain; no implementation authorised.

---

## 1. Executive assessment

### 1.1 Verdict

**V0.2 is substantially more technically coherent than v0.1 and is implementable in principle, but it is not yet implementation-ready.**

RES has resolved most of the v0.1 blockers. In particular, v0.2 now defines:

- a four-outcome counterfactual estimand for each candidate first action;
- a fixed-age continuation policy for WAIT and post-REQUEST branches;
- an explicit one-time post-reply WARN/WAIT rule;
- engine-level weighting, sparse-state backoff and an uncertainty fallback;
- out-of-engine predictor-output generation as a safeguard against in-sample risk optimism;
- a hard rate/burst token-bucket interpretation;
- full-bucket initialisation and exact fractional accrual;
- a same-cycle fresh-push request mask;
- the reply-reset treatment as a total interactive-system effect;
- a common logical warning sink inside the system-wide application-byte budget;
- paired profile evaluation and deterministic tie-breaking.

The two-agent replay remains compatible with the frozen sensor-based predictor, the existing first-warning outcome definitions, engine-level splitting and common packet-encoding principle.

However, the revised estimator introduces a more demanding nested training procedure. Two cross-fitting layers now need separate definitions: (i) cross-fitting the frozen predictor to obtain honest semantic risk states for value-table training, and (ii) cross-fitting the WARN/WAIT value tables to choose the post-reply action for REQUEST-branch targets. The current text does not fully align the cross-fitted training policies with the final deployed policies.

There is also one mathematical claim that is not valid under the specified fixed-age continuation: the assertion that the budget opportunity-cost term must be nonnegative. The token bucket itself is coherent, but a fixed continuation policy that automatically uses newly affordable requests is not necessarily monotone in available budget.

### 1.2 Repository and implementation verification

The repository was inspected at the exact RES v0.2 branch commit:

- RES branch: res/agent-decision-models-v0.2-reconciliation
- RES commit: 5ddb218799f3dbb8ba377f48e13a4fc445833f77
- Main branch HEAD at review time: d653e4d61a7af9828e122d591ba64fd28e45b20b
- Main does not yet contain the v0.2 specification.
- The v0.2 branch preserves v0.1 and adds the v0.2 proposal, RES response and second-review handoff.

The implementation files inspected on the v0.2 branch remain unchanged from the earlier review:

- src/thesis_lab/messages.py
- src/thesis_lab/agent.py
- src/thesis_lab/policies.py
- src/thesis_lab/replay.py
- src/thesis_lab/scoring.py
- src/thesis_lab/predictor.py
- src/thesis_lab/data.py
- tests/test_budget.py
- tests/test_scoring.py
- tests/test_splits.py
- configs/default.yaml
- experiments/PREREG.md
- context/02_DECISIONS.md

The agent, policy, replay and predictor implementations are still placeholders. The byte ledger and token bucket remain separate basic classes. No message codec, decision-value estimator, transaction manager or agent decision trace exists. The existing scorer and engine-level split implementation remain present.

This was a source-level review; the test suite was not executed. The presence of existing unit tests is not evidence that the v0.2 agent system works.

### 1.3 Overall classification

| Review area | Classification |
|---|---|
| 1. Four-outcome estimand and fixed-age continuation | **FEASIBLE WITH CLARIFICATION** |
| 2. REQUEST branch and post-reply rule | **FEASIBLE WITH CLARIFICATION** |
| 3. Engine-grouped cross-fitting and predictor-output alignment | **FEASIBLE WITH CLARIFICATION** |
| 4. Sparse-state support, backoff and uncertainty | **FEASIBLE WITH CLARIFICATION** |
| 5. Hard-budget objective and rate/burst token bucket | **FEASIBLE AS WRITTEN** |
| 6. Full initial bucket and bootstrap update | **FEASIBLE WITH CLARIFICATION** |
| 7. Reply-reset mediation and total-system estimand | **FEASIBLE AS WRITTEN** |
| 8. Warning sink and system-wide alarm accounting | **FEASIBLE AS WRITTEN** |
| 9. Pending trigger and same-cycle request mask | **FEASIBLE WITH CLARIFICATION** |
| 10. Profile pairing, ties, traces and scorer integration | **FEASIBLE WITH CLARIFICATION** |
| 11. Nonnegative budget opportunity-cost assertion | **NOT FEASIBLE** |
| 12. Current repository implementation as a v0.2 implementation | **NOT FEASIBLE** |

No finding requires rejecting the two-agent architecture. The blockers concern the precise estimator training/deployment contract, one incorrect monotonicity assertion, and implementation details that must be fixed before CDX starts.

---

## 2. Review of the ten requested areas

## 2.1 Four-outcome estimand and fixed-age continuation

**Classification: FEASIBLE WITH CLARIFICATION.**

The revised estimand

\[
q_y^{\nu_\theta,\mu_\theta}(z,b,a)
=P(Y^{a,\nu_\theta,\mu_\theta}=y\mid z,b)
\]

is a defensible target for a counterfactual software replay.

The important methodological improvement is that the table estimates a distribution over PREMATURE, TIMELY, LATE and MISSED first-warning outcomes. The monitor applies the active profile's loss vector after those outcome probabilities have been estimated. This avoids training a separate table for each arbitrary scalar loss vector and preserves the explicit missed-warning penalty.

The offline counterfactual construction is valid under the stated assumption that communication actions do not alter the recorded engine degradation trajectory. At a given development engine/cycle, branches can be replayed against the same recorded future trajectory. Future observations and failure time are used only to generate terminal labels. They are not features in the monitor state or runtime observations.

The fixed-age continuation \(\mu_\theta\) also resolves the prior ambiguity about what WAIT and REQUEST mean after the current action. Once the sender rule, warning threshold, request-age threshold, token-bucket rules, alarm delivery and post-reply behaviour are fixed, it can be replayed deterministically.

### Clarifications required

1. **State-generation policy:** Section 4.7 says monitor histories are generated using the frozen predictor and preregistered reference/baseline policies, but does not enumerate the exact set of behaviour policies used to populate the value-table states. The training state-generation policy set must be fixed. The table must record action-specific unique-engine support, not only state support.
2. **State abstraction and engine time:** The monitor knows the current cycle, but the explicit state abstraction does not clearly require current engine cycle/elapsed engine age to be retained. The risk/age/change/budget bins may map an early-cycle state and a late-cycle state to the same cell even if their terminal outcome distributions differ. Either include an approved engine-time feature in the state abstraction or provide development/tune evidence that the chosen abstraction is adequate without it.
3. **Policy-distribution coverage:** The decision-aware policy may visit monitor states less common under the fixed-age reference. The fallback to \(\mu_\theta\) is a sensible safety mechanism, but the training-state generation policy set and held-out fallback frequency must be reported. Do not silently extrapolate outside supported state/action cells.
4. **Estimand language:** The table estimates one-step rollout values under \(\mu_\theta\), with one post-reply improvement \(\nu_\theta\) in the REQUEST branch. It does not estimate the terminal outcome distribution of a monitor that follows the decision-aware policy indefinitely. V0.2 correctly disclaims exact POMDP optimality; retain this limitation in the implementation and thesis claims.

The fixed-age continuation must be identical across the relevant training branches and must include the same approved sender rule, profile-specific or shared warning threshold, request-age threshold, alarm accounting and token-bucket transition.

---

## 2.2 REQUEST branch and post-reply rule

**Classification: FEASIBLE WITH CLARIFICATION.**

The revised REQUEST branch is causally coherent:

1. The edge has already observed \(X_t\) and computed \(p_t\).
2. The monitor requests fresh information.
3. The edge replies with that already-computed current-cycle \(p_t\).
4. The monitor updates its semantic state.
5. The monitor applies \(\nu_\theta\) exactly once, choosing WARN or WAIT.
6. From the next cycle, the branch follows \(\mu_\theta\).

No separate reply-distribution predictor is required because the development branch generator can use the current edge observation to supply the reply, while the monitor state key contains only the information delivered to the monitor.

The one-step policy-improvement interpretation is acceptable. The decision-aware monitor is not claimed to solve a POMDP or globally optimal control problem. The held-out full replay, rather than the table alone, evaluates the actual repeated decision-aware policy.

### Important cross-fitting alignment issue

The training procedure uses engine-grouped cross-fitting of the WARN/WAIT value tables to select \(\nu_\theta\) for each development REQUEST branch. This avoids using an engine's own terminal outcome to choose its post-reply action.

However, the document does not explicitly define how the final deployed \(\nu_\theta\) is obtained or reconcile it with the cross-fitted \(\nu_\theta\) values used to generate REQUEST-branch targets.

If REQUEST targets are generated using fold-specific \(\nu_\theta^{(-k)}\), but held-out replay uses a final \(\nu_\theta^{(all)}\) fitted on all permitted development engines, the REQUEST table is estimating a slightly different post-reply policy from the one deployed. This is not leakage, but it is a training/deployment estimand mismatch.

**Smallest compatible resolution:** explicitly define the final deployment procedure and report the divergence between cross-fitted and final post-reply choices on tune engines. Alternatively, define the deployed post-reply rule as the same cross-fitted/ensemble procedure used to generate the REQUEST targets. Do not leave CDX to choose between these options.

The request branch should also log whether the post-reply state used an exact cell, a backed-off cell or the fixed-age fallback.

---

## 2.3 Engine-grouped cross-fitting and predictor-output alignment

**Classification: FEASIBLE WITH CLARIFICATION.**

Engine-grouped cross-fitting is computationally feasible for FD001. It can generate out-of-engine predictor risk estimates for development trajectories without changing the frozen predictor target or exposing held-out engine labels.

The safeguard is methodologically important: fitting the value table on risk outputs generated in-sample by a predictor trained on those same engines risks optimistic semantic-state distributions and misleading action-value estimates.

### Distribution-shift issue

The proposed approach uses cross-fitted predictor outputs for value-table training but a final outer-fold predictor fitted on all permitted development engines for held-out replay.

These two predictors share the same model specification and target but are trained on different engine sets. Their risk-output distributions may differ. This is especially important because the value table bins the risk estimate and its changes. A shift in the predictor's calibration or output distribution can move held-out states into different cells or create sparse-state fallback.

This is not a reason to reject cross-fitting. It is a requirement to validate the alignment.

### Required engineering contract

1. Define the exact inner fit/tune engine sets and the exact cross-fitting folds.
2. Generate each fit engine's risk states only from a predictor that did not train on that engine.
3. Keep all predictor hyperparameters and feature-generation rules fixed across cross-fitting and final fold fitting.
4. Define which predictor artifact generates tune-engine states.
5. Define whether the final predictor is fitted on fit engines only or refitted on all permitted development engines after tuning.
6. Compare the cross-fitted training risk distribution with the risk distribution from the final predictor on tune engines. Report calibration, quantiles, cell occupancy and the resulting state/backoff distribution.
7. Do not use outer held-out outcomes to adjust the estimator or predictor.

If the final predictor is refitted on more engines than the cross-fitting models, the output-distribution difference must be measured and considered before accepting the value-table bins. A fixed engine-disjoint predictor/value-estimator split is a possible alternative, but with only 100 FD001 engines it may leave too few engines for reliable table support. ENG does not select that trade-off.

The cross-fitting procedure is therefore implementable, but its final train/tune/final-refit arrangement needs an explicit specification.

---

## 2.4 Sparse-state support, backoff and uncertainty

**Classification: FEASIBLE WITH CLARIFICATION.**

The v0.2 hierarchy is a strong improvement:

- support is counted by unique engines rather than raw cycle rows;
- uncertainty is estimated by resampling engines;
- backoff order is fixed;
- the no-message state and profile are preserved;
- budget coarsening is restricted to the same action-feasibility class;
- the fallback is the fixed-age reference action \(\mu_\theta\);
- pooling level and support diagnostics are logged.

This is technically implementable without using held-out outcomes to choose bins or fallback rules.

### Remaining specification details

The following must be declared before implementation:

1. The exact statistic whose confidence-interval width triggers backoff: each of the four outcome probabilities, the profile-specific expected loss, or a specified combined criterion.
2. Whether the criterion is applied to every outcome probability, the maximum width, or a simultaneous interval.
3. The engine-cluster bootstrap method, confidence level and repetition count.
4. How smoothing is applied and how the four probabilities are normalised.
5. Whether minimum support is assessed separately for each action and profile.
6. How a parent cell is formed when adjacent bins have unequal widths or boundaries.
7. Whether the fixed-age fallback is used immediately after all parent cells fail, including for the post-reply decision.

The number of fit engines per outer fold is limited. Many fine-grained state/action cells may therefore back off. That is not itself a defect, but the report must include the proportion of held-out decisions using exact cells, pooled cells and the fixed-age fallback. These are evaluation diagnostics only; they must not be used to retune the model on held-out engines.

The tune set is used to select bins, smoothing, support and uncertainty thresholds. If the same tune engines are also used to report Brier score/calibration as independent validation evidence, the result is optimistic. Either treat those diagnostics as tuning diagnostics, or reserve an independent development validation split/nested procedure for the final calibration assessment.

---

## 2.5 Hard-budget objective and token-bucket envelope

**Classification: FEASIBLE AS WRITTEN.**

The hard-budget-only objective is now internally consistent:

\[
\pi_{DA}(z_t,B_t,\theta)
=\arg\min_{a\in\mathcal F_t}
\widehat Q_\theta(z_t,B_t,a).
\]

The earlier \(\lambda_B\) term is explicitly treated as provisional and not part of the v0.2 primary objective. Resource use affects action feasibility and future budget state. There is no separate byte-price penalty in the primary decision rule.

The token bucket is also correctly described as a **rate-plus-burst envelope**, not a strict rolling 100-cycle maximum:

\[
C_{u:u+n-1}\leq K+\rho n.
\]

Thus \(G\) is the nominal refill rate in bytes per 100 observed cycles; the burst cap permits actual bytes in a particular 100-cycle interval to exceed \(G\). Reporting actual bytes per 100 observed cycles is therefore essential and correctly retained.

The exact fixed-point convention is implementable. For integer \(G\), hundredths of a byte provide an exact accrual unit. The budget manager should debit packet costs in the same integer unit, with no per-cycle rounding.

### Implementation note

The existing code does not yet satisfy this contract. The current TokenBucket starts at zero and uses floating-point arithmetic; ByteLedger and TokenBucket can be mutated separately. A single manager must own the balance and ledger, and agents must never debit/charge independently.

The nominal rate, burst cap, initial state and packet costs remain preregistration values; ENG does not select them.

---

## 2.6 Full-bucket initialisation and bootstrap update

**Classification: FEASIBLE WITH CLARIFICATION.**

The proposed full initial bucket \(B_0=K\), followed by the normal cycle-1 refill/cap operation, is deterministic and common across policies. Exact fractional accrual and the requirement that the burst cap cover every enabled packet/transaction are also coherent.

The bootstrap semantic update is a reasonable way to ensure the monitor has an initial risk value and does not need to request before receiving any message.

### Required clarification: bootstrap versus initial push

The edge sender trigger already fires when no semantic update has yet been delivered. Section 9.2 separately says that monitor-based policies send one bootstrap risk update before the first monitor decision.

These must be the **same single packet**, not two independent transmissions. The implementation contract must say that the first-cycle bootstrap is the initial PUSH event, satisfies the first-report trigger, updates the sender reference and clears the pending flag. It must be charged once.

The edge-issued-alarm baseline does not need a monitor bootstrap. This creates a structural startup-cost difference between that baseline and monitor-based policies. It is acceptable if the comparison is described accurately and the cost is reported; it must not be hidden or described as a matched bootstrap.

A configuration that cannot fund the bootstrap packet is invalid under the proposed protocol, rather than a reason to silently omit the packet.

---

## 2.7 Reply-reset mediation and total-system estimand

**Classification: FEASIBLE AS WRITTEN.**

V0.2 resolves the v0.1 ambiguity explicitly. A successful reply resets the active last-semantic-delivery reference, while separate push and reply timestamps preserve diagnostics.

The same edge sender function and parameters are used in fixed-age and decision-aware variants. Different request schedules can still produce different subsequent push schedules because the replies change the sender's reference state.

This is a post-treatment mediator. It does not invalidate the total-system comparison, provided the estimand is stated as:

> the total interactive-system effect of changing the monitor's request-selection policy, including reply-mediated changes in subsequent edge pushes.

The report correctly says not to condition the primary comparison on post-treatment push counts or sender-reference resets. These should be reported as mechanism diagnostics.

No controlled direct effect holding the realised push schedule fixed should be claimed from this experiment.

---

## 2.8 Warning sink and system-wide alarm accounting

**Classification: FEASIBLE AS WRITTEN.**

The logical warning sink resolves the prior endpoint ambiguity:

- monitor-led policy: monitor → warning sink;
- edge-issued-alarm baseline: edge → warning sink.

Including alarm bytes in the system-wide application communication budget is coherent as long as the budget is described as total application-level monitoring communication, not a physical edge-monitor link. Physical routing and network latency remain out of scope.

The first warning is recorded only after the alarm is committed and delivered to the logical sink. Selecting WARN without enough tokens is not a warning event.

Implementation still needs sender/recipient metadata in the event record. This is ordinary interface work and does not require changing the packet payload or application-byte accounting.

---

## 2.9 Pending trigger and same-cycle request mask

**Classification: FEASIBLE WITH CLARIFICATION.**

The revised pending-trigger lifecycle is deterministic:

- unaffordable push sets one pending flag;
- repeated triggers coalesce;
- the latest current \(p_t\) is sent when feasible;
- successful push clears pending;
- successful reply clears pending;
- warning or terminal engine state deactivates the sender.

The same-cycle fresh-push mask is also correct. Once the monitor has received current-cycle \(p_t\), REQUEST is unavailable because it would return the same information and consume bytes without information gain.

The bootstrap packet must be integrated with this lifecycle as the initial successful push, not counted as an additional packet.

The replay should assert that:
- a pending flag cannot create duplicate packets in the same cycle;
- a reply clears pending before the next cycle's sender decision;
- no push is sent after the warning state becomes absorbing;
- the edge always responds with the already-computed current \(p_t\), not a future value.

---

## 2.10 Profile pairing, tie-breaking, traces and scorer integration

**Classification: FEASIBLE WITH CLARIFICATION.**

Both profiles on every held-out engine is a sound paired design. Engine-level resampling should retain the two profile runs together for each sampled engine.

The tie rule is deterministic:
1. lower immediate byte cost;
2. if equal, WAIT, then WARN, then REQUEST.

It is not a continuous byte-price penalty and therefore does not reintroduce the removed \(\lambda_B\) term. The tie tolerance and numeric comparison convention still need preregistration.

The existing scorer remains compatible:
- lead time \(>30\): PREMATURE;
- lead time 5–30 inclusive: TIMELY;
- lead time 0–4 inclusive: LATE;
- no warning by failure: MISSED.

A warning at the failure cycle remains LATE. No change to scoring.py is required. Replay integration must process the failure-cycle observation and all permitted same-cycle events before assigning MISSED.

The trace requirements in v0.2 are adequate in principle. They should include policy/estimator versions, event IDs, action feasibility, Q values, uncertainty/backoff metadata, budget snapshots, message directions and the first-warning event.

---

## 3. Additional mathematical issue: sign of the budget opportunity cost

**Classification: NOT FEASIBLE as stated.**

This is the principal mathematical correction required in v0.2.

The document defines:

\[
OC(z,b)=V_{paid}(z,b)-V_{free}(z,b)
\]

and states that the theoretical opportunity cost is nonnegative because a larger budget cannot worsen the optimal value when it only enlarges the feasible action set.

That monotonicity argument applies to an **optimal value function** when the policy can always ignore the additional resource and retain the same feasible continuation. It does not automatically apply to the v0.2 values under a fixed-age continuation \(\mu_\theta\).

The fixed-age continuation automatically issues a request when its age threshold is met and the transaction is affordable. A larger budget can therefore enable an additional future request. Under the fixed warning threshold and fixed continuation, that extra request can change information and warning timing in a way that worsens the four-outcome loss (for example, by inducing an earlier premature warning). The fixed continuation does not necessarily choose to ignore newly affordable communication.

Consequently, even with exact population probabilities and no estimation error, \(V_{paid}-V_{free}\) is not guaranteed to be nonnegative under the specified continuation. A finite-sample estimate may also have either sign.

### Smallest compatible correction

Keep the definitions of \(V_0\), \(V_{free}\), \(V_{paid}\), \(EVSI\), and the algebraic identity:

\[
NV=EVSI-OC=V_0-Q_{REQ}.
\]

But do not claim that \(OC\geq0\) is theoretically guaranteed under the fixed-age continuation. Describe it as a **signed budget effect under the declared continuation policy**. A negative value means that the lower budget in the paid branch prevented some future communication that would have increased loss under that continuation.

If RES wants a nonnegative opportunity-cost quantity by definition, it must instead define the post-reply continuation value as an optimised value function with the ability to decline all future optional communication. That is a different and more demanding control formulation; ENG does not recommend silently substituting it.

The smaller correction is to remove the nonnegativity claim and retain the current rollout estimand.

---

## 4. Cross-fitting and estimator implementation contract

The v0.2 estimator is feasible, but CDX needs an unambiguous training/deployment contract.

### 4.1 Required separation of procedures

The implementation plan must distinguish:

1. **Predictor cross-fitting:** generate honest out-of-engine \(p_t\) values for development value-table states.
2. **Value-table cross-fitting:** generate out-of-engine WARN/WAIT value estimates used to select \(\nu_\theta\) for REQUEST branches.
3. **Final value-table fitting:** fit the estimator artifact used at held-out inference.
4. **Final post-reply policy:** specify exactly which estimator/version selects WARN or WAIT after a held-out reply.
5. **Tune diagnostics:** use tune engines for declared selection and diagnostics, without treating repeatedly tuned tune scores as independent validation.

These procedures must have separate fold IDs and artifact metadata. A single generic “cross-fitted” flag is insufficient.

### 4.2 Required artifacts per outer fold

- outer train/tune/test engine IDs;
- predictor cross-fit fold assignments;
- predictor model/configuration IDs for each OOF prediction;
- final fold predictor artifact ID;
- state-generation policy versions;
- state abstraction and bin specification;
- WARN/WAIT value-table cross-fit assignments;
- final WARN/WAIT and REQUEST table artifacts;
- post-reply rule version;
- support/backoff/uncertainty configuration;
- tune diagnostics and final held-out fallback counts.

### 4.3 State/action support

The table must report unique-engine support separately for each action and profile. A cell supported for WAIT is not automatically supported for REQUEST. The action feasibility mask must be part of the state abstraction or be represented in a way that prevents pooling across different feasible action sets.

The held-out trace should record exact-cell, pooled-cell and fixed-age fallback decisions. These are descriptive diagnostics and must not trigger held-out retuning.

---

## 5. Shared budget and replay implementation implications

The v0.2 mathematical budget contract is sound, but the current implementation does not satisfy it.

### Existing source status

| File | Current state | Required future work |
|---|---|---|
| src/thesis_lab/messages.py | Packet dataclass; independent ByteLedger and float TokenBucket | Add packet/event metadata and one manager-owned ledger/balance transaction contract |
| src/thesis_lab/agent.py | MonitorAgent placeholder | Implement monitor state, estimator calls, feasibility and post-reply decision |
| src/thesis_lab/policies.py | Base policy placeholder | Separate edge sender and monitor decision policies |
| src/thesis_lab/replay.py | Replay stub | Implement the deterministic event sequence and terminal-cycle rules |
| src/thesis_lab/predictor.py | Predictor functions are stubs | Implement the frozen predictor and OOF/final artifact protocol |
| src/thesis_lab/scoring.py | Existing scorer implemented | Preserve unchanged; integrate delivered-warning events |
| src/thesis_lab/data.py | Engine-level fold logic implemented | Preserve split-before-windowing; expose development trajectories to offline branch generation |
| tests/test_budget.py | Three elementary budget tests | Add full-bucket, exact fixed-point, atomic transaction and ledger reconciliation tests |
| tests/test_scoring.py | Boundary tests present | Add replay-level warning delivery and failure-cycle tests |
| tests/test_splits.py | Engine fold tests present | Preserve and add cross-fitting fold-isolation checks |

### Required shared manager behaviour

One manager per engine must:
- start at the approved full balance \(K\);
- refill exactly once at the start of every observed cycle;
- use exact fixed-point token arithmetic;
- cap at \(K\);
- reserve request and reply atomically;
- charge the bootstrap push once;
- charge every alarm once;
- record packet direction and kind;
- ensure each committed packet has one ledger record and one debit;
- prevent agents from independently charging or spending;
- reset between engines.

The request/reply internal transaction ID and event sequence number are simulation metadata. They must not silently increase application-byte cost. If the actual wire schema includes a correlation field, it must be included in the common packet schema and its byte cost.

### Exact replay order

The following order is implementable and should be treated as the v0.2 contract:

1. Start cycle and refill/cap once.
2. Edge observes \(X_t\) and computes current \(p_t\).
3. Evaluate the sender trigger.
4. Deliver one bootstrap/ordinary PUSH if selected and affordable.
5. Update monitor state from delivered messages.
6. Mask REQUEST if a current-cycle push has already delivered \(p_t\).
7. Select WARN, WAIT or REQUEST.
8. If WARN, commit/deliver alarm and record first warning only after delivery.
9. If REQUEST, atomically commit request/reply, deliver current \(p_t\), update both agent states and clear pending push.
10. Apply \(\nu_\theta\) once to choose WARN or WAIT; no recursive request.
11. If WARN, commit/deliver alarm and record first warning.
12. After all permitted actions on the failure-cycle row, record MISSED if no warning has been delivered; terminate.

No action or message may occur after terminal failure.

---

## 6. Required tests before implementation acceptance

### Estimator and cross-fitting
1. Every OOF predictor risk value is generated by a model that did not train on that engine.
2. Outer held-out engines are excluded from predictor, value-table and policy fitting.
3. Predictor OOF and final-model risk distributions are compared on permitted tune data.
4. Value-table cross-fitting excludes the branch engine when selecting its post-reply action.
5. Final deployed post-reply policy matches the declared training/deployment convention.
6. Four outcome probabilities sum to one.
7. Every state/action/profile cell reports unique-engine support.
8. Backoff order is deterministic and preserves no-message/profile/action-feasibility classes.
9. Unsupported states use \(\mu_\theta\), never zero loss or an arbitrary action.
10. Held-out inference does not update estimator parameters.
11. Calibration diagnostics are not represented as independent validation if the same tune set selected the bins and smoothing.
12. The state abstraction includes the approved engine-time/context variables.

### Budget and messages
1. Initial balance equals \(K\).
2. First-cycle refill at full balance creates no extra credit.
3. Exact fractional accrual has no per-cycle rounding drift.
4. Balance remains in \([0,K]\).
5. Request/reply is all-or-nothing.
6. Successful request creates exactly one request and one reply record.
7. Failed reservation creates no debit and no delivery.
8. Bootstrap is charged exactly once.
9. Alarm is charged exactly once.
10. Ledger totals reconcile with balance debits by kind and direction.
11. Per-engine reset is exact and independent.

### Replay and agents
1. Current-cycle \(p_t\) is computed before a request can be answered.
2. Reply contains \(p_t\), never \(p_{t+1}\).
3. Current-cycle push masks REQUEST.
4. Reply clears pending push.
5. Pending triggers coalesce and transmit the latest risk only.
6. Monitor re-evaluates exactly once after reply.
7. No second request is possible in the same cycle.
8. Alarm delivery precedes first-warning recording.
9. First warning is absorbing.
10. Failure-cycle warning remains LATE; no warning by failure is MISSED.
11. No message occurs after terminal failure.
12. Replay is deterministic for fixed artifacts and configuration.

### Fairness and evaluation
1. Fixed-age and decision-aware use identical predictor artifacts and risk outputs.
2. Sender function and parameters are identical.
3. Reply-reset mediation is logged, not conditioned away.
4. Packet schema and encoding hashes are identical.
5. Budget settings and initial states are identical.
6. Both profiles are run on every held-out engine.
7. Bootstrap resampling retains paired profile/policy outcomes by engine.
8. Request-effect counterfactual uses the same post-transaction budget for pre- and post-reply choices.
9. Full-reporting bytes are reported as actual cost, not claimed to be budget-matched.
10. No held-out outcome is used to tune state bins, thresholds, support, smoothing or fallback.

---

## 7. Outstanding questions returned to [RES]

1. **Predictor cross-fitting:** Specify the exact fit/tune/cross-fit/final-refit engine sets and which predictor generates tune states. How will OOF-versus-final predictor output shift be assessed and accepted?
2. **REQUEST target/deployment alignment:** Is the held-out post-reply rule the full-development refit \(\nu_\theta\), or the same cross-fitted/ensemble procedure used to generate REQUEST-branch outcomes? Define the exact artifact.
3. **State-time feature:** Must current engine cycle/elapsed engine age be included in \(\psi\)? The monitor knows its cycle, and the abstraction should not discard it without justification.
4. **State-generation coverage:** Which exact policies generate the development monitor states? How will support under decision-aware visitation be measured?
5. **Uncertainty criterion:** Which confidence-interval width triggers backoff: each outcome probability, maximum outcome width, expected loss, or a specified combined criterion?
6. **Tune-set reuse:** Are Brier/calibration summaries on tune engines descriptive tuning diagnostics, or is a separate development validation subset required?
7. **Budget-effect sign:** Accept removal of the claim \(OC\geq0\) under fixed-age continuation and interpret \(OC\) as a signed budget effect?
8. **Bootstrap implementation:** Confirm that the bootstrap packet is the same single initial PUSH triggered by “no semantic update yet”, not an additional second risk packet.
9. **Profile-specific threshold:** Confirm whether \(\tau_\theta\) is profile-specific in the fixed-age continuation; the text proposes that default but leaves it for preregistration.
10. **Tie tolerance and probability precision:** Specify deterministic numerical comparison precision alongside \(\epsilon_{tie}\).

These are the remaining matters that require RES/researcher decisions. ENG does not choose numerical thresholds, bins, support cutoffs, confidence levels, packet sizes, token rates, burst values, loss weights or profile values.

---

## 8. Final implementation-readiness assessment

### Technically feasible
- Four-outcome counterfactual replay estimand.
- Fixed-age continuation and one-step post-reply improvement.
- Same-cycle causal request/reply using already-computed \(p_t\).
- Engine-grouped cross-fitting as a development-only procedure.
- Unique-engine support, hierarchical backoff and fixed-age fallback.
- Hard-budget-only objective and rate/burst token bucket.
- Full-bucket startup and exact fixed-point accrual.
- Reply-reset sender mediation under a total-system estimand.
- Common warning sink with system-wide application-byte charging.
- Paired profile evaluation and deterministic tie-breaking.
- Existing first-warning scoring semantics.

### Not feasible as currently stated
- The claim that the budget opportunity-cost term must be nonnegative under the fixed-age continuation.
- The current repository as an executable v0.2 implementation: the agent, policy, replay and predictor code are still placeholders; the ledger/bucket do not implement the v0.2 manager contract.

### Feasible after clarification
- Predictor OOF/final-refit data arrangement and output-distribution alignment.
- Cross-fitted post-reply rule versus final deployed post-reply rule.
- State abstraction time/context and behaviour-policy coverage.
- Exact uncertainty-width/backoff criterion and tune-set diagnostic interpretation.
- Single bootstrap packet semantics.
- Final numerical tie precision and profile threshold convention.

### Final verdict

**CONDITIONALLY FEASIBLE — NOT YET READY FOR IMPLEMENTATION.**

V0.2 has resolved most of the substantive v0.1 concerns. The remaining issues are tractable and do not require changing the frozen predictor, outcome windows, engine-level split-before-windowing, application-byte accounting or common packet-encoding principle.

Before CDX starts, RES should correct the signed budget-effect claim and define the cross-fitting/deployment alignment. The researcher must then approve v0.2 and its proposed decisions. ENG can subsequently confirm implementation readiness against the final approved text.

**No Python code was written. No tests were run. No frozen choices were changed. No entries were added to context/02_DECISIONS.md, and experiments/PREREG.md was not modified.**

**[ENG] independent v0.2 review completed.**
