"""Deterministic, paired reporting from the accepted ReplayResult."""

from collections import Counter
from fractions import Fraction
from statistics import median

from thesis_lab.access import mean
from thesis_lab.s1_scope import identity
from thesis_lab.scoring import Outcome, classify

from .adapter import ARMS, REFERENCE, replay_adapters

CONTROLS = ("EXP-00", REFERENCE)


def decisions(run):
    return {(event.cycle, event.stage): event.decision.action for event in run.decisions}


def check_budget(run, rate, cap):
    budget = run.budget
    balance = budget.initial
    if balance != cap or len(budget.refills) != run.observed_cycles:
        raise ValueError("invalid initial balance or refill coverage")
    messages = iter(budget.messages)
    event = next(messages, None)
    for cycle, refill in enumerate(budget.refills, 1):
        after = min(Fraction(cap), balance + Fraction(rate, 100))
        if (refill.cycle, refill.balance_before, refill.balance_after) != (cycle, balance, after):
            raise ValueError("replay refill differs from token bucket")
        balance = after
        while event is not None and event.packet.cycle == cycle:
            after = balance - len(event.encoded)
            if after < 0 or (event.balance_before, event.balance_after) != (balance, after):
                raise ValueError("packet debit does not conserve actual serialized bytes")
            balance = after
            event = next(messages, None)
    if event is not None or balance != budget.balance:
        raise ValueError("unmatched packet cycle or final balance")


def replay_group(settings, scope, reference, risks, write):
    adapters = replay_adapters(settings, scope, reference)
    by_arm = {arm: [] for arm in ARMS}
    weights = dict(zip(Outcome, settings.s2["profiles"][scope.profile]["loss"], strict=True))
    for risk in risks:
        runs = {}
        for arm in ARMS:
            policy = adapters[arm]()
            run = policy.run(risk)
            lookups = [] if policy.monitor is None else policy.monitor.lookups
            runs[arm] = (run, lookups)
        control_actions = {arm: decisions(runs[arm][0]) for arm in CONTROLS}
        for arm, (run, lookups) in runs.items():
            check_budget(run, scope.rate, settings.s2["budget"]["cap"])
            if (run.outcome is not classify(run.first_warning_cycle, len(risk.values), tuple(settings.s2["timely"]))
                    or run.trajectory_cycles != len(risk.values)):
                raise ValueError("warning scoring or trajectory coverage mismatch")
            budget = run.budget
            own_actions = decisions(run)
            monitor_events = tuple(event for event in run.decisions if event.stage == "monitor")
            if arm != REFERENCE and len(lookups) != len(monitor_events):
                raise ValueError("incomplete monitor lookup trace")
            diffs = {
                control: [(cycle, stage, own_actions.get((cycle, stage)), other.get((cycle, stage)))
                          for cycle, stage in sorted(own_actions.keys() | other.keys())
                          if own_actions.get((cycle, stage)) != other.get((cycle, stage))]
                for control, other in control_actions.items()
            }
            key = {"fold": scope.deployment.fold, "profile": scope.profile, "rate": scope.rate,
                   "reference": scope.reference_id, "engine": risk.engine, "policy": arm}
            statuses = Counter(lookup.status for lookup in lookups)
            edge_actions = Counter("respond" if event.delivery == "reply" else
                                   "push" if event.delivery in ("bootstrap", "push") else "wait"
                                   for event in run.edge_decisions)
            result = {
                **key, "warning_cycle": run.first_warning_cycle, "outcome": run.outcome,
                "warning_loss": weights[run.outcome], "observed_cycles": run.observed_cycles,
                "trajectory_cycles": run.trajectory_cycles, "bytes": budget.total,
                "bytes_by_kind": budget.by_kind, "bytes_by_direction": budget.by_direction,
                "bytes_per_100_observed_cycles": Fraction(100 * budget.total, run.observed_cycles),
                "monitor_actions": dict(Counter(event.decision.action for event in run.decisions)),
                "edge_actions": dict(edge_actions), "lookup_status": dict(statuses),
                "action_difference_counts": {control: len(rows) for control, rows in diffs.items()},
            }
            trace = {
                **key, "stream": risk.artifact, "codec": run.schema_fingerprint,
                "deployment_family": None if arm == REFERENCE else scope.deployment.fingerprint,
                "decisions": run.decisions, "edge": run.edge_decisions,
                "lookups": [{"cycle": event.cycle, "action": look.action, "status": look.status, "level": look.level,
                             "parent_sha256": None if look.parent is None else identity(look.parent)}
                            for event, look in zip(monitor_events, lookups)],
                "budget": budget, "action_differences": diffs,
            }
            write("engines.jsonl", result)
            write("traces.jsonl", trace)
            by_arm[arm].append(result)
    for summary in summarize_group(by_arm):
        write("summaries.jsonl", summary)
    return sum(map(len, by_arm.values()))


def summarize_group(by_arm):
    indexes = {arm: {row["engine"]: row for row in rows} for arm, rows in by_arm.items()}
    summaries = []
    for arm, rows in by_arm.items():
        if not rows or len(indexes[arm]) != len(rows) or any(indexes[arm].keys() != indexes[ref].keys() for ref in CONTROLS):
            raise ValueError("incomplete or duplicate paired engine rows")
        outcomes = {outcome: sum(row["outcome"] == outcome for row in rows) for outcome in Outcome}
        losses = [Fraction(row["warning_loss"]) for row in rows]
        lookup_counts = Counter()
        for row in rows:
            lookup_counts.update(row["lookup_status"])
        comparisons = {}
        for control in CONTROLS:
            deltas = [
                {"engine": row["engine"], "loss_delta": row["warning_loss"] - other["warning_loss"],
                 "bytes_delta": row["bytes"] - other["bytes"]}
                for row in rows
                for other in (indexes[control][row["engine"]],)
            ]
            loss_deltas = [delta["loss_delta"] for delta in deltas]
            byte_deltas = [delta["bytes_delta"] for delta in deltas]
            comparisons[control] = {
                "engine_deltas": deltas, "mean_loss_delta": mean(loss_deltas),
                "median_loss_delta": median(map(Fraction, loss_deltas)),
                "improved": sum(delta < 0 for delta in loss_deltas),
                "unchanged": sum(delta == 0 for delta in loss_deltas),
                "worsened": sum(delta > 0 for delta in loss_deltas),
                "worst_signed_loss_delta": max(loss_deltas),
                "worst_deterioration": max(0, *loss_deltas), "mean_bytes_delta": mean(byte_deltas),
                "median_bytes_delta": median(map(Fraction, byte_deltas)),
                "total_bytes_delta": sum(byte_deltas),
            }
        statuses = dict.fromkeys(("exact-deviation", "pooled-deviation", "reference-no-improvement",
                                   "unsupported-reference-fallback", "no-feasible-deviation"), 0)
        statuses.update(lookup_counts)
        lookups = sum(statuses.values())
        summaries.append({
            **{key: rows[0][key] for key in ("fold", "profile", "rate", "reference", "policy")},
            "n_engines": len(rows), "outcome_counts": outcomes,
            "outcome_rates": {outcome: Fraction(n, len(rows)) for outcome, n in outcomes.items()},
            "mean_loss": mean(losses), "median_loss": median(losses),
            "mean_bytes": mean(row["bytes"] for row in rows),
            "mean_bytes_per_100_observed_cycles": mean(row["bytes_per_100_observed_cycles"] for row in rows),
            "lookup_counts": statuses,
            "lookup_rates": {status: Fraction(n, lookups) if lookups else None for status, n in statuses.items()},
            "lookups_with_feasible_deviations": lookups - statuses["no-feasible-deviation"],
            "lookups_with_supported_deviations": sum(statuses[status] for status in
                ("exact-deviation", "pooled-deviation", "reference-no-improvement")),
            "paired": comparisons,
        })
    return summaries
