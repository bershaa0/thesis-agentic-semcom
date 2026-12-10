"""Role-local S2 replay and exact frozen registry reduction."""

from collections import Counter
from fractions import Fraction

from .access import mean
from .agent import Action
from .replay import _replay
from .s0_diagnostics import (
    Diagnostic, ValueScoreRow, distribution_pair, family_values, occupancy_pair,
    paired_request_losses, post_debit_choice, request_effect, request_values, value_validation,
)
from .s0_replay import completed_transactions, diagnostic_state
from .s1_pilot import LocalRisks
from .s1_scope import canonical, identity, rational, sha
from .s2_policy import loss_map, policies
from .s2_protected import a1c, admit_fold, infer_streams
from .s2_scope import PROTECTED_COHORT_SIZE, artifact_index, protected_cohort, protected_completion
from .scoring import Outcome, classify


def validate_replay(execution, run):
    budget = run.budget
    cap = execution.settings.cap
    observed = range(1, run.observed_cycles + 1)
    if (budget.initial != cap or tuple(r.cycle for r in budget.refills) != tuple(observed)
            or tuple(e.cycle for e in run.edge_decisions) != tuple(observed)
            or run.schema_fingerprint != execution.settings.codec.fingerprint
            or run.outcome is not classify(run.first_warning_cycle, run.trajectory_cycles)
            or (execution.baseline != "edge_alarm" and
                tuple(e.cycle for e in run.decisions if e.stage == "monitor") != tuple(observed))):
        raise ValueError("invalid or zero required replay, decision or scoring instrumentation")
    balance = Fraction(cap)
    messages = iter(budget.messages)
    packet = next(messages, None)
    for refill in budget.refills:
        accrued = min(Fraction(cap), balance + Fraction(execution.settings.rate, 100))
        if (refill.balance_before, refill.balance_after) != (balance, accrued):
            raise ValueError("invalid replay refill")
        balance = accrued
        while packet is not None and packet.packet.cycle == refill.cycle:
            debit = len(packet.encoded)
            if (packet.encoded != execution.settings.codec.encode(packet.packet)
                    or packet.balance_before != balance or packet.balance_after != balance - debit
                    or packet.balance_after < 0):
                raise ValueError("serialized application bytes or budget debit differ")
            balance = packet.balance_after
            packet = next(messages, None)
    alarms = tuple(e.packet.cycle for e in budget.messages if e.packet.kind == "alarm")
    if (packet is not None or balance != budget.balance or not run.observed_cycles
            or alarms != (() if run.first_warning_cycle is None else (run.first_warning_cycle,))
            or run.observed_cycles != (run.first_warning_cycle or run.trajectory_cycles)
            or any(event.decision.action not in event.observation.feasible for event in run.decisions)):
        raise ValueError("invalid final balance, alarm, feasibility or trajectory termination")


def replay_metrics(run, weights):
    complete = completed_transactions(run)
    return {
        "outcome": run.outcome, "warning-loss": weights[run.outcome],
        "timely": int(run.outcome is Outcome.TIMELY), "bytes": run.budget.total,
        "bytes-by-kind": run.budget.by_kind, "bytes-by-direction": run.budget.by_direction,
        "trajectory-cycles": run.trajectory_cycles, "active-cycles": run.observed_cycles,
        "bytes-per-100-full-cycles": Fraction(100 * run.budget.total, run.trajectory_cycles),
        "bootstrap": sum(event.delivery == "bootstrap" for event in run.edge_decisions),
        "push": sum(event.delivery in {"bootstrap", "push"} for event in run.edge_decisions),
        "request": len(complete), "reply": len(complete), "reset": len(complete),
        "alarm": int(run.first_warning_cycle is not None),
        "nonzero-decisions": len(run.decisions) or len(run.edge_decisions),
        "zero-decision-engines": False,
    }


def lookup_records(execution, run, tables):
    monitor = execution.monitor
    family = monitor.family
    result = []
    for event in run.decisions:
        if event.stage != "monitor":
            continue
        state = event.observation
        lookup = family.choose(state, rank_tolerance=monitor.ranking_tolerance, costs=monitor.immediate_costs)
        if (event.decision.action, event.decision.reason) != (lookup.action, lookup.status):
            raise ValueError("replay does not agree with the accepted B1 lookup")
        cell = family.grid.classify(state)
        ref = family.references[cell.profile].step(state).action
        support = []
        for level, parent in enumerate(family.hierarchy.path(cell)):
            if (parent, ref) in family.support:
                marker = tables.get((parent, ref))
                if marker is None:
                    marker = len(tables)
                    tables[parent, ref] = marker
                support.append((level, marker))
        chosen = None if lookup.parent is None else tables[lookup.parent, ref]
        result.append({"cycle": event.cycle, "cell": family.hierarchy.roots[cell], "reference": ref,
                       "lookup": {"action": lookup.action, "status": lookup.status, "level": lookup.level,
                                  "support_id": chosen},
                       "support": support, "feasible_deviation": len(cell.feasible) > 1})
    return result


def request_diagnostics(scope, execution, runs, weights):
    values, effects, transitions = {}, {}, {}
    rule = execution.settings.reference
    for engine, run in runs.items():
        values[engine], observed = [], []
        for event in run.decisions:
            if event.stage != "monitor":
                continue
            state = event.observation
            actions = state.feasible & {Action.WAIT, Action.WARN}
            shared = family_values(scope.deployment, state, state.feasible, weights)
            prior = {action: shared[action] for action in actions if action in shared}
            if not prior:
                prior = family_values(scope.deployment, state, actions, weights, allow_partial=True)
            paid = free = None
            if Action.REQUEST in shared:
                anchor = shared[Action.REQUEST]
                paid, free = paired_request_losses(anchor, {key: scope.paid_free[key] for key in anchor.population},
                                                   weights)
            reduced = request_values(state.feasible, prior, paid=paid, free=free)
            values[engine].append({"cycle": event.cycle, "feasible": state.feasible, "no_request": prior,
                                   "paid": paid, "free": free, "values": reduced})
        completed = completed_transactions(run)
        for key, before, post in completed:
            expected = diagnostic_state(before.observation, execution)
            if (expected.balance, expected.feasible) != (post.observation.balance, post.observation.feasible):
                raise ValueError("post-debit transaction loses exact balance or feasibility")
            action, reason = post_debit_choice(
                before.observation, post.observation, rule,
                lambda state, _ref, actions: family_values(scope.post_debit, state, actions, weights,
                                                           allow_partial=True),
                tolerance=execution.monitor.ranking_tolerance, costs=execution.costs,
            )
            observed.append((key, action, post.decision.action, reason))
        result = request_effect(tuple(key for key, _, _ in completed), observed)
        if "transitions" in result:
            result["transitions"] = [(before, after, n) for (before, after), n in
                                     sorted(result["transitions"].items())]
        effects[engine] = result
        transitions[engine] = observed
    n = sum(row["count"] for row in effects.values())
    counts = Counter(item[3] for rows in transitions.values() for item in rows)
    available = n - counts["missing_instrumentation"]
    changed = sum(before != after for rows in transitions.values() for _, before, after, _ in rows
                  if before is not None)
    summary = {"count": n, "available": available, "unavailable": n - available, "changed": changed,
               "counts": dict(counts), "coverage": Fraction(available, n) if n else None,
               "rate": Diagnostic(Fraction(changed, n)) if n and available == n else
               Diagnostic(None, "unresolved_actions" if n else "no_completed_transactions"),
               "complete_case": Diagnostic(Fraction(changed, available)) if available else
               Diagnostic(None, "no_available_actions" if n else "no_completed_transactions")}
    return values, effects, transitions, summary


def outcome_diagnostics(execution, scope, streams, runs, engines, settings):
    results = {}
    bins = tuple(Fraction(value) for value in settings.s1["grid"]["risk"])
    minimum = settings.s1["coverage"]["min_class_bin_engines"]
    for action in Action:
        records, decisions, reasons = {}, {}, {}
        branches = {}
        for engine, run in runs.items():
            events = [event for event in run.decisions if event.stage == "monitor"]
            feasible = [event for event in events if action in event.observation.feasible]
            decisions[engine] = len(events)
            records[engine], branches[engine] = [], []
            for event in feasible:
                forecast = scope.deployment.common_forecasts(event.observation, {action}).get(action)
                if forecast is None:
                    continue
                base = scope.comparators[action]
                if base is None:
                    raise ValueError("supported forecast without frozen comparator")
                branch = _replay(engine, streams[engine].values, execution.settings,
                                 intervention=(event.cycle, action), execution=execution)
                validate_replay(execution, branch)
                prefix = tuple(e for e in run.decisions if e.cycle < event.cycle)
                if (prefix != tuple(e for e in branch.decisions if e.cycle < event.cycle)
                        or branch.decisions[len(prefix)].observation != event.observation):
                    raise ValueError("counterfactual branch changed its actual replay prefix")
                records[engine].append(ValueScoreRow(event.cycle, branch.outcome, forecast.probabilities, base))
                branches[engine].append({"cycle": event.cycle, "support": forecast,
                                         "warning": branch.first_warning_cycle, "outcome": branch.outcome})
            if not records[engine]:
                reasons[engine] = "unsupported_forecast" if feasible else "infeasible_branch"
        measured = value_validation(required=engines, decisions=decisions, rows=records, zero_reasons=reasons,
                                    bins=bins, min_bin_engines=minimum)
        table = measured.pop("bin_table")
        measured["bins"] = [(outcome, b, record) for (outcome, b), record in table.items()]
        results[action] = (records, branches, measured, table)
    return results


def paired_outcomes(metrics, scope_key):
    stream, profile, rate, policy = scope_key
    actual = metrics[scope_key]
    peers = []
    for (other_stream, other_profile, other_rate, other_policy), rows in metrics.items():
        if other_stream != stream:
            continue
        if not (
            other_profile == profile and (other_rate == rate or
                                          (other_policy == "full" and policy != "full"))
            or other_profile != profile and other_rate == rate and other_policy == policy
        ):
            continue
        if set(rows) != set(actual):
            raise ValueError("incomplete paired policy cohort")
        peers.append({"profile": other_profile, "rate": other_rate, "policy": other_policy,
                      "engines": [(engine, row["outcome"], rows[engine]["outcome"],
                                   row["timely"] - rows[engine]["timely"],
                                   row["warning-loss"] - rows[engine]["warning-loss"],
                                   row["bytes"] - rows[engine]["bytes"]) for engine, row in actual.items()]})
    return peers


def group_value(key, grouped, pair, binary, metrics, distribution, lineage):
    name = key["metric"]
    if "policy" not in key:
        if name == "paired-predictor-lineage":
            return lineage
        if name in {"marginal-probability-distributions", "same-key-full-cf-comparison"}:
            return distribution
        return {
            "A1c-paired-binary-Brier": binary, "A1c-coverage": binary["coverage"],
            "A1c-structural-disposition": {"structure": "PASS", "a1c": binary["status"]},
        }[name]
    if key["stream"] == "p_cf/p_full":
        joined = pair[key["profile"], key["rate"], key["policy"]]
        return joined[name]
    index = tuple(key[k] for k in ("stream", "profile", "rate", "policy"))
    if name == "paired-outcomes":
        return paired_outcomes(metrics, index)
    if name in metrics[index][next(iter(metrics[index]))]:
        rows = {engine: values[name] for engine, values in metrics[index].items()}
        if name == "outcome":
            counts = {o.value: sum(x is o for x in rows.values()) for o in Outcome}
            return {"by_engine": rows, "counts": counts,
                    "rates": {k: Fraction(n, len(rows)) for k, n in counts.items()}}
        if name in {"timely", "warning-loss", "bytes", "bytes-per-100-full-cycles"}:
            return {"by_engine": rows, "equal_engine_mean": mean(rows.values())}
        return rows
    measured = grouped[index]
    if name in measured["lookup_reductions"]:
        return measured["lookup_reductions"][name]
    if key.get("action") == "REQUEST":
        values, effects, transitions, summary = measured["request"]
        if name in {"V0", "IB", "OC", "NV"}:
            return {engine: [(item["cycle"], item["values"][name]) for item in rows]
                    for engine, rows in values.items()}
        request_metrics = {"post-debit-effect": summary["rate"],
                           "complete-case-post-debit-effect": summary["complete_case"],
                           "R3-request-availability": {engine: [
                               (item["cycle"], {term: (value.value is not None, value.reason)
                                                for term, value in item["values"].items()})
                               for item in rows] for engine, rows in values.items()},
                           "R3-request-denominators": {"summary": summary, "by_engine": effects,
                                                       "transitions": transitions}}
        if name in request_metrics:
            return request_metrics[name]
    scored = measured["values"][Action(key["action"])]
    result, bins = scored[2:]
    if name in {"CE", "distinct-support-engines"}:
        row = bins[Outcome(key["class"]), key["bin"]]
        return (row["engines"] if name == "distinct-support-engines" else
                Diagnostic(abs(row["forecast"] - row["observed"])) if row["supported"] else
                Diagnostic(None, "empty_or_unsupported_bin"))
    if name == "CIL":
        primary, descriptive = result["cil"], result["cil_scored"]
        label = Outcome(key["class"])
        return {"required": Diagnostic(primary.value[label]) if primary.value is not None else primary,
                "scored_only": Diagnostic(descriptive.value[label]) if descriptive.value is not None else descriptive}
    if name in {"four-class-Brier-model", "four-class-Brier-OOF-comparator"}:
        column = int(name.endswith("comparator"))
        return {part: Diagnostic(result[field].value[column]) if result[field].value is not None else result[field]
                for part, field in (("required", "brier"), ("scored_only", "brier_scored"))}
    return {
        "supported-mass": {"required": result["C_mass"], "scored_only": result["C_mass_scored"],
                           "unsupported": result["unsupported_mass"]},
        **{field: result[field] for field in ("E_req", "E_score", "E_zero", "zero_reasons")},
        "zero-reasons": result["zero_reasons"],
        "value-required-cohort-coverage": {field: result[field] for field in
                                            ("E_req", "E_score", "E_zero", "coverage", "zero_reasons")},
    }[name]


def lookup_reductions(by_engine, family, tables):
    statuses = {engine: dict(Counter(row["lookup"]["status"] for row in rows))
                for engine, rows in by_engine.items()}
    unsupported, eligible_only = {}, {}
    for engine, rows in by_engine.items():
        count = statuses[engine].get("unsupported-reference-fallback", 0)
        unsupported[engine] = Fraction(count, len(rows))
        n = sum(row["feasible_deviation"] for row in rows)
        eligible_only[engine] = Fraction(count, n) if n else None

    def rates(values):
        defined = [x for x in values.values() if x is not None]
        return {"by_engine": values, "defined": len(defined),
                "equal_engine_mean": mean(defined) if defined else None,
                "maximum": max(defined) if defined else None}

    return {
        "support": {"family": family.fingerprint, "supported_contrasts": len(family.comparisons),
                    "supported_forecasts": len(family.forecasts), "strata": len(family.support),
                    "support_table": [(marker, parent, reference, family.support[parent, reference])
                                      for (parent, reference), marker in tables.items()],
                    "states": {engine: [(row["cell"], row["reference"], row["support"]) for row in rows]
                               for engine, rows in by_engine.items()}},
        "lookup-status": statuses,
        "pool-level": {engine: sorted(Counter(row["lookup"]["level"] for row in rows
                                              if row["lookup"]["level"] is not None).items())
                       for engine, rows in by_engine.items()},
        "unsupported-fallback": rates(unsupported),
        "eligible-unsupported-fallback": rates(eligible_only),
        "zero-support-engines": [engine for engine, rows in by_engine.items() if not any(
            row["lookup"]["status"] in {"exact-deviation", "pooled-deviation", "reference-no-improvement"} for row in rows)],
    }


def paired_states(execution, left, right, grid, engines, distribution):
    def states(runs):
        return {engine: [grid.classify(event.observation) for event in run.decisions if event.stage == "monitor"]
                for engine, run in runs.items()}

    def changes(runs):
        return {engine: [event.observation.risk_change for event in run.decisions
                         if event.observation.risk_change is not None] for engine, run in runs.items()}

    def counts(runs):
        return {engine: sorted(Counter(roots[cell] for cell in cells).items()) for engine, cells in runs.items()}

    a, b = states(left), states(right)
    cells = tuple(grid.cells())
    roots = {cell: i for i, cell in enumerate(cells)}
    occ = occupancy_pair(a, b, cells, required=engines)
    threshold = execution.settings.reference.warning_threshold
    i = next(i for i, row in enumerate(distribution["threshold_counts"]) if row[0] == threshold)
    return {
        "threshold-crossings": {"pooled": distribution["threshold_counts"][i],
                                "equal_engine": distribution["equal_engine_thresholds"][i]},
        "marginal-KS": {"pooled": distribution["ks"], "equal_engine": distribution["equal_engine_ks"]},
        "Wasserstein-1": {"pooled": distribution["wasserstein"], "equal_engine": distribution["equal_engine_wasserstein"]},
        "received-risk-change": {"p_cf": changes(left), "p_full": changes(right)},
        "full-cell-occupancy": {"cells": cells, "p_cf": counts(a), "p_full": counts(b),
                                "unlisted_cells": 0},
        "per-engine-TV": {engine: row[0] for engine, row in occ["by_engine"].items()},
        "per-engine-max-cell": {engine: row[1] for engine, row in occ["by_engine"].items()},
        "aggregate-TV": occ["aggregate"][0], "aggregate-max-cell": occ["aggregate"][1],
        "occupancy-reductions": occ,
    }


def protected_outputs(request, settings, plan, rows, endpoints, upstream):
    models, reference, scopes, required, pred_plan = admit_fold(upstream, request, settings, plan)
    streams = infer_streams(rows, endpoints, plan, settings, models, pred_plan)
    engines = plan.role_engines
    cohort = protected_cohort(plan, request.mode, PROTECTED_COHORT_SIZE)
    structural, reporting = protected_completion(cohort)
    binary = (a1c(streams["p_full"], endpoints, engines, rational(models[0]["binary_climatology"]), settings)
              if plan.role == "shift" else None)
    spec = settings.s2
    distribution = None
    if binary is not None:
        thresholds = tuple(sorted({ref.warning_threshold for ref in next(iter(scopes.values())).deployment.references.values()}))
        distribution = distribution_pair(streams["p_cf"], streams["p_full"], thresholds)
    lineage = {"manifest": request.a1b_manifest, "endpoints": endpoints, "assignment": plan.assignment,
               "full_artifact": sha(upstream["full-model.json"]), "full_fit_receipt": models[0]["fit_receipt"],
               "inner_artifacts": [sha(upstream[f"inner{i}-model.json"]) for i in range(2)] if binary else [],
               "inner_fit_receipts": [item["fit_receipt"] for item in models[1:]] if binary else [],
               "climatology": rational(models[0]["binary_climatology"]),
               "n_engines": len(engines), "n_rows": len(streams["p_full"])}
    expected_groups = tuple(dict.fromkeys(tuple(key[k] for k in ("stream", "profile", "rate", "policy"))
                                         for key in required if key["metric"] == "outcome"))
    metrics, group_runs, details, diagnostic = {}, {}, {}, {}
    risk_inputs = {
        stream: {engine: LocalRisks(engine, tuple(float(v) for (e, _), v in mapped.items() if e == engine),
                                    request.a1b_manifest, identity((engine, stream, upstream_id)))
                 for engine in engines}
        for stream, mapped in streams.items() for upstream_id in (request.upstream_manifest,)
    }
    for key in expected_groups:
        stream, profile, rate, policy = key
        weights = loss_map(settings, profile)
        if policy == "full":
            if rate != spec["budget"]["full_bytes_per_100"]:
                raise ValueError("full reporting is a distinct rate")
            scope = scopes[profile, spec["budget"]["matched_bytes_per_100"][0]]
            matched = spec["budget"]["matched_bytes_per_100"][0]
        else:
            scope = scopes[profile, rate]
            matched = rate
        execution = policies(settings, profile, scope.deployment.references[profile].warning_threshold,
                             matched, scope.deployment, reference=reference)[policy]
        scoped_risks = risk_inputs[stream]
        runs = {e: execution.run(risk) for e, risk in scoped_risks.items()}
        for run in runs.values():
            validate_replay(execution, run)
        group_runs[key] = (execution, runs)
        metrics[key] = {engine: replay_metrics(run, weights) for engine, run in runs.items()}
        if policy == "decision_aware":
            tables = {}
            lookups = {engine: lookup_records(execution, run, tables) for engine, run in runs.items()}
            requests = request_diagnostics(scope, execution, runs, weights)
            values = outcome_diagnostics(execution, scope, scoped_risks, runs, engines, settings) if binary else {}
            details[key] = {"lookup_reductions": lookup_reductions(lookups, scope.deployment, tables),
                            "request": requests, "values": values}
            diagnostic[key] = {"lookup": lookups, "request_values": requests[0], "request_effect": requests[1:],
                               "four_outcome": {action: value[:3] for action, value in values.items()}}
    count = sum(len(runs) for _, runs in group_runs.values())
    if count != plan.inventory:
        raise ValueError("declared protected replay inventory differs")
    pair = {}
    if binary:
        for profile, rate in scopes:
            for policy in ("fixed_age", "decision_aware"):
                execution, left = group_runs["p_cf", profile, rate, policy]
                _, right = group_runs["p_full", profile, rate, policy]
                pair[profile, rate, policy] = paired_states(execution, left, right,
                    scopes[profile, rate].deployment.grid, engines, distribution)
    reports = [{"key": key, "value": group_value(key, details, pair, binary, metrics, distribution, lineage)}
               for key in required]
    files = {
        "protected-plan.json": canonical({"schema": "s2-c-protected-plan-evidence-v1", "scope": request.scope,
                                          "plan": plan, "cohort": cohort, "freeze": request.freeze, "prereg": request.prereg,
                                          "upstream": artifact_index(upstream), "report_keys": required}),
        "probability-streams.json": canonical({"schema": "s2-c-protected-streams-v1", "lineage": lineage,
            "streams": {stream: [(engine, cycle, value) for (engine, cycle), value in record.items()]
                        for stream, record in streams.items()}}),
        "replay-evidence.json": canonical({"schema": "s2-c-protected-replay-v1", "groups": [
            {"key": key, "runs": runs, "metrics": metrics[key]} for key, (_, runs) in group_runs.items()]}),
        "diagnostic-evidence.json": canonical({"schema": "s2-c-protected-diagnostics-v1",
            "groups": list(diagnostic.items()), "paired_states": list(pair.items()), "a1c": binary,
            "distribution": distribution}),
        "reporting-results.json": canonical({"schema": "s2-c-protected-report-v1", "cohort": cohort, "records": reports}),
    }
    files["protected-result.json"] = canonical({
        "schema": "s2-c-protected-result-v1", "fold": request.fold, "stage": request.stage,
        "role": request.role, "scope": request.scope, "code": request.code, "runtime": request.runtime,
        "historical_source": request.historical_source, "historical_runtime": request.historical_runtime,
        "artifacts": artifact_index(files), "cohort": cohort, "structural": structural, "reporting": reporting,
        "a1c": binary, "inventory": count, "fit_count": 0,
    })
    return files
