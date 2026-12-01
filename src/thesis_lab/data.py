"""FD001 input validation, engine partitions and explicit role manifests."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import pandas as pd

SENSORS = tuple(f"s{i}" for i in range(1, 22))
COLS = ["unit", "cycle", "op1", "op2", "op3", *SENSORS]


def load_cmapss(path: str | Path) -> pd.DataFrame:
    """Read a complete or truncated C-MAPSS trajectory file with its native schema."""
    rows = pd.read_csv(path, sep=r"\s+", header=None, dtype=np.float64)
    if rows.shape[1] != len(COLS):
        raise ValueError(f"expected {len(COLS)} C-MAPSS columns, got {rows.shape[1]}")
    rows.columns = COLS
    if not np.isfinite(rows.to_numpy()).all():
        raise ValueError("C-MAPSS rows must be finite and complete")
    keys = rows[["unit", "cycle"]].to_numpy()
    if (keys <= 0).any() or (keys >= 2**63).any() or (keys != np.floor(keys)).any():
        raise ValueError("engine and cycle keys must be positive integers")
    rows = rows.astype({"unit": np.int64, "cycle": np.int64})
    rows = rows.sort_values(["unit", "cycle"]).reset_index(drop=True)
    expected = rows.groupby("unit", sort=False).cumcount() + 1
    if not rows["cycle"].eq(expected).all():
        raise ValueError("cycles must start at one and be consecutive within each engine")
    return rows


def failure_cycles(df: pd.DataFrame) -> pd.Series:
    """Return terminal cycle labels for run-to-failure training data only."""
    return df.groupby("unit")["cycle"].max()


def _engine_ids(values) -> tuple[int, ...]:
    ids = tuple(values)
    if any(isinstance(x, bool) or not isinstance(x, (int, np.integer)) or x < 1 for x in ids):
        raise ValueError("engine IDs must be positive integers")
    return tuple(sorted(map(int, ids)))


def engine_folds(unit_ids, n_splits: int = 5, tune_fraction: float = 0.25, seed: int = 42):
    """Preserve the frozen outer/test and tune partition. 'train' is the residual pool."""
    ids = np.array(sorted(set(unit_ids)))
    if not 2 <= n_splits <= len(ids) or not 0 < tune_fraction < 1:
        raise ValueError("invalid outer fold count or tuning fraction")
    rng = np.random.default_rng(seed)
    chunks = np.array_split(rng.permutation(ids), n_splits)
    for k, test in enumerate(chunks):
        rest = rng.permutation(np.concatenate([c for j, c in enumerate(chunks) if j != k]))
        n_tune = max(1, int(round(len(rest) * tune_fraction)))
        if n_tune >= len(rest):
            raise ValueError("every outer fold needs at least one residual engine")
        yield {"train": np.sort(rest[n_tune:]), "tune": np.sort(rest[:n_tune]), "test": np.sort(test)}


@dataclass(frozen=True)
class OuterFold:
    fold_id: int
    residual: tuple[int, ...]
    tune: tuple[int, ...]
    test: tuple[int, ...]

    def __post_init__(self):
        groups = tuple(_engine_ids(group) for group in (self.residual, self.tune, self.test))
        entries = sum(groups, ())
        if not all(groups) or len(entries) != len(set(entries)):
            raise ValueError("outer roles must be nonempty, disjoint sets of engines")
        for field, group in zip(("residual", "tune", "test"), groups):
            object.__setattr__(self, field, group)


def outer_folds(unit_ids, n_splits: int = 5, tune_fraction: float = 0.25, seed: int = 42):
    """Expose the residual pool without assigning predictor or validation engines."""
    for fold_id, groups in enumerate(engine_folds(unit_ids, n_splits, tune_fraction, seed)):
        yield OuterFold(fold_id, *(_engine_ids(groups[key]) for key in ("train", "tune", "test")))


@dataclass(frozen=True)
class RoleManifest:
    """Validate caller-supplied roles and inner OOF folds; never allocate them here."""

    outer: OuterFold
    pred: tuple[int, ...]
    shift: tuple[int, ...]
    inner_validation: tuple[tuple[int, ...], ...]

    def __post_init__(self):
        pred, shift = _engine_ids(self.pred), _engine_ids(self.shift)
        if not pred or not shift or tuple(sorted(pred + shift)) != _engine_ids(self.outer.residual):
            raise ValueError("D_pred and D_shift must partition the residual pool without overlap")
        inner = tuple(_engine_ids(group) for group in self.inner_validation)
        if len(inner) < 2 or not all(inner) or tuple(sorted(sum(inner, ()))) != pred:
            raise ValueError("inner validation folds must partition D_pred exactly once")
        object.__setattr__(self, "pred", pred)
        object.__setattr__(self, "shift", shift)
        object.__setattr__(self, "inner_validation", inner)

    @property
    def fingerprint(self) -> str:
        return sha256(json.dumps(asdict(self), sort_keys=True).encode()).hexdigest()
