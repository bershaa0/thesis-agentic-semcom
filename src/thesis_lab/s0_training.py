"""Precommitted S0 predictor schedules and prospective candidate evidence."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from types import MappingProxyType
from typing import TYPE_CHECKING

from .a1 import AssignedPredictors, Attempt, FitInstance, evaluate_instance, fit_instance, predict_instance
from .access import CertifiedSubset, LocalManifest, digest, evidence_digest, exact

if TYPE_CHECKING:
    from .s0_workflow import FoldPlan, FrozenFold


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
class BoundFits:
    schedule: FitSchedule
    assigned: AssignedPredictors
    direct: tuple[Attempt, ...]
    fit_support: tuple
    pred_hash: str
    fingerprint: str


def fit_schedule(schedule: FitSchedule, pred: CertifiedSubset) -> BoundFits:
    """Execute every precommitted actual instance; caller scores have no input path."""
    if type(schedule) is not FitSchedule or type(pred) is not CertifiedSubset:
        raise TypeError("expected approved synthetic fit schedule and certified predictor data")
    m = schedule.manifest
    pred.verify(m, "pred")
    attempts, support, assigned, full = [], [], [], None
    for spec in schedule.instances:
        keys = schedule.rule.keys(pred, spec.training)
        model = fit_instance(m, pred, spec, window=schedule.window,
                             model_params=dict(schedule.model_params), eligible_training_keys=keys)
        if spec.evaluation_role == "pred":
            schedule.rule.verify(pred, spec)
            predicted = predict_instance(model, m, pred)
            score = evaluate_instance(model, m, pred, predicted)
            attempts.append(Attempt(spec, score))
            support.append((spec, MappingProxyType({
                "training_rows": len(keys), "class_counts": model.class_counts,
                "model": model.fingerprint, "prediction": predicted.fingerprint,
                "comparator": model.climatology,
            })))
        elif spec.inner_fold is None:
            full = model
        else:
            assigned.append(model)
    models = AssignedPredictors(full, tuple(assigned), schedule.assignment)
    values = (schedule, models, tuple(attempts), tuple(support), pred.fingerprint,
              evidence_digest((schedule.fingerprint, models.fingerprint, pred.fingerprint,
                               tuple(attempts), tuple(support))))
    bound = object.__new__(BoundFits)
    for field, value in zip(BoundFits.__dataclass_fields__, values):
        object.__setattr__(bound, field, value)
    return bound


@dataclass(frozen=True)
class CohortPlan:
    instance: str
    engines: tuple[int, ...]
    eta: str
    rationale: str
    minimum_rows: int
    minimum_per_class: int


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


def candidate_evidence(plan: CandidatePlan, fold: FrozenFold) -> str:
    """Evaluate the local prospective plan from actual fits and observed OOF scope."""
    from .s0_workflow import FrozenFold

    if type(fold) is not FrozenFold or fold.fits.schedule != plan.schedule:
        raise ValueError("candidate outcomes must come from its precommitted actual fit schedule")
    fits = fold.fits
    manifest = fits.schedule.manifest
    plan.reserve.verify(manifest)
    if (
        plan.reporting != fold.plan
        or len(fold.budgets) != len(plan.reporting.budgets)
        or type(plan.min_branch_engines) is not int or plan.min_branch_engines < 1
        or any(spec.candidate != plan.identifier for spec in fits.schedule.instances)
    ):
        raise ValueError("bind original branch support and prospective diagnostic scope")
    for budget in fold.budgets:
        references = {item.settings.profile: item for item in budget.scope.references}
        budget.branches.verify(manifest, references)
        if budget.branches.pred_hash != fits.pred_hash or budget.branches.fit_hash != fits.fingerprint:
            raise ValueError("candidate branch scope does not bind to its actual fit")
    attempts = {item.instance.instance: item for item in fits.direct}
    cohorts = {item.instance: item for item in plan.cohorts}
    if set(cohorts) != {*attempts, "shift"} or len(cohorts) != len(plan.cohorts):
        return "INCONCLUSIVE"
    for name, cohort in cohorts.items():
        spec = attempts[name].instance if name != "shift" else fits.assigned.full.instance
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
            prevalence = dict(attempt.score.class_counts)
            if sum(item.rows for item in attempt.score.engines) < cohort.minimum_rows or any(
                prevalence[label] < cohort.minimum_per_class for label in (0, 1)
            ):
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
        len(budget.branches.engines) >= plan.min_branch_engines for budget in fold.budgets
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
