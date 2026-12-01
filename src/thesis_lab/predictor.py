"""Causal sensor features and role-checked gradient-boosted predictor artifacts."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
import pickle

import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier

from .data import RoleManifest, RunToFailureData, SENSORS

HORIZON = 30


def build_features(df: pd.DataFrame, window: int) -> pd.DataFrame:
    """Current values, trailing means and least-squares slopes by engine.

    Prefixes shorter than the requested window use available rows. A one-row
    prefix has zero slope. The keys are used only for grouping and ordering.
    """
    if isinstance(window, bool) or not isinstance(window, int) or window < 2:
        raise ValueError("feature window must be an explicit integer of at least two")
    keys = df[["unit", "cycle"]]
    if df.empty or keys.isna().any().any() or keys.duplicated().any():
        raise ValueError("features require nonempty rows with unique engine/cycle keys")
    ordered = df.sort_values(["unit", "cycle"])
    features = []
    for _, engine in ordered.groupby("unit", sort=False):
        values = engine.loc[:, list(SENSORS)].to_numpy(dtype=float)
        if not np.isfinite(values).all():
            raise ValueError("sensor features require finite readings")
        t = np.arange(len(engine), dtype=np.float64)
        if not np.array_equal(engine["cycle"].to_numpy(), t + 1):
            raise ValueError("feature rows must form a consecutive engine prefix")
        end = np.arange(1, len(engine) + 1)
        start = np.maximum(0, end - window)
        n = end - start

        sums = np.vstack([np.zeros(len(SENSORS)), np.cumsum(values, axis=0)])
        moments = np.vstack([np.zeros(len(SENSORS)), np.cumsum(t[:, None] * values, axis=0)])
        total = sums[end] - sums[start]
        mean = total / n[:, None]
        numerator = moments[end] - moments[start] - ((start + t) / 2)[:, None] * total
        denominator = n.astype(float) * (n.astype(float)**2 - 1) / 12
        slope = np.divide(
            numerator, denominator[:, None], out=np.zeros_like(mean), where=n[:, None] > 1
        )
        columns = [f"{sensor}_{stat}" for stat in ("current", "mean", "slope") for sensor in SENSORS]
        features.append(pd.DataFrame(np.column_stack((values, mean, slope)), columns=columns))
    index = pd.MultiIndex.from_frame(ordered[["unit", "cycle"]])
    return pd.concat(features, ignore_index=True).set_axis(index)


@dataclass(frozen=True)
class PredictorLineage:
    manifest_hash: str
    outer_fold: int
    inner_fold: int | None
    training_engines: tuple[int, ...]
    predicted_engines: tuple[int, ...]
    artifact_hash: str

    @property
    def training_count(self) -> int:
        return len(self.training_engines)


@dataclass(frozen=True)
class FrozenPredictor:
    lineage: PredictorLineage
    window: int
    _model: GradientBoostingClassifier

    def predict_risk(self, rows: pd.DataFrame) -> pd.Series:
        features = build_features(rows, self.window)
        return pd.Series(self._model.predict_proba(features)[:, 1], index=features.index, name="risk")


def _stream_fingerprint(engine, risks, lineage):
    payload = (engine, risks, asdict(lineage))
    return sha256(json.dumps(payload, sort_keys=True, allow_nan=False).encode()).hexdigest()


@dataclass(frozen=True)
class OOFEngineStream:
    engine: int
    risks: tuple[float, ...]  # Verified protocol uses consecutive cycles beginning at one.
    lineage: PredictorLineage
    fingerprint: str


@dataclass(frozen=True)
class OOFRisks:
    """Immutable OOF model outputs with a per-engine identity and value fingerprint."""

    streams: tuple[OOFEngineStream, ...]

    def verified_stream(self, engine: int, manifest: RoleManifest) -> OOFEngineStream:
        matches = [stream for stream in self.streams if stream.engine == engine]
        if len(matches) != 1:
            raise ValueError("expected exactly one bound OOF stream for the requested engine")
        stream = matches[0]
        lineage = stream.lineage
        if (
            lineage.manifest_hash != manifest.fingerprint
            or lineage.outer_fold != manifest.outer.fold_id
            or lineage.inner_fold is None
            or not 0 <= lineage.inner_fold < len(manifest.inner_validation)
        ):
            raise ValueError("an inner-fold predictor with matching manifest lineage is required")
        held_out = manifest.inner_validation[lineage.inner_fold]
        training = tuple(member for member in manifest.pred if member not in held_out)
        if engine not in held_out or lineage.predicted_engines != held_out or lineage.training_engines != training:
            raise ValueError("the OOF predictor must exclude the requested development engine")
        if stream.fingerprint != _stream_fingerprint(engine, stream.risks, lineage):
            raise ValueError("OOF risk values do not match their artifact and lineage fingerprint")
        return stream


def _development_rows(data, manifest):
    if not isinstance(data, RunToFailureData):
        raise TypeError("predictor labels require verified run-to-failure training data")
    rows, endpoints = data.training_rows()
    if set(rows["unit"]) != set(manifest.pred):
        raise ValueError("predictor training input must contain exactly the manifest D_pred engines")
    return rows, endpoints


def _fit(rows, endpoints, manifest, inner_fold, predicted, window, model_params):
    if type(model_params.get("random_state")) is not int:
        raise ValueError("supply an explicit integer random_state for reproducible fitting")
    features = build_features(rows, window)
    engines = features.index.get_level_values("unit")
    cycles = features.index.get_level_values("cycle")
    y = (endpoints.reindex(engines).to_numpy() - cycles <= HORIZON).astype(int)
    if len(np.unique(y)) != 2:
        raise ValueError("training rows must contain both 30-cycle label classes")
    model = GradientBoostingClassifier(**model_params)
    model.fit(features, y)
    artifact = pickle.dumps((window, HORIZON, model), protocol=4)
    lineage = PredictorLineage(
        manifest.fingerprint, manifest.outer.fold_id, inner_fold,
        tuple(sorted(int(engine) for engine in set(engines))), predicted, sha256(artifact).hexdigest(),
    )
    return FrozenPredictor(lineage, window, model)


def fit_frozen_predictor(
    data: RunToFailureData, manifest: RoleManifest, *, window: int, model_params: Mapping
) -> FrozenPredictor:
    """Fit the full per-fold artifact from explicitly assigned D_pred rows only."""
    rows, endpoints = _development_rows(data, manifest)
    return _fit(rows, endpoints, manifest, None, (), window, model_params)


def oof_risks(
    data: RunToFailureData, manifest: RoleManifest, *, window: int, model_params: Mapping
) -> OOFRisks:
    """Predict every D_pred engine using only the other inner folds for training."""
    rows, endpoints = _development_rows(data, manifest)
    streams = []
    for index, held_out in enumerate(manifest.inner_validation):
        mask = rows["unit"].isin(held_out)
        model = _fit(rows.loc[~mask], endpoints, manifest, index, held_out, window, model_params)
        predictions = model.predict_risk(rows.loc[mask])
        for engine in held_out:
            risks = tuple(map(float, predictions.xs(engine, level="unit")))
            streams.append(OOFEngineStream(
                engine, risks, model.lineage, _stream_fingerprint(engine, risks, model.lineage)
            ))
    return OOFRisks(tuple(sorted(streams, key=lambda stream: stream.engine)))
