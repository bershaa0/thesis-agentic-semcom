"""Fixed-age reference continuation and its shared post-reply rule."""

from __future__ import annotations

from dataclasses import dataclass

from .agent import Action, Decision, Observation


class Policy:
    name = "base"

    def step(self, state: Observation) -> Decision:
        raise NotImplementedError


@dataclass(frozen=True)
class FixedAge(Policy):
    warning_threshold: float
    request_age: int
    name = "fixed_age"

    def __post_init__(self):
        if not 0 <= self.warning_threshold <= 1:
            raise ValueError("warning threshold must be a probability")
        if type(self.request_age) is not int or self.request_age < 1:
            raise ValueError("request age must be a positive cycle count")

    def _warning_decision(self, state: Observation) -> Decision:
        if (
            Action.WARN in state.feasible
            and state.risk is not None
            and state.risk >= self.warning_threshold
        ):
            return Decision(Action.WARN, "delivered risk reached the affordable warning threshold")
        return Decision(Action.WAIT, "warning threshold or affordability criterion unmet")

    def post_reply(self, state: Observation) -> Decision:
        return self._warning_decision(state)

    def step(self, state: Observation) -> Decision:
        threshold = self._warning_decision(state)
        if threshold.action is Action.WARN:
            return threshold
        if (
            Action.REQUEST in state.feasible
            and state.age is not None
            and state.age >= self.request_age
        ):
            return Decision(Action.REQUEST, "information age reached the affordable request threshold")
        return Decision(Action.WAIT, "no affordable warning or aged-information request")
