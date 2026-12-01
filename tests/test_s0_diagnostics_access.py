from dataclasses import replace
from fractions import Fraction

import pytest

from s0_fixtures import LOSS, manifest, observation, plan, risks, subset
from test_s0_a1 import real_fixture_fit
from test_s0_b1_replay import family, row
from thesis_lab.a1 import (
    AssignedPredictors, Candidate, FitInstance, evaluate_instance, first_admissible, fit_instance,
    predict_instance,
)
from thesis_lab.access import Release, StageEvidence, SyntheticLedger, digest, terminal_summary
from thesis_lab.agent import Action
from thesis_lab.policies import FixedAge
from thesis_lab.s0_diagnostics import (
    MANDATORY, STRUCTURAL, Diagnostic, MetricKey, SupportedValue, ValueScoreRow, distribution_pair,
    family_values, no_request_value, occupancy_pair, optional_interval, outcome_climatology,
    paired_request_losses, post_debit_choice, replay_metrics, request_effect, request_values, structural_evidence,
    validate_registry, value_validation,
)
from thesis_lab.s0_replay import request_branches
from thesis_lab.scoring import Outcome

W, A, R = Action.WAIT, Action.WARN, Action.REQUEST
P, T, L, M = Outcome


def value(loss, *, engine=1):
    return SupportedValue(Fraction(loss), ((engine, 2),), ("fixture-parent", W, (W, A, R)))


def test_R01_only_complete_common_V0_and_term_specific_signed_contrasts():
    actions = frozenset({W, A, R})
    assert no_request_value(actions, {A: value(3)}) == (Diagnostic(None, "partial_support"), value(3))
    assert no_request_value(actions, {})[0].reason == "unsupported_no_request"
    assert no_request_value(actions, {W: value(2), A: value(3, engine=2)})[0].reason == "no_common_support"
    same = {W: value(2), A: value(3)}
    report = request_values(actions, same, paid=value(1), free=value(4))
    assert report["V0"] == Diagnostic(value(2))
    assert report["OC"].value == -3 and report["NV"].value == 1
    assert report["IB"].value - report["OC"].value == report["NV"].value
    direct = request_values(actions, same, paid=value(1))
    assert direct["NV"].value == 1 and direct["IB"].value is None
    separate = request_values(actions, same, paid=value(1, engine=2), free=value(3, engine=2))
    assert separate["OC"].value == -2 and separate["NV"].value is None
    assert request_values({W}, {W: value(1)})["NV"].reason == "infeasible_request"


def test_R01_paid_and_free_replay_share_prefix_reply_and_rules():
    local = manifest()
    setup = plan(local, cap=17)
    paid, free = request_branches(risks(local, [.1, .6, .1]), setup, 2)
    assert paid.decisions[:2] == free.decisions[:2]
    post_paid, post_free = paid.decisions[2], free.decisions[2]
    assert post_paid.observation.risk == post_free.observation.risk == .6
    assert post_free.observation.balance - post_paid.observation.balance == 9
    assert paid.edge_decisions[1] == free.edge_decisions[1]
    assert paid.outcome is M and free.outcome is L
    assert free.budget.by_kind["request"] == free.budget.by_kind["reply"] == 0

    table = family((row(1, cycle=2), row(2, cycle=2)))
    estimated = family_values(table, observation(), {W, A, R}, LOSS)
    assert set(estimated) == {W, A, R}
    pairs = {(1, 2): (paid.outcome, free.outcome), (2, 2): (P, M)}
    paid_value, free_value = paired_request_losses(estimated[R], pairs, LOSS)
    assert request_values({W, A, R}, {W: estimated[W], A: estimated[A]},
                          paid=paid_value, free=free_value)["OC"].value == Fraction(1, 2)
    with pytest.raises(ValueError, match="exact matched"):
        paired_request_losses(estimated[R], {(1, 2): (L, M)}, LOSS)


def test_R02_recomputes_actual_post_debit_scope_and_keeps_transaction_denominator():
    ref = FixedAge(.5, 1)
    pre, post = observation(risk=.8), observation(risk=.1, balance=Fraction(2),
                                                    feasible=frozenset({W, A}))

    def lookup(actions):
        def forecasts(state, actual, feasible):
            assert state.risk == pre.risk and state.balance == post.balance and actual is A
            assert feasible == {W, A}
            return actions
        return forecasts

    costs = {W: 0, A: 2, R: 9}
    outcomes = [
        post_debit_choice(pre, post, ref, item, tolerance="0", costs=costs)
        for item in (lookup({W: value(1), A: value(2)}), lookup({W: value(1)}),
                     lookup({}), None)
    ]
    assert outcomes == [(W, "full"), (W, "partial"), (A, "threshold_fallback"),
                        (None, "missing_instrumentation")]
    assert request_effect((), ())["rate"].reason == "no_completed_transactions"
    completed = tuple(range(4))
    outcome = request_effect(completed, [(i, before, A, reason)
                                         for i, (before, reason) in enumerate(outcomes)])
    assert outcome["count"] == 4 and outcome["coverage"] == Fraction(3, 4)
    assert outcome["rate"].reason == "unresolved_actions"
    assert outcome["complete_case"].value == Fraction(2, 3)
    with pytest.raises(ValueError, match="missing"):
        request_effect(completed, ())


def test_R03_paired_occupancy_and_mandatory_registry():
    movement = occupancy_pair({1: ["left"], 2: ["right"]}, {1: ["right"], 2: ["left"]},
                              ("left", "right", "absent"), required=(1, 2))
    assert movement["mean_engine"] == movement["max_engine"] == (1, 1)
    assert movement["aggregate"] == (0, 0)
    with pytest.raises(ValueError, match="zero decisions"):
        occupancy_pair({1: []}, {1: ["right"]}, ("right",), required=(1,))
    distances = distribution_pair({(1, 1): Fraction(1, 4)}, {(1, 1): Fraction(3, 4)}, ("0.5",))
    assert distances["ks"] == 1 and distances["wasserstein"] == Fraction(1, 2)
    assert distances["threshold_counts"] == ((Fraction(1, 2), 0, 1, 1),)
    local = manifest()
    metrics = replay_metrics(plan(local).run(risks(local, [.9, .1])), LOSS)
    assert metrics["startup"] == 8 and metrics["by_kind"]["alarm"] == 2

    keys = tuple(MetricKey(metric, fold, policy, profile, budget, stream, "generated")
                 for metric in sorted(MANDATORY) for fold in (0,)
                 for policy in ("fixed_age", "decision_aware") for profile in ("A", "B")
                 for budget in ("small", "large") for stream in ("p_cf", "p_full"))
    reports = [(key, Diagnostic(None, "fixture_unavailable")) for key in keys]
    checks = dict.fromkeys(STRUCTURAL, True)
    assert len(validate_registry(keys, reports)) == 16 * len(MANDATORY)
    assert structural_evidence(local, "artifact", "PASS", True, checks,
                               keys, reports).passes
    assert structural_evidence(local, "artifact", "PASS", True, checks,
                               keys, reports[:-1]).reporting == "FAIL"


def test_R04_entry_mass_and_classwise_reliability_keep_required_zero_engines():
    model = (Fraction(3, 4), Fraction(1, 4), 0, 0)
    second = (0, Fraction(1, 4), Fraction(3, 4), 0)
    base = outcome_climatology({1: (P, L), 2: (T,)})
    assert base == (Fraction(1, 4), Fraction(1, 2), Fraction(1, 4), 0)
    first, other = ValueScoreRow(1, P, model, base), ValueScoreRow(1, L, second, base)
    options = dict(required=(1, 2, 3), decisions={1: 1, 2: 1, 3: 1},
                   rows={1: [first], 2: [other], 3: []}, zero_reasons={3: "unsupported_forecast"},
                   bins=("0.5",), min_bin_engines=2)
    result = value_validation(**options)
    assert result["E_req"] == (1, 2, 3) and result["E_score"] == (1, 2) and result["E_zero"] == (3,)
    assert result["entries_by_engine"] == {1: 4, 2: 4, 3: 0}
    assert result["C_mass_scored"].value == Fraction(1, 2)
    assert result["C_mass"].reason == "zero_required_scored_entries"
    assert result["brier"].value[0] == Fraction(1, 8)
    assert set(result["cil"].value) == set(Outcome)
    assert result["CE"].value == Fraction(1, 4)
    assert value_validation(**dict(options, min_bin_engines=3))["CE"].reason == "empty_supported_bins"
    bad = replace(first, forecast=(1, 1, 0, 0))
    with pytest.raises(ValueError, match="invalid four-outcome"):
        value_validation(**dict(options, rows={1: [bad], 2: [other], 3: []}))
    with pytest.raises(ValueError):
        value_validation(**dict(options, decisions={1: 0, 2: 1, 3: 1}))
    with pytest.raises(ValueError, match="zero-score reasons"):
        value_validation(**dict(options, zero_reasons={}))


def test_R05_optional_intervals_disabled_and_fail_without_altering_point():
    point = Fraction(1, 3)
    assert optional_interval(point) == (point, Diagnostic(None, "intervals_inactive"))
    assert optional_interval(point, scale=0, replicates=(point,))[1].reason == "nonpositive_scale"
    assert optional_interval(point, scale=1, replicates=(point, float("nan")))[1].reason == "invalid_replicate_or_scale"
    assert optional_interval(point, scale=1, replicates=(point,))[0] == point


def release_for(study, local, data, artifact, role):
    return Release(study, local.roles.outer.fold_id, role,
                   "validation" if role == "shift" else "final_test",
                   data.fingerprint, local.config.settings_hash, artifact, local.fingerprint,
                   "shift-approval" if role == "shift" else "new-test-approval")


def evidence(local, artifact, status="PASS"):
    return StageEvidence(local.fingerprint, artifact, status, "PASS", "PASS", True)


def consume(ledger, release, local, data, read, **options):
    return ledger.consume(release, local, data, read,
                          eng_clearance="eng", prereg_lock="fixture-lock", **options)


def authorize(ledger, release, local, **options):
    ledger.authorize(release, local, eng_clearance="eng", prereg_lock="fixture-lock", **options)


@pytest.mark.parametrize("empty", [False, True])
def test_X01_paired_worlds_perturb_foreign_outcomes_counts_and_terminal_bits(empty):
    local = manifest()
    data = subset(local, "pred")
    foreign = manifest(1)
    snapshot = ("only-local", local.fingerprint, data.fingerprint)

    def local_artifacts(local_data):
        fit, predictions = real_fixture_fit(local, local_data)
        score = evaluate_instance(fit, local, local_data, predictions)
        selection = first_admissible((
            Candidate("unsupported", 56, 4, "0.5", True, False, True, True, "PASS", (2, 3, 10)),
            Candidate("first-local", 56, 4, "0.5", True, True, True, True, "PASS", (2, 3, 10)),
        ), residual_capacity=60, exhaustive=False)
        items = () if empty else (row(1, request=T), row(2, request=P))
        table = family(items, local=local)
        lookup = table.choose(observation(), rank_tolerance="1.50000000000000000001",
                              costs={W: 0, A: 2, R: 9})
        replay = plan(local).run(risks(local, [.1, .6, .1], artifact=fit.fingerprint))
        worst_engine = tuple((key, contrast.worst) for key, contrast in table.comparisons.items())
        return (snapshot, selection, fit.fingerprint, predictions.fingerprint, score, fit.climatology,
                table.fingerprint, worst_engine, lookup, replay)

    foreign_one = subset(foreign, "test")
    foreign_two = subset(foreign, "test", perturb=30, endpoint_adjustment=2)
    assert foreign_one.fingerprint != foreign_two.fingerprint
    assert len(foreign_one.records) != len(foreign_two.records)
    first = local_artifacts(data)
    assert terminal_summary([evidence(foreign, "changed", "FAIL")]) == "STOP"
    second = local_artifacts(data)
    assert terminal_summary([evidence(foreign, "changed")]) == "PASS"
    assert first == second


def test_X02_release_is_bound_and_consumed_before_read_abort_across_restart(tmp_path):
    local, study, artifact = manifest(), "s0_one_use", "frozen-predictor"
    ledger = SyntheticLedger(tmp_path / "events.sqlite")
    shift = subset(local, "shift")
    release = release_for(study, local, shift, artifact, "shift")
    calls = []
    views = []

    def interrupted(view):
        calls.append(view.release.fingerprint)
        views.append(view)
        reloaded = SyntheticLedger(tmp_path / "events.sqlite")
        with pytest.raises(PermissionError):
            consume(reloaded, release, local, shift, interrupted)
        with pytest.raises(PermissionError):
            reloaded.finish_shift(release, local, evidence(local, artifact))
        raise RuntimeError("generated fixture abort")

    with pytest.raises(PermissionError):
        consume(ledger, release, local, shift, interrupted)
    ledger.freeze(study, local, artifact, "manifest", "fit")
    with pytest.raises(PermissionError):
        consume(ledger, release, local, shift, interrupted)
    authorize(ledger, release, local)
    for invalid in (replace(release, role="pred"), replace(release, manifest_hash="other"),
                    replace(release, config_hash="other"), replace(release, approval_hash="some-other-token")):
        with pytest.raises(PermissionError):
            consume(ledger, invalid, local, shift, interrupted)
    assert not calls
    with pytest.raises(RuntimeError, match="abort"):
        consume(ledger, release, local, shift, interrupted)
    again = SyntheticLedger(tmp_path / "events.sqlite")
    with pytest.raises(PermissionError):
        consume(again, release, local, shift, interrupted)
    with pytest.raises(PermissionError):
        again.finish_shift(release, local, evidence(local, artifact))
    assert calls == [release.fingerprint]
    with pytest.raises(PermissionError):
        views[0].verified(local, "shift")


def test_X03_reference_only_still_needs_separate_test_clearance_and_study_seal(tmp_path):
    ledger = SyntheticLedger(tmp_path / "events.sqlite")
    study, artifact = "s0_five_fold", "local-artifact"
    for fold in range(5):
        local = manifest(fold)
        shift = subset(local, "shift")
        release = release_for(study, local, shift, artifact, "shift")
        assert not family((), local=local).comparisons
        ledger.freeze(study, local, artifact, f"confirmed-{fold}", f"fit-{fold}")
        authorize(ledger, release, local)
        consume(ledger, release, local, shift, lambda view: view.verified(local, "shift"))
        ledger.finish_shift(release, local, evidence(local, artifact))
    local = manifest()
    test = subset(local, "test")
    final = release_for(study, local, test, artifact, "test")
    with pytest.raises(PermissionError):
        consume(ledger, final, local, test, lambda _: True, test_clearance="separate")
    assert ledger.seal_study(study, range(5)) == "PASS"
    with pytest.raises(PermissionError):
        consume(ledger, final, local, test, lambda _: True)
    authorize(ledger, final, local, test_clearance="separate")
    assert consume(ledger, final, local, test, lambda _: True, test_clearance="separate")
    with pytest.raises(PermissionError):
        consume(ledger, final, local, test, lambda _: True, test_clearance="separate")


def test_X03_structural_corruption_blocks_test_after_valid_shift_attempt(tmp_path):
    local = manifest()
    shift = subset(local, "shift")
    ledger = SyntheticLedger(tmp_path / "events.sqlite")
    release = release_for("corrupt", local, shift, "a", "shift")
    ledger.freeze("corrupt", local, "a", "manifest", "fit")
    authorize(ledger, release, local)
    consume(ledger, release, local, shift, lambda _: True)
    broken = replace(evidence(local, "a"), structural="FAIL")
    ledger.finish_shift(release, local, broken)
    assert ledger.seal_study("corrupt", range(5)) == "STOP"
    with pytest.raises(PermissionError):
        ledger.finish_shift(release, local, evidence(local, "a"))


def test_T2_frozen_full_fit_can_score_only_a_consumed_generated_shift_subset(tmp_path):
    local = manifest()
    predictors, shift = subset(local, "pred"), subset(local, "shift")
    keys = tuple((local.roles.shift[0], cycle) for cycle in range(1, 40))
    spec = FitInstance(0, "fixture", "actual-full", local.roles.pred, local.roles.shift,
                       keys, len(local.roles.pred), "shift", None)
    artifact = fit_instance(local, predictors, spec, window=3,
                           model_params={"random_state": 3, "n_estimators": 4},
                           eligible_training_keys=[row[:2] for row in predictors.records])
    inner_specs = [replace(
        spec, instance=f"assigned-cf-{index}", training=training, actual_count=len(training), inner_fold=index
    ) for index, training in enumerate(((3,), (1, 2)))]
    inner = tuple(
        fit_instance(local, predictors, inner, window=3,
                     model_params={"random_state": 3, "n_estimators": 4},
                     eligible_training_keys=[row[:2] for row in predictors.records if row[0] in inner.training])
        for inner in inner_specs
    )
    assigned = AssignedPredictors(artifact, inner, ((4, 1),))
    with pytest.raises(PermissionError, match="consumed"):
        predict_instance(artifact, local, shift)
    ledger = SyntheticLedger(tmp_path / "events.sqlite")
    release = release_for("full", local, shift, assigned.fingerprint, "shift")
    ledger.freeze("full", local, assigned.fingerprint, "manifest", "fit")
    authorize(ledger, release, local)

    def read(view):
        with pytest.raises(PermissionError, match="bind"):
            predict_instance(artifact, local, view)
        pair = assigned.paired(local, view)
        assert pair["p_cf"].keys() == pair["p_full"].keys() == set(keys)
        assert pair["inner_counts"] == {1: 2}
        assert pair["full_hash"] != pair["inner_hashes"][1]
        return assigned.evaluate_full(local, view)

    score = consume(ledger, release, local, shift, read)
    assert len(score.engines) == 1 and score.engines[0].rows == len(keys)
