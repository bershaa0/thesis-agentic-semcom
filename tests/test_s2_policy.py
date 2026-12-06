from fractions import Fraction

import pytest

from thesis_lab.s1_scope import canonical, parse, rational
from thesis_lab.s2_policy import policies
from thesis_lab.s2_workflow import _selection, candidate_measurements

from test_s2_scope import stage_fixture


def streams(plan, probability):
    return [{"engine": engine, "endpoint": 10, "keys": [[engine, i] for i in range(1, 11)],
             "risks": [parse(canonical(probability))]*10} for engine in sorted(plan.role_engines)]


@pytest.mark.parametrize(("risk", "a", "b"), [
    (Fraction(3, 4), 0, 0),  # Both warn for B, exact anchor tie. Low A triggers a late-ineligible premature case below.
    (Fraction(1, 2), 0, 0),
    (Fraction(1, 4), 0, 0),
])
def test_s2_tune_complete_and_exact_ties(risk, a, b):
    request, settings, plan, *_ = stage_fixture("tune", upstream="9"*64)
    rows = candidate_measurements(request, settings, plan, streams(plan, risk))
    assert len(rows) == 80
    measurements = {"plan": request.plan, "rows": rows}
    selected = _selection(settings, plan, measurements)
    assert [r["winner"] for r in selected["reductions"]] == [a, b]
    assert rational(selected["thresholds"]["B"]) < rational(selected["thresholds"]["A"])
    with pytest.raises(ValueError, match="missing"):
        _selection(settings, plan, {"plan": request.plan, "rows": rows[:-1]})


@pytest.mark.parametrize(("value", "winners"), [(Fraction(3, 4), [1, 0]), (Fraction(1, 2), [0, 1])])
def test_s2_tune_alternative_wins_independently(value, winners):
    request, settings, plan, *_ = stage_fixture("tune", upstream="9"*64)
    engine_streams = streams(plan, value)
    for stream in engine_streams:
        stream["endpoint"] = 40
        stream["keys"] = [[stream["engine"], t] for t in range(1, 41)]
        stream["risks"] = [parse(canonical(value))]*10 + [parse(canonical(Fraction(15, 16)))]*30
    rows = candidate_measurements(request, settings, plan, engine_streams)
    selected = _selection(settings, plan, {"plan": request.plan, "rows": rows})
    assert [r["winner"] for r in selected["reductions"]] == winners
    assert selected["reductions"][winners.index(1)]["means"] == [Fraction(1), Fraction(0)]


def test_s2_policy_rates_and_selected_threshold_propagate():
    _, settings, *_ = stage_fixture()
    for profile, tau in (("A", Fraction(7, 8)), ("B", Fraction(5, 8))):
        for rate in (80, 160, 320):
            adapters = policies(settings, profile, tau, rate)
            assert all(p.settings.reference.warning_threshold == tau for p in adapters.values())
            assert adapters["full"].settings.rate == 1600
            assert adapters["edge_alarm"].edge_threshold == Fraction(3, 4)
            assert adapters["periodic"].period == 10
            assert all(p.settings.cap == 48 for p in adapters.values())
