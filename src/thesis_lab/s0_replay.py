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


@dataclass(frozen=True, init=False)
class CertifiedBranches:
    """Complete outcomes derived from actual certified local OOF risk artifacts."""
    manifest_hash: str
    pred_hash: str
    fit_hash: str
    scope: tuple
    engines: tuple[int, ...]
    rows: tuple[BranchRow, ...]
    diagnostic_rows: tuple[BranchRow, ...]
    paid_free: tuple
    fingerprint: str

    def verify(self, manifest, references):
        from .access import evidence_digest

        scope = tuple(sorted((profile, plan.pair_fingerprint) for profile, plan in references.items()))
        if (
            self.manifest_hash != manifest.fingerprint or self.scope != scope
            or self.engines != manifest.roles.pred
            or self.fingerprint != evidence_digest((
                self.manifest_hash, self.pred_hash, self.fit_hash, self.scope, self.engines,
                self.rows, self.diagnostic_rows, self.paid_free,
            ))
        ):
            raise ValueError("OOF branch evidence is incomplete, substituted or out of scope")


def compile_branches(fits, pred, references) -> CertifiedBranches:
    """Run each declared fixed reference over every actual D_pred OOF stream."""
    from .access import evidence_digest
    from .predictor import oof_risks
    from .s0_training import BoundFits, ProspectiveFits

    if type(fits) not in {BoundFits, ProspectiveFits} or pred.fingerprint != fits.pred_hash:
        raise PermissionError("branches require the actual local predictor fit and source")
    schedule = fits.schedule
    manifest = schedule.manifest
    if not references or any(
        plan.baseline != "fixed_age" or plan.config != manifest.config or plan.settings.profile != profile
        for profile, plan in references.items()
    ):
        raise ValueError("freeze the exact local fixed-reference replay scope")
    oof = oof_risks(pred.training(manifest, manifest.roles.pred), manifest.roles,
                    window=schedule.window, model_params=dict(schedule.model_params))
    models = ({model.instance.inner_fold: model.predictor.lineage.artifact_hash
               for model in fits.assigned.inner} if type(fits) is BoundFits else None)
    rows, diagnostic, paid_free = [], [], []
    for engine in manifest.roles.pred:
        source = oof.verified_stream(engine, manifest.roles)
        if models is not None and source.lineage.artifact_hash != models[source.lineage.inner_fold]:
            raise ValueError("OOF output does not match the retained actual inner fit")
        risks = oof_input(manifest, oof, engine)
        for profile, plan in sorted(references.items()):
            engine_rows = tuple(branch_rows(risks, plan))
            if not engine_rows:
                raise ValueError("required OOF trace has no decisions")
            rows.extend(engine_rows)
            for row in engine_rows:
                if Action.REQUEST not in row.state.feasible:
                    continue
                paid, free = request_branches(risks, plan, row.cycle)
                if dict(row.outcomes)[Action.REQUEST] is not paid.outcome:
                    raise ValueError("paid replay does not match the reference branch")
                paid_free.append(((profile, engine, row.cycle), (paid.outcome, free.outcome)))
                state = diagnostic_state(row.state, plan)
                targets = tuple((action, _replay(
                    engine, risks.values, plan.settings, intervention=(row.cycle, action),
                    execution=plan, diagnostic_debit=True,
                ).outcome) for action in Action if action in state.feasible)
                diagnostic.append(BranchRow(engine, row.cycle, state, plan.settings.reference.step(state).action,
                                            targets, manifest.fingerprint, risks.fingerprint))
    values = (manifest.fingerprint, pred.fingerprint, fits.fingerprint,
              tuple(sorted((k, v.pair_fingerprint) for k, v in references.items())),
              manifest.roles.pred, tuple(rows), tuple(diagnostic), tuple(paid_free))
    obj = object.__new__(CertifiedBranches)
    for field, value in zip(CertifiedBranches.__dataclass_fields__, (*values, evidence_digest(values))):
        object.__setattr__(obj, field, value)
    return obj


def diagnostic_state(pre_reply, plan):
    from dataclasses import replace

    if Action.REQUEST not in pre_reply.feasible or pre_reply.balance < plan.costs[Action.REQUEST]:
        raise ValueError("post-debit diagnostic state needs a feasible paid request")
    balance = pre_reply.balance - plan.costs[Action.REQUEST]
    feasible = {Action.WAIT}
    if balance >= plan.costs[Action.WARN]:
        feasible.add(Action.WARN)
    return replace(pre_reply, balance=balance, feasible=frozenset(feasible))


def completed_transactions(run):
    """Match both wire events to the pre/post decisions of the same actual cycle."""
    pairs = {}
    for packet in run.budget.messages:
        if packet.packet.kind in {"request", "reply"}:
            if not packet.transaction_id:
                raise ValueError("missing request transaction identity")
            pairs.setdefault(packet.transaction_id, []).append(packet)
    events = {(event.cycle, event.stage): event for event in run.decisions}
    result = []
    for identity, pair in pairs.items():
        names = [event.packet.kind for event in pair]
        if names != ["request", "reply"] or pair[0].packet.cycle != pair[1].packet.cycle:
            raise ValueError("unmatched wire transaction")
        cycle = pair[0].packet.cycle
        before, post = events.get((cycle, "monitor")), events.get((cycle, "post_reply"))
        if (
            before is None or before.decision.action is not Action.REQUEST or post is None
            or post.observation.risk != pair[1].packet.risk or post.observation.balance != pair[1].balance_after
        ):
            raise ValueError("transaction is missing its actual pre/post decision")
        result.append((identity, before, post))
    if len(result) != sum(event.stage == "post_reply" for event in run.decisions):
        raise ValueError("unmatched post-reply decision trace")
    return tuple(result)
