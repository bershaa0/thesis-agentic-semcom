# HANDOFF — [RES] to [ENG]
**Task:** Technical review of Agent Decision Models v0.1  
**Specification:** \`proposal/agent_decision_models_v0.1.md\`  
**Status:** Draft; no approval or implementation authorisation yet  
**Source of truth:** GitHub repository \`bershaa0/thesis-agentic-semcom\`

## 1. Review objective

Assess whether the mathematical model can be translated into a deterministic, reproducible software replay without changing the frozen research design. Do not implement code during this review.

## 2. Required review

Please review and return a structured response on:

1. **Shared budget:** atomic reservation of request + reply; both packets logged/charged once; shared token state; per-engine reset; refill and burst behaviour.
2. **Cycle sequencing:** edge observes/predicts → optional push → monitor decision → optional request/reply → one post-reply WARN/WAIT decision → warning or next cycle.
3. **Frozen predictor interface:** current risk estimate available to edge every cycle; monitor sees only delivered semantic packets.
4. **Decision-value estimation:** feasibility of a development-only lookup/value table using only monitor-observable semantic history; no second raw-sensor prognostic model; no held-out fitting.
5. **Action feasibility:** WARN requires alarm bytes; REQUEST requires request + reply bytes; WAIT is always feasible.
6. **Alarm semantics:** origin, destination, direction and budget path for monitor-led and edge-issued alarms.
7. **Initialisation:** initial token balance, first report, config-message handling and failure-cycle decision ordering.
8. **Fairness:** fixed-age and decision-aware variants share the same edge sender, packet encodings, engine folds and budget settings; only monitor request selection varies.

## 3. Please flag these as explicit blockers if unresolved

- Whether a same-cycle immediate reply can be represented without replay look-ahead.
- Whether the current token bucket can reserve a complete request/reply transaction.
- Whether a decision-value table is compatible with the project's "one frozen predictor" scope.
- Whether the existing first-warning scorer's failure-cycle convention matches the proposed replay sequence.
- Whether an alarm is part of the budgeted link or an external endpoint message.

## 4. Required output from [ENG]

Return:
- **Feasible as written:** items that need no change.
- **Feasible with clarification:** exact clarification required.
- **Not feasible:** technical reason and smallest alternative that preserves frozen choices.
- **Research decisions required:** items that must return to [RES]/researcher.
- **Proposed implementation contract:** interfaces, state fields, event order and invariant checks, without writing Python.

Do not choose loss weights, urgency profiles, sender thresholds, byte sizes, budget values or tie-breaking rules. These require [RES]/researcher approval and preregistration.

## 5. Handoff boundaries

- [RES] owns scientific validity and mathematical revisions.
- [ENG] owns feasibility review and implementation requirements.
- [CDX] owns Python development only after the specification and engineering contract are approved.

No assumption is made that [ENG] or [CDX] has reviewed this document. No implementation is authorised by this handoff.
