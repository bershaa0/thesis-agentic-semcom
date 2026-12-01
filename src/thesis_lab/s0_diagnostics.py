"""S0 diagnostic measurements and explicit availability/coverage reporting."""

from __future__ import annotations

from bisect import bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from fractions import Fraction

from .access import exact, losses, mean
from .agent import Action
from .b1 import PRIORITY
from .scoring import Outcome

MANDATORY = frozenset({
    "A1_attempts", "A1_absolute_paired_brier", "A1_dispersion_stability", "A1_log_loss",
    "A1_cil", "A1_ap_prevalence", "A1_fit_class_branch_support", "A1c_five_fold",
    "paired_predictor_lineage", "risk_marginals", "risk_ks_wasserstein",
    "threshold_crossings", "received_risk_changes", "joint_occupancy",
    "value_brier", "value_cil", "value_reliability", "value_supported_mass",
    "b1_family_support", "lookup_status_backoff", "fallback_occupancy",
    "request_values", "request_effect", "warning_loss_timely", "application_bytes",
    "transaction_delivery_reset",
})
STRUCTURAL = frozenset({
    "manifest_provenance", "role_access", "causal_artifacts", "a1_complete",
    "required_replays", "valid_b1_matching", "fixed_continuation", "event_score_bytes", "one_use_ledger",
})


@dataclass(frozen=True)
class Diagnostic:
    value: object | None
    reason: str | None = None

    def __post_init__(self):
        if (self.value is None) != bool(self.reason):
            raise ValueError("a diagnostic needs either a value or an availability reason")


@dataclass(frozen=True)
class MetricKey:
    metric: str
    fold: int
    policy: str
    profile: str
    budget: str
    stream: str
    cohort: str


def validate_registry(required, reports):
    raise TypeError("validation requires reports from the frozen synthetic workflow")


def structural_evidence(*_args, **_kwargs):
    raise TypeError("caller assertions cannot supply structural evidence")


def a1_metrics(attempts, fit_support):
    """Keep per-attempt scores and same-size stability, including invalid attempts."""
    attempts = tuple(attempts)
    if not attempts or set(fit_support) != {item.instance for item in attempts}:
        raise ValueError("A1 reporting requires support instrumentation for every attempt")
    reports = []
    sizes = defaultdict(list)
    for attempt in attempts:
        spec, score = attempt.instance, attempt.score
        report = {"instance": spec, "status": attempt.status, "support": fit_support[spec]}
        if score is not None and attempt.status != "INCONCLUSIVE":
            sizes[spec.fold, spec.candidate, spec.actual_count].append(score.difference)
            report.update(
                rows=sum(item.rows for item in score.engines), engine_scores=score.engines,
                brier=mean(item.model for item in score.engines),
                comparator=mean(item.comparator for item in score.engines),
                difference=score.difference, dispersion=score.dispersion,
                prevalence=score.prevalence, cil_signed=score.signed_cil, cil_abs=abs(score.signed_cil),
                log_loss=score.log_loss, weighted_ap=score.average_precision, unavailable=score.unavailable,
            )
        else:
            report["unavailable"] = (attempt.reason or "incomplete_required_scores",)
        reports.append(report)
    return {
        "attempts": tuple(reports),
        "size_stability": {key: (len(values), min(values), max(values))
                           for key, values in sizes.items()},
    }


def lookup_metrics(policy, replays, *, required):
    required = tuple(required)
    if not required or len(set(required)) != len(required) or set(replays) != set(required):
        raise ValueError("complete declared replay cohort is required")
    statuses = ("exact-deviation", "pooled-deviation", "reference-no-improvement",
                "unsupported-reference-fallback", "no-feasible-deviation")
    per_engine = {}
    for engine in required:
        decisions = [event for event in replays[engine].decisions if event.stage == "monitor"]
        if not decisions:
            raise ValueError("required monitor replay has zero decision points")
        selections = [policy.family.choose(event.observation,
                                          rank_tolerance=policy.ranking_tolerance,
                                          costs=policy.immediate_costs) for event in decisions]
        if any(selection.action is not event.decision.action
               for selection, event in zip(selections, decisions)):
            raise ValueError("frozen B1 lookup does not match replay trace")
        counts = Counter(selection.status for selection in selections)
        fallback = counts["unsupported-reference-fallback"]
        eligible_rows = len(decisions) - counts["no-feasible-deviation"]
        per_engine[engine] = {
            "decisions": len(decisions), "eligible_rows": eligible_rows,
            "status_rates": {status: Fraction(counts[status], len(decisions)) for status in statuses},
            "backoff_counts": dict(Counter(selection.level for selection in selections)),
            "fallback_overall": Fraction(fallback, len(decisions)),
            "fallback_eligible_only": Diagnostic(Fraction(fallback, eligible_rows)) if eligible_rows
            else Diagnostic(None, "no_feasible_deviation"),
        }
    table = policy.family
    conditional = [item["fallback_eligible_only"].value for item in per_engine.values()
                   if item["fallback_eligible_only"].value is not None]
    return {
        "by_engine": per_engine, "family_size": len(table.comparisons),
        "original_support": dict(table.support), "comparisons": dict(table.comparisons),
        "status_mean": {status: mean(item["status_rates"][status] for item in per_engine.values())
                        for status in statuses},
        "fallback_overall": mean(item["fallback_overall"] for item in per_engine.values()),
        "fallback_overall_max": max(item["fallback_overall"] for item in per_engine.values()),
        "fallback_eligible_only": Diagnostic(mean(conditional)) if conditional
        else Diagnostic(None, "no_feasible_deviation"),
        "fallback_eligible_max": Diagnostic(max(conditional)) if conditional
        else Diagnostic(None, "no_feasible_deviation"),
        "fallback_eligible_engines": len(conditional),
    }


def distribution_pair(left, right, thresholds):
    """Marginals, empirical KS/Wasserstein-1 and signed threshold occupancy differences."""
    if not left or set(left) != set(right):
        raise ValueError("paired predictor streams must use exactly the same nonempty keys")
    left = {key: exact(value) for key, value in left.items()}
    right = {key: exact(value) for key, value in right.items()}
    a, b = list(left.values()), list(right.values())
    thresholds = tuple(map(exact, thresholds))
    if any(not 0 <= v <= 1 for v in (*a, *b, *thresholds)):
        raise ValueError("invalid probability or threshold")
    points = sorted(set(a + b))
    ca, cb = Counter(a), Counter(b)
    gaps, count_a, count_b = [], 0, 0
    for point in points:
        count_a += ca[point]
        count_b += cb[point]
        gaps.append(Fraction(abs(count_a - count_b), len(a)))
    engines = {}
    for engine, cycle in left:
        engines.setdefault(engine, []).append((engine, cycle))
    weighted_a, weighted_b = Counter(), Counter()
    for keys in engines.values():
        weight = Fraction(1, len(engines) * len(keys))
        for key in keys:
            weighted_a[left[key]] += weight
            weighted_b[right[key]] += weight
    weighted_delta, weighted_gaps = Fraction(), []
    for point in points:
        weighted_delta += weighted_a[point] - weighted_b[point]
        weighted_gaps.append(abs(weighted_delta))
    per_engine = {
        engine: {
            "marginals": tuple((min(values[key] for key in keys), mean(values[key] for key in keys),
                                max(values[key] for key in keys)) for values in (left, right)),
            "mean_absolute_difference": mean(abs(left[key] - right[key]) for key in keys),
            "crossings": tuple(
                (t, mean(int(left[key] >= t) for key in keys), mean(int(right[key] >= t) for key in keys),
                 mean(int((left[key] >= t) != (right[key] >= t)) for key in keys))
                for t in thresholds
            ),
        } for engine, keys in engines.items()
    }
    return {
        "marginals": ((min(a), mean(a), max(a)), (min(b), mean(b), max(b))),
        "ks": max(gaps),
        "wasserstein": sum(gap * (end - start)
                           for gap, start, end in zip(gaps, points, points[1:])),
        "threshold_counts": tuple((t, sum(v >= t for v in a), sum(v >= t for v in b),
                                   sum((left[key] >= t) != (right[key] >= t) for key in left))
                                  for t in thresholds),
        "by_engine": per_engine,
        "equal_engine_marginals": tuple(tuple(mean(item["marginals"][side][stat]
                                                  for item in per_engine.values())
                                              for stat in range(3)) for side in range(2)),
        "equal_engine_mean_absolute_difference": mean(item["mean_absolute_difference"]
                                                       for item in per_engine.values()),
        "equal_engine_ks": max(weighted_gaps),
        "equal_engine_wasserstein": sum(gap * (end - start)
                                       for gap, start, end in zip(weighted_gaps, points, points[1:])),
        "equal_engine_thresholds": tuple(
            (t, *(mean(item["crossings"][index][column] for item in per_engine.values())
                   for column in range(1, 4))) for index, t in enumerate(thresholds)
        ),
    }


def occupancy_pair(left, right, grid, *, required):
    required, grid = tuple(required), tuple(grid)
    if not required or not grid or len(set(required)) != len(required) or len(set(grid)) != len(grid):
        raise ValueError("nonempty distinct required cohort and cells required")
    if set(left) != set(required) or set(right) != set(required):
        raise ValueError("incomplete paired occupancy instrumentation")
    differences = {}
    for engine in required:
        a, b = Counter(left[engine]), Counter(right[engine])
        if not a or not b or not set(a.keys() | b.keys()) <= set(grid):
            raise ValueError("zero decisions or unknown cell is a structural error")
        differences[engine] = tuple(Fraction(a[cell], a.total()) - Fraction(b[cell], b.total())
                                    for cell in grid)

    def distances(vector):
        return sum(map(abs, vector)) / 2, max(map(abs, vector))
    by_engine = {engine: distances(vector) for engine, vector in differences.items()}
    return {"by_engine": by_engine, "mean_engine": tuple(map(mean, zip(*by_engine.values()))),
            "max_engine": tuple(map(max, zip(*by_engine.values()))),
            "aggregate": distances(tuple(map(mean, zip(*differences.values()))))}


def _probabilities(vector):
    p = tuple(map(exact, vector))
    if len(p) != len(Outcome) or any(v < 0 or v > 1 for v in p) or sum(p) != 1:
        raise ValueError("invalid four-outcome forecast")
    return p


@dataclass(frozen=True)
class ValueScoreRow:
    cycle: int
    outcome: Outcome
    forecast: tuple
    climatology: tuple


def outcome_climatology(training_outcomes):
    """Freeze the action/profile climatology from D_pred OOF outcomes only."""
    if not training_outcomes or any(not rows for rows in training_outcomes.values()):
        raise ValueError("complete local training outcomes required")
    if any(not isinstance(item, Outcome) for rows in training_outcomes.values() for item in rows):
        raise ValueError("invalid D_pred branch outcome")
    return tuple(mean(mean(int(item is outcome) for item in rows)
                      for rows in training_outcomes.values()) for outcome in Outcome)


def value_validation(*, required, decisions, rows, zero_reasons, bins, min_bin_engines):
    required = tuple(required)
    bins = tuple(map(exact, bins))
    if (
        not required or len(set(required)) != len(required) or set(decisions) != set(required)
        or any(type(n) is not int or n < 1 for n in decisions.values())
        or set(rows) != set(required) or tuple(sorted(set(bins))) != bins
        or any(not 0 < edge < 1 for edge in bins)
        or type(min_bin_engines) is not int or min_bin_engines < 1
    ):
        raise ValueError("invalid required scoring cohort, bins or decision instrumentation")
    zero = {engine for engine in required if not rows[engine]}
    if set(zero_reasons) != zero or any(
        reason not in {"infeasible_branch", "unsupported_forecast"} for reason in zero_reasons.values()
    ):
        raise ValueError("invalid or missing zero-score reasons")
    entries, scores, scored, engine_cil = defaultdict(lambda: defaultdict(list)), {}, {}, {}
    comparators = set()
    for engine, records in rows.items():
        seen, model, base = set(), [], []
        cil = defaultdict(list)
        scored[engine] = len(records) * len(Outcome)
        if len(records) > decisions[engine]:
            raise ValueError("scored branch rows exceed observed decisions")
        for record in records:
            if (
                record.cycle < 1 or record.cycle in seen
                or not isinstance(record.outcome, Outcome)
            ):
                raise ValueError("invalid or duplicate scoring row")
            seen.add(record.cycle)
            forecast = _probabilities(record.forecast)
            comparator = _probabilities(record.climatology)
            comparators.add(comparator)
            y = [int(value is record.outcome) for value in Outcome]
            model.append(sum((p - label) ** 2 for p, label in zip(forecast, y)))
            base.append(sum((p - label) ** 2 for p, label in zip(comparator, y)))
            for outcome, p, label in zip(Outcome, forecast, y):
                bin_id = bisect_right(bins, p)
                entries[outcome, bin_id][engine].append((p, label))
                cil[outcome].append(p - label)
        if model:
            scores[engine] = mean(model), mean(base)
            engine_cil[engine] = {key: mean(vals) for key, vals in cil.items()}
    if len(comparators) > 1:
        raise ValueError("paired scoring requires a frozen action/profile climatology")

    supported_entries = Counter()
    table = {}
    for outcome in Outcome:
        for index in range(len(bins) + 1):
            grouped = entries[outcome, index]
            n = sum(map(len, grouped.values()))
            supported = len(grouped) >= min_bin_engines
            table[outcome, index] = {
                "engines": len(grouped), "entries": n, "supported": supported,
                "forecast": mean(mean(p for p, _ in vals) for vals in grouped.values()) if n else None,
                "observed": mean(mean(y for _, y in vals) for vals in grouped.values()) if n else None,
            }
            if supported:
                supported_entries.update({engine: len(vals) for engine, vals in grouped.items()})
    gaps = [abs(item["forecast"] - item["observed"]) for item in table.values() if item["supported"]]
    scored_only = mean(Fraction(supported_entries[engine], scored[engine])
                       for engine in scores) if scores else None
    model_mean, base_mean = tuple(map(mean, zip(*scores.values()))) if scores else (None, None)
    brier_scored = (Diagnostic((model_mean, base_mean, model_mean - base_mean))
                    if scores else Diagnostic(None, "empty_scored_cohort"))
    cil_scored = (Diagnostic({outcome: abs(mean(vals[outcome] for vals in engine_cil.values()))
                             for outcome in Outcome})
                  if scores else Diagnostic(None, "empty_scored_cohort"))
    return {
        "E_req": required, "E_score": tuple(sorted(scores)), "E_zero": tuple(sorted(zero)),
        "coverage": Fraction(len(scores), len(required)), "zero_reasons": dict(zero_reasons),
        "entries_by_engine": scored,
        "bin_table": table, "CE": Diagnostic(max(gaps)) if gaps else Diagnostic(None, "empty_supported_bins"),
        "C_mass_scored": Diagnostic(scored_only) if scores else Diagnostic(None, "empty_scored_cohort"),
        "C_mass": Diagnostic(scored_only) if not zero else Diagnostic(None, "zero_required_scored_entries"),
        "unsupported_mass": Diagnostic(1 - scored_only) if not zero else Diagnostic(None, "zero_required_scored_entries"),
        "brier": brier_scored if not zero else Diagnostic(None, "zero_required_scored_entries"),
        "cil": cil_scored if not zero else Diagnostic(None, "zero_required_scored_entries"),
        "brier_scored": brier_scored, "cil_scored": cil_scored,
    }


@dataclass(frozen=True)
class SupportedValue:
    expected_loss: Fraction
    population: tuple
    stratum: tuple

    def __post_init__(self):
        object.__setattr__(self, "expected_loss", exact(self.expected_loss))
        if self.expected_loss < 0 or not self.population or len(set(self.population)) != len(self.population):
            raise ValueError("supported value needs genuine matched rows and finite loss")


def _same_support(*values):
    return len({(value.population, value.stratum) for value in values}) == 1


def family_values(model, state, actions, profile_losses, *, allow_partial=False):
    """Translate a first common support cell into exact diagnostic branch losses."""
    weight = losses(profile_losses)
    forecast = model.common_forecasts(state, actions, allow_partial=allow_partial)
    return {
        action: SupportedValue(
            sum(p * weight[outcome] for outcome, p in zip(Outcome, _probabilities(item.probabilities))),
            item.row_keys, (model.fold, state.profile, item.parent, item.reference, item.feasible),
        )
        for action, item in forecast.items()
    }


def paired_request_losses(anchor, paired_outcomes, profile_losses):
    """Score paired paid/free outcomes on exactly the frozen comparison population."""
    if set(paired_outcomes) != set(anchor.population):
        raise ValueError("paid/free replay evidence must use the exact matched rows")
    weight = losses(profile_losses)
    grouped = defaultdict(list)
    for (engine, _), pair in paired_outcomes.items():
        if len(pair) != 2 or any(not isinstance(outcome, Outcome) for outcome in pair):
            raise ValueError("invalid matched paid/free branch outcome")
        grouped[engine].append(pair)
    return tuple(
        SupportedValue(mean(mean(weight[pair[column]] for pair in rows)
                            for rows in grouped.values()), anchor.population, anchor.stratum)
        for column in range(2)
    )

def no_request_value(feasible, estimates):
    actions = set(feasible) & {Action.WARN, Action.WAIT}
    if not actions or not set(estimates) <= actions:
        raise ValueError("invalid no-request feasibility or forecast scope")
    if not estimates:
        return Diagnostic(None, "unsupported_no_request"), None
    vals = tuple(estimates.values())
    if not _same_support(*vals):
        return Diagnostic(None, "no_common_support"), None
    chosen = min(vals, key=lambda value: value.expected_loss)
    if set(estimates) != actions:
        return Diagnostic(None, "partial_support"), chosen
    return Diagnostic(chosen), None


def request_values(feasible, no_request, *, paid=None, free=None):
    result, subset = no_request_value(feasible, no_request)
    if Action.REQUEST not in feasible:
        return {"V0": result, "subset_minimum": Diagnostic(subset) if subset else Diagnostic(None, "not_partial"),
                **{key: Diagnostic(None, "infeasible_request") for key in ("IB", "OC", "NV")}}
    v0 = result.value

    def contrast(left, right):
        if left is None or right is None or not _same_support(left, right):
            return Diagnostic(None, "missing_common_paired_support")
        return Diagnostic(left.expected_loss - right.expected_loss)

    ib, oc, nv = contrast(v0, free), contrast(paid, free), contrast(v0, paid)
    if all(result.value is not None for result in (ib, oc, nv)) and _same_support(v0, paid, free):
        if nv.value != ib.value - oc.value:
            raise ValueError("corrupt common-population request identity")
    return {"V0": result, "subset_minimum": Diagnostic(subset) if subset else Diagnostic(None, "not_partial"),
            "IB": ib, "OC": oc, "NV": nv}


def post_debit_choice(pre_reply, post_reply, reference, lookup, *, tolerance, costs):
    """Use pre-reply information at actual post-debit balance and feasibility."""
    state = replace(pre_reply, balance=post_reply.balance,
                    feasible=frozenset(post_reply.feasible & {Action.WAIT, Action.WARN}))
    if Action.WAIT not in state.feasible:
        raise ValueError("invalid post-debit feasibility")
    if lookup is None:
        return None, "missing_instrumentation"
    actual_reference = reference.step(state).action
    supported = lookup(state, actual_reference, state.feasible)
    if not set(supported) <= state.feasible:
        raise ValueError("lookup returned infeasible actions")
    if not supported or not _same_support(*supported.values()):
        return reference.post_reply(state).action, "threshold_fallback"
    tolerance = exact(tolerance)
    if tolerance < 0:
        raise ValueError("invalid ranking tolerance")
    minimum = min(value.expected_loss for value in supported.values())
    tied = (action for action, value in supported.items() if value.expected_loss - minimum <= tolerance)
    action = min(tied, key=lambda item: (costs[item], PRIORITY.index(item)))
    return action, "full" if set(supported) == state.feasible else "partial"


def request_effect(completed, observations):
    completed, observations = tuple(completed), tuple(observations)
    if len(set(completed)) != len(completed) or tuple(item[0] for item in observations) != completed:
        raise ValueError("missing or duplicate completed transaction instrumentation")
    if not completed:
        return {"count": 0, "rate": Diagnostic(None, "no_completed_transactions")}
    counts, transitions = Counter(), Counter()
    for _, action, post, reason in observations:
        if (
            post not in {Action.WAIT, Action.WARN}
            or (action is None and reason != "missing_instrumentation")
            or (action is not None and (action not in {Action.WAIT, Action.WARN}
                                        or reason not in {"full", "partial", "threshold_fallback"}))
        ):
            raise ValueError("invalid completed transaction diagnostic")
        counts[reason] += 1
        if action is not None:
            transitions[action, post] += 1
    n = len(completed) - counts["missing_instrumentation"]
    changed = sum(total for (before, after), total in transitions.items() if before != after)
    return {
        "count": len(completed), "counts": dict(counts), "transitions": dict(transitions),
        "coverage": Fraction(n, len(completed)),
        "rate": Diagnostic(Fraction(changed, n)) if n == len(completed) else Diagnostic(None, "unresolved_actions"),
        "complete_case": Diagnostic(Fraction(changed, n)) if n else Diagnostic(None, "no_available_actions"),
    }


def replay_metrics(run, profile_losses):
    warnings = int(run.outcome is Outcome.TIMELY)
    kinds = run.budget.by_kind
    delivered = [exact(event.packet.risk) for event in run.budget.messages
                 if event.packet.kind in {"risk_packet", "reply"}]
    return {
        "outcome": run.outcome, "loss": losses(profile_losses)[run.outcome], "timely": warnings,
        "bytes": run.budget.total, "bytes_per_100": Fraction(100 * run.budget.total, run.observed_cycles),
        "by_kind": kinds, "by_direction": run.budget.by_direction,
        "startup": sum(len(event.encoded) for event in run.budget.messages if event.subtype == "bootstrap"),
        "deliveries": Counter(event.delivery for event in run.edge_decisions if event.delivery),
        "received_risk_changes": tuple(current - previous
                                       for previous, current in zip(delivered, delivered[1:])),
    }


def replay_cohort(required, replays, profile_losses):
    required, replays = tuple(required), tuple(replays)
    records = dict(replays)
    if not required or len(set(required)) != len(required) or (
        len(records) != len(replays) or set(records) != set(required)
    ):
        raise ValueError("each required persistent engine needs one replay per configuration")
    by_engine = {engine: replay_metrics(run, profile_losses) for engine, run in records.items()}
    return {
        "by_engine": by_engine,
        "outcome_counts": {outcome: sum(row["outcome"] is outcome for row in by_engine.values())
                           for outcome in Outcome},
        "mean_loss": mean(row["loss"] for row in by_engine.values()),
        "timely_rate": mean(row["timely"] for row in by_engine.values()),
        "mean_bytes_per_100": mean(row["bytes_per_100"] for row in by_engine.values()),
    }


def optional_interval(point, *, scale=None, replicates=None):
    """Report disabled or invalid optional intervals without changing the point."""
    if scale is None:
        return point, Diagnostic(None, "intervals_inactive")
    try:
        if exact(scale) <= 0:
            return point, Diagnostic(None, "nonpositive_scale")
        if not replicates:
            return point, Diagnostic(None, "no_replicates")
        tuple(map(exact, replicates))
    except ValueError:
        return point, Diagnostic(None, "invalid_replicate_or_scale")
    return point, Diagnostic(None, "intervals_inactive")
