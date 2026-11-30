"""Phase 1: FD001 loading and engine-level splits. No leakage: split by engine BEFORE windowing."""
from __future__ import annotations
import numpy as np
import pandas as pd

COLS = ["unit", "cycle"] + [f"op{i}" for i in range(1, 4)] + [f"s{i}" for i in range(1, 22)]


def load_cmapss(path: str) -> pd.DataFrame:
    """Load a raw C-MAPSS txt file (whitespace separated, no header)."""
    df = pd.read_csv(path, sep=r"\s+", header=None, names=COLS)
    return df.sort_values(["unit", "cycle"]).reset_index(drop=True)


def failure_cycles(df: pd.DataFrame) -> pd.Series:
    """Failure cycle per engine = last observed cycle (valid for run-to-failure TRAIN file only).
    Offline use for labels/scoring. Never expose to agents."""
    return df.groupby("unit")["cycle"].max()


def engine_folds(unit_ids, n_splits: int = 5, tune_fraction: float = 0.25, seed: int = 42):
    """Grouped outer CV over engines. Yields dict(train, tune, test) of engine-id arrays.
    Each engine is in `test` exactly once -> one held-out outcome per engine."""
    ids = np.array(sorted(set(unit_ids)))
    rng = np.random.default_rng(seed)
    perm = rng.permutation(ids)
    chunks = np.array_split(perm, n_splits)
    for k in range(n_splits):
        test = np.sort(chunks[k])
        rest = np.concatenate([c for j, c in enumerate(chunks) if j != k])
        rest = rng.permutation(rest)
        n_tune = max(1, int(round(len(rest) * tune_fraction)))
        yield {"train": np.sort(rest[n_tune:]), "tune": np.sort(rest[:n_tune]), "test": test}
