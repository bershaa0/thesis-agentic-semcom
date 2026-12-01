"""Bound synthetic replay, baseline adapters and paired branch instrumentation."""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType

from .access import LocalManifest, SyntheticConfig, digest, exact
from .agent import Action
from .b1 import BranchRow, DecisionAware
from .replay import ReplaySettings, _replay, _risk_stream


@dataclass(frozen=True)
class RiskInput:
    engine: int
    values: tuple[float, ...]
    config_hash: str
    artifact: str
    manifest_hash: str
    fingerprint: str

    @classmethod
    def from_fixture(cls, config: SyntheticConfig, engine: int, values, *,
                     artifact: str, manifest_hash: str):
        if not isinstance(config, SyntheticConfig) or not artifact or not manifest_hash:
            raise PermissionError("fixture configuration and bound risk provenance required")
        values = _risk_stream(values)
        items = (engine, values, config.settings_hash, artifact, manifest_hash)
        return cls(*items, digest(items))

    def verify(self, config: SyntheticConfig):
        items = (self.engine, self.values, self.config_hash, self.artifact, self.manifest_hash)
        if self.config_hash != config.settings_hash or self.fingerprint != digest(items):
            raise PermissionError("unbound or changed synthetic risk input")
        _risk_stream(self.values)


@dataclass(frozen=True)
class ReplayPlan:
    config: SyntheticConfig
    settings: ReplaySettings
    baseline: str
    period: int | None
    edge_threshold: str | None
    monitor: DecisionAware | None

    def __post_init__(self):
        if not isinstance(self.config, SyntheticConfig):
            raise PermissionError("S0 replay requires explicit fixture configuration")
        valid = {"fixed_age", "decision_aware", "full", "periodic", "event", "edge_alarm"}
        if self.baseline not in valid:
            raise ValueError("undeclared replay adapter")
        if self.baseline == "periodic":
            if type(self.period) is not int or self.period < 1:
                raise ValueError("periodic reporting requires a positive declared period")
        elif self.period != (1 if self.baseline == "full" else None):
            raise ValueError("unexpected reporting period")
        if self.baseline == "edge_alarm":
            if self.edge_threshold is None or not 0 <= exact(self.edge_threshold) <= 1:
                raise ValueError("edge-local alarm needs an explicit threshold")
            object.__setattr__(self, "edge_threshold", exact(self.edge_threshold))
        elif self.edge_threshold is not None:
            raise ValueError("edge threshold supplied to a monitor policy")
        if (self.monitor is not None) != (self.baseline == "decision_aware"):
            raise ValueError("decision-aware adapter needs a B1 policy")
        codec = self.settings.codec
        alarm = codec.size("alarm")
        required = alarm if self.baseline == "edge_alarm" else max(alarm, codec.size("risk_packet"))
        if self.baseline in {"fixed_age", "decision_aware"}:
            required = max(required, codec.size("request") + codec.size("reply"))
        if self.settings.cap < required:
            raise ValueError("burst cap cannot fund an enabled packet or atomic transaction")
        if self.monitor is not None and (
            self.monitor.family.references.get(self.settings.profile) != self.settings.reference
            or self.monitor.immediate_costs != self.costs
        ):
            raise ValueError("decision-aware policy must use the same reference and wire costs")

    @property
    def costs(self):
        codec = self.settings.codec
        return MappingProxyType({
            Action.WAIT: 0,
            Action.WARN: codec.size("alarm"),
            Action.REQUEST: codec.size("request") + codec.size("reply"),
        })

    @property
    def pair_fingerprint(self):
        settings = self.settings
        return digest((self.config.settings_hash, vars(settings.sender), vars(settings.reference),
                       settings.profile, settings.codec.fingerprint, exact(settings.rate),
                       settings.cap, "v0.3.0", "window-5-30"))

    def run(self, risks: RiskInput):
        risks.verify(self.config)
        if self.monitor is not None and self.monitor.family.manifest_hash != risks.manifest_hash:
            raise PermissionError("policy and predictor stream must share local manifest lineage")
        return _replay(risks.engine, risks.values, self.settings, execution=self)


def paired(risks: RiskInput, reference: ReplayPlan, decision_aware: ReplayPlan):
    if (
        reference.baseline != "fixed_age" or decision_aware.baseline != "decision_aware"
        or reference.pair_fingerprint != decision_aware.pair_fingerprint
    ):
        raise ValueError("paired policies require the complete common frozen replay configuration")
    return reference.run(risks), decision_aware.run(risks)


def oof_input(manifest: LocalManifest, oof, engine: int) -> RiskInput:
    stream = oof.verified_stream(engine, manifest.roles)
    return RiskInput.from_fixture(manifest.config, engine, stream.risks,
                                  artifact=stream.lineage.artifact_hash,
                                  manifest_hash=manifest.fingerprint)


def branch_rows(risks: RiskInput, reference: ReplayPlan):
    if reference.baseline != "fixed_age":
        raise ValueError("branch generation requires the fixed reference continuation")
    observed = reference.run(risks)
    for event in observed.decisions:
        if event.stage != "monitor":
            continue
        outcomes = []
        for action in Action:
            if action in event.observation.feasible:
                result = observed if action is event.decision.action else _replay(
                    risks.engine, risks.values, reference.settings,
                    intervention=(event.cycle, action), execution=reference,
                )
                outcomes.append((action, result.outcome))
        yield BranchRow(risks.engine, event.cycle, event.observation,
                        event.decision.action, tuple(outcomes), risks.manifest_hash,
                        risks.fingerprint)


def request_branches(risks: RiskInput, reference: ReplayPlan, cycle: int):
    if reference.baseline != "fixed_age":
        raise ValueError("request diagnostics require fixed continuation")
    observed = reference.run(risks)
    if not any(event.stage == "monitor" and event.cycle == cycle
               and Action.REQUEST in event.observation.feasible for event in observed.decisions):
        raise ValueError("no feasible request at this reference decision")
    arguments = dict(intervention=(cycle, Action.REQUEST), execution=reference)
    paid = _replay(risks.engine, risks.values, reference.settings, **arguments)
    free = _replay(risks.engine, risks.values, reference.settings, free_cycle=cycle, **arguments)
    return paid, free
