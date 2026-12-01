"""Deterministic fixed-age replay and one-step counterfactual branch targets."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
import math
from typing import TYPE_CHECKING

from .agent import Action, Decision, EdgeAgent, MonitorAgent, Observation, SenderSettings
from .messages import BudgetTrace, PacketCodec, SharedBudgetManager
from .policies import FixedAge
from .scoring import Outcome, classify

if TYPE_CHECKING:
    import pandas as pd

    from .data import RoleManifest
    from .predictor import PredictorLineage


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
class ReplayResult:
    first_warning_cycle: int | None
    outcome: Outcome
    observed_cycles: int
    trajectory_cycles: int
    decisions: tuple[DecisionEvent, ...]
    budget: BudgetTrace


def replay_engine(
    engine_id: int, risks: Iterable[float], settings: ReplaySettings
) -> ReplayResult:
    """Replay a complete run-to-failure causal risk stream for one engine.

    The trajectory endpoint is used by the offline scorer after the last
    active cycle. Policies receive only the monitor observation.
    """
    return _replay(engine_id, _risk_stream(risks), settings)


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
    warning = None
    intervention_applied = False
    for cycle, risk in enumerate(risks, 1):
        budget.begin_cycle(cycle)
        fresh_push = edge.wants_push(cycle, risk) and budget.can_commit_packet("risk_packet")
        if fresh_push:
            budget.commit_push(risk)
            edge.delivered(cycle, risk)
            monitor.delivered(cycle, risk, "push")
        elif cycle == 1:
            raise ValueError("budget cannot fund the mandatory first semantic update")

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
            budget.commit_request_reply(risk)
            edge.delivered(cycle, risk)
            monitor.delivered(cycle, risk, "reply")
            feasible = {Action.WAIT}
            if budget.can_commit_packet("alarm"):
                feasible.add(Action.WARN)
            state = monitor.observe(cycle, budget.balance, frozenset(feasible))
            decision = policy.post_reply(state)
            if decision.action not in state.feasible:
                raise ValueError("post-reply action must be feasible WARN or WAIT")
            decisions.append(DecisionEvent(cycle, "post_reply", state, decision, edge.pending))

        if decision.action is Action.WARN:
            budget.commit_alarm("monitor")
            warning = cycle
            break

    if intervention is not None and not intervention_applied:
        raise ValueError("branch cycle is outside the reference decision trace")
    return ReplayResult(
        warning, classify(warning, len(risks)), cycle, len(risks),
        tuple(decisions), budget.finalize_engine(),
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
    risks: pd.Series,
    lineage: PredictorLineage,
    manifest: RoleManifest,
    settings: ReplaySettings,
) -> BranchTargets:
    """Connect an engine-keyed OOF stream to the development branch pipeline."""
    if (
        lineage.manifest_hash != manifest.fingerprint
        or lineage.outer_fold != manifest.outer.fold_id
        or lineage.inner_fold is None
        or not 0 <= lineage.inner_fold < len(manifest.inner_validation)
    ):
        raise ValueError("an inner-fold predictor with matching manifest lineage is required")
    held_out = manifest.inner_validation[lineage.inner_fold]
    training = tuple(engine for engine in manifest.pred if engine not in held_out)
    if (
        engine_id not in held_out
        or lineage.predicted_engines != held_out
        or lineage.training_engines != training
    ):
        raise ValueError("the OOF predictor must exclude the requested development engine")
    if (
        list(risks.index.names) != ["unit", "cycle"]
        or not set(risks.index.get_level_values("unit")) <= set(manifest.pred)
        or engine_id not in risks.index.get_level_values("unit")
    ):
        raise ValueError("expected engine-keyed D_pred risk rows")
    engine_risks = risks.xs(engine_id, level="unit").sort_index()
    if list(engine_risks.index) != list(range(1, len(engine_risks) + 1)):
        raise ValueError("OOF risk rows must have consecutive engine cycles")
    return counterfactual_targets(engine_id, engine_risks, settings, cycle)
