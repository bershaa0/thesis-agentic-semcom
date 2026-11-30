"""Paired analysis: every policy replayed on the same engines; bootstrap resampled BY ENGINE."""
from __future__ import annotations
import numpy as np


def paired_bootstrap_diff(timely_a, timely_b, n_boot: int = 10000, seed: int = 42, alpha: float = 0.05):
    """timely_a/b: 0/1 arrays aligned by engine. Returns (mean_diff, lo, hi) for A - B."""
    a, b = np.asarray(timely_a, float), np.asarray(timely_b, float)
    if a.shape != b.shape:
        raise ValueError("arrays must be aligned by engine")
    d = a - b
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(d), size=(n_boot, len(d)))
    boots = d[idx].mean(axis=1)
    return float(d.mean()), float(np.quantile(boots, alpha / 2)), float(np.quantile(boots, 1 - alpha / 2))
