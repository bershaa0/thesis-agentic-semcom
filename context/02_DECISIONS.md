# DECISION LOG (append-only; newest last). Format: ID, date, decision, why, who decides.
# Frozen choices live in configs/default.yaml and change ONLY via an entry here.

## D-001 | 2026-11-30 | Evaluate on FD001 train file with engine-grouped CV
Why: only complete run-to-failure trajectories expose the 5-30 cycle window. Test file = secondary check.

## D-002 | 2026-11-30 | Predictor frozen across all policies
Why: differences must be attributable to the communication policy, not prediction quality.

## D-003 | 2026-11-30 | Bytes = application-level serialized bytes (placeholder sizes)
Why: simple, inspectable; thesis states explicitly it is not network traffic.
