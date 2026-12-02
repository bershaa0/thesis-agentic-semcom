from fractions import Fraction
import math

import pytest

from thesis_lab.agent import Action, EdgeAgent
from thesis_lab.messages import Packet, SharedBudgetManager
from thesis_lab.s1_pilot import LocalRisks, coverage, reference_configuration, run_pilot, trace_report
from thesis_lab.s1_scope import CertifiedReservePackage, parse, rational
from thesis_lab.scoring import Outcome

from test_s1_scope import fixture_scope, open_fixture, signing


def test_S1_coverage_distinct_engine_breadth_and_influence_are_exact():
    engines = tuple(range(1, 16))
    labels = {(e, cycle): int(cycle > 2) for e in engines for cycle in range(1, 5)}
    assert coverage(engines, labels, Fraction(2, 15), 15)["pass"]
    assert not coverage(engines, labels, Fraction(2, 16), 15)["pass"]
    thin = {(e, cycle): int(e != 1) for e in engines for cycle in range(1, 40)}
    evidence = coverage(engines, thin, Fraction(2, 15), 15)
    assert min(evidence["class_rows"]) > 15 and not evidence["pass"]
    with pytest.raises(ValueError):
        coverage(engines[:-1], labels, Fraction(2, 15), 15)


def test_S1_reference_codec_fractional_debit_and_paid_free():
    config, _ = fixture_scope()
    (reference, _), grid, hierarchy = reference_configuration(config.settings)
    codec = reference.settings.codec
    assert [codec.size(k) for k in ("risk_packet", "request", "reply", "alarm", "config")] == [16,8,16,8,9]
    assert reference.settings.rate == 160
    packet = Packet("risk_packet", 2**32-1, 2**32-1, 0.75)
    assert codec.decode(packet.kind, codec.encode(packet), engine_id=packet.engine_id, cycle=packet.cycle) == packet
    with pytest.raises(Exception):
        codec.encode(Packet("risk_packet", 2**32, 1, 0.75))
    edge = EdgeAgent(reference.settings.sender)
    edge.delivered(1, 0.0)
    assert not edge.push_triggers(2, math.nextafter(0.2, 0), exact=True)
    assert edge.push_triggers(2, 0.2, exact=True)
    streams = tuple(LocalRisks(e, (0.25,)*12, "0"*64, "1"*64) for e in range(1001,1006))
    report = trace_report(streams, reference, grid, hierarchy, dict(zip(Outcome, (1,0,2,4))), 5)
    assert report["paid_free_status"] == "observed"
    assert report["family_count"] > 0
    trace = report["records"][0]["reference"]
    assert trace.budget.initial == 48
    assert trace.budget.messages[0].subtype == "bootstrap"
    assert trace.budget.by_kind["config"] == 0
    assert trace.budget.by_kind["request"] * 2 == trace.budget.by_kind["reply"]
    assert Action.REQUEST not in trace.decisions[-1].observation.feasible
    assert any(e.last_reply_cycle is not None for e in trace.edge_decisions)
    assert all(row["keys"] for row in report["support"])


def test_S1_actual_fit_first_admissible_and_complete_reporting(tmp_path, signing):
    target, _, receipt, path = open_fixture(tmp_path, signing)
    config, schedule, *_ = target
    trust = signing[1]
    reserve = CertifiedReservePackage.open(path, config, schedule, receipt, trust)
    result = parse(run_pilot(config, schedule, reserve, receipt, trust))["science"]
    assert result["selected"] == 40 and result["s_plan"] == "PASS"
    assert [item["status"] for item in result["attempts"]] == [
        "PASS", "NOT_RUN_FIRST_ADMISSIBLE", "NOT_RUN_FIRST_ADMISSIBLE"]
    for fit in result["attempts"][0]["direct"]:
        assert len(fit["paired_rows"]) == 15*34
        assert rational(fit["mean_difference"]) < 0 and fit["status"] == "PASS"
        assert set(row[0][0] for row in fit["paired_rows"]) == set(schedule.holdout)
        assert set(key[0] for key in fit["training_keys"]).isdisjoint(schedule.holdout)
        assert [p["profile"] for p in fit["reference_profiles"]] == ["A", "B"]
        assert all(len(p["records"]) == 15 for p in fit["reference_profiles"])
    assert all(value["status"] == "NOT_APPLICABLE_S1" for value in result["deferred"].values())


def test_S1_restricted_exhaustion_missing_training_class_is_inconclusive(tmp_path, signing):
    target, _, receipt, path = open_fixture(tmp_path, signing, short_training=True)
    config, schedule, *_ = target
    trust = signing[1]
    reserve = CertifiedReservePackage.open(path, config, schedule, receipt, trust)
    result = parse(run_pilot(config, schedule, reserve, receipt, trust))["science"]
    assert result["selected"] is None and result["s_plan"] == "INCONCLUSIVE"
    assert all(f["status"] == "FAILED_TRAINING_CLASS_AVAILABILITY"
               for a in result["attempts"] for f in a["direct"])


def test_S1_actual_nonnegative_direct_contrast_cannot_pass():
    from thesis_lab.s1_pilot import _direct_fit
    from thesis_lab.s1_scope import validate_rows
    from test_s1_scope import generated_rows

    config, schedule = fixture_scope()
    rows, ends = validate_rows(*generated_rows(schedule.reserve, invert=schedule.holdout),
                               schedule.reserve)
    candidate = schedule.candidates[0]
    references, grid, hierarchy = reference_configuration(config.settings)
    result = _direct_fit(schedule, candidate, candidate.fits[0], rows, ends, config.settings,
                         references, grid, hierarchy)
    assert result["evaluation"]["pass"]
    assert result["mean_difference"] > 0 and result["status"] == "FAIL"


@pytest.mark.parametrize("profile", ["A", "B"])
def test_C01_actual_refill_push_pull_and_cap(profile):
    config, _ = fixture_scope()
    references, _, _ = reference_configuration(config.settings)
    settings = next(ref.settings for ref in references if ref.settings.profile == profile)
    manager = SharedBudgetManager(1001, settings.codec, settings.rate, settings.cap)
    assert manager.balance == 48
    for cycle in range(1, 7):
        manager.begin_cycle(cycle)
        if cycle in (1, 2):
            manager.commit_push(0.25, bootstrap=cycle == 1)
        if cycle == 6:
            manager.commit_request_reply(0.25)
    assert manager.balance == 0
    for elapsed in range(1, 36):
        manager.begin_cycle(6 + elapsed)
        assert manager.balance == min(Fraction(48), Fraction(8 * elapsed, 5))
        assert manager.can_commit_packet("risk_packet") == (elapsed >= 10)
        assert manager.can_request() == (elapsed >= 15)
    refill = manager.snapshot().refills
    assert all(r.balance_after == min(48, r.balance_before + Fraction(8, 5))
               for r in refill)
    # A fresh drain proves an actual atomic 24-byte debit at the first affordable cycle.
    pull = SharedBudgetManager(1001, settings.codec, settings.rate, settings.cap)
    for cycle in range(1, 22):
        pull.begin_cycle(cycle)
        if cycle in (1, 2):
            pull.commit_push(0.25)
        if cycle == 6:
            pull.commit_request_reply(0.25)
    assert pull.balance == 24
    pull.commit_request_reply(0.25)
    assert pull.balance == 0
    request, reply = pull.snapshot().messages[-2:]
    assert (len(request.encoded), len(reply.encoded)) == (8, 16)
    assert request.transaction_id == reply.transaction_id


def test_M01_reject_self_consistent_outer_hash_with_fabricated_scientific_evidence(tmp_path, signing):
    from copy import deepcopy
    from thesis_lab.s1_pilot import validate_pilot_result
    from thesis_lab.s1_scope import canonical, identity

    target, _, receipt, path = open_fixture(tmp_path, signing)
    config, schedule, *_ = target
    trust = signing[1]
    reserve = CertifiedReservePackage.open(path, config, schedule, receipt, trust)
    raw = run_pilot(config, schedule, reserve, receipt, trust)
    complete = parse(raw)
    valid = validate_pilot_result(raw, config, schedule, reserve, receipt, trust)
    assert valid.selected == 40
    for tamper in ("probe", "config", "short-attempts", "comparator", "prediction", "branch", "deferred", "receipt"):
        value = deepcopy(complete)
        science = value["science"]
        fit = science["attempts"][0]["direct"][0]
        if tamper == "probe":
            value["science"] = {"generated": "probe"}
        elif tamper == "config":
            science["config"] = "0"*64
        elif tamper == "short-attempts":
            science["attempts"].pop()
        elif tamper == "comparator":
            fit["comparator"] = {"numerator": 0, "denominator": 1}
        elif tamper == "prediction":
            fit["paired_rows"][0][-1] = {"numerator": 1, "denominator": 1}
        elif tamper == "branch":
            fit["reference_profiles"][0]["support"].pop()
        elif tamper == "deferred":
            science["deferred"].clear()
        else:
            value["receipt"] = "0"*64
        value["scientific_hash"] = identity(value["science"])
        with pytest.raises((PermissionError, ValueError)):
            validate_pilot_result(canonical(value), config, schedule, reserve, receipt, trust)
