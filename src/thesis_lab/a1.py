"""Exact finite-cohort A1 scoring and fold-local candidate checks."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
import math
import pickle

import pandas as pd
from sklearn.metrics import average_precision_score

from .access import CertifiedSubset, LocalManifest, ReleasedSubset, digest, exact, mean
from .data import COLS
from .predictor import HORIZON, FrozenPredictor, _fit


@dataclass(frozen=True)
class FitInstance:
    fold: int
    candidate: str
    instance: str
    training: tuple[int, ...]
    evaluation: tuple[int, ...]
    evaluation_keys: tuple[tuple[int, int], ...]
    actual_count: int
    evaluation_role: str
    inner_fold: int | None

    def __post_init__(self):
        if (
            self.actual_count != len(self.training) or not self.training or not self.evaluation
            or len(set(self.training)) != len(self.training)
            or len(set(self.evaluation)) != len(self.evaluation)
            or set(self.training) & set(self.evaluation)
            or not self.evaluation_keys or len(set(self.evaluation_keys)) != len(self.evaluation_keys)
            or {engine for engine, _ in self.evaluation_keys} != set(self.evaluation)
            or self.evaluation_role not in {"pred", "shift"}
        ):
            raise ValueError("invalid or incomplete fit/evaluation instance")


@dataclass(frozen=True)
class FitArtifact:
    instance: FitInstance
    predictor: FrozenPredictor
    climatology: Fraction
    manifest_hash: str
    training_hash: str
    config_hash: str
    class_counts: tuple[int, int]

    @property
    def fingerprint(self):
        return digest((vars(self.instance), self.predictor.lineage.artifact_hash, self.climatology,
                       self.manifest_hash, self.training_hash, self.config_hash, self.class_counts))

    def verify_model(self):
        artifact = pickle.dumps((self.predictor.window, HORIZON, self.predictor._model), protocol=4)
        if sha256(artifact).hexdigest() != self.predictor.lineage.artifact_hash:
            raise ValueError("frozen predictor artifact has changed")


@dataclass(frozen=True)
class AssignedPredictors:
    """The actual full fit and retained inner fits with predeclared assignment."""
    full: FitArtifact
    inner: tuple[FitArtifact, ...]
    inner_for_engine: tuple[tuple[int, int], ...]

    def __post_init__(self):
        mapping = dict(self.inner_for_engine)
        models = {artifact.instance.inner_fold: artifact for artifact in self.inner}
        if (
            self.full.instance.inner_fold is not None or not models or None in models
            or len(models) != len(self.inner)
            or len(mapping) != len(self.inner_for_engine)
            or set(mapping) != set(self.full.instance.evaluation)
            or any(model.manifest_hash != self.full.manifest_hash for model in self.inner)
            or any(index not in models or engine not in models[index].instance.evaluation
                   for engine, index in mapping.items())
        ):
            raise ValueError("invalid frozen p_cf/p_full assignment")

    def assigned(self, engine):
        index = dict(self.inner_for_engine)[engine]
        return next(artifact for artifact in self.inner if artifact.instance.inner_fold == index)

    @property
    def fingerprint(self):
        return digest((self.full.fingerprint,
                       sorted((item.instance.inner_fold, item.fingerprint) for item in self.inner),
                       sorted(self.inner_for_engine)))

    def paired(self, manifest: LocalManifest, data: ReleasedSubset):
        checked = _evaluation_data(data, manifest, "shift", self.fingerprint)
        full = _predict_instance(self.full, manifest, checked)
        used = {artifact.instance.inner_fold for artifact in
                (self.assigned(engine) for engine in self.full.instance.evaluation)}
        inner = {artifact.instance.inner_fold: _predict_instance(artifact, manifest, checked)
                 for artifact in self.inner if artifact.instance.inner_fold in used}
        rows = {(e, t): p for e, t, p in full.rows}
        matches = {}
        for engine, index in self.inner_for_engine:
            for e, cycle, probability in inner[index].rows:
                if e == engine:
                    matches[e, cycle] = probability
        if matches.keys() != rows.keys():
            raise ValueError("p_cf and p_full must score the exact same keys")
        return {
            "p_cf": matches, "p_full": rows, "full_hash": full.fingerprint,
            "inner_hashes": {index: item.fingerprint for index, item in inner.items()},
            "inner_counts": {artifact.instance.inner_fold: artifact.instance.actual_count
                             for artifact in self.inner if artifact.instance.inner_fold in used},
            "inner_assignment": self.inner_for_engine,
        }

    def evaluate_full(self, manifest: LocalManifest, data: ReleasedSubset):
        checked = _evaluation_data(data, manifest, "shift", self.fingerprint)
        return _evaluate_instance(self.full, checked, _predict_instance(self.full, manifest, checked))


def fit_instance(manifest: LocalManifest, data: CertifiedSubset, instance: FitInstance, *,
                 window: int, model_params, eligible_training_keys) -> FitArtifact:
    if data.role == "reserve" and (
        instance.evaluation_role != "pred" or not set(instance.training + instance.evaluation) <= set(manifest.reserve)
    ):
        raise PermissionError("reserve fits may use only prospective training and evaluation engines")
    if instance.fold != manifest.roles.outer.fold_id:
        raise PermissionError("fit instance belongs to a different fold")
    if not set(instance.evaluation) <= set(manifest.ids(instance.evaluation_role)):
        raise PermissionError("evaluation cohort falls outside the declared local role")
    if instance.inner_fold is None:
        if (
            set(instance.training) != set(manifest.roles.pred) or instance.evaluation_role != "shift"
            or set(instance.evaluation) != set(manifest.roles.shift)
        ):
            raise ValueError("full artifact requires all local D_pred and unseen D_shift scoring")
    else:
        inner = manifest.roles.inner_validation
        if not 0 <= instance.inner_fold < len(inner):
            raise ValueError("unknown inner model")
        held_out = set(inner[instance.inner_fold])
        actual_inner_training = set(manifest.roles.pred) - held_out
        # A direct-size attempt may have a common untouched development holdout.
        # The retained inner artifact used on shift must be the actual OOF fit.
        if instance.actual_count != len(actual_inner_training) or (
            instance.evaluation_role == "shift" and set(instance.training) != actual_inner_training
        ):
            raise ValueError("inner artifact must use actual assigned training size and unseen evaluation")
    training = data.training(manifest, instance.training)
    rows, ends = training.training_rows()
    all_labels = {(int(row.unit), int(row.cycle)): int(ends.loc[row.unit] - row.cycle <= HORIZON)
                  for row in rows.itertuples()}
    keys = tuple(eligible_training_keys)
    if (
        len(keys) != len(set(keys)) or not set(keys) <= all_labels.keys()
        or {engine for engine, _ in keys} != set(instance.training)
    ):
        raise ValueError("each training engine needs valid eligible comparator rows")
    labels = {key: all_labels[key] for key in keys}
    baseline = mean(mean(value for (member, _), value in labels.items() if member == engine)
                    for engine in instance.training)
    model = _fit(rows, ends, manifest.roles, instance.inner_fold, instance.evaluation, window,
                 model_params)
    return FitArtifact(instance, model, baseline, manifest.fingerprint,
                       digest((tuple(map(tuple, rows.to_numpy().tolist())), tuple(sorted(keys)))),
                       digest((window, model_params, "causal-prefix-v1", HORIZON)),
                       (len(all_labels) - sum(all_labels.values()), sum(all_labels.values())))


@dataclass(frozen=True)
class Predictions:
    artifact_hash: str
    evaluation_hash: str
    rows: tuple[tuple[int, int, float], ...]
    fingerprint: str

    def verify(self, artifact_hash, evaluation_hash):
        if (
            self.artifact_hash != artifact_hash or self.evaluation_hash != evaluation_hash
            or self.fingerprint != digest((artifact_hash, evaluation_hash, self.rows))
        ):
            raise ValueError("evaluation predictions do not match frozen artifact and input")


def _evaluation_data(data, manifest, role, artifact_hash):
    if role == "shift":
        if not isinstance(data, ReleasedSubset):
            raise PermissionError("protected synthetic evaluation requires a consumed release")
        if data.release.artifact_hash != artifact_hash:
            raise PermissionError("consumed release does not bind this frozen predictor artifact")
        return data.verified(manifest, role)
    if not isinstance(data, CertifiedSubset):
        raise PermissionError("expected certified local development data")
    data.verify(manifest, "reserve" if role == "pred" and data.role == "reserve" else role)
    return data


def predict_instance(artifact: FitArtifact, manifest: LocalManifest, data):
    checked = _evaluation_data(data, manifest, artifact.instance.evaluation_role, artifact.fingerprint)
    return _predict_instance(artifact, manifest, checked)


def _predict_instance(artifact, manifest, data):
    instance = artifact.instance
    if artifact.manifest_hash != manifest.fingerprint:
        raise PermissionError("artifact belongs to a different local manifest")
    if isinstance(data, CertifiedSubset) and data.role == "reserve" and (
        not set(instance.evaluation) <= set(manifest.reserve)
    ):
        raise PermissionError("reserve predictions require an inspected evaluation engine")
    artifact.verify_model()
    rows = pd.DataFrame([row for row in data.records if row[0] in instance.evaluation], columns=COLS)
    p = artifact.predictor.predict_risk(rows)
    if not set(instance.evaluation_keys) <= set(p.index):
        raise ValueError("required scoring keys are missing")
    predicted = tuple((engine, cycle, float(p.loc[(engine, cycle)]))
                      for engine, cycle in sorted(instance.evaluation_keys))
    return Predictions(artifact.fingerprint, data.fingerprint, predicted,
                       digest((artifact.fingerprint, data.fingerprint, predicted)))


@dataclass(frozen=True)
class EngineBrier:
    engine: int
    rows: int
    model: Fraction
    comparator: Fraction

    @property
    def difference(self):
        return self.model - self.comparator


@dataclass(frozen=True)
class Score:
    engines: tuple[EngineBrier, ...]
    prevalence: Fraction
    signed_cil: Fraction
    average_precision: float | None
    log_loss: float | None
    unavailable: tuple[str, ...]
    class_counts: tuple[tuple[int, int], ...]

    @property
    def difference(self):
        return mean(engine.difference for engine in self.engines)

    @property
    def dispersion(self):
        return mean((engine.difference - self.difference) ** 2 for engine in self.engines)


def paired_brier(keys, labels, probabilities, climatology) -> Score:
    keys = tuple(keys)
    if (
        not keys or len(set(keys)) != len(keys) or set(keys) != set(labels)
        or set(keys) != set(probabilities)
        or any(len(key) != 2 or any(type(v) is not int or v < 1 for v in key) for key in keys)
    ):
        raise ValueError("complete paired, unique eligible rows are required")
    c = exact(climatology)
    if not 0 <= c <= 1:
        raise ValueError("invalid climatology")
    grouped = {}
    for key in keys:
        probability, label = exact(probabilities[key]), labels[key]
        if not 0 <= probability <= 1 or type(label) is not int or label not in {0, 1}:
            raise ValueError("invalid prediction or binary target")
        grouped.setdefault(key[0], []).append((probability, label))

    scores, weights, truth, risk, logs = [], [], [], [], []
    unavailable = set()
    for engine, rows in sorted(grouped.items()):
        scores.append(EngineBrier(engine, len(rows), mean((p - y)**2 for p, y in rows),
                                  mean((c - y)**2 for _, y in rows)))
        for p, y in rows:
            weights.append(1 / len(rows))
            truth.append(y)
            risk.append(float(p))
            probability_of_target = p if y else 1 - p
            if probability_of_target:
                logs.append((math.log(probability_of_target.numerator)
                             - math.log(probability_of_target.denominator)) / len(rows))
            else:
                unavailable.add("infinite_log_loss")
    if not any(truth):
        unavailable.add("no_positive_targets_for_AP")
    return Score(
        tuple(scores), mean(mean(y for _, y in rows) for rows in grouped.values()),
        mean(mean(p - y for p, y in rows) for rows in grouped.values()),
        float(average_precision_score(truth, risk, sample_weight=weights)) if any(truth) else None,
        -math.fsum(logs) / len(grouped) if "infinite_log_loss" not in unavailable else None,
        tuple(sorted(unavailable)),
        ((0, len(truth) - sum(truth)), (1, sum(truth))),
    )


def evaluate_instance(artifact, manifest, data, predictions) -> Score:
    instance = artifact.instance
    if artifact.manifest_hash != manifest.fingerprint:
        raise PermissionError("evaluation artifact must be fold-local")
    data = _evaluation_data(data, manifest, instance.evaluation_role, artifact.fingerprint)
    if predictions != _predict_instance(artifact, manifest, data):
        raise ValueError("predictions do not match frozen artifact and its actual outputs")
    return _evaluate_instance(artifact, data, predictions)


def _evaluate_instance(artifact, data, predictions) -> Score:
    instance = artifact.instance
    artifact.verify_model()
    predictions.verify(artifact.fingerprint, data.fingerprint)
    ends = dict(data.endpoints)
    found = {(row[0], row[1]) for row in data.records}
    keys = instance.evaluation_keys
    if not set(keys) <= found or len(predictions.rows) != len(keys):
        raise ValueError("incomplete evaluation instance")
    labels = {(e, t): int(ends[e] - t <= HORIZON) for e, t in keys}
    return paired_brier(keys, labels, {(e, t): p for e, t, p in predictions.rows},
                        artifact.climatology)


@dataclass(frozen=True)
class Attempt:
    instance: FitInstance
    score: Score | None
    reason: str | None = None

    @property
    def status(self):
        if self.score is None:
            if not self.reason:
                raise ValueError("missing attempt needs a reason")
            return "INCONCLUSIVE"
        expected = {engine: sum(e == engine for e, _ in self.instance.evaluation_keys)
                    for engine in self.instance.evaluation}
        if len(self.score.engines) != len(expected) or {
            row.engine: row.rows for row in self.score.engines
        } != expected:
            return "INCONCLUSIVE"
        return "PASS" if self.score.difference < 0 else "FAIL"


def summarize_example_scores(required, attempts, *, full_folds: tuple[int, ...] | None = None):
    """Arithmetic over descriptive fixture scores. This issues no run evidence."""
    required, attempts = tuple(required), tuple(attempts)
    if not required or len(set(required)) != len(required):
        raise ValueError("schedule requires distinct predeclared instances")
    if full_folds is not None and (
        len(required) != 5 or len(set(full_folds)) != 5
        or {item.fold for item in required} != set(full_folds)
        or any(item.inner_fold is not None or item.evaluation_role != "shift" for item in required)
    ):
        raise ValueError("A1c requires five distinct actual full-fit fold contrasts")
    recorded = {item.instance: item for item in attempts}
    if len(recorded) != len(attempts) or not recorded.keys() <= set(required):
        raise ValueError("duplicate or unplanned attempts")
    result = tuple(recorded.get(item, Attempt(item, None, "required attempt missing"))
                   for item in required)
    statuses = {item.status for item in result}
    return ("FAIL" if "FAIL" in statuses else "INCONCLUSIVE" if statuses != {"PASS"} else "PASS",
            result)


@dataclass(frozen=True)
class Candidate:
    identifier: str
    predictors: int
    shift: int
    eta: str
    coverage: bool
    fit_and_support: bool
    lawful: bool
    diagnostic_plan: bool
    pilot_status: str
    common_holdout: tuple[int, int, int] | None  # H, q, g, only when applicable.


def candidate_status(candidate: Candidate, *, residual_capacity: int) -> str:
    p, m, eta = candidate.predictors, candidate.shift, exact(candidate.eta)
    if not 0 < eta < 2 or p < 1 or m < 1:
        raise ValueError("invalid prospective cohort requirements")
    if p + m != residual_capacity or m == 1 or Fraction(2, m) > eta:
        return "INFEASIBLE"
    if candidate.common_holdout is not None:
        h, q, g = candidate.common_holdout
        if min(h, q, g) < 1:
            raise ValueError("common holdout schedule requires positive counts")
        if not h <= g <= p // q or q * h + m > residual_capacity:
            return "INFEASIBLE"
    if candidate.pilot_status == "FAIL" or not candidate.lawful:
        return "FAIL"
    if candidate.pilot_status != "PASS" or not all(
        (candidate.coverage, candidate.fit_and_support, candidate.diagnostic_plan)
    ):
        return "INCONCLUSIVE"
    return "PASS"


def screen_candidate_examples(candidates, *, residual_capacity: int, exhaustive: bool):
    """Capacity arithmetic for examples only. Use typed candidate evidence in S0."""
    attempted = []
    candidates = tuple(candidates)
    if len({item.identifier for item in candidates}) != len(candidates):
        raise ValueError("candidate order must contain distinct frozen IDs")
    for candidate in candidates:
        status = candidate_status(candidate, residual_capacity=residual_capacity)
        attempted.append((candidate.identifier, status))
        if status == "PASS":
            return "PASS", candidate.identifier, tuple(attempted)
    excluded = attempted and all(status in {"FAIL", "INFEASIBLE"} for _, status in attempted)
    return ("INFEASIBLE" if exhaustive and excluded else "INCONCLUSIVE", None, tuple(attempted))
