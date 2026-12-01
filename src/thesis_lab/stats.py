"""Paired analysis: every policy replayed on the same engines; bootstrap resampled BY ENGINE."""
from __future__ import annotations
from collections.abc import Hashable, Mapping
from dataclasses import dataclass
import math
from numbers import Integral, Real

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


@dataclass(frozen=True)
class SimultaneousBounds:
    estimates: dict
    upper: dict
    critical_value: float

    @property
    def eligible(self) -> frozenset:
        return frozenset(key for key, value in self.upper.items() if value < 0)


def simultaneous_upper_bounds(
    family: Mapping[Hashable, Mapping[int, float]], *, repetitions: int, alpha: float, seed: int
) -> SimultaneousBounds:
    """D-015 bounds for a pre-enumerated, fixed family of paired engine contrasts."""
    if (
        not isinstance(family, Mapping) or not family
        or type(repetitions) is not int or repetitions < 1
        or not isinstance(alpha, Real) or not 0 < alpha < 1
    ):
        raise ValueError("supply a nonempty family and explicit valid bootstrap settings")
    if type(seed) is not int:
        raise ValueError("supply an explicit integer bootstrap seed")
    if any(not isinstance(effects, Mapping) or not effects for effects in family.values()):
        raise ValueError("unsupported comparisons do not enter the bootstrap family")
    if any(
        not isinstance(engine, Integral) or isinstance(engine, bool) or engine < 1
        or not isinstance(effect, Real) or isinstance(effect, bool) or not math.isfinite(effect)
        for effects in family.values()
        for engine, effect in effects.items()
    ):
        raise ValueError("paired contrasts require positive engine IDs and finite numeric effects")
    engines = sorted({engine for effects in family.values() for engine in effects})
    positions = {engine: position for position, engine in enumerate(engines)}
    indices, values, estimates = {}, {}, {}
    for key, effects in family.items():
        ordered = sorted(effects)
        indices[key] = [positions[engine] for engine in ordered]
        values[key] = np.array([effects[engine] for engine in ordered], dtype=float)
        if not np.isfinite(values[key]).all():
            raise ValueError("paired engine contrasts must be finite")
        estimates[key] = float(values[key].mean())
        if not math.isfinite(estimates[key]):
            raise ValueError("paired engine mean must be finite")

    rng = np.random.default_rng(seed)
    maxima = np.empty(repetitions)
    for replicate in range(repetitions):
        weights = rng.exponential(size=len(engines))
        if not (np.isfinite(weights) & (weights > 0)).all():
            raise ValueError("invalid engine multiplier")
        errors = [
            estimates[key] - np.average(values[key], weights=weights[indices[key]])
            for key in family
        ]
        if not np.isfinite(errors).all():
            raise ValueError("invalid simultaneous bootstrap replicate")
        maxima[replicate] = max(errors)
    rank = max(0, math.ceil((1 - alpha) * repetitions) - 1)
    critical_value = float(np.partition(maxima, rank)[rank])
    upper = {key: estimate + critical_value for key, estimate in estimates.items()}
    return SimultaneousBounds(estimates, upper, critical_value)
