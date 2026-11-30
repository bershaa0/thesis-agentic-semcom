# DECISION LOG (append-only; newest last). Format: ID, date, decision, why, who decides.
# Frozen choices live in configs/default.yaml and change ONLY via an entry here.

## D-001 | 2026-11-30 | Evaluate on FD001 train file with engine-grouped CV
Why: only complete run-to-failure trajectories expose the 5-30 cycle window. Test file = secondary check.

## D-002 | 2026-11-30 | Predictor frozen across all policies
Why: differences must be attributable to the communication policy, not prediction quality.

## D-003 | 2026-11-30 | Bytes = application-level serialized bytes (placeholder sizes)
Why: simple, inspectable; thesis states explicitly it is not network traffic.

## D-004 | 2026-11-30 | Agentic AI means autonomous multi-agent systems
Why: supervisor clarified that agentic refers to autonomous multi-agent systems. The thesis therefore specifies two goal-directed software agents with distinct local observations, internal states, objectives, action sets and autonomous decision policies. An LLM planner is not required and remains out of scope.
Scope: conceptual clarification only. No change to the frozen predictor, outcome windows, engine-level splitting, application-byte accounting or common packet-encoding principle.
Who decides: Researcher, following supervisor clarification.
