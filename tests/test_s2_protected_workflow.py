from dataclasses import replace
from fractions import Fraction

import pytest

from thesis_lab.s0_diagnostics import Diagnostic, SupportedValue, request_effect, request_values
from thesis_lab.agent import Action
from thesis_lab.s1_scope import parse
from thesis_lab.s2_protected import PROTECTED_FILES, admit_fold
from thesis_lab.s2_protected_workflow import protected_outputs, validate_replay
from thesis_lab.s2_scope import artifact_index
from test_s2_protected_scope import frame, freeze, inputs, projections, settings


@pytest.mark.parametrize(("role", "n_reports", "n_traces"), [("shift", 3318, 128), ("test", 660, 64)])
def test_generated_role_replay_and_reporting(settings, projections, freeze, role, n_reports, n_traces):
    request, plan, package, upstream = inputs(settings, projections[0], freeze, role, size=2)
    rows, ends = frame(request, settings, plan, package)
    files = protected_outputs(request, settings, plan, rows, ends, upstream)
    assert set(files) == set(PROTECTED_FILES)
    outcome = parse(files["protected-result.json"])
    assert outcome["fit_count"] == 0 and outcome["inventory"] == n_traces
    assert outcome["artifacts"] == artifact_index({n: f for n, f in files.items() if n != "protected-result.json"})
    specification = parse(files["protected-plan.json"])
    results = parse(files["reporting-results.json"])["records"]
    assert [r["key"] for r in results] == specification["report_keys"] and len(results) == n_reports
    assert {key["rate"] for key in specification["report_keys"] if key.get("policy") == "full"} == {1600}
    assert {r["key"]["role"] for r in results} == {role}
    reports = [r for r in results if r["key"]["metric"] == "lookup-status"]
    assert reports and all("exact-deviation" not in stats for r in reports for stats in r["value"].values())
    replay = parse(files["replay-evidence.json"])["groups"]
    for group in replay:
        for engine, run in group["runs"].items():
            metrics = group["metrics"][engine]
            assert sum(len(message["encoded"]) // 2 for message in run["budget"]["messages"]) == metrics["bytes"]
            assert metrics["trajectory-cycles"] == 34 and metrics["active-cycles"] <= 34
    streams = parse(files["probability-streams.json"])["streams"]
    assert set(streams) == ({"p_full", "p_cf"} if role == "shift" else {"p_full"})
    if role == "shift":
        ce = [r for r in results if r["key"]["metric"] == "CE"]
        assert any(r["value"]["value"] is None for r in ce)
    else:
        assert files == protected_outputs(request, settings, plan, rows, ends, upstream)


def test_request_applicability_and_signed_debit():
    feasible = frozenset(Action)
    group = ((1001, 1),)
    v0 = SupportedValue(Fraction(3), group, ("shared",))
    paid = replace(v0, expected_loss=Fraction(1))
    free = replace(v0, expected_loss=Fraction(2))
    result = request_values(feasible, {Action.WAIT: v0}, paid=paid, free=free)
    assert result["V0"].reason == "partial_support" and result["OC"].value == -1
    assert result["IB"].value is None and result["NV"].value is None
    no_transactions = request_effect((), ())
    assert no_transactions["rate"] == Diagnostic(None, "no_completed_transactions")
    unresolved = request_effect(("x",), (("x", None, Action.WAIT, "missing_instrumentation"),))
    assert unresolved["rate"].value is None and unresolved["coverage"] == 0
    with pytest.raises(ValueError):
        request_effect(("x",), ())
