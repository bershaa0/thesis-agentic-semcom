import math
from dataclasses import replace
from fractions import Fraction

import numpy as np
import pytest

from thesis_lab.agent import Action, Decision, Observation
from thesis_lab.diagnostics import BranchEvidence, ReferenceStatus, matched_support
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
