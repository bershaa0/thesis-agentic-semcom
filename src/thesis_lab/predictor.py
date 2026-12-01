"""Causal sensor features and role-checked gradient-boosted predictor artifacts."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from hashlib import sha256
import pickle

import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier

from .data import RoleManifest, SENSORS, failure_cycles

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


def _development_rows(rows, manifest):
    if set(rows["unit"]) != set(manifest.pred):
        raise ValueError("predictor training input must contain exactly the manifest D_pred engines")


def _fit(rows, manifest, inner_fold, predicted, window, model_params):
    if type(model_params.get("random_state")) is not int:
        raise ValueError("supply an explicit integer random_state for reproducible fitting")
    features = build_features(rows, window)
    engines = features.index.get_level_values("unit")
    cycles = features.index.get_level_values("cycle")
    y = (failure_cycles(rows).reindex(engines).to_numpy() - cycles <= HORIZON).astype(int)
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
    pred_rows: pd.DataFrame, manifest: RoleManifest, *, window: int, model_params: Mapping
) -> FrozenPredictor:
    """Fit the full per-fold artifact from explicitly assigned D_pred rows only."""
    _development_rows(pred_rows, manifest)
    return _fit(pred_rows, manifest, None, (), window, model_params)


def oof_risks(
    pred_rows: pd.DataFrame, manifest: RoleManifest, *, window: int, model_params: Mapping
) -> tuple[pd.Series, tuple[PredictorLineage, ...]]:
    """Predict every D_pred engine using only the other inner folds for training."""
    _development_rows(pred_rows, manifest)
    predictions, lineage = [], []
    for index, held_out in enumerate(manifest.inner_validation):
        held_out_rows = pred_rows["unit"].isin(held_out)
        model = _fit(pred_rows.loc[~held_out_rows], manifest, index, held_out, window, model_params)
        predictions.append(model.predict_risk(pred_rows.loc[held_out_rows]))
        lineage.append(model.lineage)
    return pd.concat(predictions).sort_index(), tuple(lineage)
