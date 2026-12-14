"""Matched branch support and observational diagnostics for the fixed reference."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Hashable, Iterable, Mapping
from dataclasses import dataclass
from enum import Enum
import math

from .agent import Action
from .replay import BranchTargets
from .scoring import Outcome
from .stats import SimultaneousBounds


@dataclass(frozen=True)
class Stratum:
    fold: int
    profile: str
    cell: Hashable
    reference: Action
    feasible: frozenset[Action]


@dataclass(frozen=True)
class Comparison:
    stratum: Stratum
    candidate: Action

    def __post_init__(self):
        if Action.REQUEST in (self.stratum.reference, self.candidate):
            raise ValueError("ENG-003 gates REQUEST loss comparisons")


@dataclass(frozen=True)
class BranchEvidence:
    fold: int
    engine: int
    cell: Hashable
    targets: BranchTargets

    @property
    def stratum(self) -> Stratum:
        event = self.targets.reference
        return Stratum(self.fold, event.observation.profile, self.cell, event.decision.action,
                       event.observation.feasible)


class ReferenceStatus(str, Enum):
    NO_FEASIBLE_DEVIATION = "no_feasible_deviation"
    UNSUPPORTED_REFERENCE_FALLBACK = "unsupported_reference_fallback"
    SUPPORTED_NOT_EVALUATED = "supported_not_evaluated"
    REFERENCE_NO_IMPROVEMENT = "reference_no_improvement"
    ELIGIBLE_DEVIATION_OFFLINE = "eligible_deviation_offline"
    REQUEST_COMPARISON_GATED = "request_comparison_gated"


def _permitted_candidates(stratum: Stratum) -> frozenset[Action]:
    if stratum.reference is Action.REQUEST:
        return frozenset()
    return stratum.feasible - {stratum.reference, Action.REQUEST}


@dataclass(frozen=True)
class SupportReport:
    rows: dict[Stratum, int]
    engines: dict[Stratum, int]
    family: dict[Comparison, dict[int, float]]

    def reference_status(self, stratum: Stratum, bounds: SimultaneousBounds | None = None):
        """Describe offline support without activating a learned policy."""
        if stratum.feasible == {stratum.reference}:
            return ReferenceStatus.NO_FEASIBLE_DEVIATION
        if not _permitted_candidates(stratum):
            return ReferenceStatus.REQUEST_COMPARISON_GATED
        supported = {key for key in self.family if key.stratum == stratum}
        if not supported:
            return ReferenceStatus.UNSUPPORTED_REFERENCE_FALLBACK
        if bounds is None:
            return ReferenceStatus.SUPPORTED_NOT_EVALUATED
        if set(bounds.upper) != set(self.family):
            raise ValueError("bounds must cover the same simultaneous family")
        if supported & bounds.eligible:
            return ReferenceStatus.ELIGIBLE_DEVIATION_OFFLINE
        return ReferenceStatus.REFERENCE_NO_IMPROVEMENT


def matched_support(
    evidence: Iterable[BranchEvidence],
    losses: Mapping[str, Mapping[Outcome, float]],
    *,
    min_engines: int,
) -> SupportReport:
    """Compute equal-engine contrasts for supplied exact cells or unique parents.

    Cell/parent membership is an explicit input. Every submitted row must have
    an outcome for every feasible action, preserving the common matched set.
    """
    if type(min_engines) is not int or min_engines < 1:
        raise ValueError("supply an explicit positive engine support minimum")
    grouped = defaultdict(lambda: defaultdict(list))
    seen = set()
    for row in evidence:
        stratum = row.stratum
        cycle = row.targets.reference.cycle
        identity = (stratum.fold, stratum.profile, stratum.cell, row.engine, cycle)
        outcomes = dict(row.targets.outcomes)
        if (
            identity in seen
            or set(outcomes) != stratum.feasible
            or len(outcomes) != len(row.targets.outcomes)
            or stratum.reference not in outcomes
        ):
            raise ValueError("each decision needs one matched target per feasible action")
        seen.add(identity)
        grouped[stratum][row.engine].append(outcomes)

    family = {}
    for stratum, engines in grouped.items():
        candidates = _permitted_candidates(stratum)
        if not candidates or len(engines) < min_engines:
            continue
        weights = losses[stratum.profile]
        if (
            set(weights) != set(Outcome)
            or weights[Outcome.TIMELY] != 0
            or any(not math.isfinite(value) or value <= 0 for outcome, value in weights.items()
                   if outcome is not Outcome.TIMELY)
        ):
            raise ValueError("explicit losses must have zero timely and positive finite other costs")
        for candidate in Action:
            if candidate in candidates:
                family[Comparison(stratum, candidate)] = {
                    engine: math.fsum(weights[row[candidate]] - weights[row[stratum.reference]]
                                     for row in rows) / len(rows)
                    for engine, rows in engines.items()
                }
    return SupportReport(
        {stratum: sum(map(len, engines.values())) for stratum, engines in grouped.items()},
        {stratum: len(engines) for stratum, engines in grouped.items()},
        family,
    )
