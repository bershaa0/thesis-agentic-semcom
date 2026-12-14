from dataclasses import replace
from fractions import Fraction

import pytest

from thesis_lab.s0_diagnostics import Diagnostic, SupportedValue, request_effect, request_values
from thesis_lab.agent import Action
from thesis_lab.s1_pilot import reference_configuration
from thesis_lab.s1_scope import canonical, parse, rational
from thesis_lab.s2_protected import PROTECTED_FILES
from thesis_lab.s2_protected_workflow import protected_outputs
from thesis_lab.s2_scope import artifact_index
from thesis_lab.s2_trusted import Consumed, Release, seal_record
from test_s2_protected_scope import HELPER, frame, freeze, inputs, projections, settings


@pytest.mark.parametrize(("role", "n_reports", "n_traces"), [("shift", 3318, 128), ("test", 660, 64)])
def test_generated_role_replay_and_reporting(settings, projections, freeze, role, n_reports, n_traces):
    request, plan, package, upstream = inputs(settings, projections[0], freeze, role, size=2)
    rows, ends = frame(request, settings, plan, package)
    files = protected_outputs(request, settings, plan, rows, ends, upstream)
    assert set(files) == set(PROTECTED_FILES)
    outcome = parse(files["protected-result.json"])
    assert outcome["fit_count"] == 0 and outcome["inventory"] == n_traces
    assert (outcome["structural"], outcome["reporting"]) == ("SMOKE-PASS", "SMOKE-COMPLETE")
    assert outcome["cohort"]["kind"] == "generated-smoke"
    assert outcome["cohort"]["engines"] == 2 and outcome["cohort"]["registry_engines"] == 20
    assert not outcome["cohort"]["registry_cohort_complete"]
    receipt = Consumed.for_release(Release(request, "1"*64, "2"*64, "3"*64))
    seal_record(receipt, files)
    with pytest.raises(PermissionError, match="complete successful artifacts"):
        seal_record(receipt, {**files, "protected-result.json": canonical({
            **outcome, "structural": "PASS", "reporting": "COMPLETE",
        })})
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


def test_f02_request_reports_through_real_generated_replay(settings, monkeypatch):
    from thesis_lab import s2_protected_workflow as workflow

    projection = HELPER["fixture_projection"](0, settings, reference_configuration(settings.s1),
                                              request_cases=True)
    freeze = HELPER["generated_freeze"](settings, (projection,))
    request, plan, package, upstream = inputs(settings, projection, freeze, "test", size=2, request_cases=True)
    rows, ends = frame(request, settings, plan, package)

    real_family_values = workflow.family_values
    real_post_debit_choice = workflow.post_debit_choice
    missing = []

    def partial_forecasts(family, state, actions, weights, **options):
        forecast = real_family_values(family, state, actions, weights, **options)
        if (state.profile, state.age, state.last_delivery) == ("A", 5, "bootstrap") and state.balance in {40, 16}:
            # Exercise partial downstream availability on a verified, complete fixture.
            return {action: value for action, value in forecast.items() if action is not Action.WARN}
        return forecast

    def missing_post_debit(pre, post, rule, lookup, **options):
        if not missing and (pre.profile, pre.age, post.balance) == ("B", 5, 12):
            missing.append(True)
            lookup = None
        return real_post_debit_choice(pre, post, rule, lookup, **options)

    monkeypatch.setattr(workflow, "family_values", partial_forecasts)
    monkeypatch.setattr(workflow, "post_debit_choice", missing_post_debit)
    outputs = protected_outputs(request, settings, plan, rows, ends, upstream)
    diagnostics = {tuple(key): value for key, value in parse(outputs["diagnostic-evidence.json"])["groups"]}
    replays = {tuple(group["key"]): group["runs"] for group in parse(outputs["replay-evidence.json"])["groups"]}
    expected = {("A", 80): "full", ("A", 160): "partial", ("A", 320): "threshold_fallback",
                ("B", 80): "missing_instrumentation"}
    engine = str(plan.role_engines[0])
    for (profile, rate), reason in expected.items():
        key = ("p_full", profile, rate, "decision_aware")
        actual = replays[key][engine]
        packets = [event for event in actual["budget"]["messages"] if event["packet"]["cycle"] == 6]
        assert [p["packet"]["kind"] for p in packets] == ["request", "reply"]
        assert packets[0]["transaction_id"] == packets[1]["transaction_id"]
        assert sum(len(p["encoded"]) // 2 for p in packets) == 24
        assert rational(packets[0]["balance_before"]) - rational(packets[1]["balance_after"]) == 24
        item = diagnostics[key]
        first = next(event for event in item["request_values"][engine] if event["cycle"] == 6)
        assert first["feasible"] == ["request", "wait", "warn"]
        assert first["paid"]["population"] == first["free"]["population"]
        assert len(first["paid"]["population"]) == 5
        terms = first["values"]
        assert rational(terms["OC"]["value"]) == -1
        effects, transitions, summary = item["request_effect"]
        before = {"full": "warn", "partial": "wait", "threshold_fallback": "wait",
                  "missing_instrumentation": None}[reason]
        assert transitions[engine][0] == [packets[0]["transaction_id"], before, "wait", reason]
        assert summary["count"] == sum(len(rows) for rows in transitions.values())
        if reason == "partial":
            assert terms["V0"]["reason"] == "partial_support" and terms["subset_minimum"]["value"]
            assert terms["IB"]["value"] is None and terms["NV"]["value"] is None
        else:
            assert rational(terms["NV"]["value"]) == rational(terms["IB"]["value"]) - rational(terms["OC"]["value"])
        if reason == "missing_instrumentation":
            assert missing and effects[engine]["rate"]["value"] is None
            assert summary["rate"]["reason"] == "unresolved_actions"
            assert summary["unavailable"] == 1 and summary["available"] == summary["count"] - 1
            assert summary["complete_case"]["value"] is not None
