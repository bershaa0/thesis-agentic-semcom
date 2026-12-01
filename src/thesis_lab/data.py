"""FD001 input validation, engine partitions and explicit role manifests."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path

import numpy as np
import pandas as pd

SENSORS = tuple(f"s{i}" for i in range(1, 22))
COLS = ["unit", "cycle", "op1", "op2", "op3", *SENSORS]
# Exact bytes of the researcher-provided canonical FD001 training file on main.
FD001_TRAIN_SHA256 = "963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8"


def load_cmapss(path: str | Path) -> pd.DataFrame:
    """Parse complete or truncated trajectories without certifying failure endpoints."""
    return _parse_cmapss(path)


def _parse_cmapss(source) -> pd.DataFrame:
    rows = pd.read_csv(source, sep=r"\s+", header=None, dtype=np.float64)
    if rows.shape[1] != len(COLS):
        raise ValueError(f"expected {len(COLS)} C-MAPSS columns, got {rows.shape[1]}")
    rows.columns = COLS
    return _validate_rows(rows)


def _validate_rows(rows: pd.DataFrame) -> pd.DataFrame:
    if rows.empty or list(rows.columns) != COLS:
        raise ValueError("expected nonempty rows in the canonical C-MAPSS schema")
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


def _verified_fd001_bytes(path: str | Path) -> bytes:
    raw = Path(path).read_bytes()
    if sha256(raw).hexdigest() != FD001_TRAIN_SHA256:
        raise ValueError("file does not match the canonical run-to-failure FD001 training source")
    return raw


@dataclass(frozen=True, init=False)
class RunToFailureData:
    """Certified train trajectories, or explicitly synthetic rows with known endpoints."""

    _rows: pd.DataFrame
    _endpoints: tuple[tuple[int, int], ...]

    @classmethod
    def from_fd001(cls, path: str | Path, *, engine_ids) -> RunToFailureData:
        """Verify and parse the same bytes, then retain only the requested engines."""
        selected = set(_engine_ids(engine_ids))
        rows = _parse_cmapss(BytesIO(_verified_fd001_bytes(path)))
        if not selected or not selected <= set(rows["unit"]):
            raise ValueError("supply existing authorised training engine IDs")
        rows = rows[rows["unit"].isin(selected)]
        return cls._verified(rows, failure_cycles(rows).to_dict())

    @classmethod
    def from_synthetic(cls, rows: pd.DataFrame, *, failure_endpoints) -> RunToFailureData:
        """Build a fixture from test-defined failure cycles independent of the row count."""
        return cls._verified(_validate_rows(rows), failure_endpoints)

    @classmethod
    def _verified(cls, rows, endpoints):
        certified = tuple(sorted(endpoints.items()))
        if (
            any(type(unit) is not int or type(cycle) is not int or unit <= 0 or cycle <= 0
                for unit, cycle in certified)
            or dict(certified) != failure_cycles(rows).to_dict()
        ):
            raise ValueError("each trajectory must reach its declared failure endpoint")
        data = object.__new__(cls)
        object.__setattr__(data, "_rows", rows.copy(deep=True))
        object.__setattr__(data, "_endpoints", certified)
        return data

    def training_rows(self) -> tuple[pd.DataFrame, pd.Series]:
        """Return a detached copy with its offline failure labels."""
        rows = self._rows.copy(deep=True)
        endpoints = pd.Series(dict(self._endpoints), dtype=np.int64)
        if failure_cycles(rows).to_dict() != endpoints.to_dict():
            raise ValueError("training trajectories are incomplete")
        return rows, endpoints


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


def main(argv=None) -> None:
    """Verify the configured training file identity without parsing its trajectories."""
    import argparse

    import yaml

    parser = argparse.ArgumentParser(description=main.__doc__)
    parser.add_argument("--config", type=Path, required=True, help="run from the repository root")
    args = parser.parse_args(argv)
    try:
        settings = yaml.safe_load(args.config.read_text(encoding="utf-8"))
        path = Path(settings["data_path"])
        verified = _verified_fd001_bytes(path)
    except (OSError, ValueError, TypeError, KeyError, yaml.YAMLError) as exc:
        parser.exit(1, f"FD001 training source check failed: {exc}\n")
    print(f"{path}: readable, {len(verified)} bytes, canonical FD001 training SHA-256 verified")


if __name__ == "__main__":
    main()
