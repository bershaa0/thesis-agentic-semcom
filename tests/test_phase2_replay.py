from dataclasses import asdict
from fractions import Fraction

import pandas as pd
import pytest

from thesis_lab.agent import Action, SenderSettings
from thesis_lab.data import SENSORS, OuterFold, RoleManifest
from thesis_lab.messages import PacketCodec, PacketSchema, SharedBudgetManager
from thesis_lab.policies import FixedAge
from thesis_lab.predictor import fit_frozen_predictor, oof_risks
from thesis_lab.replay import (
    ReplaySettings, counterfactual_targets, development_branch_targets, replay_engine,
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


def test_reply_clears_pending_push_and_updates_the_sender_reference():
    run = replay_engine(1, [0.1, 0.7, 0.72, 0.74], settings(
        delta=0.4, threshold=1, age=3, cap=24, push_layout="!d7x"
    ))
    assert run.decisions[-2].pending_push
    assert run.decisions[-2].decision.action is Action.REQUEST
    assert not run.decisions[-1].pending_push
    assert run.budget.by_kind["risk_packet"] == 15

    later = replay_engine(1, [0.1, 0.7, 0.72, 0.74, 0.75, 0.77], settings(
        delta=0.4, threshold=1, age=1, cap=24, rate=400, push_layout="!d7x"
    ))
    assert [event.packet.cycle for event in later.budget.messages
            if event.packet.kind == "risk_packet"] == [1]
    assert not later.decisions[-1].pending_push


def test_oof_lineage_connects_to_development_branch_targets():
    rows = pd.DataFrame([
        {"unit": engine, "cycle": cycle, **{sensor: 2 * engine + cycle for sensor in SENSORS}}
        for engine in (1, 2)
        for cycle in range(1, 41)
    ])
    manifest = RoleManifest(OuterFold(0, (1, 2, 3), (4,), (5,)), (1, 2), (3,), ((1,), (2,)))
    params = {"window": 3, "model_params": {"random_state": 1, "n_estimators": 3}}
    risks, (first, second) = oof_risks(rows, manifest, **params)
    replay = settings(threshold=1, age=100)
    targets = development_branch_targets(1, 1, risks, first, manifest, replay)
    assert targets.reference.observation.risk == risks.loc[(1, 1)]
    assert dict(targets.outcomes) == {Action.WAIT: Outcome.MISSED, Action.WARN: Outcome.PREMATURE}
    with pytest.raises(ValueError, match="exclude"):
        development_branch_targets(1, 1, risks, second, manifest, replay)
    full = fit_frozen_predictor(rows, manifest, **params)
    with pytest.raises(ValueError, match="inner-fold"):
        development_branch_targets(1, 1, risks, full.lineage, manifest, replay)
