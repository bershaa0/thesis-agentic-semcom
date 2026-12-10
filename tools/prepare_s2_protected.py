"""Build only deterministic, explicitly generated protected qualification inputs."""

import argparse
from fractions import Fraction
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

import pandas as pd

from thesis_lab.agent import Action, Observation
from thesis_lab.data import COLS
from thesis_lab.s1_pilot import reference_configuration
from thesis_lab.s1_scope import canonical, encode_rows, identity, parse, sha
from thesis_lab.s1_trusted import write_private
from thesis_lab.s2_policy import policies
from thesis_lab.s2_predictor import MODELS, _model_context, _seal_metadata, model_specs, verify_models
from thesis_lab.s2_scope import (
    GENERATED_PROTECTED, PROTECTED_STAGES, FoldPlan, ProtectedPlan, ProtectedRequest,
    Request, Settings, artifact_index, request_from_mapping,
)
from thesis_lab.s2_trusted import Registry, namespace, protected_prerequisite
from thesis_lab.s2_workflow import reporting_registry

ROOT = Path(__file__).resolve().parents[1]
GENERATED_SOURCE = identity("generated-protected-fixture-source-v1")
GENERATED_RUNTIME = identity("generated-protected-fixture-runtime-v1")
CONFIRMATION = identity("generated-protected-fixture-confirmation-v1")


def approved_settings():
    return Settings(*((ROOT/"configs"/f"{stage}_prospective_settings.json").read_bytes()
                      for stage in ("s2", "s1")))


def request_fixture(ref_id, grid, hierarchy, predictor, settings, reference, profile, rate):
    """Hand-authored generated matched rows for the first age-triggered request."""
    rows = tuple((engine, 6) for engine in predictor[:5])
    counts = tuple((engine, 1) for engine, _ in rows)
    costs = reference.costs
    balance = min(Fraction(reference.settings.cap), Fraction(reference.settings.cap
                  - reference.settings.codec.size("risk_packet")) + 5 * Fraction(rate, 100))
    before = Observation(risk=0.07, age=5, risk_change=None, balance=balance,
                         last_delivery="bootstrap", profile=profile, feasible=frozenset(Action))
    after = Observation(risk=before.risk, age=before.age, risk_change=None,
                        balance=balance - costs[Action.REQUEST], last_delivery="bootstrap",
                        profile=profile, feasible=frozenset({Action.WAIT, Action.WARN}))
    weights = settings.s2["profiles"][profile]["loss"]

    def family(name, state, ref, indices):
        parent = (hierarchy.roots[grid.classify(state)],)
        actions = hierarchy.cells[parent[0]].feasible
        return {
            "identity": identity(("generated-request", name, ref_id)),
            "support": [((parent, ref), (counts, len(rows), 0))],
            "forecasts": [
                ((parent, ref, action), {"probabilities": tuple(Fraction(i == indices[action]) for i in range(4)),
                 "engine_rows": counts, "parent": parent, "reference": ref, "feasible": actions, "row_keys": rows})
                for action in sorted(actions)
            ],
            "contrasts": [
                ((parent, ref, action),
                 {"by_engine": [(engine, delta) for engine, _ in rows], "matched_rows": len(rows),
                  "omitted_rows": 0}, delta, delta, delta < 0)
                for action in sorted(actions) if action != ref
                for delta in (Fraction(weights[indices[action]] - weights[indices[ref]]),)
            ],
        }

    indices = {Action.WAIT: 2, Action.WARN: 3, Action.REQUEST: 1}
    deployment = family("deployment", before, Action.REQUEST, indices)
    diagnostic = family("post-debit", after, Action.WAIT, {Action.WAIT: 3, Action.WARN: 1})
    pairs = [{"engine": engine, "cycle": cycle, "paid": "timely", "free": "premature",
              "debit": costs[Action.REQUEST]} for engine, cycle in rows]
    return deployment, diagnostic, pairs


def fixture_projection(fold, settings, reference_bundle, *, request_cases=False):
    reference, grid, hierarchy = reference_bundle
    predictor = tuple(range(1001 + 100*fold, 1041 + 100*fold))
    opaque = identity(("generated-protected-plan", fold))
    manifest = identity(("generated-confirmed", fold))
    historical = FoldPlan(fold, predictor, predictor, (predictor[:20], predictor[20:]), opaque)
    pred = Request(
        "generated-protected-fixture", fold, f"pred{fold}", "synthetic-audit", "S2-PRED", "pred",
        "final-fit-oof-build", CONFIRMATION, manifest, identity(("pred-parent", fold)),
        identity(("pred-prerequisite", fold)), identity(("generated-pred-data", fold)), identity(historical),
        settings.fingerprint, GENERATED_SOURCE, GENERATED_RUNTIME, identity(("pred-descriptor", fold)), None,
    )
    files = {"pred-request.json": canonical(pred), "pred-plan.json": canonical(historical)}
    for name, spec in zip(MODELS, model_specs(historical), strict=True):
        # Pure numeric fixtures, with a known split and distinct full/inner margins.
        model = {**_model_context(pred, settings, spec),
                 "training_keys_hash": identity(("fixture-keys", spec[1])),
                 "training_labels_hash": identity(("fixture-labels", spec[1])),
                 "training_prior": Fraction(1, 2), "binary_climatology": Fraction(1, 2),
                 "trees": [["split", 0, 3.5, ["leaf", -1.0], ["leaf", 1.0 + (spec[0] or 0) / 4]]]
                 + [["leaf", -0.5] if i % 2 == 0 else ["leaf", 0.5] for i in range(98)]
                 + [["split", 0, 3.5, ["leaf", -50.0], ["leaf", 50.0]]]}
        model = parse(canonical(model))
        files[name] = canonical({**model, **_seal_metadata(model, pred)})
    verify_models(files, pred, settings, historical)

    thresholds = {"A": Fraction(3, 4), "B": Fraction(5, 8) if fold % 2 else Fraction(1, 2)}
    selected = parse(canonical({"schema": "s2-c-selected-thresholds-v1", "thresholds": thresholds,
                                "plan": identity(("generated-tune", fold)),
                                "measurements": identity(("generated-measurements", fold)), "reductions": []}))
    config = identity((settings.fingerprint, manifest, selected["thresholds"]))
    plans = {"schema": "s2-c-reference-plans-v1", "selected_config": config, "grid": grid,
             "cells": hierarchy.cells, "paths": hierarchy.paths, "references": []}
    family_scopes, branch_scopes = [], []
    for profile, threshold in thresholds.items():
        for rate in settings.s2["budget"]["matched_bytes_per_100"]:
            adapters = policies(settings, profile, threshold, rate, reference=reference)
            base = adapters["fixed_age"].settings
            scope = {"profile": profile, "threshold": threshold, "rate": rate, "cap": base.cap,
                     "codec": base.codec.fingerprint, "selected_config": config, "sender": base.sender,
                     "request_age": base.reference.request_age}
            ref_id = identity(scope)
            plans["references"].append({**scope, "identity": ref_id})
            empty = {"identity": identity(("generated-empty", ref_id)), "contrasts": [],
                     "forecasts": [], "support": []}
            state = Observation(risk=0.07, age=0, risk_change=None, balance=Fraction(32),
                                last_delivery="bootstrap", profile=profile,
                                feasible=frozenset({Action.WAIT, Action.WARN}))
            parent = (hierarchy.roots[grid.classify(state)],)
            engine_rows = tuple((e, 1) for e in predictor[:5])
            row_keys = tuple((e, 1) for e in predictor[:5])
            probs = (Fraction(0), Fraction(1), Fraction(0), Fraction(0))
            deployment = {
                "identity": identity(("generated-supported", ref_id)),
                "contrasts": [((parent, Action.WAIT, Action.WARN),
                               {"by_engine": [(e, Fraction(0)) for e, _ in engine_rows],
                                "matched_rows": 5, "omitted_rows": 0}, Fraction(0), Fraction(0), False)],
                "support": [((parent, Action.WAIT), (engine_rows, 5, 0))],
                "forecasts": [((parent, Action.WAIT, action), {"probabilities": probs, "engine_rows": engine_rows,
                               "parent": parent, "reference": Action.WAIT, "feasible": (Action.WAIT, Action.WARN),
                               "row_keys": row_keys}) for action in (Action.WAIT, Action.WARN)],
            }
            paid_free = []
            diagnostics = empty
            if request_cases:
                deployment, diagnostics, paid_free = request_fixture(
                    ref_id, grid, hierarchy, predictor, settings, adapters["fixed_age"], profile, rate)
                if rate == 320:
                    diagnostics = empty
            descriptors = {
                name: {"threshold": (item.edge_threshold if name == "edge_alarm"
                                     else item.settings.reference.warning_threshold),
                       "rate": item.settings.rate, "cap": item.settings.cap, "period": item.period,
                       "codec": item.settings.codec.fingerprint, "family": None, "budget_matched": name != "full"}
                for name, item in adapters.items()
            }
            descriptors["decision_aware"] = {**descriptors["fixed_age"], "family": identity(
                (deployment["identity"], Fraction(0), adapters["fixed_age"].costs))}
            family_scopes.append({"reference": ref_id, "deployment": deployment, "diagnostics": diagnostics,
                                  "comparators": {a: ({"status": "UNAVAILABLE", "reason": "no feasible OOF branches"}
                                                  if a is Action.REQUEST and not request_cases else
                                                  {"status": "AVAILABLE", "probabilities": probs,
                                                   "engines": predictor[:5]}) for a in Action},
                                  "policies": descriptors})
            branch_scopes.append({"reference": ref_id, "paid_free": paid_free})
    reference_hash = identity(plans)
    policy = {"schema": "s2-c-selected-policy-config-v1", "selection": identity(selected),
              "thresholds": thresholds, "reference_plans": reference_hash, "settings": settings.fingerprint,
              **{name: settings.s2[name] for name in ("baseline_policies", "edge_alarm_threshold", "budget",
                                                      "periodic", "timely")},
              **{name: settings.s1[name] for name in ("codec", "sender")},
              "postreply": "selected-threshold-once-or-wait"}
    scientific = {
        "selected-thresholds.json": canonical(selected), "policy-config.json": canonical(policy),
        "reference-plans.json": canonical(plans),
        "estimator-families.json": canonical({"schema": "s2-c-estimator-families-v1",
                                             "reference_plans": reference_hash, "scopes": family_scopes}),
        "branch-evidence.json": canonical({"schema": "s2-c-branch-evidence-v1",
                                           "reference_plans": reference_hash, "scopes": branch_scopes}),
        "reporting-registry.json": canonical(reporting_registry(historical, settings, selected)),
    }
    scientific["frozen-fold.json"] = canonical({
        "schema": "s2-c-frozen-fold-v1", "fold": fold, "local_release": identity(("generated-release", fold)),
        "upstream": artifact_index({name: files[name] for name in MODELS}), "data": pred.data,
        "selection": identity(selected), "config": identity(policy), "protected_plan": opaque,
        "code": pred.code, "runtime": pred.runtime, "artifacts": artifact_index(scientific),
    })
    seal = identity(("generated-tune-scope", fold))
    scientific["sealed.json"] = canonical({"schema": "s2-c-seal-v1", "authority": "trusted-researcher",
        "stage": "S2-TUNE", "fold": fold, "scope": seal, "consumed": identity(("generated-tune-consume", fold)),
        "descriptor": identity(("generated-tune-descriptor", fold)), "artifacts": artifact_index(scientific)})
    return {**files, **scientific}, historical, manifest, seal


def generated_freeze(settings, projections):
    return {"schema": "s2-c-generated-freeze-v1", "source": GENERATED_SOURCE, "runtime": GENERATED_RUNTIME,
            "folds": [{"fold": historical.fold, "manifest": manifest, "seal": seal,
                       "upstream": identity(artifact_index(files))}
                      for files, historical, manifest, seal in projections]}


def generated_input(role, fold, settings, projection, *, code, runtime, descriptor, freeze, prereg,
                    prerequisite, size=20, request_cases=False):
    upstream, historical, manifest, seal = projection
    stage = "S2-" + role.upper()
    if stage not in PROTECTED_STAGES or not 1 <= size <= 20 or historical.fold != fold:
        raise PermissionError("only a bounded generated same-fold protected cohort is permitted")
    start = 1041 + (0 if role == "shift" else 20) + 100*fold
    engines = tuple(range(start, start + size))
    assignment = tuple(i % 2 for i in range(size)) if role == "shift" else ()
    plan = ProtectedPlan(fold, role, engines, historical.protected_plan, manifest, assignment,
                         size * (64 if role == "shift" else 32))
    if request_cases and role != "test":
        raise PermissionError("REQUEST witness fixture is generated TEST only")
    frame = pd.DataFrame([(e, cycle, *([float(min(cycle, 3) if request_cases and cycle < 10 else cycle)]
                                     * (len(COLS)-2)))
                          for e in engines for cycle in range(1, 35)], columns=COLS)
    rows = encode_rows(frame)
    endpoints = canonical([(e, 34) for e in engines])
    data = identity([sha(rows), sha(endpoints)])
    request = ProtectedRequest(
        "generated-protected-fixture", fold, f"{role}{fold}", GENERATED_PROTECTED, stage, role,
        PROTECTED_STAGES[stage][1], CONFIRMATION, manifest, seal, prerequisite, data, identity(plan),
        settings.fingerprint, code, runtime, descriptor, identity(artifact_index(upstream)),
        freeze=freeze, prereg=prereg, historical_source=GENERATED_SOURCE, historical_runtime=GENERATED_RUNTIME,
    )
    header = canonical({"schema": "s2-c-protected-payload-v1", "scope": request.scope, "role": role,
                        "source": "generated-protected", "manifest": manifest, "plan": request.plan,
                        "data": data, "rows": sha(rows), "endpoints": sha(endpoints)})
    return request, plan, {"header.json": header, "rows.csv": rows, "endpoints.json": endpoints}, upstream


def propose_registry(control, root, role, lock):
    folder = control/role
    requests = tuple(map(request_from_mapping, parse((folder/"requests.json").read_bytes())))
    req = requests[0]
    target = {"schema": "s2-c-target-v1", "stage": req.stage, "mode": req.mode, "code": req.code,
              "runtime": req.runtime, "config": req.config, "platform": sha((root/"platform.json").read_bytes()),
              "control": str(control), "root": str(root)}
    protocol = {"schema": "s2-c-protocol-v1", "study": req.study, "stage": req.stage, "mode": req.mode,
                "reference": identity(lock)}
    registry = Registry(req.study, req.stage, req.mode, identity(target), identity(protocol),
                        req.a1b_confirmation, requests, schema="s2-c-protected-registry-v1")
    write_private(folder/"registry.json", canonical(registry))
    write_private(folder/"target-protocol.json", canonical({"target": target, "protocol": protocol}))
    print(canonical({"registry": registry.fingerprint, "target": registry.target,
                     "protocol": registry.protocol}).decode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", type=Path, required=True)
    parser.add_argument("--stage", choices=tuple(PROTECTED_STAGES), required=True)
    parser.add_argument("--runtime-json", type=Path, required=True)
    parser.add_argument("--phase", choices=("plans", "packages", "registry"), required=True)
    args = parser.parse_args()
    control, root = namespace(args.control, args.stage, GENERATED_PROTECTED)
    role = PROTECTED_STAGES[args.stage][0]
    predecessor = protected_prerequisite(control, args.stage)
    settings = approved_settings()
    if args.runtime_json != root/"runtime.json" or args.runtime_json.resolve() != args.runtime_json:
        raise PermissionError("runtime must be the exact same generated role runtime file")
    raw_runtime = args.runtime_json.read_bytes()
    code, runtime = parse(raw_runtime)["code"], sha(raw_runtime)
    reference = reference_configuration(settings.s1)
    projections = [fixture_projection(fold, settings, reference) for fold in range(5)]
    freeze = generated_freeze(settings, projections)
    lock = {"schema": "s2-c-generated-prereg-v1", "state": "LOCKED", "freeze": identity(freeze),
            "code": code, "runtime": runtime, "settings": settings.fingerprint}
    if predecessor is not None and predecessor[1:] != (identity(lock), identity(freeze)):
        raise PermissionError("TEST fixture differs from the accepted generated SHIFT lock")
    prerequisite = identity(lock) if predecessor is None else predecessor[0]
    if args.phase == "registry":
        propose_registry(control, root, role, lock)
        return
    if args.phase == "plans":
        record_dir = control/role
        record_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
        write_private(record_dir/"protected-authority.json", canonical(
            {"schema": "s2-c-generated-protected-authority-v1", "prereg": lock, "freeze": freeze}))
    requests = []
    for fold, projection in enumerate(projections):
        folder = root/f"fold{fold}"
        if args.phase == "plans":
            folder.mkdir(mode=0o700, parents=True, exist_ok=True)
        descriptor = (identity(("generated-unbound-descriptor", role, fold)) if args.phase == "plans" else
                      sha((folder/"descriptor.json").read_bytes()))
        request, plan, package, upstream = generated_input(
            role, fold, settings, projection, code=code, runtime=runtime, descriptor=descriptor,
            freeze=identity(freeze), prereg=identity(lock), prerequisite=prerequisite,
        )
        if args.phase == "plans":
            write_private(folder/"plan.json", canonical(plan))
            write_private(folder/"prepare.json", canonical({
                "schema": "s2-c-descriptor-v1", "fold": fold, "data": request.data,
                "study": request.study, "run": request.run, "mode": GENERATED_PROTECTED,
                "uuid": str(uuid5(NAMESPACE_URL, f"s2-generated-qualification:{root}:{fold}")),
                "vcpus": 4, "memory": 8192, "output_bytes": 4 * 2**30,
            }))
            continue
        if (folder/"plan.json").read_bytes() != canonical(plan):
            raise PermissionError("prepared role plan changed")
        for name, files in (("package", package), ("upstream", upstream)):
            location = folder/name
            location.mkdir(mode=0o700)
            for item, raw in files.items():
                write_private(location/item, raw)
        requests.append(request)
    if requests:
        write_private(control/role/"requests.json", canonical(requests))


if __name__ == "__main__":
    main()
