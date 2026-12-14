import math
from dataclasses import replace
from fractions import Fraction

import numpy as np
import pytest

from thesis_lab.agent import Action, Decision, Observation
from thesis_lab.diagnostics import BranchEvidence, Comparison, ReferenceStatus, matched_support
from thesis_lab.replay import BranchTargets, DecisionEvent
from thesis_lab.scoring import Outcome
from thesis_lab.stats import simultaneous_upper_bounds


def evidence(engine, cycle, candidate, *, reference=Action.WAIT):
    feasible = frozenset({Action.WAIT, Action.WARN})
    observation = Observation(0.1, 3, None, "push", "fixture", Fraction(10), feasible)
    event = DecisionEvent(cycle, "monitor", observation, Decision(reference, "fixture"), False)
    alternative = next(iter(feasible - {reference}))
    outcomes = ((reference, Outcome.MISSED), (alternative, candidate))
    return BranchEvidence(0, engine, "fixture_cell", BranchTargets(event, outcomes))


def test_matched_reports_cluster_by_engine_and_stratify_actual_reference():
    rows = [
        evidence(1, 1, Outcome.TIMELY),
        evidence(1, 2, Outcome.LATE),
        evidence(2, 1, Outcome.PREMATURE),
        evidence(3, 1, Outcome.TIMELY, reference=Action.WARN),
    ]
    costs = {"fixture": {Outcome.TIMELY: 0, Outcome.MISSED: 6,
                         Outcome.PREMATURE: 2, Outcome.LATE: 4}}
    report = matched_support(rows, costs, min_engines=2)
    key, contrasts = next(iter(report.family.items()))
    assert key.stratum == rows[0].stratum and key.candidate is Action.WARN
    assert contrasts == {1: -4, 2: -4}
    assert report.rows[key.stratum] == 3 and report.engines[key.stratum] == 2
    assert report.reference_status(rows[-1].stratum) is ReferenceStatus.UNSUPPORTED_REFERENCE_FALLBACK
    assert report.reference_status(key.stratum) is ReferenceStatus.SUPPORTED_NOT_EVALUATED
    bounds = simultaneous_upper_bounds(report.family, repetitions=9, alpha=0.2, seed=7)
    assert report.reference_status(key.stratum, bounds) is ReferenceStatus.ELIGIBLE_DEVIATION_OFFLINE

    partial = replace(rows[0], targets=replace(rows[0].targets, outcomes=rows[0].targets.outcomes[:1]))
    with pytest.raises(ValueError, match="matched target"):
        matched_support([partial], costs, min_engines=1)


def test_simultaneous_bounds_reuse_engine_weights_and_use_erratum_sign():
    family = {"fold0": {1: -3.0, 2: 7.0}, "fold1": {1: -2.0, 3: -1.0}}
    repetitions, alpha, seed = 25, 0.2, 71
    rng = np.random.default_rng(seed)
    expected, reversed_max = [], []
    for _ in range(repetitions):
        w1, w2, w3 = rng.exponential(size=3)
        errors = (2.0 - (-3 * w1 + 7 * w2) / (w1 + w2),
                  -1.5 - (-2 * w1 - w3) / (w1 + w3))
        expected.append(max(errors))
        reversed_max.append(max(-error for error in errors))
    rank = math.ceil((1 - alpha) * repetitions) - 1
    bounds = simultaneous_upper_bounds(family, repetitions=repetitions, alpha=alpha, seed=seed)
    assert bounds.critical_value == pytest.approx(sorted(expected)[rank])
    assert bounds.critical_value != pytest.approx(sorted(reversed_max)[rank])
    assert bounds.upper["fold0"] == pytest.approx(2 + bounds.critical_value)


def test_request_targets_are_retained_but_request_contrasts_and_eligibility_are_gated():
    base = evidence(1, 1, Outcome.TIMELY)
    event = base.targets.reference
    observation = replace(event.observation, feasible=frozenset(Action))
    outcomes = base.targets.outcomes + ((Action.REQUEST, Outcome.TIMELY),)
    mixed = replace(base, targets=BranchTargets(replace(event, observation=observation), outcomes))
    request_ref = replace(mixed, cell="request_ref", targets=replace(
        mixed.targets, reference=replace(mixed.targets.reference, decision=Decision(Action.REQUEST, "fixture"))
    ))
    request_alone = replace(mixed, cell="request_alone", targets=BranchTargets(
        replace(event, observation=replace(observation, feasible=frozenset({Action.WAIT, Action.REQUEST}))),
        ((Action.WAIT, Outcome.MISSED), (Action.REQUEST, Outcome.TIMELY)),
    ))
    costs = {"fixture": {Outcome.TIMELY: 0, Outcome.MISSED: 6,
                         Outcome.PREMATURE: 2, Outcome.LATE: 4}}
    report = matched_support([mixed, request_ref, request_alone], costs, min_engines=1)
    allowed = Comparison(mixed.stratum, Action.WARN)
    assert set(report.family) == {allowed}
    assert dict(mixed.targets.outcomes)[Action.REQUEST] is Outcome.TIMELY
    bounds = simultaneous_upper_bounds(report.family, repetitions=9, alpha=0.2, seed=7)
    assert bounds.eligible == {allowed}
    for row in (request_ref, request_alone):
        assert report.reference_status(row.stratum, bounds) is ReferenceStatus.REQUEST_COMPARISON_GATED
    with pytest.raises(ValueError, match="ENG-003"):
        Comparison(mixed.stratum, Action.REQUEST)
    with pytest.raises(ValueError, match="ENG-003"):
        Comparison(request_ref.stratum, Action.WAIT)


@pytest.mark.parametrize("family", [
    {}, {"empty": {}}, {"unkeyed": [1.0]}, {"bad_id": {"1": 0.1}},
    {"bad_value": {1: "0.1"}}, {"nan": {1: float("nan")}}, {"inf": {1: float("inf")}},
])
def test_invalid_bootstrap_families_fail_before_resampling(family):
    with pytest.raises(ValueError):
        simultaneous_upper_bounds(family, repetitions=9, alpha=0.2, seed=7)
