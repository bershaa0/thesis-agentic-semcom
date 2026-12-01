from dataclasses import replace
from fractions import Fraction
import json

import pandas as pd
import pytest

from s0_fixtures import CONFIG, manifest, subset
from thesis_lab.a1 import (
    Attempt, Candidate, FitInstance, evaluate_instance, summarize_example_scores, fit_instance,
    screen_candidate_examples, paired_brier, predict_instance,
)
from thesis_lab.access import SyntheticConfig
from thesis_lab.data import COLS
from thesis_lab.predictor import build_features
from thesis_lab.s0_diagnostics import a1_metrics


def instance(fold=0, name="one", engine=3, *, full=False):
    return FitInstance(fold, "fixture", name, (1, 2), (engine,), ((engine, 1),),
                       2, "shift" if full else "pred", None if full else 1)


def scores(engine, probability):
    key = (engine, 1)
    return paired_brier((key,), {key: 1}, {key: probability}, "0.5")


def real_fixture_fit(local, pred):
    training = local.roles.pred[:2]
    evaluation = (local.roles.pred[-1],)
    keys = tuple(row[:2] for row in pred.records if row[0] in evaluation)
    spec = FitInstance(local.roles.outer.fold_id, "fixture", "actual-inner", training, evaluation,
                       keys, len(training), "pred", 1)
    fit = fit_instance(local, pred, spec, window=3,
                       model_params={"random_state": 3, "n_estimators": 4},
                       eligible_training_keys=[row[:2] for row in pred.records if row[0] in training])
    return fit, predict_instance(fit, local, pred)


def test_A01_real_fixture_fit_uses_only_training_climatology_and_prefix_features():
    local = manifest()
    pred = subset(local, "pred")
    fit, outputs = real_fixture_fit(local, pred)
    ends = dict(pred.endpoints)
    assert fit.climatology == (Fraction(31, ends[1]) + Fraction(31, ends[2])) / 2
    assert fit.predictor.lineage.training_engines == (1, 2)
    assert fit.class_counts == (11, 62)
    score = evaluate_instance(fit, local, pred, outputs)
    assert score.engines[0].rows == ends[3]
    assert score.prevalence == Fraction(31, ends[3])
    rows = pd.DataFrame(pred.records, columns=COLS)
    features = build_features(rows, 3)
    assert features.loc[(1, 1), "s1_mean"] == features.loc[(1, 1), "s1_current"]
    assert features.loc[(1, 1), "s1_slope"] == 0
    prefix = build_features(rows.query("unit == 1 and cycle <= 2"), 3)
    pd.testing.assert_frame_equal(prefix, features.loc[[(1, 1), (1, 2)]])


def test_A01_paired_brier_weights_engines_before_rows():
    keys = ((1, 1), (2, 1), (2, 2), (2, 3))
    y = {key: 1 for key in keys}
    p = {key: ("0" if key[0] == 1 else "1") for key in keys}
    result = paired_brier(keys, y, p, "0.5")
    assert result.difference == Fraction(1, 4)
    assert result.dispersion == Fraction(1, 4)
    assert result.log_loss is None
    assert result.signed_cil == -Fraction(1, 2)


@pytest.mark.parametrize("defect", ["empty", "duplicate", "missing", "nan", "outside", "target"])
def test_A02_invalid_scoring_is_structural(defect):
    keys, labels, probabilities = [(1, 1)], {(1, 1): 0}, {(1, 1): 0}
    if defect == "empty":
        keys.clear()
    elif defect == "duplicate":
        keys *= 2
    elif defect == "missing":
        probabilities.clear()
    elif defect == "nan":
        probabilities[1, 1] = float("nan")
    elif defect == "outside":
        probabilities[1, 1] = 2
    else:
        labels[1, 1] = 2
    with pytest.raises(ValueError):
        paired_brier(keys, labels, probabilities, "0.5")


def test_A02_lineage_comparator_and_attempt_completeness():
    local = manifest()
    pred = subset(local, "pred")
    fit, outputs = real_fixture_fit(local, pred)
    for artifact, predictions in ((replace(fit, climatology=Fraction(1, 2)), outputs),
                                  (fit, replace(outputs, rows=outputs.rows[:-1]))):
        with pytest.raises(ValueError, match="frozen artifact"):
            evaluate_instance(artifact, local, pred, predictions)
    with pytest.raises(ValueError, match="incomplete"):
        replace(fit.instance, actual_count=1)
    with pytest.raises(ValueError, match="incomplete"):
        replace(fit.instance, evaluation_keys=())
    status, attempts = summarize_example_scores((fit.instance,), ())
    assert status == "INCONCLUSIVE" and len(attempts) == 1 and attempts[0].reason
    missing = a1_metrics(attempts, {fit.instance: {"class_counts": fit.class_counts, "branches": 0}})
    assert missing["attempts"][0]["unavailable"] == ("required attempt missing",)
    scored = Attempt(fit.instance, evaluate_instance(fit, local, pred, outputs))
    summary = a1_metrics((scored,), {fit.instance: {"class_counts": fit.class_counts, "branches": 0}})
    assert summary["attempts"][0]["cil_abs"] == abs(scored.score.signed_cil)
    assert summary["size_stability"][(0, "fixture", 2)][0] == 1


@pytest.mark.parametrize("probability,verdict", [("0.75", "PASS"), ("0.5", "FAIL"), ("0.25", "FAIL")])
def test_A03_strict_sign_for_every_direct_size_and_full_fold(probability, verdict):
    required = (instance(name="actual-two"), replace(instance(name="actual-one"),
                                                      training=(1,), actual_count=1))
    attempted = (Attempt(required[0], scores(3, "0.75")), Attempt(required[1], scores(3, probability)))
    assert summarize_example_scores(required, attempted)[0] == verdict
    folds = tuple(range(5))
    full = tuple(instance(fold, engine=fold + 10, full=True) for fold in folds)
    evidence = tuple(Attempt(spec, scores(spec.evaluation[0], probability if spec.fold == 4 else "1"))
                     for spec in full)
    assert summarize_example_scores(full, evidence, full_folds=folds)[0] == verdict
    assert summarize_example_scores(full, evidence[:-1], full_folds=folds)[0] == "INCONCLUSIVE"
    with pytest.raises(ValueError, match="duplicate"):
        summarize_example_scores(full, (*evidence, evidence[0]), full_folds=folds)
    with pytest.raises(ValueError, match="five distinct"):
        summarize_example_scores(full[:-1], evidence[:-1], full_folds=folds)


def test_A04_influence_capacity_rationale_and_first_admissible():
    candidate = Candidate("first", 56, 4, "0.5", True, True, True, True, "PASS", (2, 3, 10))
    missing = replace(candidate, identifier="missing", coverage=False)
    impossible = replace(candidate, identifier="capacity", common_holdout=(30, 2, 30))
    assert screen_candidate_examples((missing, candidate), residual_capacity=60, exhaustive=False)[:2] == ("PASS", "first")
    assert screen_candidate_examples((missing,), residual_capacity=60, exhaustive=True)[0] == "INCONCLUSIVE"
    assert screen_candidate_examples((impossible,), residual_capacity=60, exhaustive=False)[0] == "INCONCLUSIVE"
    assert screen_candidate_examples((impossible,), residual_capacity=60, exhaustive=True)[0] == "INFEASIBLE"
    one = replace(candidate, predictors=59, shift=1, common_holdout=None)
    assert screen_candidate_examples((one,), residual_capacity=60, exhaustive=True)[0] == "INFEASIBLE"
    with pytest.raises(ValueError, match="prospective"):
        screen_candidate_examples((replace(candidate, eta="2"),), residual_capacity=60, exhaustive=True)


def test_T1_empirical_paths_and_foreign_subsets_fail_closed():
    config = json.loads(CONFIG.read_text())
    for changes in ({"mode": "empirical"}, {"source_kind": "FD001"},
                    {"data_path": "forbidden"}, {"empirical": {}}, {"optional_intervals": True}):
        with pytest.raises(ValueError, match="generated"):
            SyntheticConfig.from_mapping(dict(config, **changes))
    local, foreign = manifest(), manifest(1)
    data = subset(local, "pred")
    with pytest.raises(PermissionError):
        data.training(foreign, foreign.roles.pred)
    with pytest.raises(PermissionError):
        subset(local, "shift").training(local, local.roles.shift)
    with pytest.raises(PermissionError):
        replace(data, records=data.records[:-1]).training(local, local.roles.pred)
