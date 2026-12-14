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
    choose_candidate, prepare_candidate,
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


def candidate_for(plan, *, minimum_shift_class=1, common_holdout=None):
    m = plan.manifest
    reserve = ReserveLedger(m.reserve, m.roles.outer.tune, m.roles.outer.test, m.excluded)
    cohorts = tuple(CohortPlan(spec.instance, spec.evaluation, "1",
                              "explicit synthetic coverage", 10, 1)
                    for spec in plan.schedule.instances if spec.evaluation_role == "pred") + (
        CohortPlan("shift", m.roles.shift, "1", "fixture only", 10, minimum_shift_class),
    )
    return CandidatePlan("fixture", plan.schedule, reserve, cohorts, 2, plan, common_holdout)


def freeze_for(ledger, study, plan, development, *, candidate=None):
    candidate = candidate or candidate_for(plan)
    selected = ledger.select_candidates(study, ((candidate, generated(plan.manifest, "reserve")),))
    confirmation = ledger.confirm_manifest(selected, plan.manifest, eng_review="fixture-eng",
                                           researcher_approval="fixture-manifest")
    return ledger.freeze(selected, confirmation, development, fit_approval="fixture-fit")


def protected(study, fold, role="shift"):
    local = fold.plan.manifest
    data = generated(local, role)
    release = Release(study, local.roles.outer.fold_id, role,
                      "validation" if role == "shift" else "final_test",
                      data.fingerprint, local.config.settings_hash, fold.fingerprint,
                      local.fingerprint, "shift-permission" if role == "shift" else "test-permission",
                      fold.prerequisites_hash)
    return release, data


def run(ledger, study, fold):
    release, data = protected(study, fold)
    m = fold.plan.manifest
    ledger.authorize(release, m, **CLEARANCE)
    return release, ledger.run_shift(release, fold, data, **CLEARANCE)


@pytest.fixture(scope="module")
def observed(tmp_path_factory):
    plan = setup()
    pred, development = prepared(plan)
    ledger = SyntheticLedger(tmp_path_factory.mktemp("actual-shift") / "events.sqlite")
    fold = freeze_for(ledger, "observed", plan, development)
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
    ledger = SyntheticLedger(tmp_path / "omission.sqlite")
    bad_fold = freeze_for(ledger, "omission", bad_plan, prepared(bad_plan)[1])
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
    assert freeze_for(other, "observed", fold.plan, prepared(fold.plan)[1]).fingerprint == fold.fingerprint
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
    plan, prepared_candidate = fold.plan, fold.selection.selected
    candidate = candidate_for(plan)
    reserve, cohorts = candidate.reserve, candidate.cohorts
    assert candidate_evidence(candidate, prepared_candidate) == "PASS"
    assert choose_candidate(((candidate, prepared_candidate),))[0:2] == ("PASS", "fixture")
    with pytest.raises(PermissionError, match="protected roles"):
        candidate_evidence(replace(candidate, reserve=replace(reserve, inspected=())), prepared_candidate)
    with pytest.raises(ValueError, match="actual fit schedule"):
        candidate_evidence(replace(candidate, schedule=replace(plan.schedule, window=4)), prepared_candidate)
    with pytest.raises(ValueError, match="diagnostic scope"):
        candidate_evidence(replace(candidate, reporting=replace(plan, rank_tolerance=".1")), prepared_candidate)
    assert candidate_evidence(replace(candidate, cohorts=cohorts[:-1]), prepared_candidate) == "INCONCLUSIVE"
    small = replace(candidate, cohorts=(*cohorts[:-1], replace(cohorts[-1], eta=".9")))
    assert candidate_evidence(small, prepared_candidate) == "INFEASIBLE"
    outer = plan.manifest.roles.outer
    assert choose_candidate(((small, prepared_candidate),), (outer, reserve))[0] == "INCONCLUSIVE"


def test_M01_common_holdout_has_actual_sizes_without_replacing_retained_oof_fits(tmp_path):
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
    candidate = candidate_for(plan, common_holdout=holdout)
    development = prepared(plan)[1]
    assessment = prepare_candidate(candidate, generated(m, "reserve"))
    assert candidate_evidence(candidate, assessment) == "PASS"
    frozen = freeze_for(SyntheticLedger(tmp_path / "common.sqlite"), "common", plan,
                        development, candidate=candidate)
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
    outputs = [freeze_for(SyntheticLedger(tmp_path / f"world-{i}.sqlite"), "observed", plan,
                          custodian.development(m)) for i, custodian in enumerate(worlds)]
    assert outputs[0].fingerprint == outputs[1].fingerprint == first.fingerprint
    terminal = SyntheticLedger(tmp_path / "foreign-stop.sqlite")
    assert terminal.seal_study("foreign-study-with-failed-or-missing-evidence", range(5)) == "STOP"
    assert freeze_for(SyntheticLedger(tmp_path / "after-stop.sqlite"), "observed", plan,
                      worlds[1].development(m)).fingerprint == first.fingerprint
    assert {row[3] for row in outputs[0].calibration} == set(m.roles.outer.tune)
    assert any(row[2] == "decision_aware" for row in outputs[0].calibration)
    assert {row[4] for row in outputs[0].calibration} == {tune.fingerprint}
    changed = freeze_for(SyntheticLedger(tmp_path / "tune.sqlite"), "observed", plan,
                         prepared(plan, tune_delta=3)[1])
    assert changed.fits.fingerprint == first.fits.fingerprint and changed.fingerprint != first.fingerprint
    with pytest.raises(PermissionError):
        freeze_for(SyntheticLedger(tmp_path / "wrong-role.sqlite"), "observed", plan,
                   replace(worlds[0].development(m), tune=generated(m, "shift")))


def test_C04_five_actual_negatives_and_separate_final_release(tmp_path):
    ledger = SyntheticLedger(tmp_path / "five.sqlite")
    folds = []
    for index in range(5):
        plan = setup(index, support=5)
        frozen = freeze_for(ledger, "five", plan, prepared(plan)[1])
        folds.append(frozen)
        assert not any(budget.family.comparisons for budget in frozen.budgets)
        release, result = run(ledger, "five", frozen)
        assert result.passes
        ledger.finish_shift(release, plan.manifest, result)
    assert ledger.seal_study("five", range(5)) == "PASS"
    final, data = protected("five", folds[0], "test")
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


@pytest.mark.parametrize("reason", ["failed_actual_a1a", "inconclusive_s_plan"])
def test_R01_nonpassing_prospective_attempts_cannot_confirm_or_freeze(tmp_path, reason):
    ledger = SyntheticLedger(tmp_path / "rejected.sqlite")
    plan = setup()
    _, development = prepared(plan)
    reserve = generated(plan.manifest, "reserve")
    candidate = candidate_for(plan)
    if reason == "failed_actual_a1a":
        rows = tuple((*row[:5], *([0] * 21)) for row in reserve.records)
        reserve = CertifiedSubset.generated(plan.manifest, "reserve", rows, dict(reserve.endpoints))
        status = "FAIL"
    else:
        candidate = replace(candidate, cohorts=candidate.cohorts[:-1])
        status = "INCONCLUSIVE"
    selected = ledger.select_candidates("no-pass", ((candidate, reserve),))
    assert selected.selected is None and selected.attempts[0][1] == status
    with pytest.raises(PermissionError, match="successful actual"):
        ledger.confirm_manifest(selected, plan.manifest, eng_review="fixture-eng",
                                researcher_approval="fixture-manifest")
    with pytest.raises(PermissionError, match="successful actual"):
        ledger.freeze(selected, None, development, fit_approval="fixture-fit")


def test_R01_manifest_selection_and_prerequisite_bindings_are_mandatory(observed, tmp_path):
    _, fold, _, release, _ = observed
    plan, m = fold.plan, fold.plan.manifest
    ledger = SyntheticLedger(tmp_path / "unauthorized.sqlite")
    development = prepared(plan)[1]
    with pytest.raises(PermissionError, match="candidate evidence"):
        freeze_fold(ledger, None, None, development, fit_approval="fixture-fit")
    with pytest.raises(PermissionError):
        ledger.authorize(release, m, **CLEARANCE)
    with pytest.raises(PermissionError):
        ledger.confirm_manifest(fold.selection, m, eng_review="fixture-eng",
                                researcher_approval="fixture-manifest")
    selection = ledger.select_candidates("rejected", ((candidate_for(plan), generated(m, "reserve")),))
    with pytest.raises(PermissionError, match="exactly the selected manifest"):
        ledger.confirm_manifest(selection, replace(m, reserve=m.reserve[:-1]), eng_review="fixture-eng",
                                researcher_approval="fixture-manifest")
    with pytest.raises(PermissionError, match="immutable manifest"):
        ledger.freeze(selection, None, development, fit_approval="fixture-fit")
    with pytest.raises(PermissionError, match="immutable manifest"):
        ledger.freeze(selection, fold.confirmation, development, fit_approval="fixture-fit")
    approval = ledger.confirm_manifest(selection, m, eng_review="fixture-eng",
                                       researcher_approval="fixture-manifest")
    with pytest.raises(PermissionError):
        ledger.confirm_manifest(selection, m, eng_review="fixture-eng",
                                researcher_approval="replacement")
    with pytest.raises(PermissionError, match="separate final-fit approval"):
        ledger.freeze(selection, approval, development, fit_approval="fixture-manifest")
    substituted = copy(selection)
    object.__setattr__(substituted, "search_hash", "wrong")
    with pytest.raises(PermissionError):
        ledger.freeze(substituted, approval, development, fit_approval="fixture-fit")
    changed = SyntheticLedger(tmp_path / "changed-source.sqlite")
    mismatch = changed.select_candidates("changed", ((candidate_for(plan), generated(m, "reserve")),))
    approved = changed.confirm_manifest(mismatch, m, eng_review="fixture-eng",
                                       researcher_approval="fixture-manifest")
    with pytest.raises(PermissionError, match="confirmed inspected reserve"):
        changed.freeze(mismatch, approved, replace(development, pred=generated(m, "pred", delta=3)),
                       fit_approval="fixture-fit")
    final = ledger.freeze(selection, approval, development, fit_approval="fixture-fit")
    valid, shift = protected("rejected", final)
    for invalid in (replace(valid, prerequisites_hash=""), replace(valid, prerequisites_hash="unrelated")):
        with pytest.raises(PermissionError):
            ledger.authorize(invalid, m, **CLEARANCE)
        with pytest.raises(PermissionError):
            ledger.run_shift(invalid, final, shift, **CLEARANCE)


def test_R01_negative_brier_does_not_rescue_unmet_actual_shift_coverage(tmp_path):
    ledger = SyntheticLedger(tmp_path / "coverage.sqlite")
    plan = setup()
    cohort_plan = candidate_for(plan, minimum_shift_class=11)
    fold = freeze_for(ledger, "class-shortfall", plan, prepared(plan)[1], candidate=cohort_plan)
    release, result = run(ledger, "class-shortfall", fold)
    assert result.score.difference < 0
    assert dict(result.essential_coverage.class_counts)[0] == 10
    assert result.essential_coverage.plan.minimum_per_class == 11
    assert not result.essential_coverage.passes and not result.passes
    report = next(item.measurement for key, item in result.reports if key.metric == "A1c_five_fold")
    assert report["essential_coverage"] == result.essential_coverage
    ledger.finish_shift(release, plan.manifest, result)
    with ledger._connect() as db:
        gates = db.execute("SELECT kind FROM events WHERE kind IN ('terminal_stop', 'shift_pass')").fetchall()
    assert gates == [("terminal_stop",)]
    assert ledger.seal_study("class-shortfall", range(5)) == "STOP"


def test_R01_precommitted_order_and_final_fit_after_confirmation(tmp_path, monkeypatch):
    from thesis_lab import s0_training

    plan = setup()
    _, development = prepared(plan)
    reserve = generated(plan.manifest, "reserve")
    candidate = candidate_for(plan)
    first_schedule = replace(plan.schedule, instances=tuple(
        replace(spec, candidate="first-incomplete") for spec in plan.schedule.instances
    ))
    first = replace(candidate, identifier="first-incomplete", schedule=first_schedule,
                    reporting=replace(plan, schedule=first_schedule), cohorts=candidate.cohorts[:-1])
    fitted_roles = []
    actual_fit = s0_training.fit_instance

    def trace_fit(manifest, data, spec, **options):
        fitted_roles.append(spec.evaluation_role)
        return actual_fit(manifest, data, spec, **options)

    monkeypatch.setattr(s0_training, "fit_instance", trace_fit)
    ledger = SyntheticLedger(tmp_path / "order.sqlite")
    selected = ledger.select_candidates("ordered", ((first, reserve), (candidate, reserve)))
    assert tuple(attempt[:2] for attempt in selected.attempts) == (
        ("first-incomplete", "INCONCLUSIVE"), ("fixture", "PASS")
    )
    assert fitted_roles and set(fitted_roles) == {"pred"}
    with pytest.raises(PermissionError):
        ledger.select_candidates("ordered", ((candidate, reserve), (first, reserve)))
    confirmation = ledger.confirm_manifest(selected, plan.manifest, eng_review="fixture-eng",
                                           researcher_approval="fixture-manifest")
    with pytest.raises(PermissionError):
        ledger.freeze(selected, confirmation, development, fit_approval="")
    assert set(fitted_roles) == {"pred"}
    frozen = ledger.freeze(selected, confirmation, development, fit_approval="fixture-fit")
    assert fitted_roles.count("shift") == 3
    assert frozen.selection.fingerprint == selected.fingerprint
    assert frozen.confirmation.fingerprint == confirmation.fingerprint


@pytest.mark.parametrize("baseline", ["periodic", "event", "edge_alarm"])
@pytest.mark.parametrize("change", [{"rate": 154}, {"cap": 24}])
def test_R02_reject_budget_matched_baseline_allowance_mismatch(baseline, change):
    budget = setup().budgets[0]
    baselines = tuple(replace(item, settings=replace(item.settings, **change))
                      if item.baseline == baseline and item.settings.profile == "A" else item
                      for item in budget.baselines)
    with pytest.raises(ValueError, match="identical declared rate and burst"):
        replace(budget, baselines=baselines)


def test_R02_full_reporting_remains_a_separate_information_reference(observed):
    _, fold, _, _, result = observed
    budget = fold.plan.budgets[0]
    # The full reference may declare different resources. It retains its own
    # accounting and is not included in the matched allowance validation.
    baselines = tuple(replace(item, settings=replace(item.settings, rate=900, cap=45))
                      if item.baseline == "full"
                      else replace(item, settings=replace(item.settings, rate="155.0"))
                      for item in budget.baselines)
    assert replace(budget, baselines=baselines).baselines == baselines
    recorded = [item.measurement["scope"] for key, item in result.reports
                if key.metric == "application_bytes" and key.policy == "full"]
    assert recorded and set(recorded) == {"information_reference"}


def _reserve_search_plans():
    base = setup()
    outer = OuterFold(0, tuple(range(1, 11)), (11, 12), (13,))

    def make(identifier, pred, shift, inspected):
        groups = pred[:3], pred[3:]
        roles = RoleManifest(outer, pred, shift, groups)
        local = LocalManifest(roles, inspected, (), base.manifest.config)
        unseen = inspected[-2:]

        def keys(engines):
            return tuple((e, t) for e in engines for t in range(1, LENGTH + 1))

        specs = [FitInstance(0, identifier, "full", pred, shift, keys(shift), len(pred), "shift", None)]
        for index, group in enumerate(groups):
            final_train = tuple(e for e in pred if e not in group)
            train = inspected[:len(final_train)]
            specs.extend((
                FitInstance(0, identifier, f"direct-{index}", train, unseen,
                            keys(unseen), len(train), "pred", index),
                FitInstance(0, identifier, f"inner-{index}", final_train, shift,
                            keys(shift), len(final_train), "shift", index),
            ))
        schedule = replace(base.schedule, manifest=local, instances=tuple(specs),
                           assignment=tuple((e, i % 2) for i, e in enumerate(shift)))
        return replace(base, schedule=schedule)

    shared = (1, 2, 3, 4, 5, 6)
    first = make("first", (*shared, 7), (8, 9, 10), shared)
    later = make("later", (*shared, 8), (7, 9, 10), shared)
    # This candidate attempts to drop previously inspected 6 and add 8.
    moved = make("moved", (1, 2, 3, 4, 5, 7, 8), (6, 9, 10), (1, 2, 3, 4, 5, 8))
    return first, later, moved


def _reserve_candidate(plan):
    return replace(candidate_for(plan), identifier=plan.schedule.instances[0].candidate)


def test_R01_cross_candidate_reserve_violation_rejected_before_access(tmp_path, monkeypatch):
    first, later, moved = _reserve_search_plans()
    first_candidate, later_candidate, moved_candidate = map(_reserve_candidate, (first, later, moved))
    full_first = generated(first.manifest, "pred")
    reserve = generated(first.manifest, "reserve")
    substituted = generated(later.manifest, "reserve", delta=3)
    changed_reserve = generated(moved.manifest, "reserve")
    assert set(first.manifest.reserve) < set(first.manifest.roles.pred)
    assert (set(first.manifest.roles.pred) - set(first.manifest.reserve)) & set(later.manifest.roles.shift) == {7}
    assert set(first.manifest.reserve) & set(moved.manifest.roles.shift) == {6}
    access = CertifiedSubset.__getattribute__

    def forbid_reads(self, name):
        if name in {"records", "endpoints"}:
            pytest.fail("invalid cross-candidate search read data before rejecting the proposed scope")
        return access(self, name)

    monkeypatch.setattr(CertifiedSubset, "__getattribute__", forbid_reads)
    ledger = SyntheticLedger(tmp_path / "reserve-violation.sqlite")
    with pytest.raises(PermissionError, match="certified local reserve"):
        ledger.select_candidates("blocked", ((first_candidate, full_first), (later_candidate, reserve)))
    with pytest.raises(PermissionError, match="certified local reserve"):
        prepare_candidate(first_candidate, full_first)
    with pytest.raises(PermissionError, match="one precommitted inspected reserve source"):
        ledger.select_candidates("blocked", ((first_candidate, reserve), (later_candidate, substituted)))
    with pytest.raises(PermissionError, match="preserve fold, reserve and protected roles"):
        ledger.select_candidates("blocked", ((first_candidate, reserve), (moved_candidate, changed_reserve)))
    with pytest.raises(PermissionError, match="actual candidate selection"):
        ledger.confirm_manifest(None, later.manifest, eng_review="fixture-eng",
                                researcher_approval="fixture-manifest")
    with ledger._connect() as db:
        assert db.execute("SELECT kind FROM events").fetchall() == []


def test_R01_strict_reserve_search_preserves_later_candidate_and_final_oof(tmp_path, monkeypatch):
    first, later, moved = _reserve_search_plans()
    first_candidate, later_candidate, moved_candidate = map(_reserve_candidate, (first, later, moved))
    first_candidate = replace(first_candidate, cohorts=first_candidate.cohorts[:-1])
    reserve = generated(first.manifest, "reserve")
    changed_reserve = generated(moved.manifest, "reserve")
    ledger = SyntheticLedger(tmp_path / "reserve-success.sqlite")
    pred = generated(later.manifest, "pred")
    tune = generated(later.manifest, "tune")
    access = CertifiedSubset.__getattribute__
    reads = []

    def observe_reads(self, name):
        if name in {"records", "endpoints"}:
            role = access(self, "role")
            with ledger._connect() as db:
                kinds = {kind for kind, in db.execute("SELECT kind FROM events")}
            if role == "reserve":
                assert "candidate_search" in kinds
            elif role in {"pred", "tune"}:
                assert {"manifest_confirmed", "fit_authorized"} <= kinds
            rows = access(self, name)
            reads.append((role, {row[0] for row in rows}))
            return rows
        return access(self, name)

    monkeypatch.setattr(CertifiedSubset, "__getattribute__", observe_reads)
    # Routing final data produces handles, without inspecting rows.
    development = FixtureCustodian((pred, tune)).development(later.manifest)
    assert not reads
    selection = ledger.select_candidates("reserve", ((first_candidate, reserve), (later_candidate, reserve)))
    assert tuple(attempt[:2] for attempt in selection.attempts) == (
        ("first", "INCONCLUSIVE"), ("later", "PASS")
    )
    assert reads and all(role == "reserve" and ids == set(later.manifest.reserve) for role, ids in reads)
    assert all(branches.engines == {5, 6} for branches in selection.selected.branches)
    with pytest.raises(PermissionError, match="already used"):
        ledger.select_candidates("reserve", ((later_candidate, reserve), (first_candidate, reserve)))
    with pytest.raises(PermissionError, match="already used"):
        ledger.select_candidates("reserve", ((moved_candidate, changed_reserve),))
    with pytest.raises(PermissionError, match="exactly the selected manifest"):
        ledger.confirm_manifest(selection, first.manifest, eng_review="fixture-eng",
                                researcher_approval="fixture-manifest")
    confirmation = ledger.confirm_manifest(selection, later.manifest, eng_review="fixture-eng",
                                           researcher_approval="fixture-manifest")
    assert all(role == "reserve" for role, _ in reads)
    fold = ledger.freeze(selection, confirmation, development, fit_approval="fixture-fit")
    assert all(budget.branches.engines == later.manifest.roles.pred for budget in fold.budgets)
    assert any(role == "pred" and 8 in ids for role, ids in reads)
    assert all(7 not in ids for _, ids in reads)
