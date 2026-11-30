"""Replay engine: feed one complete run-to-failure engine through (edge, monitor, policy) cycle by cycle,
log every message, return first_warning_cycle + ledger. Replay stops at the failure cycle."""


def replay_engine(engine_df, predictor, policy, ledger, bucket):
    raise NotImplementedError("Phase 1-3")
