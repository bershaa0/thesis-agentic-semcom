"""Authoritative synthetic S0 execution path from local inputs to sealed evidence."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, replace

import pandas as pd

from .a1 import Score, _evaluate_instance, _predict_instance
from .access import (
    CertifiedSubset, ManifestConfirmation, ReleasedSubset, SyntheticLedger, evidence_digest, exact, losses,
    mean,
)
from .agent import Action
from .b1 import DecisionAware, Grid, build_family
from .data import COLS
from .replay import _replay
from .scoring import Outcome
from .s0_diagnostics import (
    MANDATORY, Diagnostic, MetricKey, ValueScoreRow, a1_metrics, distribution_pair, family_values,
    lookup_metrics, occupancy_pair, outcome_climatology, paired_request_losses, post_debit_choice,
    replay_cohort, replay_metrics, request_effect, request_values, value_validation,
)
from .s0_replay import (
    ReplayPlan, RiskInput, compile_branches, completed_transactions, diagnostic_state,
)
from .s0_training import CandidateSelection, CohortCoverage, FitSchedule, _fit_final

BASELINES = frozenset({"edge_alarm", "event", "full", "periodic"})
STREAMS = ("p_cf", "p_full")


@dataclass(frozen=True)
class BudgetPlan:
    name: str
    references: tuple[ReplayPlan, ...]
    baselines: tuple[ReplayPlan, ...]

    def __post_init__(self):
        if not self.name or type(self.references) is not tuple or type(self.baselines) is not tuple:
            raise ValueError("declare immutable reference and baseline scope")
        profiles = {item.settings.profile for item in self.references}
        if (
            not profiles or len(self.references) != len(profiles)
            or any(item.baseline != "fixed_age" for item in self.references)
            or {(item.settings.profile, item.baseline) for item in self.baselines}
            != {(profile, baseline) for profile in profiles for baseline in BASELINES}
            or len(self.baselines) != len(profiles) * len(BASELINES)
            or len({item.settings.codec.fingerprint for item in (*self.references, *self.baselines)}) != 1
            or len({(item.settings.sender, exact(item.settings.rate), item.settings.cap)
                    for item in self.references}) != 1
            or len({item.edge_threshold for item in self.baselines if item.baseline == "edge_alarm"}) != 1
        ):
            raise ValueError("require the complete declared profiles and common baseline codec")
        matched = (*self.references, *(item for item in self.baselines if item.baseline != "full"))
        if len({(exact(item.settings.rate), item.settings.cap) for item in matched}) != 1:
            raise ValueError("budget-matched policies require identical declared rate and burst allowances")

    @property
    def fingerprint(self):
        return evidence_digest((self.name, [(item.baseline, item.pair_fingerprint, item.period,
                                            item.edge_threshold)
                                           for item in (*self.references, *self.baselines)]))


@dataclass(frozen=True)
class FoldPlan:
    schedule: FitSchedule
    grid: Grid
    budgets: tuple[BudgetPlan, ...]
    profile_losses: tuple
    min_engines: int
    rank_tolerance: str
    probability_bins: tuple
    min_bin_engines: int

    def __post_init__(self):
        if (
            type(self.budgets) is not tuple or not self.budgets
            or len({budget.name for budget in self.budgets}) != len(self.budgets)
            or type(self.profile_losses) is not tuple or type(self.probability_bins) is not tuple
            or len(self.grid.profiles) != 2
            or len(dict(self.profile_losses)) != len(self.profile_losses)
            or set(dict(self.profile_losses)) != set(self.grid.profiles)
            or any({item.settings.profile for item in budget.references} != set(self.grid.profiles)
                   for budget in self.budgets)
            or any(item.config != self.manifest.config for budget in self.budgets
                   for item in (*budget.references, *budget.baselines))
            or any(type(n) is not int or n < 1 for n in (self.min_engines, self.min_bin_engines))
            or exact(self.rank_tolerance) < 0
        ):
            raise ValueError("incomplete or inconsistent frozen replay/reporting configuration")
        for profile in self.grid.profiles:
            self.loss(profile)

    @property
    def manifest(self):
        return self.schedule.manifest

    def loss(self, profile):
        return losses(dict(dict(self.profile_losses)[profile]))

    @property
    def fingerprint(self):
        return evidence_digest((self.schedule.fingerprint, self.grid, [item.fingerprint for item in self.budgets],
                                self.profile_losses, self.min_engines, self.rank_tolerance,
                                self.probability_bins, self.min_bin_engines, self.applicability))

    @property
    def applicability(self):
        """Freeze metric scopes before any shift outcome or replay is available."""
        result = []
        def add(names, policy, profile, budget, stream, cohort):
            result.extend(MetricKey(name, self.manifest.roles.outer.fold_id, policy,
                                    profile, budget, stream, cohort) for name in names)
        add(("A1_attempts", "A1_absolute_paired_brier", "A1_dispersion_stability", "A1_log_loss",
             "A1_cil", "A1_ap_prevalence", "A1_fit_class_branch_support", "A1c_five_fold"),
            "predictor", "", "", "", "fit_schedule")
        add(("paired_predictor_lineage", "risk_marginals", "risk_ks_wasserstein", "threshold_crossings"),
            "predictor", "", "", "paired", "shift")
        for budget in self.budgets:
            for profile in self.grid.profiles:
                add(("b1_family_support",), "decision_aware", profile, budget.name, "oof", "pred")
                for policy in ("fixed_age", "decision_aware"):
                    add(("joint_occupancy",), policy, profile, budget.name, "paired", "shift")
                    for stream in STREAMS:
                        add(("received_risk_changes", "warning_loss_timely", "application_bytes",
                             "transaction_delivery_reset"), policy, profile, budget.name, stream, "shift")
                for stream in STREAMS:
                    add(("value_brier", "value_cil", "value_reliability", "value_supported_mass",
                         "lookup_status_backoff", "fallback_occupancy", "request_values", "request_effect"),
                        "decision_aware", profile, budget.name, stream, "shift")
                    add(("warning_loss_timely",), "paired_warning", profile, budget.name, stream, "shift")
                for item in budget.baselines:
                    if item.settings.profile == profile:
                        add(("warning_loss_timely", "application_bytes"), item.baseline, profile,
                            budget.name, "p_full", "shift")
        return tuple(sorted(result, key=lambda key: tuple(vars(key).values())))


@dataclass(frozen=True)
class LocalDevelopment:
    pred: CertifiedSubset
    tune: CertifiedSubset


class FixtureCustodian:
    """Routes only certified local development roles to a logical S0 worker."""

    def __init__(self, subsets):
        self._subsets = {}
        for subset in subsets:
            key = (subset.fold, subset.role)
            if key in self._subsets:
                raise ValueError("duplicate custodian role subset")
            self._subsets[key] = subset

    def development(self, manifest):
        fold = manifest.roles.outer.fold_id
        pred, tune = (self._subsets[fold, role] for role in ("pred", "tune"))
        pred.verify(manifest, "pred")
        tune.verify(manifest, "tune")
        return LocalDevelopment(pred, tune)


@dataclass(frozen=True)
class FrozenBudget:
    scope: BudgetPlan
    branches: object
    family: object
    debit_family: object
    learned: tuple[ReplayPlan, ...]

    @property
    def fingerprint(self):
        return evidence_digest((self.scope.fingerprint, self.branches.fingerprint, self.family.fingerprint,
                                self.debit_family.fingerprint,
                                tuple(item.monitor.fingerprint for item in self.learned)))


@dataclass(frozen=True, init=False)
class FrozenFold:
    plan: FoldPlan
    fits: object
    calibration: tuple
    budgets: tuple[FrozenBudget, ...]
    selection: CandidateSelection
    confirmation: ManifestConfirmation
    fit_authorization: str

    @property
    def prerequisites_hash(self):
        return evidence_digest((self.selection.fingerprint, self.confirmation.fingerprint,
                                self.fit_authorization))

    @property
    def fingerprint(self):
        return evidence_digest((self.plan.fingerprint, self.fits.fingerprint, self.calibration,
                                [item.fingerprint for item in self.budgets], self.prerequisites_hash))


def _risk_inputs(manifest, artifact, source, engines):
    artifact.verify_model()
    result = {}
    for engine in engines:
        records = [row for row in source.records if row[0] == engine]
        if not records:
            raise ValueError("required trajectory missing")
        values = artifact.predictor.predict_risk(pd.DataFrame(records, columns=COLS))
        result[engine] = RiskInput.from_fixture(manifest.config, engine, values,
                                                artifact=artifact.fingerprint,
                                                manifest_hash=manifest.fingerprint)
    return result


def freeze_fold(ledger, selection, confirmation, development, *, fit_approval) -> FrozenFold:
    if type(ledger) is not SyntheticLedger or type(selection) is not CandidateSelection:
        raise PermissionError("frozen fold requires successful candidate evidence and a confirmed manifest")
    if type(development) is not LocalDevelopment:
        raise TypeError("expected scoped development roles")
    selected = selection.require_success()
    plan = selected.plan.reporting
    m = plan.manifest
    development.pred.verify(m, "pred")
    development.tune.verify(m, "tune")
    if selected.fits.pred_hash != development.pred.fingerprint:
        raise PermissionError("final fit requires the predictor source used in candidate assessment")
    fit_authorization = ledger._begin_final_fit(selection, confirmation, fit_approval)
    fits = _fit_final(selected.fits, development.pred)
    tune = _risk_inputs(m, fits.assigned.full, development.tune, m.roles.outer.tune)
    budgets, calibration = [], []
    weights = {profile: plan.loss(profile) for profile in plan.grid.profiles}
    for scope in plan.budgets:
        references = {item.settings.profile: item for item in scope.references}
        branches = compile_branches(fits, development.pred, references)
        options = dict(plans=references, profile_losses=weights, min_engines=plan.min_engines)
        family = build_family(m, plan.grid, branches, **options)
        debit_family = build_family(m, plan.grid, branches, diagnostic=True, **options)
        learned = tuple(replace(item, baseline="decision_aware", monitor=DecisionAware(
            family, plan.rank_tolerance, item.costs
        )) for item in scope.references)
        # Measure the predeclared, inactive fixture settings on the certified tune role.
        # This does not fit the sensor predictor or devise an empirical tuning rule.
        for item in (*scope.references, *learned):
            for engine, stream in tune.items():
                measured = item.run(stream)
                calibration.append((scope.name, item.settings.profile, item.baseline, engine,
                                    development.tune.fingerprint, stream.fingerprint,
                                    evidence_digest(replay_metrics(measured, weights[item.settings.profile]))))
        budgets.append(FrozenBudget(scope, branches, family, debit_family, learned))
    fold = object.__new__(FrozenFold)
    values = (plan, fits, tuple(calibration), tuple(budgets), selection, confirmation, fit_authorization)
    for field, value in zip(FrozenFold.__dataclass_fields__, values):
        object.__setattr__(fold, field, value)
    ledger._record_frozen(fold)
    return fold


@dataclass(frozen=True, init=False)
class ReportValue:
    evidence_id: str
    measurement: object
    binding: str

    @property
    def fingerprint(self):
        return self.binding

    @classmethod
    def _observed(cls, plan_hash, key, source, measurement):
        item = object.__new__(cls)
        object.__setattr__(item, "evidence_id", source)
        object.__setattr__(item, "measurement", measurement)
        object.__setattr__(item, "binding", evidence_digest((plan_hash, key, source, measurement)))
        return item


@dataclass(frozen=True, init=False)
class ShiftResult:
    release_hash: str
    manifest_hash: str
    artifact_hash: str
    prerequisites_hash: str
    score: object
    essential_coverage: CohortCoverage
    reports: tuple[tuple[MetricKey, ReportValue], ...]

    @property
    def fingerprint(self):
        return evidence_digest((self.release_hash, self.manifest_hash, self.artifact_hash,
                                self.prerequisites_hash, self.score, self.essential_coverage, self.reports))

    @property
    def passes(self):
        return self.essential_coverage.passes and self.score.difference < 0


def _computed_reports(fold, view, score, coverage, streams):
    plan, m = fold.plan, fold.plan.manifest
    plan_hash = plan.fingerprint
    records = {}

    def add(policy, profile, budget, stream, cohort, source, **measurements):
        for metric, value in measurements.items():
            key = MetricKey(metric, m.roles.outer.fold_id, policy, profile, budget, stream, cohort)
            if key in records or value is None:
                raise ValueError("missing or duplicate computed instrumentation")
            records[key] = ReportValue._observed(plan_hash, key, source, value)

    fits = fold.fits
    a1 = a1_metrics(fits.direct, dict(fits.fit_support))
    attempts = a1["attempts"]
    add("predictor", "", "", "", "fit_schedule", fits.fingerprint,
        A1_attempts=attempts,
        A1_absolute_paired_brier=tuple((item["brier"], item["comparator"]) for item in attempts),
        A1_dispersion_stability=a1["size_stability"],
        A1_log_loss=tuple(Diagnostic(item["log_loss"]) if item["log_loss"] is not None
                          else Diagnostic(None, "infinite_log_loss") for item in attempts),
        A1_cil=tuple((item["cil_signed"], item["cil_abs"]) for item in attempts),
        A1_ap_prevalence=tuple((Diagnostic(item["weighted_ap"]) if item["weighted_ap"] is not None
                               else Diagnostic(None, "no_positive_targets_for_AP"), item["prevalence"])
                               for item in attempts),
        A1_fit_class_branch_support=(tuple(item["support"] for item in attempts),
                                     tuple(budget.branches.fingerprint for budget in fold.budgets)),
        A1c_five_fold={"fold_contribution": score, "required_engines": m.roles.shift,
                       "essential_coverage": coverage})
    threshold_values = sorted({exact(item.settings.reference.warning_threshold) for budget in plan.budgets
                               for item in budget.references})
    risks = {stream: {(e, cycle): risk for e, item in per_engine.items()
                      for cycle, risk in enumerate(item.values, 1)}
             for stream, per_engine in streams.items()}
    lineage = {stream: tuple((e, item.artifact, item.fingerprint) for e, item in per_engine.items())
               for stream, per_engine in streams.items()}
    distributions = distribution_pair(risks["p_cf"], risks["p_full"], threshold_values)
    add("predictor", "", "", "paired", "shift", evidence_digest(lineage),
        paired_predictor_lineage=lineage, risk_marginals=distributions["equal_engine_marginals"],
        risk_ks_wasserstein=(distributions["equal_engine_ks"], distributions["equal_engine_wasserstein"],
                             distributions["equal_engine_mean_absolute_difference"]),
        threshold_crossings=distributions["equal_engine_thresholds"])

    for budget in fold.budgets:
        policies = (*budget.scope.references, *budget.learned, *budget.scope.baselines)
        traces = {}
        for execution in policies:
            profile, policy, name = execution.settings.profile, execution.baseline, budget.scope.name
            weight = plan.loss(profile)
            applicable = STREAMS if policy not in BASELINES else ("p_full",)
            for stream in applicable:
                inputs = streams[stream]
                runs = {e: execution.run(item) for e, item in inputs.items()}
                for run in runs.values():
                    _validate_run(execution, run)
                traces[policy, profile, stream] = runs
                collective = replay_cohort(m.roles.shift, runs.items(), weight)
                source = evidence_digest((tuple(item.fingerprint for item in inputs.values()), runs,
                                          budget.fingerprint, execution.pair_fingerprint, policy))
                add(policy, profile, name, stream, "shift", source,
                    warning_loss_timely=(collective["outcome_counts"], collective["mean_loss"],
                                         collective["timely_rate"]),
                    application_bytes={"by_engine": collective["by_engine"],
                                       "mean_per_100": collective["mean_bytes_per_100"],
                                       "scope": "information_reference" if policy == "full" else "declared"})
                if policy in BASELINES:
                    continue
                add(policy, profile, name, stream, "shift", source,
                    received_risk_changes={e: item["received_risk_changes"]
                                           for e, item in collective["by_engine"].items()},
                    transaction_delivery_reset={e: (tuple(ev.delivery for ev in run.edge_decisions),
                                                    len(completed_transactions(run)),
                                                    run.budget.by_kind)
                                                for e, run in runs.items()})
                if policy == "decision_aware":
                    values = _value_reports(plan, budget, execution, inputs, runs)
                    lookup = lookup_metrics(execution.monitor, runs, required=m.roles.shift)
                    requests, effects = _request_reports(budget, execution, runs, weight)
                    add(policy, profile, name, stream, "shift", source,
                        value_brier={a: (v["brier"], v["brier_scored"], v["coverage"])
                                     for a, v in values.items()},
                        value_cil={a: (v["cil"], v["cil_scored"], v["coverage"])
                                   for a, v in values.items()},
                        value_reliability={a: (v["CE"], v["bin_table"]) for a, v in values.items()},
                        value_supported_mass=values, lookup_status_backoff=lookup,
                        fallback_occupancy=(lookup["fallback_overall"], lookup["fallback_overall_max"],
                                            lookup["fallback_eligible_only"], lookup["fallback_eligible_max"]),
                        request_values=requests, request_effect=effects)
        for profile in plan.grid.profiles:
            family = budget.family
            add("decision_aware", profile, budget.scope.name, "oof", "pred", budget.branches.fingerprint,
                b1_family_support={key: item for key, item in family.support.items()
                                   if family.hierarchy.cells[key[0][0]].profile == profile})
            for policy in ("fixed_age", "decision_aware"):
                state_counts = [
                    {engine: [plan.grid.classify(event.observation) for event in run.decisions
                              if event.stage == "monitor"]
                     for engine, run in traces[policy, profile, stream].items()}
                    for stream in STREAMS
                ]
                add(policy, profile, budget.scope.name, "paired", "shift",
                    evidence_digest([traces[policy, profile, stream] for stream in STREAMS]),
                    joint_occupancy=occupancy_pair(*state_counts, family.hierarchy.cells,
                                                   required=m.roles.shift))
            for stream in STREAMS:
                left, right = (traces[policy, profile, stream] for policy in ("fixed_age", "decision_aware"))
                pairs = {e: (left[e].outcome, right[e].outcome) for e in m.roles.shift}
                add("paired_warning", profile, budget.scope.name, stream, "shift",
                    evidence_digest((left, right)),
                    warning_loss_timely=(pairs, mean(int(b is Outcome.TIMELY) - int(a is Outcome.TIMELY)
                                                     for a, b in pairs.values())))
    validate_report(plan, records)
    return tuple((key, records[key]) for key in plan.applicability)


def validate_report(plan: FoldPlan, records):
    if type(plan) is not FoldPlan or set(records) != set(plan.applicability) or (
        {key.metric for key in records} != MANDATORY
    ):
        raise ValueError("computed reporting does not match frozen applicability")
    tuple_metrics = frozenset({
        "A1_attempts", "A1_absolute_paired_brier", "A1_log_loss", "A1_cil", "A1_ap_prevalence",
        "A1_fit_class_branch_support", "risk_marginals", "risk_ks_wasserstein", "threshold_crossings",
        "fallback_occupancy", "warning_loss_timely",
    })
    zero = {"zero_required_scored_entries", "empty_scored_cohort"}
    allowed = {
        "A1_log_loss": {"infinite_log_loss"}, "A1_ap_prevalence": {"no_positive_targets_for_AP"},
        "value_brier": zero, "value_cil": zero, "value_reliability": {"empty_supported_bins"},
        "value_supported_mass": zero | {"empty_supported_bins"},
        "lookup_status_backoff": {"no_feasible_deviation"},
        "fallback_occupancy": {"no_feasible_deviation"},
        "request_values": {"partial_support", "not_partial", "unsupported_no_request", "no_common_support",
                           "missing_common_paired_support", "infeasible_request"},
        "request_effect": {"no_completed_transactions"},
    }

    def verify_availability(value, reasons):
        if isinstance(value, Diagnostic):
            if value.reason and value.reason not in reasons:
                raise ValueError("unsupported diagnostic availability reason for component")
            return
        if isinstance(value, Mapping):
            value = value.values()
        elif not isinstance(value, (tuple, list)):
            return
        for item in value:
            verify_availability(item, reasons)

    plan_hash = plan.fingerprint
    for key, report in records.items():
        expected = tuple if key.metric in tuple_metrics else Mapping
        if (
            type(report) is not ReportValue or type(report.evidence_id) is not str
            or len(report.evidence_id) != 64 or not isinstance(report.measurement, expected)
            or report.binding != evidence_digest((plan_hash, key, report.evidence_id,
                                                  report.measurement))
        ):
            raise ValueError("report requires typed actual evidence in its computed component scope")
        if key.metric == "A1c_five_fold" and (
            type(report.measurement.get("fold_contribution")) is not Score
            or report.measurement.get("required_engines") != plan.manifest.roles.shift
            or type(report.measurement.get("essential_coverage")) is not CohortCoverage
        ):
            raise ValueError("full-fit score must cover the exact shift cohort")
        verify_availability(report.measurement, allowed.get(key.metric, ()))
    return records


def _validate_run(execution, run):
    observed = tuple(event.cycle for event in run.budget.refills)
    alarms = tuple(event.packet.cycle for event in run.budget.messages if event.packet.kind == "alarm")
    if (
        observed != tuple(range(1, run.observed_cycles + 1))
        or alarms != (() if run.first_warning_cycle is None else (run.first_warning_cycle,))
        or run.schema_fingerprint != execution.settings.codec.fingerprint
        or (execution.baseline != "edge_alarm" and not any(event.stage == "monitor"
                                                           for event in run.decisions))
    ):
        raise ValueError("required replay failed its cycle, alarm, schema or decision checks")


def _value_reports(plan, budget, execution, streams, runs):
    profile = execution.settings.profile
    model = budget.family
    reports = {}
    for action in Action:
        source = {}
        for row in budget.branches.rows:
            if row.state.profile == profile and action in row.state.feasible:
                source.setdefault(row.engine, []).append(dict(row.outcomes)[action])
        base = outcome_climatology(source) if source else None
        rows, decisions, reasons = {}, {}, {}
        for engine, run in runs.items():
            events = [event for event in run.decisions if event.stage == "monitor"]
            rows[engine], decisions[engine] = [], len(events)
            feasible = [event for event in events if action in event.observation.feasible]
            for event in feasible:
                forecast = model.common_forecasts(event.observation, {action}).get(action)
                if forecast is None:
                    continue
                branch = _replay(engine, streams[engine].values, execution.settings,
                                 intervention=(event.cycle, action), execution=execution)
                prefix = tuple(e for e in branch.decisions if e.cycle < event.cycle)
                if prefix != tuple(e for e in run.decisions if e.cycle < event.cycle):
                    raise ValueError("four-outcome branch changed its actual replay prefix")
                target = next(e for e in branch.decisions if e.cycle == event.cycle and e.stage == "monitor")
                if target.observation != event.observation or base is None:
                    raise ValueError("unbound four-outcome branch or training comparator")
                rows[engine].append(ValueScoreRow(event.cycle, branch.outcome, forecast.probabilities, base))
            if not rows[engine]:
                reasons[engine] = "unsupported_forecast" if feasible else "infeasible_branch"
        measured = value_validation(required=plan.manifest.roles.shift, decisions=decisions, rows=rows,
                                    zero_reasons=reasons, bins=plan.probability_bins,
                                    min_bin_engines=plan.min_bin_engines)
        measured["comparator_binding"] = evidence_digest((budget.branches.fingerprint, profile, action, base))
        measured["branch_binding"] = evidence_digest((runs, rows, model.fingerprint, action))
        reports[action] = measured
    return reports


def _request_reports(budget, execution, runs, weight):
    values, effects = {}, {}
    profile = execution.settings.profile
    paid_free = dict(budget.branches.paid_free)
    rule = execution.settings.reference
    family = budget.family
    for engine, run in runs.items():
        values[engine] = []
        for event in run.decisions:
            if event.stage != "monitor":
                continue
            state = event.observation
            no_request = state.feasible & {Action.WAIT, Action.WARN}
            # For feasible requests try a single parent for all terms before
            # computing the legitimate stand-alone no-request baseline.
            shared = family_values(family, state, state.feasible, weight)
            prior = {action: shared[action] for action in no_request if action in shared}
            if not prior:
                prior = family_values(family, state, no_request, weight, allow_partial=True)
            paid, free = None, None
            if Action.REQUEST in shared:
                anchor = shared[Action.REQUEST]
                paid, free = paired_request_losses(anchor, {
                    (e, t): paid_free[profile, e, t] for e, t in anchor.population
                }, weight)
            values[engine].append((event.cycle, request_values(state.feasible, prior, paid=paid, free=free)))
        completed = completed_transactions(run)
        selected = []
        for key, before, post in completed:
            expected = diagnostic_state(before.observation, execution)
            if expected.balance != post.observation.balance or expected.feasible != post.observation.feasible:
                raise ValueError("actual paid transaction does not match diagnostic debit")
            pre, reason = post_debit_choice(
                before.observation, post.observation, rule,
                lambda state, reference, actions: family_values(
                    budget.debit_family, state, actions, weight, allow_partial=True
                ),
                tolerance=execution.monitor.ranking_tolerance, costs=execution.costs,
            )
            selected.append((key, pre, post.decision.action, reason))
        effects[engine] = request_effect(tuple(key for key, _, _ in completed), selected)
    return values, effects


def execute_shift(fold: FrozenFold, view: ReleasedSubset) -> ShiftResult:
    if type(fold) is not FrozenFold or type(view) is not ReleasedSubset or (
        view.release.artifact_hash != fold.fingerprint
        or view.release.prerequisites_hash != fold.prerequisites_hash
    ):
        raise PermissionError("require frozen fit, calibration, family, replay, and reporting bindings")
    plan, models = fold.plan, fold.fits.assigned
    m = plan.manifest
    view.verified(m, "shift")
    for artifact in (models.full, *models.inner):
        plan.schedule.rule.verify(view, artifact.instance)
    values = _predict_instance(models.full, m, view)
    score = _evaluate_instance(models.full, view, values)
    selected = fold.selection.require_success()
    shift_plan = next(cohort for cohort in selected.plan.cohorts if cohort.instance == "shift")
    coverage = shift_plan.assess(score)
    streams = {
        "p_cf": {e: _risk_inputs(m, models.assigned(e), view, (e,))[e] for e in m.roles.shift},
        "p_full": _risk_inputs(m, models.full, view, m.roles.shift),
    }
    reports = _computed_reports(fold, view, score, coverage, streams)
    result = object.__new__(ShiftResult)
    for field, value in zip(ShiftResult.__dataclass_fields__,
                            (view.release.fingerprint, m.fingerprint, fold.fingerprint,
                             fold.prerequisites_hash, score, coverage, reports)):
        object.__setattr__(result, field, value)
    return result
