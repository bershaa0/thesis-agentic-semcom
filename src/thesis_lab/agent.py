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
    last_push_cycle: int | None = None
    last_reply_cycle: int | None = None

    def push_triggers(self, cycle: int, risk: float, *, exact: bool = False) -> tuple[str, ...]:
        reasons = []
        if self.pending:
            reasons.append("already_pending")
        if self.reference_risk is None:
            reasons.append("initial_report")
        else:
            change = Fraction(risk) - Fraction(self.reference_risk) if exact else risk - self.reference_risk
            if abs(change) >= self.settings.delta:
                reasons.append("risk_change")
            if cycle - self.reference_cycle >= self.settings.max_silence:
                reasons.append("maximum_silence")
        self.pending = bool(reasons)
        return tuple(reasons)

    def delivered(self, cycle: int, risk: float, kind: str = "push") -> None:
        self.reference_cycle = cycle
        self.reference_risk = risk
        self.pending = False
        if kind == "reply":
            self.last_reply_cycle = cycle
        else:
            self.last_push_cycle = cycle


@dataclass(frozen=True)
class Observation:
    """Only delivered semantic information and exact current feasibility."""
    risk: float | None
    age: int | None
    risk_change: float | Fraction | None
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
    _change: float | Fraction | None = None
    _kind: str | None = None

    def delivered(self, cycle: int, risk: float, kind: str, *, exact: bool = False) -> None:
        if self._risk is not None:
            self._change = Fraction(risk) - Fraction(self._risk) if exact else risk - self._risk
        self._risk, self._cycle, self._kind = risk, cycle, kind

    def observe(self, cycle: int, balance: Fraction, feasible: frozenset[Action]) -> Observation:
        age = None if self._cycle is None else cycle - self._cycle
        return Observation(self._risk, age, self._change, self._kind, self.profile, balance, feasible)
