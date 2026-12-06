"""Automatic local threshold selection, OOF-only construction and immutable freeze."""

from fractions import Fraction
from itertools import product

from .access import mean
from .agent import Action
from .s1_pilot import LocalRisks, reference_configuration
from .s1_scope import canonical, identity, parse, rational, sha
from .s1_trusted import exact_fields
from .s2_policy import final_families, loss_map, policies
from .s2_predictor import PRED_FILES, predict, verify_oof
from .s2_scope import artifact_index
from .scoring import Outcome

TUNE_FILES = ("tune-plan.json", "tune-streams.json", "candidate-measurements.json",
              "selected-thresholds.json", "reference-plans.json", "branch-evidence.json",
              "estimator-families.json", "policy-config.json", "reporting-registry.json", "frozen-fold.json")


def candidate_measurements(request, settings, plan, streams):
    plan.verify(request, settings)
    if request.role != "tune" or tuple(stream["engine"] for stream in streams) != tuple(sorted(plan.role_engines)):
        raise PermissionError("tune requires all 20 exact local engine streams")
    grid = settings.s2
    reference, _, _ = reference_configuration(settings.s1)
    results = []
    for profile in ("A", "B"):
        for option, candidate in enumerate(grid["profiles"][profile]["thresholds"]):
            tau = rational(candidate)
            adapter = policies(settings, profile, tau, grid["budget"]["tune_bytes_per_100"],
                               reference=reference)["fixed_age"]
            weights = loss_map(settings, profile)
            for stream in streams:
                values = tuple(float(rational(x)) for x in stream["risks"])
                if (not values or len(values) != stream["endpoint"]
                        or stream["keys"] != [[stream["engine"], t] for t in range(1, len(values)+1)]):
                    raise ValueError("invalid or incomplete tune stream")
                risk = LocalRisks(stream["engine"], values, request.a1b_manifest, identity(stream))
                trace = adapter.run(risk)
                if not trace.decisions or trace.budget.total != sum(trace.budget.by_kind.values()):
                    raise ValueError("nonzero valid reference decision trace required")
                results.append({"engine": risk.engine, "profile": profile, "option": option,
                                "threshold": candidate, "stream": risk.artifact, "outcome": trace.outcome,
                                "loss": weights[trace.outcome], "bytes": trace.budget.total, "trace": trace})
    return results


def _selection(settings, plan, measurements):
    rows = measurements["rows"]
    expected = list(product(("A", "B"), range(2), sorted(plan.role_engines)))
    actual = [(row["profile"], row["option"], row["engine"]) for row in rows]
    if expected != actual:
        raise ValueError("missing, duplicated or unordered tune candidate rows")
    thresholds, reductions = {}, []
    for profile in ("A", "B"):
        weights = loss_map(settings, profile)
        candidates = settings.s2["profiles"][profile]["thresholds"]
        scores = []
        for option in range(2):
            subset = [r for r in rows if (r["profile"], r["option"]) == (profile, option)]
            if any(row["threshold"] != candidates[option] or row["loss"] != weights[Outcome(row["outcome"])]
                   for row in subset):
                raise ValueError("candidate outcome, loss or threshold mismatches the frozen grid")
            scores.append(mean(row["loss"] for row in subset))
        winner = min(range(2), key=lambda k: (scores[k], k))
        thresholds[profile] = candidates[winner]
        reductions.append({"profile": profile, "means": scores, "winner": winner,
                           "reason": "first-exact-tie" if scores[0] == scores[1] else "minimum-exact-loss"})
    return {"schema": "s2-c-selected-thresholds-v1", "plan": measurements["plan"],
            "measurements": identity(measurements), "thresholds": thresholds, "reductions": reductions}


def reporting_registry(plan, settings, selected):
    spec = settings.s2
    profiles = tuple(spec["profiles"])
    matched = tuple(spec["budget"]["matched_bytes_per_100"])
    groups = []
    for role, stream, profile, policy in product(
        ("shift", "test"), ("p_full", "p_cf"), profiles, spec["baseline_policies"],
    ):
        if role == "test" and stream == "p_cf":
            continue
        for rate in ((spec["budget"]["full_bytes_per_100"],) if policy == "full" else matched):
            common = {"fold": plan.fold, "rate": rate, "profile": profile, "policy": policy,
                      "stream": stream, "role": role, "cohort": "all-required-role-engines"}
            metric_names = ["outcome", "warning-loss", "timely", "bytes", "bytes-by-kind", "bytes-by-direction",
                            "trajectory-cycles", "active-cycles", "bytes-per-100-full-cycles", "bootstrap",
                            "push", "request", "reply", "reset", "alarm", "paired-outcomes", "nonzero-decisions"]
            if policy == "decision_aware":
                metric_names += ["support", "lookup-status", "pool-level", "unsupported-fallback",
                                 "eligible-unsupported-fallback", "zero-support-engines"]
                for metric in ("V0", "IB", "OC", "NV", "post-debit-effect", "complete-case-post-debit-effect"):
                    groups.append({**common, "metric": metric, "action": "REQUEST"})
            groups.extend({**common, "metric": metric} for metric in metric_names)
    for profile, rate in product(profiles, matched):
        scope = {"fold": plan.fold, "rate": rate, "profile": profile, "role": "shift",
                 "cohort": "all-required-role-engines"}
        for policy in ("fixed_age", "decision_aware"):
            groups.extend({**scope, "stream": "p_cf/p_full", "policy": policy, "metric": metric}
                          for metric in ("threshold-crossings", "marginal-KS", "Wasserstein-1",
                                         "received-risk-change", "full-cell-occupancy", "per-engine-TV",
                                         "per-engine-max-cell", "aggregate-TV", "aggregate-max-cell"))
        for stream, action in product(("p_cf", "p_full"), Action):
            common = {**scope, "stream": stream, "policy": "decision_aware", "action": action.value}
            groups.extend({**common, "metric": metric} for metric in (
                "four-class-Brier-model", "four-class-Brier-OOF-comparator", "supported-mass",
                "E_req", "E_score", "E_zero", "zero-reasons"))
            for outcome in Outcome:
                groups.append({**common, "metric": "CIL", "class": outcome.value})
                for bin_index in range(5):
                    groups.extend({**common, "metric": metric, "class": outcome.value, "bin": bin_index}
                                  for metric in ("CE", "distinct-support-engines"))
    groups.append({"fold": plan.fold, "role": "shift", "stream": "p_full", "metric": "A1c-paired-binary-Brier",
                   "cohort": "all-required-role-engines"})
    if len({identity(key) for key in groups}) != len(groups):
        raise ValueError("duplicate mandatory reporting key")
    return {"schema": "s2-c-reporting-registry-v1", "selection": identity(selected),
            "keys": groups, "required_cohort_size": {"shift": 20, "test": 20},
            "availability": "retain required cohort, scoring subset and exact zero reasons",
            "protected_plan": plan.protected_plan, "optional_intervals": False}


def _local_tune_identity(request):
    """Use only the fold-local scientific inputs, without aggregate release evidence."""
    return identity({
        "fold": request.fold, "stage": request.stage, "role": request.role,
        "mode": request.mode, "manifest": request.a1b_manifest, "data": request.data,
        "plan": request.plan, "settings": request.config, "code": request.code,
        "runtime": request.runtime,
    })


def build_tune_outputs(request, settings, plan, rows, endpoints, pred_request, pred_plan, pred_files):
    plan.verify(request, settings)
    if (request.role != "tune" or pred_request.role != "pred" or set(pred_files) != set(PRED_FILES)
            or (request.fold, request.mode, request.a1b_confirmation, request.a1b_manifest,
                request.config, request.code, request.runtime)
            != (pred_request.fold, pred_request.mode, pred_request.a1b_confirmation, pred_request.a1b_manifest,
                pred_request.config, pred_request.code, pred_request.runtime)
            or request.parent_scope != pred_request.scope or plan.predictor != pred_plan.predictor
            or plan.protected_plan != pred_plan.protected_plan):
        raise PermissionError("TUNE requires a bound own-fold PRED input and no raw or protected rows")
    models, oof = verify_oof(pred_files, pred_request, settings, pred_plan)
    expected = sorted(plan.role_engines)
    risk = predict(models[0], rows, settings)
    if sorted(endpoints) != expected or sorted(set(risk.index.get_level_values("unit"))) != expected:
        raise ValueError("unexpected TUNE engine scope")
    tune_streams = []
    for engine in expected:
        local = risk.xs(engine, level="unit")
        tune_streams.append({"engine": engine, "endpoint": endpoints[engine],
                             "keys": [[engine, int(cycle)] for cycle in local.index],
                             "risks": [parse(canonical(Fraction(float(x)))) for x in local]})
    tune_plan = {"schema": "s2-c-tune-plan-v1", "fold": request.fold, "data": request.data,
                 "engines": expected, "source": _local_tune_identity(request), "local_plan": request.plan,
                 "model": sha(pred_files["full-model.json"]), "upstream": identity(artifact_index(pred_files)),
                 "oof": sha(pred_files["oof-replay.json"]), "settings": settings.fingerprint,
                 "profiles": settings.s2["profiles"], "sender": settings.s1["sender"],
                 "codec": settings.s1["codec"], "budget": settings.s2["budget"], "rules": settings.s2["tuning"]}
    measurements = {"schema": "s2-c-candidate-measurements-v1", "plan": identity(tune_plan),
                    "streams": identity(tune_streams), "rows": candidate_measurements(request, settings, plan, tune_streams)}
    selection = _selection(settings, plan, measurements)
    branch_plans, branches, families = final_families(settings, request, plan, oof["streams"], selection)
    config = {"schema": "s2-c-selected-policy-config-v1", "selection": identity(selection),
              "thresholds": selection["thresholds"], "reference_plans": identity(branch_plans),
              "settings": settings.fingerprint, "baseline_policies": settings.s2["baseline_policies"],
              "edge_alarm_threshold": settings.s2["edge_alarm_threshold"], "budget": settings.s2["budget"],
              "periodic": settings.s2["periodic"], "codec": settings.s1["codec"], "sender": settings.s1["sender"],
              "postreply": "selected-threshold-once-or-wait", "timely": [5, 30]}
    output = dict(zip(TUNE_FILES[:-1], map(canonical, [
        tune_plan, {"schema": "s2-c-tune-streams-v1", "plan": identity(tune_plan), "streams": tune_streams},
        measurements, selection, branch_plans,
        {"schema": "s2-c-branch-evidence-v1", "reference_plans": identity(branch_plans), "scopes": branches},
        {"schema": "s2-c-estimator-families-v1", "reference_plans": identity(branch_plans), "scopes": families},
        config, reporting_registry(plan, settings, selection),
    ])))
    output["frozen-fold.json"] = canonical({"schema": "s2-c-frozen-fold-v1", "fold": request.fold,
        "local_release": _local_tune_identity(request), "upstream": artifact_index(pred_files),
        "data": request.data, "selection": identity(selection), "config": identity(config),
        "protected_plan": plan.protected_plan, "code": request.code, "runtime": request.runtime,
        "artifacts": artifact_index(output)})
    return output


def verify_tune_outputs(files, *args):
    if set(files) != set(TUNE_FILES) or build_tune_outputs(*args) != files:
        raise ValueError("TUNE artifact differs from deterministic no-fit reconstruction")
    return files
