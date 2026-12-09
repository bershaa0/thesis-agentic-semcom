"""Eligibility-only views over the accepted B1 lookup and S2 replay."""

from dataclasses import dataclass, field, replace
from fractions import Fraction
from types import MappingProxyType

from thesis_lab.agent import Decision
from thesis_lab.s2_policy import policies

CAPS = {"EXP-01": Fraction(0), "EXP-03a": Fraction(1, 4),
        "EXP-03b": Fraction(1, 2), "EXP-03c": Fraction(1)}
CANDIDATES = ("EXP-00", "EXP-01", "EXP-02", "EXP-03a", "EXP-03b", "EXP-03c")
REFERENCE = "fixed_age"
ARMS = (*CANDIDATES, REFERENCE)


def eligible(policy, contrast):
    if policy not in CANDIDATES:
        raise ValueError("unknown eligibility predicate")
    if len({engine for engine, _ in contrast.by_engine}) < 5:
        return False
    if policy == "EXP-00":
        return contrast.eligible
    return contrast.average < 0 and (policy == "EXP-02" or contrast.worst <= CAPS[policy])


@dataclass(frozen=True)
class Eligibility:
    average: Fraction
    eligible: bool


@dataclass
class RecordedMonitor:
    monitor: object
    lookups: list = field(default_factory=list)

    def step(self, observation):
        choice = self.monitor.family.choose(
            observation, rank_tolerance=self.monitor.ranking_tolerance,
            costs=self.monitor.immediate_costs,
        )
        self.lookups.append(choice)
        return Decision(choice.action, choice.status)


def replay_adapters(settings, scope, reference):
    """Build the original controls and change only the eligible flag for alternatives."""
    plan = policies(settings, scope.profile, scope.threshold, scope.rate, scope.deployment,
                    reference=reference)
    reference_policy = plan[REFERENCE]
    original = plan["decision_aware"]
    if original.monitor.ranking_tolerance != str(settings.s2["ranking_tolerance"]):
        raise ValueError("accepted replay ranking tolerance changed")
    arms = {REFERENCE: lambda: reference_policy}
    for arm in CANDIDATES:
        monitor = original.monitor
        if arm != "EXP-00":
            comparisons = {
                key: Eligibility(item.average, eligible(arm, item))
                for key, item in scope.deployment.comparisons.items()
            }
            family_view = replace(scope.deployment, comparisons=MappingProxyType(comparisons))
            monitor = replace(monitor, family=family_view)
        # Recording is per replay. The sealed family and the immutable view are shared.
        arms[arm] = lambda monitor=monitor: replace(original, monitor=RecordedMonitor(monitor))
    return arms
