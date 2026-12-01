"""Negative and integrated fixtures from the ENG targeted correction report."""

from copy import copy
from dataclasses import replace
from fractions import Fraction

import pytest

from s0_fixtures import LOSS, configuration, plan as replay_plan, risks
from test_s0_b1_replay import grid, row
from thesis_lab.a1 import FitInstance, evaluate_instance, fit_instance, predict_instance
from thesis_lab.access import CertifiedSubset, LocalManifest, Release, StageEvidence, SyntheticLedger, digest
from thesis_lab.agent import Action
from thesis_lab.b1 import build_family
from thesis_lab.data import OuterFold, RoleManifest
from thesis_lab.s0_diagnostics import Diagnostic, distribution_pair, replay_metrics, structural_evidence
from thesis_lab.s0_replay import compile_branches
from thesis_lab.s0_training import (
    CandidatePlan, CohortPlan, EligibleRows, FitSchedule, ReserveLedger, candidate_evidence,
    choose_candidate, fit_schedule,
)
from thesis_lab.s0_workflow import BudgetPlan, FixtureCustodian, FoldPlan, freeze_fold, validate_report

LENGTH = 36
CLEARANCE = {"eng_clearance": "synthetic-eng-token", "prereg_lock": "synthetic-lock-token"}


def setup(fold=0, *, support=2):
    k = 12 * fold
    fit = tuple(k + i for i in range(1, 5))
    shift, tune, test = ((k + 5, k + 6), (k + 7, k + 8), (k + 9,))
    roles = RoleManifest(OuterFold(fold, fit + shift, tune, test), fit, shift, (fit[:2], fit[2:]))
    local = LocalManifest(roles, fit, (), configuration())

    def keys(engines):
        return tuple((e, t) for e in engines for t in range(1, LENGTH + 1))

    specs = [FitInstance(fold, "fixture", "full", fit, shift, keys(shift), 4, "shift", None)]
    for index, engines in enumerate(roles.inner_validation):
        train = tuple(e for e in fit if e not in engines)
        specs.append(FitInstance(fold, "fixture", f"direct-{index}", train, engines,
                                 keys(engines), len(train), "pred", index))
        specs.append(FitInstance(fold, "fixture", f"inner-{index}", train, shift,
                                 keys(shift), len(train), "shift", index))
    rules = FitSchedule(local, EligibleRows(1, 1), 3, (("random_state", 3), ("n_estimators", 6)),
                        tuple(specs), ((shift[0], 0), (shift[1], 1)))
    profiles = ("A", "B")
    baselines = ("full", "event", "edge_alarm", "periodic")
    budgets = tuple(BudgetPlan(
        budget,
        tuple(replay_plan(local, profile=p, threshold=.8 if p == "A" else .85,
                          cap=cap, rate=155, delta=.99) for p in profiles),
        tuple(replay_plan(local, baseline=b, profile=p, threshold=.8 if p == "A" or b == "edge_alarm" else .85,
                          rate=850 if b == "full" else 155, cap=cap,
                          period=2 if b == "periodic" else None) for p in profiles for b in baselines),
    ) for budget, cap in (("small", 25), ("large", 30)))
    return FoldPlan(rules, grid(profiles), budgets, tuple((p, tuple(LOSS.items())) for p in profiles),
                    support, "0", ("0.5",), 2)


def generated(manifest, role, *, delta=0, extra=0):
    engines = manifest.ids(role)
    length = LENGTH + extra
    rows = tuple((e, t, 0, 0, 0, *([int(t >= LENGTH - 30) + delta] * 21))
                 for e in engines for t in range(1, length + 1))
    return CertifiedSubset.generated(manifest, role, rows, dict.fromkeys(engines, length))


def prepared(plan, *, tune_delta=0):
    m = plan.manifest
    pred, tune = generated(m, "pred"), generated(m, "tune", delta=tune_delta)
    return pred, FixtureCustodian((pred, tune)).development(m)


def protected(ledger, study, fold, role="shift"):
    local = fold.plan.manifest
    data = generated(local, role)
    release = Release(study, local.roles.outer.fold_id, role,
                      "validation" if role == "shift" else "final_test",
                      data.fingerprint, local.config.settings_hash, fold.fingerprint,
                      local.fingerprint, "shift-permission" if role == "shift" else "test-permission")
    return release, data


def run(ledger, study, fold):
    release, data = protected(ledger, study, fold)
    m = fold.plan.manifest
    ledger.freeze(study, m, fold.fingerprint, "manifest", "fit")
    ledger.authorize(release, m, **CLEARANCE)
    return release, ledger.run_shift(release, fold, data, **CLEARANCE)


@pytest.fixture(scope="module")
def observed(tmp_path_factory):
    plan = setup()
    pred, development = prepared(plan)
    fold = freeze_fold(plan, development)
    ledger = SyntheticLedger(tmp_path_factory.mktemp("actual-shift") / "events.sqlite")
    release, result = run(ledger, "observed", fold)
    return pred, fold, ledger, release, result


def test_C01_reject_registry_substitution_and_accepts_only_actual_frozen_scope(observed):
    _, fold, _, _, result = observed
    records = dict(result.reports)
    assert validate_report(fold.plan, records) == records
    with pytest.raises(ValueError, match="actual evidence"):
        validate_report(fold.plan, dict.fromkeys(records, Diagnostic(None, "fixture_unavailable")))
    with pytest.raises(ValueError, match="frozen applicability"):
        validate_report(fold.plan, dict(list(records.items())[1:]))
    with pytest.raises(TypeError, match="caller assertions"):
        structural_evidence(fold.plan.manifest, fold.fingerprint, "PASS", True, {}, (), {})
    key = next(iter(records))
    with pytest.raises(TypeError):
        replace(records[key], measurement="PASS")
    with pytest.raises(ValueError):
        wrong_scope = dict(records)
        wrong_scope[key] = next(record for other, record in records.items() if other != key)
        validate_report(fold.plan, wrong_scope)


def test_C02_reject_partial_shift_and_tampered_predictions_or_declared_rows(observed, tmp_path):
    pred, fold, _, _, result = observed
    plan, m = fold.plan, fold.plan.manifest
    full = plan.schedule.instances[0]
    incomplete = replace(full, evaluation=full.evaluation[:1],
                         evaluation_keys=tuple(key for key in full.evaluation_keys if key[0] == full.evaluation[0]))
    with pytest.raises(ValueError, match="exact shift"):
        replace(plan.schedule, instances=(incomplete, *plan.schedule.instances[1:]))
    with pytest.raises(ValueError, match="all local D_pred"):
        fit_instance(m, pred, incomplete, window=3, model_params={"random_state": 3},
                     eligible_training_keys=tuple(row[:2] for row in pred.records))
    # A caller cannot self-certify fabricated predictions with their own hash.
    direct = plan.schedule.instances[1]
    model = fit_instance(m, pred, direct, window=3, model_params=dict(plan.schedule.model_params),
                         eligible_training_keys=plan.schedule.rule.keys(pred, direct.training))
    output = predict_instance(model, m, pred)
    changed = tuple((e, t, .01) for e, t, _ in output.rows)
    fake = replace(output, rows=changed, fingerprint=digest((output.artifact_hash, output.evaluation_hash, changed)))
    with pytest.raises(ValueError, match="actual outputs"):
        evaluate_instance(model, m, pred, fake)
    trimmed = replace(full, evaluation_keys=full.evaluation_keys[1:])
    bad_plan = replace(plan, schedule=replace(plan.schedule, instances=(trimmed, *plan.schedule.instances[1:])))
    bad_fold = freeze_fold(bad_plan, prepared(bad_plan)[1])
    ledger = SyntheticLedger(tmp_path / "omission.sqlite")
    with pytest.raises(ValueError, match="precommitted eligible"):
        run(ledger, "omission", bad_fold)
    assert set(row.engine for row in result.score.engines) == set(m.roles.shift)
    assert all(row.rows == LENGTH for row in result.score.engines)


def test_C03_reject_incomplete_forged_and_out_of_scope_oof(observed):
    pred, fold, _, _, _ = observed
    plan, budget = fold.plan, fold.budgets[0]
    refs = {item.settings.profile: item for item in budget.scope.references}
    kwargs = dict(plans=refs, profile_losses={p: plan.loss(p) for p in refs}, min_engines=2)
    with pytest.raises(TypeError, match="certified OOF"):
        build_family(plan.manifest, plan.grid, (row(1),), **kwargs)
    with pytest.raises(PermissionError, match="actual local"):
        compile_branches(fold.fits, generated(plan.manifest, "pred", delta=3), refs)
    with pytest.raises(ValueError, match="out of scope"):
        renamed = dict(refs)
        renamed["A"] = replace(refs["A"], settings=replace(refs["A"].settings, cap=26))
        build_family(plan.manifest, plan.grid, budget.branches, **dict(kwargs, plans=renamed))
    with pytest.raises(TypeError):
        replace(budget.branches, rows=budget.branches.rows[:-1])
    # Even altering the private layout cannot retain the actual sealed identity.
    detached = compile_branches(fold.fits, pred, refs)
    omitted = tuple(item for item in detached.rows if item.engine != 1)
    object.__setattr__(detached, "rows", omitted)
    with pytest.raises(ValueError, match="incomplete"):
        build_family(plan.manifest, plan.grid, detached, **kwargs)
    detached = compile_branches(fold.fits, pred, refs)
    first, *rest = detached.rows
    altered = replace(first, outcomes=tuple((a, next(o for o in LOSS if o != outcome))
                                             for a, outcome in first.outcomes))
    object.__setattr__(detached, "rows", (altered, *rest))
    with pytest.raises(ValueError, match="substituted"):
        build_family(plan.manifest, plan.grid, detached, **kwargs)


def test_C04_caller_pass_read_completion_and_substituted_results_cannot_unlock(observed, tmp_path):
    _, fold, ledger, release, result = observed
    m = fold.plan.manifest
    with pytest.raises(PermissionError):
        ledger.finish_shift(release, m, StageEvidence(m.fingerprint, fold.fingerprint, "PASS", "PASS", "PASS", True))
    other = SyntheticLedger(tmp_path / "other.sqlite")
    other.freeze("observed", m, fold.fingerprint, "manifest", "fit")
    other.authorize(release, m, **CLEARANCE)
    other.consume(release, m, generated(m, "shift"), lambda _: True, **CLEARANCE)
    with pytest.raises(PermissionError):
        other.finish_shift(release, m, result)
    with pytest.raises(PermissionError):
        other.run_shift(release, fold, generated(m, "shift"), **CLEARANCE)
    altered = copy(result)
    object.__setattr__(altered, "score", replace(result.score, signed_cil=Fraction()))
    assert altered.fingerprint != result.fingerprint
    with pytest.raises(PermissionError):
        ledger.finish_shift(release, m, altered)


def test_M01_prospective_candidate_is_bound_to_cohorts_reserve_and_actual_fits(observed):
    _, fold, _, _, _ = observed
    plan, fits = fold.plan, fold.fits
    m = plan.manifest
    reserve = ReserveLedger(m.reserve, m.roles.outer.tune, m.roles.outer.test, m.excluded)
    cohorts = tuple(CohortPlan(item.instance.instance, item.instance.evaluation, "1",
                              "explicit synthetic coverage", 10, 1) for item in fits.direct) + (
        CohortPlan("shift", m.roles.shift, "1", "fixture only", 10, 1),
    )
    candidate = CandidatePlan("fixture", plan.schedule, reserve, cohorts, 2, plan, None)
    assert candidate_evidence(candidate, fold) == "PASS"
    assert choose_candidate(((candidate, fold),))[0:2] == ("PASS", "fixture")
    with pytest.raises(PermissionError, match="protected roles"):
        candidate_evidence(replace(candidate, reserve=replace(reserve, inspected=())), fold)
    with pytest.raises(ValueError, match="actual fit schedule"):
        candidate_evidence(replace(candidate, schedule=replace(plan.schedule, window=4)), fold)
    with pytest.raises(ValueError, match="diagnostic scope"):
        candidate_evidence(replace(candidate, reporting=replace(plan, rank_tolerance=".1")), fold)
    assert candidate_evidence(replace(candidate, cohorts=cohorts[:-1]), fold) == "INCONCLUSIVE"
    small = replace(candidate, cohorts=(*cohorts[:-1], replace(cohorts[-1], eta=".9")))
    assert candidate_evidence(small, fold) == "INFEASIBLE"
    assert choose_candidate(((small, fold),), (m.roles.outer, reserve))[0] == "INCONCLUSIVE"


def test_M01_common_holdout_has_actual_sizes_without_replacing_retained_oof_fits():
    plan = setup()
    m = plan.manifest
    holdout = m.roles.inner_validation[0]
    direct = [spec for spec in plan.schedule.instances if spec.evaluation_role == "pred"]
    instances = tuple(
        replace(spec, training=direct[0].training, evaluation=holdout, evaluation_keys=direct[0].evaluation_keys)
        if spec.evaluation_role == "pred" else spec
        for spec in plan.schedule.instances
    )
    plan = replace(plan, schedule=replace(plan.schedule, instances=instances))
    frozen = freeze_fold(plan, prepared(plan)[1])
    cohorts = tuple(CohortPlan(item.instance.instance, holdout, "1", "fixture holdout", 10, 1)
                    for item in frozen.fits.direct) + (
        CohortPlan("shift", m.roles.shift, "1", "fixture only", 10, 1),
    )
    reserve = ReserveLedger(m.reserve, m.roles.outer.tune, m.roles.outer.test, m.excluded)
    candidate = CandidatePlan("fixture", plan.schedule, reserve, cohorts, 2, plan, holdout)
    assert candidate_evidence(candidate, frozen) == "PASS"
    assert {model.predictor.lineage.training_engines for model in frozen.fits.assigned.inner} == {
        m.roles.inner_validation[0], m.roles.inner_validation[1]
    }


def test_M02_actual_learned_completed_transactions_and_infeasible_v0(observed):
    _, fold, _, _, result = observed
    measured = [item.measurement for key, item in result.reports if key.metric == "request_effect"]
    assert measured and any(value["count"] > 0 for group in measured for value in group.values())
    assert all(value["rate"].reason in {None, "no_completed_transactions"}
               for group in measured for value in group.values())
    values = [item.measurement for key, item in result.reports if key.metric == "request_values"]
    assert any(value["V0"].value is not None and value["NV"].reason == "infeasible_request"
               for group in values for rows in group.values() for _, value in rows)


def test_M03_r4_reporting_provenance_by_actual_branch_and_comparator(observed):
    _, _, _, _, result = observed
    results = [item.measurement for key, item in result.reports if key.metric == "value_supported_mass"]
    assert all(
        len(value["comparator_binding"]) == len(value["branch_binding"]) == 64
        and ((value["brier"].value is None and value["cil"].value is None) if value["E_zero"]
             else value["brier"].value == value["brier_scored"].value)
        for group in results for value in group.values()
    )
    key, report = next((key, item) for key, item in result.reports if key.metric == "value_supported_mass")
    with pytest.raises(TypeError):
        replace(report, measurement={Action.WAIT: "substituted comparator"})


def test_M04_mandatory_reductions_and_scope_reject_dropped_policy(observed):
    _, fold, _, _, result = observed
    moments = distribution_pair({(1, 1): 0, (2, 1): 1, (2, 2): 1},
                                {(1, 1): 1, (2, 1): 1, (2, 2): 1}, ("0.5",))
    assert moments["equal_engine_mean_absolute_difference"] == Fraction(1, 2)
    assert moments["equal_engine_thresholds"][0][-1] == Fraction(1, 2)
    assert moments["equal_engine_ks"] == moments["equal_engine_wasserstein"] == Fraction(1, 2)
    assert any(key.policy == "paired_warning" for key, _ in result.reports)
    assert all(item.measurement["scope"] == "information_reference" for key, item in result.reports
               if key.policy == "full" and key.metric == "application_bytes")
    assert all("fallback_overall_max" in item.measurement for key, item in result.reports
               if key.metric == "lookup_status_backoff")
    with pytest.raises(ValueError, match="complete declared"):
        replace(fold.plan.budgets[0], baselines=fold.plan.budgets[0].baselines[:-1])
    m = fold.plan.manifest
    delivery = replay_plan(m, baseline="event", delta=.15, threshold=1).run(risks(m, [.1, .4, .4, .4]))
    assert replay_metrics(delivery, LOSS)["received_risk_changes"] == (Fraction(.4) - Fraction(.1),)


def test_M05_custodian_routes_worlds_actual_tune_and_learned_artifacts(observed, tmp_path):
    pred, first, _, _, _ = observed
    plan, m = first.plan, first.plan.manifest
    foreign = setup(1).manifest
    tune = generated(m, "tune")
    worlds = (
        FixtureCustodian((pred, tune, generated(foreign, "shift"))),
        FixtureCustodian((generated(foreign, "shift", delta=3, extra=2), tune, pred)),
    )
    outputs = [freeze_fold(plan, custodian.development(m)) for custodian in worlds]
    assert outputs[0].fingerprint == outputs[1].fingerprint == first.fingerprint
    terminal = SyntheticLedger(tmp_path / "foreign-stop.sqlite")
    assert terminal.seal_study("foreign-study-with-failed-or-missing-evidence", range(5)) == "STOP"
    assert freeze_fold(plan, worlds[1].development(m)).fingerprint == first.fingerprint
    assert {row[3] for row in outputs[0].calibration} == set(m.roles.outer.tune)
    assert any(row[2] == "decision_aware" for row in outputs[0].calibration)
    assert {row[4] for row in outputs[0].calibration} == {tune.fingerprint}
    changed = freeze_fold(plan, prepared(plan, tune_delta=3)[1])
    assert changed.fits.fingerprint == first.fits.fingerprint and changed.fingerprint != first.fingerprint
    with pytest.raises(PermissionError):
        freeze_fold(plan, replace(worlds[0].development(m), tune=generated(m, "shift")))


def test_C04_five_actual_negatives_and_separate_final_release(tmp_path):
    ledger = SyntheticLedger(tmp_path / "five.sqlite")
    folds = []
    for index in range(5):
        plan = setup(index, support=5)
        frozen = freeze_fold(plan, prepared(plan)[1])
        folds.append(frozen)
        assert not any(budget.family.comparisons for budget in frozen.budgets)
        release, result = run(ledger, "five", frozen)
        assert result.passes
        ledger.finish_shift(release, plan.manifest, result)
    assert ledger.seal_study("five", range(5)) == "PASS"
    final, data = protected(ledger, "five", folds[0], "test")
    m = folds[0].plan.manifest
    with pytest.raises(PermissionError):
        ledger.authorize(final, m, **CLEARANCE)
    with pytest.raises(PermissionError):
        ledger.consume(final, m, data, lambda _: True, test_clearance="separate", **CLEARANCE)
    ledger.authorize(final, m, test_clearance="separate", **CLEARANCE)
    expired = ledger.consume(final, m, data, lambda view: view.verified(m, "test"),
                             test_clearance="separate", **CLEARANCE)
    with pytest.raises(PermissionError, match="closed"):
        _ = expired.records
    with pytest.raises(PermissionError):
        ledger.consume(final, m, data, lambda _: True, test_clearance="separate", **CLEARANCE)
