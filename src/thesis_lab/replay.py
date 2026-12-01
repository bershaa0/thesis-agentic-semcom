"""Deterministic fixed-age replay and one-step counterfactual branch targets."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
import math
from typing import TYPE_CHECKING

from .agent import Action, Decision, EdgeAgent, MonitorAgent, Observation, SenderSettings
from .messages import BudgetTrace, PacketCodec, SharedBudgetManager
from .policies import FixedAge
from .predictor import OOFRisks
from .scoring import Outcome, classify

if TYPE_CHECKING:
    from .data import RoleManifest


@dataclass(frozen=True)
class ReplaySettings:
    sender: SenderSettings
    reference: FixedAge
    profile: str
    codec: PacketCodec
    rate: int | str
    cap: int


@dataclass(frozen=True)
class DecisionEvent:
    cycle: int
    stage: str
    observation: Observation
    decision: Decision
    pending_push: bool


@dataclass(frozen=True)
class EdgeDecisionEvent:
    cycle: int
    risk: float
    reference_risk: float | None
    reference_cycle: int | None
    triggers: tuple[str, ...]
    pending_before: bool
    push_affordable: bool | None
    pending_after_push: bool
    delivery: str | None
    pending_after: bool


@dataclass(frozen=True)
class ReplayResult:
    first_warning_cycle: int | None
    outcome: Outcome
    observed_cycles: int
    trajectory_cycles: int
    decisions: tuple[DecisionEvent, ...]
    budget: BudgetTrace
    edge_decisions: tuple[EdgeDecisionEvent, ...]
    schema_fingerprint: str


def replay_engine(
    engine_id: int, risks: Iterable[float], settings: ReplaySettings
) -> ReplayResult:
    """Replay a complete run-to-failure causal risk stream for one engine.

    The trajectory endpoint is used by the offline scorer after the last
    active cycle. Policies receive only the monitor observation.
    """
    return _replay(engine_id, _risk_stream(risks), settings)


def paired_replay(
    engine_id: int, risks: Iterable[float], left: ReplaySettings, right: ReplaySettings
) -> tuple[ReplayResult, ReplayResult]:
    """Run a pair on identical input and refuse different packet layouts up front."""
    if left.codec.fingerprint != right.codec.fingerprint:
        raise ValueError("paired policies require identical wire schema fingerprints")
    values = _risk_stream(risks)
    return _replay(engine_id, values, left), _replay(engine_id, values, right)


def _risk_stream(risks):
    values = tuple(float(risk) for risk in risks)
    if not values or any(not math.isfinite(risk) or not 0 <= risk <= 1 for risk in values):
        raise ValueError("replay requires a nonempty run-to-failure probability stream")
    return values


def _replay(engine_id, risks, settings, intervention=None):
    budget = SharedBudgetManager(engine_id, settings.codec, settings.rate, settings.cap)
    edge = EdgeAgent(settings.sender)
    monitor = MonitorAgent(settings.profile)
    policy = settings.reference
    decisions = []
    edge_decisions = []
    warning = None
    intervention_applied = False
    for cycle, risk in enumerate(risks, 1):
        budget.begin_cycle(cycle)
        reference_risk, reference_cycle, pending_before = (
            edge.reference_risk, edge.reference_cycle, edge.pending
        )
        triggers = edge.push_triggers(cycle, risk)
        affordable = budget.can_commit_packet("risk_packet") if triggers else None
        fresh_push = affordable is True
        delivery = None
        if fresh_push:
            delivered = budget.commit_push(risk)
            edge.delivered(delivered.cycle, delivered.risk)
            monitor.delivered(delivered.cycle, delivered.risk, "push")
            delivery = "push"
        elif cycle == 1:
            raise ValueError("budget cannot fund the mandatory first semantic update")
        pending_after_push = edge.pending

        feasible = {Action.WAIT}
        if budget.can_commit_packet("alarm"):
            feasible.add(Action.WARN)
        if not fresh_push and budget.can_request():
            feasible.add(Action.REQUEST)
        state = monitor.observe(cycle, budget.balance, frozenset(feasible))
        decision = policy.step(state)
        if intervention is not None and cycle == intervention[0]:
            decision = Decision(intervention[1], "one-step counterfactual action")
            intervention_applied = True
        if decision.action not in state.feasible:
            raise ValueError("requested monitor action is infeasible")
        decisions.append(DecisionEvent(cycle, "monitor", state, decision, edge.pending))

        if decision.action is Action.REQUEST:
            delivered = budget.commit_request_reply(risk)
            edge.delivered(delivered.cycle, delivered.risk)
            monitor.delivered(delivered.cycle, delivered.risk, "reply")
            delivery = "reply"
            feasible = {Action.WAIT}
            if budget.can_commit_packet("alarm"):
                feasible.add(Action.WARN)
            state = monitor.observe(cycle, budget.balance, frozenset(feasible))
            decision = policy.post_reply(state)
            if decision.action not in state.feasible:
                raise ValueError("post-reply action must be feasible WARN or WAIT")
            decisions.append(DecisionEvent(cycle, "post_reply", state, decision, edge.pending))

        edge_decisions.append(EdgeDecisionEvent(
            cycle, risk, reference_risk, reference_cycle, triggers, pending_before,
            affordable, pending_after_push, delivery, edge.pending,
        ))
        if decision.action is Action.WARN:
            budget.commit_alarm("monitor")
            warning = cycle
            break

    if intervention is not None and not intervention_applied:
        raise ValueError("branch cycle is outside the reference decision trace")
    return ReplayResult(
        warning, classify(warning, len(risks)), cycle, len(risks),
        tuple(decisions), budget.finalize_engine(), tuple(edge_decisions), settings.codec.fingerprint,
    )


@dataclass(frozen=True)
class BranchTargets:
    reference: DecisionEvent
    outcomes: tuple[tuple[Action, Outcome], ...]


def counterfactual_targets(
    engine_id: int, risks: Iterable[float], settings: ReplaySettings, cycle: int
) -> BranchTargets:
    """Generate only feasible targets from the same prefix and reference rule.

    The caller supplies an authorised development OOF stream. This generates
    branch labels, without computing the ENG-003 request-value comparison.
    """
    values = _risk_stream(risks)
    reference = _replay(engine_id, values, settings)
    for event in reference.decisions:
        if event.stage == "monitor" and event.cycle == cycle:
            break
    else:
        raise ValueError("branch cycle is outside the reference decision trace")
    outcomes = []
    for action in Action:
        if action in event.observation.feasible:
            result = reference if action is event.decision.action else _replay(
                engine_id, values, settings, intervention=(cycle, action)
            )
            outcomes.append((action, result.outcome))
    return BranchTargets(event, tuple(outcomes))


def development_branch_targets(
    engine_id: int,
    cycle: int,
    oof: OOFRisks,
    manifest: RoleManifest,
    settings: ReplaySettings,
) -> BranchTargets:
    """Replay the verified risk values belonging to an inner-fold model output."""
    if not isinstance(oof, OOFRisks):
        raise TypeError("development branch targets require a bound OOF risk result")
    stream = oof.verified_stream(engine_id, manifest)
    return counterfactual_targets(engine_id, stream.risks, settings, cycle)
