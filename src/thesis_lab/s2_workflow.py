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


# Compound required reports map to existing scientific definitions. These are
# schemas for a future release, not measured reports or assigned availability.
REPORT_FIELDS = {
    "paired-predictor-lineage": ("full_artifact", "inner_artifact", "inner_index", "fit_receipts",
                                "fold_manifest", "exact_common_eligible_keys", "n_engines", "n_rows"),
    "marginal-probability-distributions": ("by_engine", "pooled", "equal_engine_marginals"),
    "same-key-full-cf-comparison": ("common_keys", "by_engine_mean_absolute_difference",
                                    "equal_engine_mean_absolute_difference"),
    "threshold-crossings": ("selected_threshold", "per_engine", "pooled_counts", "equal_engine_rates"),
    "A1c-paired-binary-Brier": ("paired_full_climatology_keys", "per_engine_contrasts", "equal_engine_mean"),
    "A1c-coverage": ("expected_engines", "observed_engines", "eligible_rows", "rows_by_class",
                     "engines_by_class", "complete_keys", "influence", "coverage_disposition"),
    "A1c-structural-disposition": ("manifest_provenance", "role_access", "causal_artifacts", "a1_complete",
                                   "required_replays", "valid_b1_matching", "fixed_continuation",
                                   "event_score_bytes", "one_use_ledger", "disposition"),
    "B1-family-support": ("exact_and_parent_paths", "family_sizes", "actual_reference", "feasible_signature",
                          "matched_engines", "matched_rows", "omitted_rows", "per_engine_contrasts", "W",
                          "eligibility"),
    "lookup-status": ("exact-deviation", "pooled-deviation", "reference-no-improvement",
                      "unsupported-reference-fallback", "no-feasible-deviation", "rates"),
    "eligible-unsupported-fallback": ("exact_level", "pool_level", "all_decisions", "eligible_decisions",
                                      "eligible_fallback", "equal_engine_mean", "equal_engine_max"),
    "zero-decision-engines": ("required_engines", "zero_engines", "structural_disposition"),
    "zero-support-engines": ("required_engines", "zero_engines", "availability_reason"),
    "R3-request-availability": ("feasible_no_request_actions", "parent", "actual_reference",
                               "feasible_signature", "common_action_support", "availability_by_term",
                               "partial_V0", "signed_OC", "common_population_identity"),
    "R3-request-denominators": ("all_completed_transactions", "available_count", "full", "partial",
                                "threshold_fallback", "missing_instrumentation", "action_transitions",
                                "coverage", "full_rate", "complete_case_rate", "availability_reason"),
    "value-required-cohort-coverage": ("E_req", "E_score", "E_zero", "zero_reasons", "supported_mass",
                                       "scored_only_descriptive_mass", "same_supported_keys"),
    "occupancy-reductions": ("all_cells_including_zero", "per_engine_TV", "per_engine_max_cell",
                             "equal_engine_mean", "max", "aggregate_TV", "aggregate_max_cell"),
}


def _report_thresholds(selected, spec):
    return [{"profile": profile, "policy": policy, "threshold":
             spec["edge_alarm_threshold"] if policy == "edge_alarm" else selected["thresholds"][profile],
             "streams": ["p_full", "p_cf"],
             "rates": ([spec["budget"]["full_bytes_per_100"]] if policy == "full"
                       else spec["budget"]["matched_bytes_per_100"]),
             "postreply": policy in {"fixed_age", "decision_aware"}}
            for profile, policy in product(spec["profiles"], spec["baseline_policies"])]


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
                            "push", "request", "reply", "reset", "alarm", "paired-outcomes", "nonzero-decisions",
                            "zero-decision-engines"]
            if policy == "decision_aware":
                metric_names += ["support", "lookup-status", "pool-level", "unsupported-fallback",
                                 "eligible-unsupported-fallback", "zero-support-engines"]
                for metric in ("V0", "IB", "OC", "NV", "post-debit-effect", "complete-case-post-debit-effect",
                               "R3-request-availability", "R3-request-denominators"):
                    groups.append({**common, "metric": metric, "action": "REQUEST"})
            groups.extend({**common, "metric": metric} for metric in metric_names)
    for profile, rate in product(profiles, matched):
        scope = {"fold": plan.fold, "rate": rate, "profile": profile, "role": "shift",
                 "cohort": "all-required-role-engines"}
        for policy in ("fixed_age", "decision_aware"):
            groups.extend({**scope, "stream": "p_cf/p_full", "policy": policy, "metric": metric}
                          for metric in ("threshold-crossings", "marginal-KS", "Wasserstein-1",
                                         "received-risk-change", "full-cell-occupancy", "per-engine-TV",
                                         "per-engine-max-cell", "aggregate-TV", "aggregate-max-cell",
                                         "occupancy-reductions"))
        for stream, action in product(("p_cf", "p_full"), Action):
            common = {**scope, "stream": stream, "policy": "decision_aware", "action": action.value}
            groups.extend({**common, "metric": metric} for metric in (
                "four-class-Brier-model", "four-class-Brier-OOF-comparator", "supported-mass",
                "E_req", "E_score", "E_zero", "zero-reasons", "value-required-cohort-coverage"))
            for outcome in Outcome:
                groups.append({**common, "metric": "CIL", "class": outcome.value})
                for bin_index in range(5):
                    groups.extend({**common, "metric": metric, "class": outcome.value, "bin": bin_index}
                                  for metric in ("CE", "distinct-support-engines"))
    paired = {"fold": plan.fold, "role": "shift", "stream": "p_cf/p_full",
              "cohort": "all-required-role-engines"}
    groups.extend({**paired, "metric": metric} for metric in (
        "paired-predictor-lineage", "marginal-probability-distributions", "same-key-full-cf-comparison"))
    groups.extend({**paired, "stream": "p_full", "metric": metric} for metric in (
        "A1c-paired-binary-Brier", "A1c-coverage", "A1c-structural-disposition"))
    groups.extend({"fold": plan.fold, "role": "pred", "stream": "OOF", "rate": rate, "profile": profile,
                   "cohort": "all-required-prediction-engines", "metric": "B1-family-support"}
                  for profile, rate in product(profiles, matched))
    if len({identity(key) for key in groups}) != len(groups):
        raise ValueError("duplicate mandatory reporting key")
    return {
        "schema": "s2-c-reporting-registry-v2", "selection": identity(selected),
        "keys": groups, "compound_metrics": REPORT_FIELDS,
        "cohorts": {
            "pred": {"size": 40, "engines": sorted(plan.predictor), "keys": "certified-local-OOF"},
            "shift": {"size": 20, "plan": plan.protected_plan, "keys": "deferred-until-authorized-release"},
            "test": {"size": 20, "plan": plan.protected_plan, "keys": "deferred-until-authorized-release"},
        },
        "applicability": {
            "shift": {"primary": "p_full", "secondary": "p_cf", "pair": "same-engine-cycle-keys"},
            "test": {"primary": "p_full", "aggregation": "one-contribution-per-engine-configuration"},
            "A1c": {"stream": "p_full", "role": "shift", "folds_required": 5,
                    "rule": "all-five-strict-negative-with-coverage-and-structural-validity"},
            "branch_support": {"role": "pred", "stream": "OOF", "source": "estimator-families.json"},
            "requests": {"policy": "decision_aware", "denominator": "all-completed-transactions"},
            "availability": {
                "unsupported": "report exact reason, coverage and scored-only descriptive mass",
                "zero_required_decisions": "structural-stop",
                "empty_supported_bin": "CE undefined",
                "zero_completed_transactions": "not-applicable",
                "unavailable_completed_action": "full rate unresolved, complete cases separately",
                "corrupt_or_missing_instrumentation": "structural-stop",
            },
        },
        "threshold_bindings": _report_thresholds(selected, spec),
        "protected_plan": plan.protected_plan, "optional_intervals": False,
    }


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
