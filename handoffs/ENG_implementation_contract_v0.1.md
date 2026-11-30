# [ENG] Provisional Implementation Contract v0.1 — Agent Decision Models v0.2.3

**Date:** 2026-11-30  
**Input baseline:** RES commit `6eb3521a566ca6f804a257b15b3a44dd95146982`  
**Specification:** `proposal/agent_decision_models_v0.2.3.md`  
**Status:** **PROVISIONAL — NOT CLEARED FOR CDX**  
**Purpose:** Define the minimum engineering boundaries for the restricted development pipeline after Phase 1 is cleared and the researcher explicitly authorises Phase 2.

This contract is an engineering interface proposal, not implementation permission. It selects no scientific parameters, engine allocation, thresholds, bins, packet costs, token allowance, bootstrap settings or acceptance tolerances. It does not authorise access to (D_{shift}) or (D_{test}).

---

## 1. System architecture and ownership

The implementation must preserve the two-agent architecture and one central budget owner:

```text
FD001 engine rows
       |
engine-level role manifest (split before windows/features)
       |
       +--> D_pred --> frozen sensor predictor --> OOF risk streams
       |                                      |
       |                                      +--> decision-value branch targets
       |
       +--> D_tune --> declared policy/state calibration only
       |
       +--> D_shift --> sealed independent validation (later phase)
       |
       +--> D_test  --> sealed final evaluation (later phase)

Replay cycle
   Edge agent ---- proposed PUSH ----+
       |                             |
       +---- current risk p_t        v
                                SharedBudgetManager
   Monitor agent -- WARN/WAIT/REQUEST |
       |                             |
       +---- request/reply transaction
       |
       +---- warning sink alarm -----+
                                     |
                               Byte ledger + trace
```

- Edge agent: sensor access, frozen predictor output, sender state and PUSH/RESPOND decisions.
- Monitor agent: delivered semantic history, message age, urgency profile, budget/action feasibility and WARN/WAIT/REQUEST decision.
- SharedBudgetManager: the sole authority for token accrual, affordability, atomic commitment and byte ledger.
- Replay engine: deterministic event sequencing and state transition.
- Offline scorer/analysis: may access failure cycle and future rows only after replay; no such fields may enter agent observations or runtime features.

## 2. Data and role-manifest contract

### 2.1 Required data interface

- Load the canonical FD001 training file and preserve engine/cycle keys.
- Validate row schema, finite values, unique `(engine_id, cycle)`, consecutive cycle ordering and run-to-failure structure.
- Split by engine ID before any window or feature generation.
- Preserve the current five outer folds, seed and 20 (D_{test})/20 (D_{tune}) per-fold structure.
- Represent the remaining 60 engines as an unallocated residual pool until the researcher approves evidence-derived (D_{pred}/D_{shift}) counts and IDs.
- The current three-role `engine_folds` output must not be labelled a completed four-role manifest.

### 2.2 Role manifest

The eventual manifest must be immutable and machine-readable, with at least:

- outer fold ID;
- persistent engine ID;
- exactly one role within that fold: (D_{pred}), (D_{tune}), (D_{shift}), or (D_{test});
- role-allocation version/hash;
- inner OOF fold assignment for (D_{pred}) engines;
- predictor artifact/training-engine lineage.

Required validation: no within-fold overlap; exactly 20 (D_{test}) and 20 (D_{tune}) engines per fold; (|D_{pred}|+|D_{shift}|=60); every engine is assigned to (D_{test}) exactly once across outer folds; pooled inference clusters by persistent engine ID.

No role counts or IDs may be filled by CDX before researcher approval.

## 3. Frozen predictor and decision-value estimator

### 3.1 Frozen sensor predictor

- Preserve the single gradient-boosted classifier and the failure-within-30-cycles target.
- Fit the predictor on (D_{pred}) only.
- Generate OOF predictions for every (D_{pred}) engine using deterministic inner engine folds; each engine's OOF predictor excludes that engine and all its rows.
- Record predictor training-engine IDs/counts and artifact hashes for every OOF and full-fit model.
- Generate runtime risk only from trailing/current sensor observations; no centered windows, future sensor rows, true RUL, failure cycle, engine lifetime, absolute cycle or percentage-of-life feature may enter the runtime model.
- (D_{tune}) may be used for declared policy/state calibration, not to fit, retrain or recalibrate the sensor predictor.

### 3.2 Decision-value estimator

- Input only monitor-observable semantic state, profile, exact budget/action-feasibility state and permitted message history.
- Output a normalised four-outcome probability vector for each supported feasible action and declared continuation.
- Use only OOF semantic streams/branch outcomes from (D_{pred}) for estimator fitting.
- REQUEST training targets and deployment must use the same fixed (pi^{post}_\theta) exactly once, then the same continuation (mu_\theta).
- Do not use true RUL, future sensor data, untransmitted edge risk or absolute engine time as runtime inputs.
- Implement the corrected D-015 UCB only after RES has resolved ENG-001. Until then the action-selection confidence gate is disabled.

## 4. SharedBudgetManager and packet ledger

A single `SharedBudgetManager` must own token balance and ledger. Agents submit proposed packet/transaction events; they never independently debit the bucket or charge the ledger.

Required operations (names illustrative, interface semantics binding):

- `begin_cycle(engine_id, cycle)`: apply exactly one refill/cap operation.
- `can_commit_packet(kind)`: check affordability without mutation.
- `commit_packet(kind, event_id, direction, metadata)`: atomically debit once and append one ledger event.
- `commit_request_reply(transaction_id)`: all-or-nothing request+reply commitment; record two category rows exactly once.
- `commit_alarm(policy_origin, event_id)`: charge one alarm packet exactly once to the common logical sink.
- `snapshot()`: expose current balance and immutable accounting state for replay.
- `finalize_engine()`: assert balance/ledger conservation and report per-kind totals.

Binding invariants:

1. Full initial balance (B_0=K) per engine.
2. Exact fractional accrual (ho=G/100), using rational or exact fixed-point arithmetic; no repeated floating-point rounding.
3. (0leq Bleq K) at every event boundary.
4. Request/reply is atomic; both packet costs are included or neither is.
5. Each committed packet has one debit and one ledger event.
6. Each successful alarm delivery is charged once and is not also counted as an edge-monitor hop.
7. Per-kind and per-direction totals reconcile to the system total.
8. Packet sizes and (G,K) are read from the locked run configuration; current YAML values are placeholders until then.

The common logical warning sink is an accounting boundary. Do not simulate or claim physical routing, latency, packet loss or energy.

## 5. Deterministic replay/event contract

For every observed engine cycle:

1. Apply one token refill/cap.
2. Edge observes current (X_t) and computes (p_t) using only (X_{\leq t}).
3. Edge updates sender state and evaluates the push trigger.
4. If PUSH is selected and affordable, commit/deliver current (p_t); update the monitor's delivered-message state.
5. Monitor constructs its exact feasible-action signature. If a successful current-cycle push delivered (p_t), mask REQUEST.
6. Monitor selects one action from feasible WARN/WAIT/REQUEST.
7. If WARN: commit one alarm packet, then record first warning and make the warning outcome absorbing.
8. If REQUEST: atomically commit request+reply; return the already-computed current (p_t); update the monitor message state and edge semantic-delivery reference; clear pending push.
9. Apply the fixed post-reply threshold rule exactly once using the post-transaction budget. If it delivers WARN, commit one alarm packet and record first warning.
10. No recursive request in the same cycle.
11. After permitted actions on the failure-cycle row, if no warning has been delivered, record MISSED and terminate; do not advance to a fictitious cycle or deliver post-terminal messages.

State transition requirements:

- Successful PUSH and successful REPLY both reset the semantic-delivery reference.
- Successful PUSH and successful REPLY both clear the coalesced pending-push flag.
- A pending trigger stores only a boolean flag; when affordable, transmit latest current-cycle risk, never a stale queued value.
- A successful current-cycle PUSH masks same-cycle REQUEST.
- The edge sender function and parameters remain identical across fixed-age and decision-aware variants; reply-mediated push-schedule changes are part of the total system effect.

## 6. Decision selection, support and inference

- The fixed-age action (a_\mu) is always the fallback and must be feasible.
- Candidate actions must share the exact row-specific reference action, exact feasible-action signature and common matched rows.
- Family membership is fixed from (D_{pred}) original-sample support before bootstrap weights or observed loss rankings are examined.
- Use one strictly positive exponential multiplier per persistent engine ID, shared across all comparisons/folds/profiles in the family.
- The D-015 simultaneous upper-bound sign is currently blocked by ENG-001; do not implement until the corrected RES specification is reviewed.
- Unsupported actions must never be assigned zero loss or an invented forecast.
- RES must resolve ENG-003 before request-value diagnostics or any implementation relying on (V_0).
- RES must resolve ENG-004 before implementing the independent calibration-mass gate.

No (n_{min}), bins, backoff rules, bootstrap count, confidence level, seed or tie tolerance is selected here.

## 7. Validation and allocation boundary

- (D_{tune}) is for tuning only.
- (D_{shift}) is sealed for one-time independent validation after the preregistration is locked.
- (D_{test}) remains sealed until the independent validation passes and ENG grants final clearance.
- D-014 requires development-only predictor learning curves for (n_{pred,min}) and a development-only design-stage precision analysis for (n_{shift,min}).
- RES must resolve ENG-005's per-fold versus pooled persistent-engine definition before the allocation analysis.
- If the 60-engine residual pool cannot satisfy the evidence-derived minima, report infeasibility. Do not borrow test/tune engines, merge (D_{shift}) into (D_{tune}), or activate D-013 automatically.

## 8. Required development tests

At minimum:

- split-before-windowing and no within-fold role overlap;
- one outer-test assignment per persistent engine;
- OOF predictor excludes every row of its held-out engine;
- no future sensor, true RUL, failure cycle or lifetime feature in runtime agent inputs;
- deterministic feature generation and predictor lineage;
- current-cycle push masks REQUEST;
- successful reply resets semantic-delivery reference and clears pending push;
- pending pushes coalesce and transmit latest current risk;
- one refill per observed cycle and full initial bucket;
- exact fractional accrual and burst-cap enforcement;
- request/reply atomicity and exactly-once packet ledger;
- alarm charged exactly once across monitor-led and edge-alarm policies;
- per-kind/per-direction byte totals reconcile to total;
- deterministic event replay and terminal-cycle handling;
- fixed post-reply rule shared by training targets and deployment;
- fixed-age and decision-aware variants share sender function/configuration;
- D-015 matched-row and persistent-engine cluster identity checks;
- unsupported-action/fallback statuses are mutually exclusive;
- paired profile replay preserves engine pairing.

Tests for D-015 upper-bound eligibility and (C_{mass}) must wait until ENG-001 and ENG-004 are resolved.

---

## 9. Configuration and implementation boundary

Separate the configuration into:

- **Frozen design choices:** dataset, target horizon, primary warning window, engine-level split-before-windowing, predictor identity, common packet-encoding principle and approved event/accounting semantics.
- **Unlocked preregistration parameters:** loss weights, role minima/allocations, bins, support thresholds, tolerances, bootstrap settings, packet sizes, token rate/burst cap, sender/profile thresholds and tie tolerance.

The numeric values currently in `configs/default.yaml` are placeholders, not approved experiment settings. The locked PREREG and run-specific config must agree before any experiment.

**This contract is not CDX authorisation.** Phase 1 remains open pending RES corrections. Phase 2 may begin only after ENG re-review and explicit researcher approval of the restricted development-only scope. No (D_{shift}) validation or (D_{test}) evaluation is authorised by this document.
