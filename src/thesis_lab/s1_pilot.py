"""One certified reserve, actual direct fits, and prospective reference reporting."""

from __future__ import annotations

from bisect import bisect_right
from collections import defaultdict
from dataclasses import dataclass, fields
from fractions import Fraction
import math
from types import SimpleNamespace

import numpy as np
import pandas as pd
from sklearn._loss.link import LogitLink
import sklearn

from .a1 import paired_brier
from .access import mean
from .agent import Action, SenderSettings
from .b1 import Grid, Hierarchy, PRIORITY
from .messages import PacketCodec, PacketSchema
from .policies import FixedAge
from .predictor import PredictorLineage, _fit, build_features
from .replay import ReplaySettings, _replay, _risk_stream
from .s0_replay import branch_rows, request_branches
from .scoring import Outcome
from .s1_scope import CertifiedReservePackage, canonical, identity, parse, rational, sha, verify_schedule

OUTCOMES = tuple(Outcome)
RESULT_SCHEMA = 2
DEFERRED = {
    "R3_V0_IB_OC_NV": "requires supported forecasts and a later diagnostic policy",
    "four_outcome_forecast_Brier_CIL_CE_mass": "requires four-outcome forecasts",
    "deployed_lookup_backoff_fallback": "no learned deployment at S1",
    "p_cf_p_full_TV_max_cell_KS_Wasserstein_threshold": "requires later paired shift streams",
    "A1c": "requires a frozen full predictor and separately released shift data",
    "B1_eligibility_deployment": "requires final retained OOF and local construction",
    "final_policy_comparisons": "requires separately authorized final replay",
}


def labels_for(rows, ends, horizon):
    return {(int(unit), int(cycle)): int(ends[unit] - cycle <= horizon)
            for unit, cycle in rows[["unit", "cycle"]].itertuples(index=False, name=None)}


def coverage(engines, labels, eta, minimum):
    if (not engines or len(set(engines)) != len(engines) or {k[0] for k in labels} != set(engines)
            or any(type(y) is not int or y not in (0, 1) for y in labels.values())):
        raise ValueError("coverage requires exact complete paired engine/class membership")
    by_engine = {engine: [0, 0] for engine in sorted(engines)}
    for (engine, _), label in labels.items():
        by_engine[engine][label] += 1
    counts = tuple(sum(counts[y] for counts in by_engine.values()) for y in (0, 1))
    breadth = tuple(sum(counts[y] > 0 for counts in by_engine.values()) for y in (0, 1))
    m = len(engines)
    return {
        "m": m, "rows": len(labels), "class_rows": counts, "class_engines": breadth,
        "per_engine": list(by_engine.items()), "short_engine_ids": [e for e, c in by_engine.items() if not c[0]],
        "influence": Fraction(2, m), "eta": eta,
        "pass": m >= minimum and Fraction(2, m) <= eta and len(labels) >= 2*m
        and min(counts) >= m and min(breadth) >= (m+1)//2,
    }


@dataclass(frozen=True)
class PilotReference:
    settings: ReplaySettings
    baseline = "fixed_age"
    monitor = None

    def run(self, risks):
        return _replay(risks.engine, _risk_stream(risks.values), self.settings, execution=self)


@dataclass(frozen=True)
class LocalRisks:
    engine: int
    values: tuple[float, ...]
    manifest_hash: str
    artifact: str

    @property
    def fingerprint(self):
        return identity(self)


def reference_configuration(settings):
    schema = settings["codec"]
    keys = ("engine_id", "cycle")
    codec = PacketCodec({kind: PacketSchema(schema[kind], keys + extra) for kind, extra in (
        ("risk_packet", ("risk",)), ("request", ()), ("reply", ("risk",)),
        ("alarm", ()), ("config", ("payload",)),
    )})
    sender = settings["sender"]
    plan = tuple(PilotReference(ReplaySettings(
        SenderSettings(rational(sender["delta"]), sender["silence"]),
        FixedAge(rational(spec["warn"]), sender["request_age"]), profile, codec,
        settings["budget"]["bytes_per_100"], settings["budget"]["cap"],
    )) for profile, spec in sorted(settings["profiles"].items()))
    signatures = ((Action.WAIT,), (Action.WAIT, Action.WARN), (Action.WAIT, Action.REQUEST), PRIORITY)
    grid = Grid(**{axis: tuple(cuts) for axis, cuts in settings["grid"].items()},
                profiles=tuple(sorted(settings["profiles"])), signatures=signatures)
    return plan, grid, Hierarchy.make(grid)


def trace_report(streams, reference, grid, hierarchy, losses, n_min):
    keyed = defaultdict(list)
    records, request_count = [], 0
    for risks in streams:
        observed = reference.run(risks)
        stream_hash = risks.fingerprint
        branches = tuple(branch_rows(risks, reference))
        required = {event.cycle: event for event in observed.decisions if event.stage == "monitor"}
        if not required or len(branches) != len(required) or set(row.cycle for row in branches) != set(required):
            raise ValueError("incomplete or duplicate feasible branch decisions")
        requests = []
        for row in branches:
            event = required[row.cycle]
            outcomes = dict(row.outcomes)
            if (row.state != event.observation or row.engine != risks.engine
                    or row.manifest_hash != risks.manifest_hash or row.stream_hash != stream_hash or row.reference is not event.decision.action
                    or set(outcomes) != set(event.observation.feasible)
                    or len(outcomes) != len(row.outcomes)
                    or outcomes[row.reference] != observed.outcome):
                raise ValueError("branch trace does not match the actual reference and feasible signature")
            cell = grid.classify(event.observation)
            if event.observation.balance > reference.settings.cap:
                raise ValueError("observation exceeds frozen burst")
            for region in hierarchy.path(cell):
                for action in cell.feasible:
                    keyed[region, row.reference, action].append((risks.engine, row.cycle))
            if Action.REQUEST in outcomes:
                paid, free = request_branches(risks, reference, row.cycle)
                post = lambda trace: next(d.observation for d in trace.decisions
                                          if d.cycle == row.cycle and d.stage == "post_reply")
                lhs, rhs = post(paid), post(free)
                shared = ("risk", "age", "risk_change", "last_delivery", "profile")
                if (paid.outcome != outcomes[Action.REQUEST] or lhs.risk != risks.values[row.cycle-1]
                        or any(getattr(lhs, field) != getattr(rhs, field) for field in shared)
                        or rhs.balance - lhs.balance != 24):
                    raise ValueError("paid/free request branches differ beyond the debit intervention")
                requests.append({"cycle": row.cycle, "paid": paid, "free": free,
                                 "debit_effect": losses[paid.outcome] - losses[free.outcome]})
        request_count += len(requests)
        records.append({"engine": risks.engine, "risk_stream": stream_hash, "reference": observed,
                        "loss": losses[observed.outcome], "branches": branches, "paid_free": requests,
                        "bytes_by_kind": observed.budget.by_kind, "bytes_by_direction": observed.budget.by_direction,
                        "bytes_per_100": Fraction(100*observed.budget.total, observed.trajectory_cycles)})
    distinct = {record["engine"] for record in records}
    if len(distinct) != len(streams) or len(distinct) < n_min:
        raise ValueError("incomplete prospective branch engine scope")
    support = []
    for (region, ref, action), keys in sorted(keyed.items()):
        engines = sorted({engine for engine, _ in keys})
        support.append({"region": region, "actual_reference": ref, "action": action,
                        "keys": sorted(keys), "engines": engines, "rows": len(keys),
                        "supported": action != ref and len(engines) >= n_min})
    family_count = sum(item["supported"] for item in support)
    return {"profile": reference.settings.profile, "codec": reference.settings.codec.fingerprint,
            "records": records, "cells": hierarchy.cells, "support": support, "family_count": family_count,
            "family_status": "observed" if family_count else "no_supported_comparison",
            "paid_free_status": "observed" if request_count else "no_feasible_request",
            "outcome_counts": {outcome: sum(r["reference"].outcome == outcome for r in records)
                               for outcome in OUTCOMES},
            "active_cycles": sum(r["reference"].observed_cycles for r in records),
            "trajectory_cycles": sum(r["reference"].trajectory_cycles for r in records)}


def _encode_tree(tree, node=0):
    left = int(tree.children_left[node])
    if left == -1:
        return ["leaf", float(tree.value[node, 0, 0])]
    return ["split", int(tree.feature[node]), float(tree.threshold[node]),
            _encode_tree(tree, left), _encode_tree(tree, int(tree.children_right[node]))]


def _predict_from_evidence(evaluate, predictor, training_labels, trees):
    """Evaluate the fitted numeric tree artifact without loading guest executable objects."""
    return _predict_from_prior(evaluate, predictor, sum(training_labels.values()) / len(training_labels), trees)


def _predict_from_prior(evaluate, predictor, prior, trees):
    settings = predictor["model"]
    features = build_features(evaluate, predictor["window"])
    vectors = features.to_numpy(dtype=np.float32)
    if type(trees) is not list or len(trees) != settings["n_estimators"] or not np.isfinite(vectors).all():
        raise ValueError("invalid fitted tree inventory or nonfinite features")
    eps = np.finfo(np.float64).eps
    link = LogitLink()
    raw = np.full(len(vectors), link.link(np.clip(prior, eps, 1-eps)), dtype=np.float64)

    def evaluate_tree(tree, positions, depth):
        if type(tree) is not list:
            raise ValueError("invalid fitted tree node")
        if (len(tree) == 2 and tree[0] == "leaf" and type(tree[1]) is float and math.isfinite(tree[1])):
            raw[positions] += settings["learning_rate"] * tree[1]
            return
        if not (len(tree) == 5 and tree[0] == "split" and depth < settings["max_depth"]
                and type(tree[1]) is int and 0 <= tree[1] < vectors.shape[1]
                and type(tree[2]) is float and math.isfinite(tree[2])):
            raise ValueError("invalid fitted tree split")
        _, feature, threshold, left, right = tree
        mask = vectors[positions, feature].astype(np.float64) <= threshold
        evaluate_tree(left, positions[mask], depth+1)
        evaluate_tree(right, positions[~mask], depth+1)

    positions = np.arange(len(raw))
    for tree in trees:
        evaluate_tree(tree, positions, 0)
    if not np.isfinite(raw).all():
        raise ValueError("nonfinite fitted margins")
    return pd.Series(link.inverse(raw), index=features.index, name="risk")


def _direct_fit(schedule, candidate, spec, rows, ends, settings, plans, grid, hierarchy, *, supplied=None):
    train = rows[rows["unit"].isin(spec.training)]
    evaluate = rows[rows["unit"].isin(spec.evaluation)]
    predictor = settings["predictor"]
    training_labels = labels_for(train, ends, predictor["horizon"])
    training = coverage(spec.training, training_labels, Fraction(2, len(spec.training)), len(spec.training))
    # Training breadth is descriptive. Only availability of both classes gates the fit.
    del training["pass"]
    if min(training["class_rows"]) == 0:
        return {"instance": spec, "training": training, "status": "FAILED_TRAINING_CLASS_AVAILABILITY"}
    by_engine = dict(training["per_engine"])
    comparator = mean(Fraction(by_engine[engine][1], sum(by_engine[engine])) for engine in spec.training)
    fit_scope = identity((schedule.fingerprint, candidate.size, spec))
    if supplied is None:
        manifest = SimpleNamespace(fingerprint=fit_scope, outer=schedule.outer)
        fitted = _fit(train, pd.Series({engine: ends[engine] for engine in spec.training}),
                      manifest, spec.instance, spec.evaluation, predictor["window"], predictor["model"])
        trees = [_encode_tree(stage[0].tree_) for stage in fitted._model.estimators_]
    else:
        trees = supplied["model"]
    predicted = _predict_from_evidence(evaluate, predictor, training_labels, trees)
    if supplied is None and not np.array_equal(predicted.to_numpy(), fitted.predict_risk(evaluate).to_numpy()):
        raise ValueError("portable numeric artifact does not reproduce the pinned predictor")
    lineage = PredictorLineage(fit_scope, schedule.outer.fold_id, spec.instance,
                               tuple(sorted(spec.training)), spec.evaluation, identity(trees))
    labels = labels_for(evaluate, ends, predictor["horizon"])
    keys = tuple(labels)
    risks = {(int(unit), int(cycle)): float(value) for (unit, cycle), value in predicted.items()}
    score = paired_brier(keys, labels, risks, comparator)
    rule = settings["coverage"]
    actual_coverage = coverage(spec.evaluation, labels, rational(rule["pilot_eta"]), rule["pilot_min_engines"])
    artifact = identity({"scope": fit_scope, "model": lineage.artifact_hash,
                         "training_keys": tuple(training_labels), "comparator": comparator,
                         "training_labels": tuple(training_labels.items()),
                         "runtime": schedule.config, "parameters": predictor})
    streams = tuple(LocalRisks(engine, _risk_stream(predicted.xs(engine, level="unit")),
                               fit_scope, artifact) for engine in spec.evaluation)
    bin_engines = defaultdict(set)
    for key in keys:
        bucket = bisect_right(grid.risk, Fraction(risks[key]))
        bin_engines[labels[key], bucket].add(key[0])
    bins = [{"class": y, "bin": b, "engines": sorted(bin_engines[y, b]),
             "meets_breadth": len(bin_engines[y, b]) >= rule["min_class_bin_engines"]}
            for y in (0, 1) for b in range(len(grid.risk)+1)]
    local = {"instance": spec, "training": training, "evaluation": actual_coverage,
            "training_keys": tuple(training_labels), "model": trees, "lineage": lineage,
            "artifact": artifact, "comparator": comparator, "paired_rows": [
                (key, labels[key], Fraction(risks[key])) for key in keys],
            "scores": score, "mean_model_brier": mean(e.model for e in score.engines),
            "mean_comparator_brier": mean(e.comparator for e in score.engines),
            "engine_contrasts": [(e.engine, e.difference) for e in score.engines],
            "mean_difference": score.difference, "dispersion": score.dispersion,
            "absolute_cil": abs(score.signed_cil), "class_bin_breadth": bins, "missing_rows": 0,
            "status": "PASS" if actual_coverage["pass"] and score.difference < 0 else "FAIL"}
    if supplied is not None and canonical(local) != canonical({
        name: value for name, value in supplied.items() if name != "reference_profiles"
    }):
        raise ValueError("fit, paired results or comparator differ from certified local evidence")
    reports = []
    for reference in plans:
        loss_vector = settings["profiles"][reference.settings.profile]["loss"]
        reports.append(trace_report(streams, reference, grid, hierarchy,
                                    dict(zip(OUTCOMES, loss_vector)), rule["min_branch_engines"]))
    return {**local, "reference_profiles": reports}


def _result(config, schedule, reserve, receipt, trust, *, supplied=None):
    from .s1_control import verify_receipt

    verify_schedule(config, schedule)
    request = verify_receipt(receipt, trust)
    if (type(reserve) is not CertifiedReservePackage or request.mode != config.mode
            or request.config != config.fingerprint or request.schedule != schedule.fingerprint
            or request.fold != schedule.outer.fold_id):
        raise PermissionError("pilot requires matching certified local reserve and consumed receipt")
    science = _science(config, schedule, request, reserve, supplied=supplied)
    return canonical({"schema": RESULT_SCHEMA, "scope": request.scope, "receipt": identity(receipt),
                      "scientific_hash": identity(science), "science": science})


def _science(config, schedule, request, reserve, *, supplied=None):
    """Pure scientific calculation after route-specific input validation."""
    settings = config.settings
    if sklearn.__version__ != settings["scikit_learn"]:
        raise RuntimeError("incorrect pinned scikit-learn version")
    rows, ends = reserve.local_rows(request, schedule)
    plans, grid, hierarchy = reference_configuration(settings)
    attempts, selected = [], None
    for index, candidate in enumerate(schedule.candidates):
        if selected is not None:
            attempts.append({"p": candidate.size, "status": "NOT_RUN_FIRST_ADMISSIBLE"})
            continue
        evidence = supplied["attempts"][index]["direct"] if supplied is not None else (None, None)
        if (type(evidence) not in (list, tuple) or len(evidence) != len(candidate.fits)
                or supplied is not None and not all(type(item) is dict for item in evidence)):
            raise ValueError("missing or malformed direct-fit evidence")
        direct = [_direct_fit(schedule, candidate, fit, rows, ends, settings, plans, grid, hierarchy,
                              supplied=item)
                  for fit, item in zip(candidate.fits, evidence)]
        m = len(candidate.shift.engines)
        eta = rational(settings["coverage"]["shift_eta"])
        planned = m >= candidate.shift.minimum_engines and Fraction(2, m) <= eta
        success = all(fit["status"] == "PASS" for fit in direct)
        if success and planned:
            selected = candidate.size
        contrasts = [item["mean_difference"] for item in direct if "mean_difference" in item]
        attempts.append({"p": candidate.size, "status": "PASS" if selected else "CANDIDATE_FAILED",
                         "a1a": "PASS" if success else "FAIL", "fit_contrast_range":
                         (max(contrasts)-min(contrasts) if len(contrasts) == len(direct) else None),
                         "shift_plan": identity(candidate.shift), "shift_count": m,
                         "shift_eta": eta, "shift_count_plan_met": planned,
                         "shift_actual_coverage": "NOT_APPLICABLE_S1", "direct": direct})
    return {"schema": RESULT_SCHEMA, "config": config.fingerprint, "schedule": schedule.fingerprint,
               "local_reserve": request.data, "attempts": attempts, "selected": selected,
               "s_plan": "PASS" if selected else "INCONCLUSIVE",
               "deferred": {key: {"status": "NOT_APPLICABLE_S1", "reason": reason}
                            for key, reason in DEFERRED.items()}, "optional_intervals": False}


def run_pilot(config, schedule, reserve, receipt, trust):
    return _result(config, schedule, reserve, receipt, trust)


@dataclass(frozen=True, init=False)
class ValidatedPilotResult:
    scope: str
    receipt: str
    result: str
    scientific: str
    config: str
    schedule: str
    reserve: str
    selected: int | None

    @property
    def seal_payload(self):
        return {"schema": RESULT_SCHEMA, **{field.name: getattr(self, field.name) for field in fields(self)}}


def validate_pilot_result(raw, config, schedule, reserve, receipt, trust):
    """Rebuild the complete report from bound input and safe numeric fit evidence."""
    result = parse(raw)
    if (type(result) is not dict or set(result) != {"schema", "scope", "receipt", "scientific_hash", "science"}
            or result["schema"] != RESULT_SCHEMA or type(result["science"]) is not dict):
        raise ValueError("malformed versioned pilot result")
    science = result["science"]
    if result["receipt"] != identity(receipt):
        raise PermissionError("result does not bind authorized scientific input and candidate inventory")
    _check_science_header(science, config, schedule, receipt["request"]["data"])
    try:
        expected = _result(config, schedule, reserve, receipt, trust, supplied=science)
    except (KeyError, TypeError, IndexError, OverflowError) as error:
        raise ValueError("malformed pilot evidence") from error
    if raw != expected:
        raise ValueError("result differs from validated local scientific evidence")
    value = object.__new__(ValidatedPilotResult)
    for field, item in zip(fields(value), (result["scope"], result["receipt"], sha(raw),
                          result["scientific_hash"], science["config"], science["schedule"],
                          science["local_reserve"], science["selected"])):
        object.__setattr__(value, field.name, item)
    return value


def _check_science_header(science, config, schedule, data):
    fixed_registry = {key: {"status": "NOT_APPLICABLE_S1", "reason": reason}
                      for key, reason in DEFERRED.items()}
    if (type(science) is not dict or science.get("deferred") != fixed_registry
            or science.get("config") != config.fingerprint or science.get("schedule") != schedule.fingerprint
            or science.get("local_reserve") != data or type(science.get("attempts")) is not list
            or len(science["attempts"]) != len(schedule.candidates)
            or not all(type(attempt) is dict for attempt in science["attempts"])):
        raise PermissionError("result does not bind authorized scientific input and candidate inventory")
