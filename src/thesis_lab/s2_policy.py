"""Role-derived replay, selected-threshold policies and final OOF families."""

from dataclasses import dataclass
from fractions import Fraction
from types import SimpleNamespace

from .access import exact
from .agent import Action
from .b1 import BranchRow, DecisionAware, summarize_branch_rows
from .policies import FixedAge
from .replay import _replay, _risk_stream
from .s0_diagnostics import outcome_climatology, replay_metrics
from .s0_replay import diagnostic_state
from .s1_pilot import LocalRisks, reference_configuration
from .s1_scope import identity, rational
from .scoring import Outcome


@dataclass(frozen=True)
class Policy:
    settings: object
    baseline: str
    period: int | None = None
    edge_threshold: Fraction | None = None
    monitor: DecisionAware | None = None

    @property
    def costs(self):
        codec = self.settings.codec
        return {Action.WAIT: 0, Action.WARN: codec.size("alarm"),
                Action.REQUEST: codec.size("request") + codec.size("reply")}

    def run(self, risks):
        return _replay(risks.engine, _risk_stream(risks.values), self.settings, execution=self)


def policies(settings, profile, threshold, rate, family=None, *, reference=None):
    spec = settings.s2
    coverage = spec["budget"]
    if (profile not in spec["profiles"]
            or threshold not in tuple(map(rational, spec["profiles"][profile]["thresholds"]))
            or rate not in coverage["matched_bytes_per_100"]):
        raise ValueError("policy plan has an unapproved profile, threshold or constrained rate")
    if reference is None:
        reference, _, _ = reference_configuration(settings.s1)
    reference = next(item.settings for item in reference if item.settings.profile == profile)
    base = type(reference)(reference.sender, FixedAge(threshold, reference.reference.request_age),
                           profile, reference.codec, rate, coverage["cap"])
    adapters = {"fixed_age": Policy(base, "fixed_age"),
                "periodic": Policy(base, "periodic", period=spec["periodic"]["period"]),
                "event": Policy(base, "event"),
                "edge_alarm": Policy(base, "edge_alarm", edge_threshold=rational(spec["edge_alarm_threshold"])),
                "full": Policy(type(base)(base.sender, base.reference, profile, base.codec,
                                         coverage["full_bytes_per_100"], base.cap), "full", period=1)}
    if family is not None:
        if family.references.get(profile) != base.reference:
            raise PermissionError("learned policy must bind the same selected threshold and reference")
        adapters["decision_aware"] = Policy(
            base, "decision_aware", monitor=DecisionAware(family, "0", adapters["fixed_age"].costs))
    return adapters


def loss_map(settings, profile):
    return dict(zip(Outcome, settings.s2["profiles"][profile]["loss"]))


def _reference_rows(risks, policy, run, manifest):
    rows, diagnostic, paid_free = [], [], []
    for event in run.decisions:
        if event.stage != "monitor":
            continue
        def fork(action, **kwargs):
            return _replay(risks.engine, risks.values, policy.settings, intervention=(event.cycle, action),
                           execution=policy, **kwargs)

        branches = {a: (run if a is event.decision.action else fork(a)) for a in Action
                    if a in event.observation.feasible}
        rows.append(BranchRow(risks.engine, event.cycle, event.observation, event.decision.action,
                              tuple((a, result.outcome) for a, result in branches.items()),
                              manifest, risks.fingerprint))
        if Action.REQUEST in branches:
            paid = branches[Action.REQUEST]
            free = fork(Action.REQUEST, free_cycle=event.cycle)
            paid_free.append({"engine": risks.engine, "cycle": event.cycle, "risk": exact(risks.values[event.cycle-1]),
                              "paid": paid.outcome, "free": free.outcome,
                              "debit": policy.costs[Action.REQUEST],
                              "paid_bytes": paid.budget.total, "free_bytes": free.budget.total})
            state = diagnostic_state(event.observation, policy)
            targets = tuple((action, fork(action, diagnostic_debit=True).outcome)
                            for action in Action if action in state.feasible)
            diagnostic.append(BranchRow(risks.engine, event.cycle, state, policy.settings.reference.step(state).action,
                                        targets, manifest, risks.fingerprint))
    if not rows:
        raise ValueError("required OOF reference trace contains zero decisions")
    return rows, diagnostic, paid_free


def _family_json(family):
    return {
        "identity": family.fingerprint,
        "contrasts": [(key, contrast, contrast.average, contrast.worst, contrast.eligible)
                      for key, contrast in sorted(family.comparisons.items())],
        "forecasts": sorted(family.forecasts.items()),
        "support": sorted(family.support.items()),
    }


def final_families(settings, request, plan, streams, selected):
    if request.role != "tune" or tuple(stream["engine"] for stream in streams) != tuple(sorted(plan.predictor)):
        raise PermissionError("final families require all certified local OOF engines after selection")
    reference, grid, hierarchy = reference_configuration(settings.s1)
    # The common hierarchy is large. Store each full path once for all scoped families.
    selected_config = identity((request.config, request.a1b_manifest, selected["thresholds"]))
    plans = {"schema": "s2-c-reference-plans-v1", "selected_config": selected_config,
             "grid": grid, "cells": hierarchy.cells, "paths": hierarchy.paths, "references": []}
    evidence, families = [], []
    for profile in ("A", "B"):
        threshold = rational(selected["thresholds"][profile])
        losses = loss_map(settings, profile)
        for rate in settings.s2["budget"]["matched_bytes_per_100"]:
            adapter = policies(settings, profile, threshold, rate, reference=reference)["fixed_age"]
            scope = {"profile": profile, "threshold": threshold, "rate": rate, "cap": adapter.settings.cap,
                     "codec": adapter.settings.codec.fingerprint, "selected_config": selected_config,
                     "sender": adapter.settings.sender, "request_age": adapter.settings.reference.request_age}
            reference_id = identity(scope)
            plans["references"].append({**scope, "identity": reference_id})
            rows, diagnostic, paid_free, traces, required = [], [], [], [], []
            for stream in streams:
                risks = LocalRisks(stream["engine"], tuple(float(rational(x)) for x in stream["risks"]),
                                   request.a1b_manifest, identity(stream))
                run = adapter.run(risks)
                required.extend((risks.engine, event.cycle, profile) for event in run.decisions
                                if event.stage == "monitor")
                branch, diagnostic_branch, pairs = _reference_rows(risks, adapter, run, request.a1b_manifest)
                rows.extend(branch)
                diagnostic.extend(diagnostic_branch)
                paid_free.extend(pairs)
                traces.append((risks.engine, {**replay_metrics(run, losses),
                    "warning_cycle": run.first_warning_cycle, "active_cycles": run.observed_cycles,
                    "trajectory_cycles": run.trajectory_cycles,
                    "bytes_per_100_full_cycles": Fraction(100*run.budget.total, run.trajectory_cycles)}))
            manifest = SimpleNamespace(fingerprint=request.a1b_manifest, roles=SimpleNamespace(
                pred=plan.predictor, outer=SimpleNamespace(fold_id=request.fold)))
            refs = {p: FixedAge(rational(selected["thresholds"][p]), adapter.settings.reference.request_age)
                    for p in grid.profiles}
            kwargs = {"references": refs, "profile_losses": {p: loss_map(settings, p) for p in grid.profiles},
                      "min_engines": settings.s1["coverage"]["min_branch_engines"]}
            family = summarize_branch_rows(manifest, grid, rows, required_rows=required, **kwargs)
            post_debit = summarize_branch_rows(
                manifest, grid, diagnostic,
                required_rows=[(row.engine, row.cycle, profile) for row in diagnostic], **kwargs)
            climatologies = {}
            for action in Action:
                cohorts = {}
                for row in rows:
                    if action in row.state.feasible:
                        cohorts.setdefault(row.engine, []).append(dict(row.outcomes)[action])
                climatologies[action.value] = (
                    {"status": "AVAILABLE", "probabilities": outcome_climatology(cohorts), "engines": sorted(cohorts)}
                    if cohorts else {"status": "UNAVAILABLE", "reason": "no feasible OOF branches"}
                )
            adapters = policies(settings, profile, threshold, rate, family, reference=reference)
            policy_descriptors = {
                name: {"threshold": (item.edge_threshold if name == "edge_alarm"
                                    else item.settings.reference.warning_threshold),
                       "rate": item.settings.rate, "cap": item.settings.cap, "period": item.period,
                       "codec": item.settings.codec.fingerprint,
                       "family": item.monitor.fingerprint if item.monitor is not None else None,
                       "budget_matched": name != "full"}
                for name, item in adapters.items()
            }
            evidence.append({"reference": reference_id, "traces": traces, "required": required,
                             "branches": rows, "post_debit": diagnostic, "paid_free": paid_free})
            families.append({"reference": reference_id, "deployment": _family_json(family),
                             "diagnostics": _family_json(post_debit), "comparators": climatologies,
                             "policies": policy_descriptors})
    return plans, evidence, families
