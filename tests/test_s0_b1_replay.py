from dataclasses import replace
from fractions import Fraction

import pytest

from s0_fixtures import FULL, LOSS, codec, manifest, observation, plan, risks
from thesis_lab.access import exact
from thesis_lab.agent import Action
from thesis_lab.b1 import BranchRow, DecisionAware, Grid, Hierarchy, summarize_branch_rows
from thesis_lab.messages import Packet, SharedBudgetManager
from thesis_lab.policies import FixedAge
from thesis_lab.s0_diagnostics import lookup_metrics, replay_cohort
from thesis_lab.s0_replay import RiskInput, branch_rows, paired
from thesis_lab.scoring import Outcome

W, A, R = Action.WAIT, Action.WARN, Action.REQUEST
P, T, L, M = Outcome


def grid(profiles=("A",)):
    return Grid(("0.5",), (1, 2), ("0",), (10,), profiles,
                ((W,), (W, A), (W, R), (W, A, R)))


def row(engine, warning=L, request=P, wait=M, *, state=None, cycle=1, ref=W):
    state = state or observation()
    outcomes = tuple((action, result) for action, result in ((W, wait), (A, warning), (R, request))
                     if action in state.feasible)
    return BranchRow(engine, cycle, state, ref, outcomes, manifest().fingerprint, f"fixture-{engine}")


def family(rows, *, local=None, bins=None, min_engines=2, lex=None, rules=None):
    local = local or manifest()
    bins = bins or grid()
    rules = rules or {profile: FixedAge(.9, 10) for profile in bins.profiles}
    return summarize_branch_rows(local, bins, rows, references=rules,
                        profile_losses={profile: lex or LOSS for profile in bins.profiles},
                        min_engines=min_engines,
                        required_rows=[(item.engine, item.cycle, item.state.profile) for item in rows])


def choice(model, state=None, tolerance="0", costs=None):
    return model.choose(state or observation(), rank_tolerance=tolerance,
                        costs=costs or {W: 0, A: 2, R: 9})


def test_B01_eligibility_checks_every_engine_before_ranking():
    model = family((row(1, warning=T, request=T), row(2, warning=M, request=P)))
    root = model.hierarchy.path(model.grid.classify(observation()))[0]
    warn, request = (model.comparisons[root, W, action] for action in (A, R))
    assert warn.average < 0 and not warn.eligible and warn.signs == (1, 1, 0)
    assert request.eligible and request.signs == (2, 0, 0)
    assert choice(model, tolerance="100").action is R
    positive = family((row(1, warning=T, wait=L), row(2, warning=P, wait=L)))
    assert not positive.comparisons[root, W, A].eligible
    assert exact("-0.0") == 0
    close_losses = {P: "0.00000000000000000002", T: "-0.0", L: "0.00000000000000000001", M: "1"}
    tiny = family((row(1, warning=L, request=P, wait=P), row(2, warning=L, request=P, wait=P)),
                  lex=close_losses)
    assert tiny.comparisons[root, W, A].worst == -Fraction(1, 10**20)
    assert choice(tiny).action is A
    with pytest.raises(ValueError):
        family((row(1), row(2)), lex=dict(LOSS, missed="NaN"))


def test_B02_counts_unique_engines_and_stratifies_actual_reference_and_feasibility():
    patient = observation(age=20)
    narrow = observation(feasible=frozenset({W, A}))
    rows = (row(1), row(1, cycle=2), row(2, state=patient, ref=R),
            row(2, cycle=2, state=narrow), row(3, state=narrow))
    model = family(rows)
    assert choice(model).status == "unsupported-reference-fallback"
    assert choice(model, patient).action is R
    assert choice(model, narrow).status == "exact-deviation"
    assert all(len(item.by_engine) == 2 for item in model.comparisons.values())
    with pytest.raises(ValueError, match="corrupt"):
        family((*rows, rows[0]))
    with pytest.raises(ValueError, match="corrupt"):
        family((replace(rows[0], outcomes=rows[0].outcomes[:-1]),))
    with pytest.raises(ValueError, match="corrupt"):
        family((replace(rows[0], reference=R),))
    with pytest.raises(ValueError, match="does not cover"):
        summarize_branch_rows(manifest(), grid(), (), references={"A": FixedAge(.9, 10)},
                     profile_losses={"A": LOSS}, min_engines=2, required_rows=((1, 1, "A"),))


def test_B03_full_grid_ordered_parents_and_dedup_without_merging_protected_axes():
    bins = grid(("A", "B"))
    hierarchy = Hierarchy.make(bins)
    root = bins.classify(observation(risk_change=-.25))
    peer = replace(root, change=1)
    first, second = hierarchy.path(root), hierarchy.path(peer)
    assert first[1] is second[1]
    assert len(set(hierarchy.cells)) == len(hierarchy.cells) == len(hierarchy.roots)
    assert {hierarchy.cells[i].age for i in first[2]} == {0, 1}
    assert {hierarchy.cells[i].age for i in first[3]} == {0, 1, 2}
    for path in hierarchy.paths:
        for before, after in zip(path, path[1:]):
            assert set(before) < set(after)
            assert len({(hierarchy.cells[i].profile, hierarchy.cells[i].feasible,
                         hierarchy.cells[i].delivery, hierarchy.cells[i].no_message)
                        for i in after}) == 1
    rows = (row(1), row(2))
    changes = {**LOSS, M: "11"}
    assert set(family(rows).comparisons) == set(family(rows, lex=changes).comparisons)


def test_B04_lookup_status_rank_mean_tie_priority_and_first_level():
    model = family((row(1, request=T), row(2, request=P)))
    root = model.hierarchy.path(model.grid.classify(observation()))[0]
    assert model.comparisons[root, W, A].worst < model.comparisons[root, W, R].worst
    assert choice(model).action is R
    assert choice(model, tolerance="2").action is A
    tie = family((row(1, warning=T, request=T), row(2, warning=T, request=T)))
    assert choice(tie, costs={W: 0, A: 2, R: 1}).action is R
    assert choice(tie, costs={W: 0, A: 2, R: 2}).action is A
    urgent = observation(risk=.99)
    wait_tie = family((row(1, warning=M, request=T, wait=T, state=urgent, ref=A),
                       row(2, warning=M, request=T, wait=T, state=urgent, ref=A)))
    assert choice(wait_tie, urgent, costs={W: 0, A: 0, R: 0}).action is W
    assert choice(tie, observation(risk_change=.1)).status == "pooled-deviation"
    assert choice(model, observation(feasible=frozenset({W}))).status == "no-feasible-deviation"
    assert choice(family(())).status == "unsupported-reference-fallback"
    worse = family((row(1, warning=M, request=M), row(2, warning=M, request=M)))
    assert choice(worse).status == "reference-no-improvement"
    late = observation(age=20)
    assert choice(family(()), late).action is R
    remote = observation(risk_change=.25)
    stop_at_exact = family((row(1, request=M), row(2, request=M), row(3, warning=M, request=T,
                                                                    state=remote)))
    assert choice(stop_at_exact).status == "exact-deviation" and choice(stop_at_exact).action is A


def test_P01_pair_preserves_complete_configuration_and_reference_only_parity():
    local = manifest()
    bound = risks(local, [.1, .1, .6, .1, .1])
    for profile in ("A", "B"):
        reference = plan(local, profile=profile, age=2)
        table = family((), local=local, bins=grid((profile,)),
                       rules={profile: reference.settings.reference})
        policy = DecisionAware(table, "0", reference.costs)
        da = plan(local, baseline="decision_aware", profile=profile, age=2, monitor=policy)
        ref, run = paired(bound, reference, da)
        assert ref.budget == run.budget and ref.edge_decisions == run.edge_decisions
        assert [(d.cycle, d.decision.action) for d in ref.decisions] == [
            (d.cycle, d.decision.action) for d in run.decisions
        ]
        for change in ({"cap": 24}, {"rate": 25}, {"delta": .8}, {"push": "<d"}):
            with pytest.raises(ValueError, match="complete common"):
                paired(bound, plan(local, profile=profile, age=2, **change), da)
        with pytest.raises(PermissionError):
            paired(replace(bound, artifact="different-model"), reference, da)
        assert not {"profile", "failure_cycle", "future_risk"} & set(vars(ref.edge_decisions[0]))


def test_P01_all_declared_baseline_adapters_use_the_same_wire_codec():
    local = manifest()
    bound = risks(local, [.1, .1, .1])
    full = plan(local, baseline="full", cap=25, rate=800).run(bound)
    periodic = plan(local, baseline="periodic", period=2).run(bound)
    event = plan(local, baseline="event", delta=.4).run(bound)
    assert len(full.budget.messages) == 3 and len(periodic.budget.messages) == 2
    assert len(event.budget.messages) == 1
    assert {full.schema_fingerprint, periodic.schema_fingerprint, event.schema_fingerprint} == {
        codec().fingerprint
    }


def test_T3_T4_T5_bound_branch_rows_drive_learned_replay_and_reporting():
    local = manifest()
    reference = plan(local, age=100)
    streams = [RiskInput.from_fixture(local.config, engine, [.1] * 8, artifact=f"oof-{engine}",
                                      manifest_hash=local.fingerprint) for engine in (1, 2)]
    rows = tuple(item for stream in streams for item in branch_rows(stream, reference))
    learned = family(rows, local=local, rules={"A": reference.settings.reference})
    policy = DecisionAware(learned, "0", reference.costs)
    run_plan = plan(local, baseline="decision_aware", age=100, monitor=policy)
    paired_runs = {stream.engine: paired(stream, reference, run_plan) for stream in streams}
    assert all(before.outcome is M and after.outcome is T for before, after in paired_runs.values())
    da = {engine: pair[1] for engine, pair in paired_runs.items()}
    assert lookup_metrics(policy, da, required=(1, 2))["status_mean"]["exact-deviation"] == 1
    assert replay_cohort((1, 2), da.items(), LOSS)["timely_rate"] == 1
    with pytest.raises(ValueError, match="one replay per configuration"):
        replay_cohort((1, 2), (*da.items(), (1, da[1])), LOSS)


def test_P02_charges_exact_startup_and_alarm_and_atomic_shared_budget():
    local = manifest()
    run = plan(local, cap=17).run(risks(local, [.9, .1]))
    assert len(run.budget.refills) == 1
    push, alarm = run.budget.messages
    assert push.subtype == "bootstrap" and alarm.direction == "monitor->warning_sink"
    assert run.budget.total == sum(run.budget.by_kind.values()) == sum(run.budget.by_direction.values()) == 10
    edge = plan(local, baseline="edge_alarm", cap=2).run(risks(local, [.9, .1]))
    assert [event.direction for event in edge.budget.messages] == ["edge->warning_sink"]
    with pytest.raises(ValueError, match="burst cap"):
        plan(local, cap=8)
    budget = SharedBudgetManager(1, codec(), 25, 16)
    budget.begin_cycle(1)
    budget.commit_push(.1)
    snapshot = budget.snapshot()
    with pytest.raises(RuntimeError, match="insufficient"):
        budget.commit_request_reply(.2)
    assert budget.snapshot() == snapshot
    budget.begin_cycle(2)
    assert budget.balance == Fraction(33, 4)
    other = SharedBudgetManager(2, codec(), 25, 16)
    assert other.balance == 16 and not other.snapshot().messages
    for kind, risk, payload in (("risk_packet", .1, None), ("reply", .9, None),
                                ("config", None, b"aa"), ("alarm", None, None),
                                ("request", None, None)):
        packet = Packet(kind, 1, 2, risk, payload)
        assert codec().decode(kind, codec().encode(packet), engine_id=1, cycle=2) == packet


def test_P03_events_respect_terminal_request_mask_reply_reset_and_absorption():
    local = manifest()
    setup = plan(local, cap=19)
    run = setup.run(risks(local, [.1, .6, .1]))
    assert run.first_warning_cycle == 2 and run.outcome is L
    first, before, post = run.decisions
    assert R not in first.observation.feasible and before.decision.action is R
    assert post.decision.action is A and R not in post.observation.feasible
    assert run.edge_decisions[1].last_push_cycle == 1 and run.edge_decisions[1].last_reply_cycle == 2
    terminal = setup.run(risks(local, [.1, .9]))
    assert terminal.outcome is M and R not in terminal.decisions[-1].observation.feasible
    assert [row.reference for row in branch_rows(risks(local, [.1, .9]), setup)] == [W, W]
    coalesced = plan(local, cap=10, rate=200, age=100, delta=.4, threshold=1)
    recorded = coalesced.run(risks(local, [.1, .9, .8, .2])).budget.messages
    assert [(event.packet.cycle, event.packet.risk) for event in recorded] == [(1, .1), (4, .2)]
    for lead, expected in ((31, P), (30, T), (5, T), (4, L), (0, L)):
        assert setup.run(risks(local, [.9] + [.1] * lead)).outcome is expected
