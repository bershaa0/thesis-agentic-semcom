from dataclasses import asdict, replace
from fractions import Fraction

import pandas as pd
import pytest

from thesis_lab.agent import Action, SenderSettings
from thesis_lab.data import COLS, SENSORS, OuterFold, RoleManifest, RunToFailureData
from thesis_lab.messages import Packet, PacketCodec, PacketSchema, SharedBudgetManager
from thesis_lab.policies import FixedAge
from thesis_lab.predictor import OOFRisks, fit_frozen_predictor, oof_risks
from thesis_lab.replay import (
    ReplaySettings, counterfactual_targets, development_branch_targets, paired_replay, replay_engine,
)
from thesis_lab.scoring import Outcome


def codec(push_layout="!d"):
    return PacketCodec({
        "risk_packet": PacketSchema(push_layout, ("risk",)),
        "request": PacketSchema("!B", ("engine_id",)),
        "reply": PacketSchema("!d", ("risk",)),
        "alarm": PacketSchema("!H", ("cycle",)),
        "config": PacketSchema("!2s", ("payload",)),
    })


def settings(*, delta=0.9, threshold=0.5, age=1, cap=19, rate=0, push_layout="!d"):
    return ReplaySettings(SenderSettings(delta, 100), FixedAge(threshold, age),
                          "fixture", codec(push_layout), rate, cap)


def test_shared_budget_has_full_balance_exact_refills_and_atomic_transactions():
    budget = SharedBudgetManager(1, codec(), 25, 10)
    assert budget.balance == 10
    budget.begin_cycle(1)
    budget.commit_push(0.25)
    before = budget.snapshot()
    with pytest.raises(RuntimeError, match="insufficient"):
        budget.commit_request_reply(0.5)
    assert budget.snapshot() == before
    with pytest.raises(ValueError, match="in order"):
        budget.begin_cycle(1)
    budget.begin_cycle(2)
    assert budget.balance == Fraction(9, 4)
    budget.commit_alarm("edge")
    with pytest.raises(RuntimeError):
        budget.commit_alarm("monitor")
    trace = budget.finalize_engine()
    assert trace.by_kind["alarm"] == 2
    assert trace.total == sum(trace.by_direction.values()) == 10
    assert trace.by_direction["edge->warning_sink"] == 2
    assert trace.balance == Fraction(1, 4)


def test_failed_encoding_cannot_partially_charge_request_reply():
    budget = SharedBudgetManager(1, codec(), 0, 20)
    budget.begin_cycle(1)
    with pytest.raises(ValueError, match="probability"):
        budget.commit_request_reply(float("nan"))
    assert budget.balance == 20
    assert budget.snapshot().total == 0
    budget.commit_request_reply(0.7)
    before = budget.snapshot()
    with pytest.raises(RuntimeError, match="duplicate"):
        budget.commit_request_reply(0.7)
    assert budget.snapshot() == before
    assert [event.transaction_id for event in before.messages] == ["1:request", "1:request"]


def test_replay_orders_push_request_reply_and_alarm_with_local_observations():
    risks = [0.1, 0.6] + [0.1] * 8
    run = replay_engine(1, risks, settings())
    assert run == replay_engine(1, risks, settings())
    assert run.first_warning_cycle == 2 and run.outcome is Outcome.TIMELY
    assert run.observed_cycles == 2 and run.trajectory_cycles == 10
    first, second, post = run.decisions
    assert Action.REQUEST not in first.observation.feasible
    assert second.decision.action is Action.REQUEST and second.observation.risk == 0.1
    assert post.stage == "post_reply" and post.observation.risk == 0.6
    assert post.decision.action is Action.WARN and post.observation.balance == 2
    assert set(asdict(second.observation)) == {
        "risk", "age", "risk_change", "last_delivery", "profile", "balance", "feasible"
    }
    assert [event.packet.kind for event in run.budget.messages] == [
        "risk_packet", "request", "reply", "alarm"
    ]
    assert run.budget.total == 19
    assert [item.cycle for item in run.budget.refills] == [1, 2]

    branch = counterfactual_targets(1, risks, settings(), 2)
    assert branch.reference == second
    assert dict(branch.outcomes)[Action.REQUEST] == run.outcome
    assert dict(branch.outcomes)[Action.WAIT] is Outcome.MISSED
    assert Action.REQUEST not in dict(counterfactual_targets(1, risks, settings(), 1).outcomes)


def test_post_reply_masks_unaffordable_warning_and_terminal_cycle_is_observed():
    run = replay_engine(1, [0.1, 0.6], settings(cap=17))
    assert run.outcome is Outcome.MISSED
    assert run.first_warning_cycle is None
    assert run.decisions[-1].observation.feasible == {Action.WAIT}
    assert run.budget.by_kind["alarm"] == 0
    terminal_warning = replay_engine(1, [0.1, 0.6], settings())
    assert terminal_warning.outcome is Outcome.LATE
    with pytest.raises(ValueError, match="mandatory"):
        replay_engine(1, [0.1], settings(cap=7))


def test_pending_pushes_coalesce_and_send_latest_risk_when_affordable():
    run = replay_engine(1, [0.1, 0.8, 0.9, 0.2], settings(
        delta=0.4, threshold=1, age=100, cap=10, rate=200
    ))
    assert [event.pending_push for event in run.decisions] == [False, True, True, False]
    pushes = [event.packet for event in run.budget.messages]
    assert [(packet.cycle, packet.risk) for packet in pushes] == [(1, 0.1), (4, 0.2)]
    initial, deferred, repeated, sent = run.edge_decisions
    assert initial.triggers == ("initial_report",) and initial.delivery == "push"
    assert initial.reference_risk is None and initial.push_affordable is True
    assert deferred.triggers == ("risk_change",)
    assert not deferred.pending_before and deferred.pending_after_push and deferred.pending_after
    assert deferred.push_affordable is False and deferred.delivery is None
    assert (deferred.reference_risk, deferred.reference_cycle) == (0.1, 1)
    assert repeated.triggers == ("already_pending", "risk_change")
    assert sent.triggers == ("already_pending",) and sent.delivery == "push"
    assert sent.risk == 0.2 and not sent.pending_after_push and not sent.pending_after


def test_reply_clears_pending_push_and_updates_the_sender_reference():
    run = replay_engine(1, [0.1, 0.7, 0.72, 0.74], settings(
        delta=0.4, threshold=1, age=3, cap=24, push_layout="!d7x"
    ))
    assert run.decisions[-2].pending_push
    assert run.decisions[-2].decision.action is Action.REQUEST
    assert not run.decisions[-1].pending_push
    assert run.budget.by_kind["risk_packet"] == 15
    assert run.edge_decisions[-1].push_affordable is False
    assert run.edge_decisions[-1].pending_after_push
    assert run.edge_decisions[-1].delivery == "reply" and not run.edge_decisions[-1].pending_after

    later = replay_engine(1, [0.1, 0.7, 0.72, 0.74, 0.75, 0.77], settings(
        delta=0.4, threshold=1, age=1, cap=24, rate=400, push_layout="!d7x"
    ))
    assert [event.packet.cycle for event in later.budget.messages
            if event.packet.kind == "risk_packet"] == [1]
    assert not later.decisions[-1].pending_push


def test_oof_lineage_connects_to_development_branch_targets():
    rows = pd.DataFrame([
        [engine, cycle, 0, 0, 0] + [10 * engine + cycle for _ in SENSORS]
        for engine in (1, 2)
        for cycle in range(1, 41)
    ], columns=COLS)
    data = RunToFailureData.from_synthetic(rows, failure_endpoints={1: 40, 2: 40})
    manifest = RoleManifest(OuterFold(0, (1, 2, 3), (4,), (5,)), (1, 2), (3,), ((1,), (2,)))
    params = {"window": 3, "model_params": {"random_state": 1, "n_estimators": 3}}
    oof = oof_risks(data, manifest, **params)
    first, second = oof.streams
    replay = settings(threshold=1, age=100)
    targets = development_branch_targets(1, 1, oof, manifest, replay)
    assert targets.reference.observation.risk == first.risks[0]
    assert dict(targets.outcomes) == {Action.WAIT: Outcome.MISSED, Action.WARN: Outcome.PREMATURE}
    with pytest.raises(ValueError, match="exclude"):
        development_branch_targets(1, 1, OOFRisks((replace(first, lineage=second.lineage),)),
                                   manifest, replay)
    full = fit_frozen_predictor(data, manifest, **params)
    with pytest.raises(ValueError, match="inner-fold"):
        development_branch_targets(1, 1, OOFRisks((replace(first, lineage=full.lineage),)),
                                   manifest, replay)
    full_risks = full.predict_risk(rows)
    assert tuple(full_risks.xs(1, level="unit")) != first.risks
    with pytest.raises(TypeError, match="bound OOF risk result"):
        development_branch_targets(1, 1, full_risks, manifest, replay)
    substituted = replace(first, risks=tuple(full_risks.xs(1, level="unit")))
    with pytest.raises(ValueError, match="fingerprint"):
        development_branch_targets(1, 1, OOFRisks((substituted, second)), manifest, replay)


@pytest.mark.parametrize("kind,risk,payload", [
    ("risk_packet", 0.1, None), ("request", None, None), ("reply", 0.8, None),
    ("alarm", None, None), ("config", None, b"ok"),
])
def test_packet_round_trip_for_each_kind(kind, risk, payload):
    schema = codec()
    packet = Packet(kind, 1, 3, risk, payload)
    encoded = schema.encode(packet)
    assert schema.decode(kind, encoded, engine_id=1, cycle=3) == packet
    assert len(encoded) == schema.size(kind)
    if kind == "request":
        with pytest.raises(ValueError, match="replay envelope"):
            schema.decode(kind, encoded, engine_id=2, cycle=3)


def test_paired_replay_requires_same_schema_even_with_equal_byte_counts():
    left = settings()
    right = settings(push_layout=">d")
    one, two = paired_replay(1, iter([0.1, 0.6]), left, right)
    assert one == two
    assert one.schema_fingerprint == left.codec.fingerprint == right.codec.fingerprint
    incompatible = settings(push_layout="<d")
    assert left.codec.size("risk_packet") == incompatible.codec.size("risk_packet")
    with pytest.raises(ValueError, match="identical wire schema fingerprints"):
        paired_replay(1, [0.1, 0.6], left, incompatible)


def test_maximum_silence_reason_is_traced():
    setup = replace(settings(threshold=1, age=100), sender=SenderSettings(0.9, 2))
    run = replay_engine(1, [0.1] * 3, setup)
    assert run.edge_decisions[1].triggers == () and run.edge_decisions[1].push_affordable is None
    assert run.edge_decisions[2].triggers == ("maximum_silence",)
    assert run.edge_decisions[2].delivery == "push"


def test_budget_managers_isolate_engines_and_reject_inactive_events():
    left = SharedBudgetManager(1, codec(), 25, 10)
    right = SharedBudgetManager(2, codec(), 25, 10)
    with pytest.raises(RuntimeError, match="active cycle"):
        left.commit_push(0.4)
    with pytest.raises(ValueError, match="in order"):
        right.begin_cycle(2)
    left.begin_cycle(1)
    left.commit_push(0.4)
    assert right.snapshot().messages == () and right.balance == 10
    right.begin_cycle(1)
    right.commit_push(0.5)
    assert left.finalize_engine().messages[0].packet.engine_id == 1
    assert right.snapshot().messages[0].packet.engine_id == 2
    with pytest.raises(RuntimeError, match="active cycle"):
        left.commit_alarm("monitor")
