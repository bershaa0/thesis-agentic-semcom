"""Edge delivery state and the monitor's strictly local observation interface."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from fractions import Fraction
import math


class Action(str, Enum):
    WAIT = "wait"
    WARN = "warn"
    REQUEST = "request"


@dataclass(frozen=True)
class SenderSettings:
    delta: float
    max_silence: int

    def __post_init__(self):
        if not math.isfinite(self.delta) or not 0 <= self.delta <= 1:
            raise ValueError("sender delta must be a probability difference")
        if type(self.max_silence) is not int or self.max_silence < 1:
            raise ValueError("sender silence limit must be a positive cycle count")


@dataclass
class EdgeAgent:
    settings: SenderSettings
    pending: bool = False
    reference_risk: float | None = None
    reference_cycle: int | None = None

    def wants_push(self, cycle: int, risk: float) -> bool:
        self.pending = (
            self.pending
            or self.reference_risk is None
            or abs(risk - self.reference_risk) >= self.settings.delta
            or cycle - self.reference_cycle >= self.settings.max_silence
        )
        return self.pending

    def delivered(self, cycle: int, risk: float) -> None:
        self.reference_cycle = cycle
        self.reference_risk = risk
        self.pending = False


@dataclass(frozen=True)
class Observation:
    """Only delivered semantic information and exact current feasibility."""
    risk: float | None
    age: int | None
    risk_change: float | None
    last_delivery: str | None
    profile: str
    balance: Fraction
    feasible: frozenset[Action]


@dataclass(frozen=True)
class Decision:
    action: Action
    reason: str


@dataclass
class MonitorAgent:
    profile: str
    _risk: float | None = None
    _cycle: int | None = None
    _change: float | None = None
    _kind: str | None = None

    def delivered(self, cycle: int, risk: float, kind: str) -> None:
        self._change = None if self._risk is None else risk - self._risk
        self._risk, self._cycle, self._kind = risk, cycle, kind

    def observe(self, cycle: int, balance: Fraction, feasible: frozenset[Action]) -> Observation:
        age = None if self._cycle is None else cycle - self._cycle
        return Observation(self._risk, age, self._change, self._kind, self.profile, balance, feasible)
