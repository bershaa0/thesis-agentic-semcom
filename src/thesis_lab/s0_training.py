"""Precommitted S0 predictor schedules and prospective candidate evidence."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from types import MappingProxyType
from typing import TYPE_CHECKING

import pandas as pd

from .a1 import AssignedPredictors, Attempt, FitInstance, evaluate_instance, fit_instance, predict_instance
from .access import CertifiedSubset, LocalManifest, digest, evidence_digest, exact
from .data import COLS

if TYPE_CHECKING:
    from .s0_workflow import FoldPlan


@dataclass(frozen=True)
class EligibleRows:
    first_cycle: int
    stride: int

    def __post_init__(self):
        if any(type(x) is not int or x < 1 for x in (self.first_cycle, self.stride)):
            raise ValueError("explicit frozen synthetic eligibility rule required")

    def keys(self, source, engines):
        return tuple(sorted((engine, cycle) for engine, cycle, *_ in source.records
                            if engine in engines and cycle >= self.first_cycle
                            and (cycle - self.first_cycle) % self.stride == 0))

    def verify(self, source, spec):
        keys = self.keys(source, spec.evaluation)
        if tuple(sorted(spec.evaluation_keys)) != keys or {e for e, _ in keys} != set(spec.evaluation):
            raise ValueError("evaluation omits a precommitted eligible row or engine")


@dataclass(frozen=True)
class FitSchedule:
    manifest: LocalManifest
    rule: EligibleRows
    window: int
    model_params: tuple[tuple[str, object], ...]
    instances: tuple[FitInstance, ...]
    assignment: tuple[tuple[int, int], ...]

    def __post_init__(self):
        m = self.manifest
        full = [spec for spec in self.instances if spec.inner_fold is None]
        direct = [spec for spec in self.instances if spec.evaluation_role == "pred"]
        held = [spec for spec in self.instances if spec.evaluation_role == "shift" and spec.inner_fold is not None]
        groups = set(range(len(m.roles.inner_validation)))
        if (
            type(self.rule) is not EligibleRows or type(self.model_params) is not tuple
            or len(dict(self.model_params)) != len(self.model_params)
            or any(type(value) not in (int, float, str, bool, type(None))
                   for _, value in self.model_params)
            or type(self.instances) is not tuple or type(self.assignment) is not tuple
            or len({spec.instance for spec in self.instances}) != len(self.instances)
            or len(full) != 1 or full[0].evaluation_role != "shift"
            or set(full[0].evaluation) != set(m.roles.shift)
            or {spec.inner_fold for spec in direct} != groups
            or {spec.inner_fold for spec in held} != groups or len(held) != len(groups)
            or {e for e, _ in self.assignment} != set(m.roles.shift)
            or len(dict(self.assignment)) != len(self.assignment)
            or any(spec.fold != m.roles.outer.fold_id for spec in self.instances)
        ):
            raise ValueError("freeze the complete local direct/full/inner schedule and exact shift membership")
        for spec in self.instances:
            if spec.evaluation_role == "shift" and not set(spec.evaluation) <= set(m.roles.shift):
                raise ValueError("protected schedule includes a foreign engine")
        digest(self.model_params)

    @property
    def fingerprint(self):
        return digest((self.manifest.fingerprint, vars(self.rule), self.window, self.model_params,
                       [vars(spec) for spec in self.instances], self.assignment))


@dataclass(frozen=True, init=False)
class ProspectiveFits:
    schedule: FitSchedule
    direct: tuple[Attempt, ...]
    fit_support: tuple
    reserve_hash: str

    @property
    def fingerprint(self):
        return evidence_digest((self.schedule.fingerprint, self.direct, self.fit_support, self.reserve_hash))


@dataclass(frozen=True, init=False)
class BoundFits(ProspectiveFits):
    assigned: AssignedPredictors
    pred_hash: str

    @property
    def fingerprint(self):
        return digest((super().fingerprint, self.assigned.fingerprint, self.pred_hash))


def _fit_declared(schedule, pred, spec):
    keys = schedule.rule.keys(pred, spec.training)
    model = fit_instance(schedule.manifest, pred, spec, window=schedule.window,
                         model_params=dict(schedule.model_params), eligible_training_keys=keys)
    return model, keys


def _fit_prospective(schedule: FitSchedule, reserve: CertifiedSubset):
    """Execute only the declared synthetic direct-size attempts before confirmation."""
    if type(schedule) is not FitSchedule or type(reserve) is not CertifiedSubset:
        raise TypeError("expected approved synthetic fit schedule and certified reserve data")
    m = schedule.manifest
    reserve.verify(m, "reserve")
    attempts, support, models = [], [], []
    for spec in schedule.instances:
        if spec.evaluation_role != "pred":
            continue
        model, keys = _fit_declared(schedule, reserve, spec)
        schedule.rule.verify(reserve, spec)
        predicted = predict_instance(model, m, reserve)
        score = evaluate_instance(model, m, reserve, predicted)
        attempts.append(Attempt(spec, score))
        models.append(model)
        support.append((spec, MappingProxyType({
            "training_rows": len(keys), "class_counts": model.class_counts,
            "model": model.fingerprint, "prediction": predicted.fingerprint,
            "comparator": model.climatology,
        })))
    bound = object.__new__(ProspectiveFits)
    for field, value in zip(ProspectiveFits.__dataclass_fields__,
                            (schedule, tuple(attempts), tuple(support), reserve.fingerprint)):
        object.__setattr__(bound, field, value)
    return bound, tuple(models)


def _fit_final(prospective: ProspectiveFits, pred: CertifiedSubset) -> BoundFits:
    schedule = prospective.schedule
    manifest = schedule.manifest
    pred.verify(manifest, "pred")
    inspected = set(manifest.reserve)
    rows = tuple(row for row in pred.records if row[0] in inspected)
    ends = tuple(item for item in pred.endpoints if item[0] in inspected)
    if prospective.reserve_hash != digest((manifest.subset_binding("reserve"), "reserve", rows, ends)):
        raise PermissionError("final fit requires the confirmed inspected reserve data")
    inner, full = [], None
    for spec in schedule.instances:
        if spec.evaluation_role != "shift":
            continue
        model, _ = _fit_declared(schedule, pred, spec)
        if spec.inner_fold is None:
            full = model
        else:
            inner.append(model)
    bound = object.__new__(BoundFits)
    for field in ProspectiveFits.__dataclass_fields__:
        object.__setattr__(bound, field, getattr(prospective, field))
    object.__setattr__(bound, "assigned", AssignedPredictors(full, tuple(inner), schedule.assignment))
    object.__setattr__(bound, "pred_hash", pred.fingerprint)
    return bound


@dataclass(frozen=True)
class CohortPlan:
    instance: str
    engines: tuple[int, ...]
    eta: str
    rationale: str
    minimum_rows: int
    minimum_per_class: int

    def assess(self, score):
        """Check the precommitted essential coverage on the actual paired scores."""
        return CohortCoverage(self, tuple(row.engine for row in score.engines),
                              sum(row.rows for row in score.engines), score.class_counts)


@dataclass(frozen=True)
class CohortCoverage:
    plan: CohortPlan
    engines: tuple[int, ...]
    rows: int
    class_counts: tuple[tuple[int, int], ...]

    @property
    def passes(self):
        counts = dict(self.class_counts)
        return (
            set(self.engines) == set(self.plan.engines)
            and len(self.engines) == len(set(self.engines)) >= 2
            and Fraction(2, len(self.engines)) <= exact(self.plan.eta)
            and set(counts) == {0, 1} and sum(counts.values()) == self.rows
            and self.rows >= self.plan.minimum_rows
            and all(counts[label] >= self.plan.minimum_per_class for label in (0, 1))
        )


@dataclass(frozen=True)
class ReserveLedger:
    inspected: tuple[int, ...]
    protected_tune: tuple[int, ...]
    protected_test: tuple[int, ...]
    exclusions: tuple[int, ...]

    def verify(self, manifest: LocalManifest):
        if (
            self.inspected != manifest.reserve or self.exclusions != manifest.excluded
            or self.protected_tune != manifest.roles.outer.tune
            or self.protected_test != manifest.roles.outer.test
            or set(self.inspected) & set(manifest.roles.shift)
        ):
            raise PermissionError("inspected reserve/exclusions or protected roles changed")


@dataclass(frozen=True)
class CandidatePlan:
    identifier: str
    schedule: FitSchedule
    reserve: ReserveLedger
    cohorts: tuple[CohortPlan, ...]
    min_branch_engines: int
    reporting: FoldPlan
    common_holdout: tuple[int, ...] | None

    @property
    def fingerprint(self):
        return evidence_digest((self.identifier, self.schedule.fingerprint, self.reserve, self.cohorts,
                                self.min_branch_engines, self.reporting.fingerprint, self.common_holdout))


@dataclass(frozen=True, init=False)
class PreparedCandidate:
    plan: CandidatePlan
    fits: ProspectiveFits
    branches: tuple[ReserveBranchEvidence, ...]

    @property
    def fingerprint(self):
        return digest((self.plan.fingerprint, self.fits.fingerprint,
                                tuple(branch.fingerprint for branch in self.branches)))


@dataclass(frozen=True)
class ReserveBranchEvidence:
    budget_hash: str
    fits_hash: str
    traces: tuple[tuple[str, int, str, str, str], ...]

    @property
    def fingerprint(self):
        return evidence_digest(self)

    @property
    def engines(self):
        return frozenset(engine for _, engine, _, _, _ in self.traces)

    def verify(self, budget, fits):
        expected = sorted((spec.instance, engine, reference.settings.profile, support["model"])
                          for spec, support in fits.fit_support for engine in spec.evaluation
                          for reference in budget.references)
        if (
            self.budget_hash != budget.fingerprint or self.fits_hash != fits.fingerprint
            or [trace[:4] for trace in self.traces] != expected
            or any(not trace[-1] for trace in self.traces)
        ):
            raise ValueError("prospective branch evidence is incomplete or out of reserve scope")


def _reserve_branch_evidence(plan, reserve, fits, models):
    from .s0_replay import RiskInput, branch_rows

    manifest = plan.schedule.manifest
    streams = []
    for model in models:
        # Reuse the actual direct-size models on their unseen reserve cohorts.
        # These traces are prospective evidence, never the deployed OOF family.
        rows = [row for row in reserve.records if row[0] in model.instance.evaluation]
        risks = model.predictor.predict_risk(pd.DataFrame(rows, columns=COLS))
        for engine in model.instance.evaluation:
            stream = RiskInput.from_fixture(manifest.config, engine, risks.xs(engine, level="unit"),
                                            artifact=model.fingerprint, manifest_hash=manifest.fingerprint)
            streams.append((model.instance.instance, stream))
    results = []
    for budget in plan.reporting.budgets:
        traces = []
        for instance, stream in streams:
            for reference in budget.references:
                branches = tuple(branch_rows(stream, reference))
                if not branches:
                    raise ValueError("required prospective reference trace has no decisions")
                traces.append((instance, stream.engine, reference.settings.profile, stream.artifact,
                               evidence_digest((stream.fingerprint, branches))))
        results.append(ReserveBranchEvidence(budget.fingerprint, fits.fingerprint, tuple(sorted(traces))))
    return tuple(results)


def prepare_candidate(plan: CandidatePlan, reserve: CertifiedSubset) -> PreparedCandidate:
    plan.reserve.verify(plan.schedule.manifest)
    if plan.reporting.schedule != plan.schedule or any(
        not set(spec.training + spec.evaluation) <= set(plan.reserve.inspected)
        for spec in plan.schedule.instances if spec.evaluation_role == "pred"
    ):
        raise PermissionError("prospective attempts require the declared schedule and inspected reserve")
    fits, models = _fit_prospective(plan.schedule, reserve)
    branches = _reserve_branch_evidence(plan, reserve, fits, models)
    result = object.__new__(PreparedCandidate)
    for field, value in zip(PreparedCandidate.__dataclass_fields__, (plan, fits, branches)):
        object.__setattr__(result, field, value)
    return result


def candidate_evidence(plan: CandidatePlan, prepared: PreparedCandidate) -> str:
    """Evaluate the local prospective plan from actual fits and observed OOF scope."""
    if type(prepared) is not PreparedCandidate or prepared.fits.schedule != plan.schedule:
        raise ValueError("candidate outcomes must come from its precommitted actual fit schedule")
    fits = prepared.fits
    manifest = fits.schedule.manifest
    plan.reserve.verify(manifest)
    if (
        plan.reporting != prepared.plan.reporting
        or len(prepared.branches) != len(plan.reporting.budgets)
        or type(plan.min_branch_engines) is not int or plan.min_branch_engines < 1
        or any(spec.candidate != plan.identifier for spec in fits.schedule.instances)
    ):
        raise ValueError("bind original branch support and prospective diagnostic scope")
    for budget, branches in zip(plan.reporting.budgets, prepared.branches):
        branches.verify(budget, fits)
    attempts = {item.instance.instance: item for item in fits.direct}
    cohorts = {item.instance: item for item in plan.cohorts}
    if set(cohorts) != {*attempts, "shift"} or len(cohorts) != len(plan.cohorts):
        return "INCONCLUSIVE"
    for name, cohort in cohorts.items():
        spec = attempts[name].instance if name != "shift" else next(
            item for item in plan.schedule.instances if item.inner_fold is None
        )
        if cohort.engines != spec.evaluation or not cohort.rationale.strip():
            return "INCONCLUSIVE"
        eta = exact(cohort.eta)
        if not 0 < eta < 2 or cohort.minimum_rows < 1 or cohort.minimum_per_class < 1:
            raise ValueError("invalid prospectively specified cohort influence or coverage")
        if len(cohort.engines) < 2 or Fraction(2, len(cohort.engines)) > eta:
            return "INFEASIBLE"
        if name != "shift":
            attempt = attempts[name]
            if not set(spec.training + spec.evaluation) <= set(plan.reserve.inspected):
                raise PermissionError("direct-size attempts must stay inside the inspected reserve")
            if attempt.status != "PASS":
                return attempt.status
            if not cohort.assess(attempt.score).passes:
                return "INCONCLUSIVE"
        else:
            # Prospective coverage is checked against the declared eligible scope. The
            # protected outcomes needed to assess actual class counts are still sealed.
            if len(spec.evaluation_keys) < max(cohort.minimum_rows, 2 * cohort.minimum_per_class):
                return "INFEASIBLE"
    if plan.common_holdout is not None:
        p, m = len(manifest.roles.pred), len(manifest.roles.shift)
        q = len(manifest.roles.inner_validation)
        g = min(map(len, manifest.roles.inner_validation))
        h = len(plan.common_holdout)
        if len(set(plan.common_holdout)) != h or not 1 <= h <= g <= p // q or (
            q * h + m > len(manifest.roles.outer.residual)
        ):
            return "INFEASIBLE"
        if any(set(attempt.instance.evaluation) != set(plan.common_holdout) for attempt in attempts.values()):
            return "INCONCLUSIVE"
    return "PASS" if all(
        len(branches.engines) >= plan.min_branch_engines for branches in prepared.branches
    ) else "INCONCLUSIVE"


def choose_candidate(candidates, certified_exhaustion=None):
    """First admissible bound candidate; optional exhaustive proof is computed from roles."""
    candidates = tuple(candidates)
    if len({plan.identifier for plan, _ in candidates}) != len(candidates):
        raise ValueError("duplicate candidate identifiers")
    attempts = []
    for plan, fold in candidates:
        status = candidate_evidence(plan, fold)
        attempts.append((plan.identifier, status))
        if status == "PASS":
            return "PASS", plan.identifier, tuple(attempts)
    if certified_exhaustion is not None:
        outer, ledger = certified_exhaustion
        if ledger.protected_tune != outer.tune or ledger.protected_test != outer.test or (
            not set(ledger.inspected) <= set(outer.residual)
            or set(ledger.exclusions) & set(outer.residual)
        ):
            raise PermissionError("exhaustion cannot change inspected reserve or protected roles")
        lawful = {
            frozenset(pred)
            for count in range(2, len(outer.residual))
            for pred in combinations(outer.residual, count)
            if set(ledger.inspected) <= set(pred) and not set(ledger.exclusions) & set(pred)
        }
        seen = {frozenset(plan.schedule.manifest.roles.pred) for plan, _ in candidates
                if plan.schedule.manifest.roles.outer == outer and plan.reserve == ledger}
        shift_limits = {
            (exact(cohort.eta), cohort.rationale)
            for plan, _ in candidates for cohort in plan.cohorts
            if cohort.instance == "shift" and cohort.rationale.strip()
        }
        # A failed observed schedule does not exhaust other possible schedules
        # over the same allocation. Only prove the schedule-independent limit here.
        if seen == lawful and len(shift_limits) == 1 and all(
            status == "INFEASIBLE" for _, status in attempts
        ):
            eta, _ = next(iter(shift_limits))
            if all(Fraction(2, len(outer.residual) - len(pred)) > eta for pred in lawful):
                return "INFEASIBLE", None, tuple(attempts)
    return "INCONCLUSIVE", None, tuple(attempts)


@dataclass(frozen=True, init=False)
class CandidateSelection:
    study: str
    fold: int
    search_hash: str
    attempts: tuple[tuple[str, str, str], ...]
    selected: PreparedCandidate | None

    @classmethod
    def _assess(cls, study, fold, search_hash, candidates):
        attempts = []
        winner = None
        for plan, reserve in candidates:
            prepared = prepare_candidate(plan, reserve)
            status = candidate_evidence(plan, prepared)
            attempts.append((plan.identifier, status, prepared.fingerprint))
            if status == "PASS":
                winner = prepared
                break
        selection = object.__new__(cls)
        for field, value in zip(cls.__dataclass_fields__, (study, fold, search_hash, tuple(attempts), winner)):
            object.__setattr__(selection, field, value)
        return selection

    def require_success(self):
        if (
            self.selected is None or not self.attempts or self.attempts[-1] != (
                self.selected.plan.identifier, "PASS", self.selected.fingerprint
            )
            or candidate_evidence(self.selected.plan, self.selected) != "PASS"
        ):
            raise PermissionError("successful actual A1a/S_plan candidate selection required")
        return self.selected

    @property
    def fingerprint(self):
        return digest((self.study, self.fold, self.search_hash, self.attempts,
                       self.selected.fingerprint if self.selected is not None else None))
