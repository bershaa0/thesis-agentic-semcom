"""Decode accepted canonical S2 outputs into immutable replay inputs."""

from dataclasses import dataclass
from fractions import Fraction
from types import MappingProxyType

from thesis_lab.agent import Action
from thesis_lab.b1 import Contrast, Family, Forecast
from thesis_lab.policies import FixedAge
from thesis_lab.s1_pilot import LocalRisks
from thesis_lab.s1_scope import canonical, identity, integer_ids, parse, rational, require_hash
from thesis_lab.s1_trusted import exact_fields
from thesis_lab.s2_policy import _family_json, policies
from thesis_lab.s2_scope import artifact_index

FILES = (
    "estimator-families.json", "frozen-fold.json", "policy-config.json", "reference-plans.json",
    "sealed.json", "selected-thresholds.json", "tune-plan.json", "tune-streams.json",
)


def document(raw, schema, fields):
    value = exact_fields(parse(raw), f"schema {fields}")
    if value["schema"] != schema:
        raise ValueError(f"expected {schema}")
    return value


def count(value, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError("invalid evidence count or index")
    return value


def decode_family(raw, *, fold, manifest, grid, hierarchy, references, profile, minimum):
    """Verify the canonical serialized mapping and its internal match/support relations."""
    exact_fields(raw, "identity contrasts forecasts support")
    parents = {parent for path in hierarchy.paths for parent in path}

    def keyed(key):
        parent = tuple(count(i) for i in key[0])
        if parent not in parents or hierarchy.cells[parent[0]].profile != profile:
            raise ValueError("foreign hierarchy parent or profile")
        signature = hierarchy.cells[parent[0]].feasible
        actions = tuple(Action(item) for item in key[1:])
        if any(item not in signature for item in actions):
            raise ValueError("infeasible serialized action")
        return (parent, *actions)

    def pairs(items, decode_value):
        result = tuple((count(engine, 1), decode_value(value)) for engine, value in items)
        integer_ids(e for e, _ in result)
        if tuple(sorted(result)) != result:
            raise ValueError("engine pairs must be in canonical order")
        return result

    def insert(mapping, key, value):
        if key in mapping:
            raise ValueError("duplicate compound family key")
        mapping[key] = value

    support, forecasts, comparisons, common_rows = {}, {}, {}, {}
    for key, (engines, rows, omitted) in raw["support"]:
        local = pairs(engines, lambda value: count(value, 1))
        if not local or sum(n for _, n in local) != count(rows, 1):
            raise ValueError("support row inventory mismatch")
        insert(support, keyed(key), (local, rows, count(omitted)))

    for key, forecast in raw["forecasts"]:
        exact_fields(forecast, "probabilities engine_rows parent reference feasible row_keys")
        parent, reference, action = keyed(key)
        signature = hierarchy.cells[parent[0]].feasible
        engines, rows, _ = support[parent, reference]
        row_keys = tuple((count(engine, 1), count(cycle, 1)) for engine, cycle in forecast["row_keys"])
        seen = {}
        for engine, _ in row_keys:
            seen[engine] = seen.get(engine, 0) + 1
        probabilities = tuple(map(rational, forecast["probabilities"]))
        if (
            len(engines) < minimum or tuple(map(Action, forecast["feasible"])) != signature
            or tuple(forecast["parent"]) != parent or Action(forecast["reference"]) is not reference
            or pairs(forecast["engine_rows"], lambda value: count(value, 1)) != engines
            or len(set(row_keys)) != rows or tuple(sorted(row_keys)) != row_keys
            or tuple(sorted(seen.items())) != engines
            or common_rows.setdefault((parent, reference), row_keys) != row_keys or len(probabilities) != 4
            or any(not 0 <= p <= 1 for p in probabilities) or sum(probabilities) != 1
        ):
            raise ValueError("forecast or matched support does not reproduce")
        insert(forecasts, (parent, reference, action),
               Forecast(probabilities, engines, parent, reference, signature, row_keys))

    for key, encoded, average, worst, veto in raw["contrasts"]:
        exact_fields(encoded, "by_engine matched_rows omitted_rows")
        parent, reference, action = keyed(key)
        engines, rows, omitted = support[parent, reference]
        differences = pairs(encoded["by_engine"], rational)
        item = Contrast(differences, count(encoded["matched_rows"], 1), count(encoded["omitted_rows"]))
        if (
            len(engines) < minimum or action is reference
            or tuple(e for e, _ in differences) != tuple(e for e, _ in engines)
            or (item.matched_rows, item.omitted_rows) != (rows, omitted)
            or item.average != rational(average) or item.worst != rational(worst)
            or type(veto) is not bool or item.eligible != veto
        ):
            raise ValueError("contrast arithmetic, action, or distinct-engine support differs")
        insert(comparisons, (parent, reference, action), item)

    expected = {(parent, reference, action)
                for (parent, reference), (engines, _, _) in support.items() if len(engines) >= minimum
                for action in hierarchy.cells[parent[0]].feasible}
    if set(forecasts) != expected or set(comparisons) != {key for key in expected if key[1] != key[2]}:
        raise ValueError("supported forecast or contrast inventory differs")
    family = Family(fold, manifest, grid, hierarchy, references, MappingProxyType(comparisons),
                    MappingProxyType(forecasts), MappingProxyType(support), require_hash(raw["identity"]))
    if canonical(_family_json(family)) != canonical(raw):
        raise ValueError("family did not round-trip losslessly")
    return family


@dataclass(frozen=True)
class Scope:
    profile: str
    rate: int
    threshold: Fraction
    reference_id: str
    deployment: Family
    diagnostics: Family


def load_scopes(family_doc, plans, *, pin, settings, thresholds, reference_configuration):
    reference, grid, hierarchy = reference_configuration
    selected = identity((settings.fingerprint, pin["a1b_manifest"], thresholds))
    if (plans["selected_config"] != selected
            or any(canonical(plans[name]) != canonical(value) for name, value in (
                ("grid", grid), ("cells", hierarchy.cells), ("paths", hierarchy.paths)))
            or family_doc["reference_plans"] != identity(plans)):
        raise ValueError("sealed reference plans or hierarchy differ from the accepted configuration")
    refs = MappingProxyType({p: FixedAge(rational(thresholds[p]), reference[0].settings.reference.request_age)
                             for p in grid.profiles})
    scope_rows = {}
    for row in family_doc["scopes"]:
        exact_fields(row, "reference deployment diagnostics comparators policies")
        key = require_hash(row["reference"])
        if key in scope_rows:
            raise ValueError("duplicate scoped family reference")
        scope_rows[key] = row

    expected_plans, scopes = [], []
    for profile in grid.profiles:
        threshold = rational(thresholds[profile])
        for rate in settings.s2["budget"]["matched_bytes_per_100"]:
            base = policies(settings, profile, threshold, rate, reference=reference)["fixed_age"].settings
            descriptor = {"profile": profile, "threshold": threshold, "rate": rate, "cap": base.cap,
                          "codec": base.codec.fingerprint, "selected_config": selected,
                          "sender": base.sender, "request_age": base.reference.request_age}
            reference_id = identity(descriptor)
            expected_plans.append({**descriptor, "identity": reference_id})
            row = scope_rows.pop(reference_id)
            families = {
                name: decode_family(
                    row[name], fold=pin["fold"], manifest=pin["a1b_manifest"], grid=grid,
                    hierarchy=hierarchy, references=refs, profile=profile,
                    minimum=settings.s1["coverage"]["min_branch_engines"],
                )
                for name in ("deployment", "diagnostics")
            }
            plan = policies(settings, profile, threshold, rate, families["deployment"], reference=reference)
            descriptors = {
                name: {"threshold": (item.edge_threshold if name == "edge_alarm"
                                     else item.settings.reference.warning_threshold),
                       "rate": item.settings.rate, "cap": item.settings.cap, "period": item.period,
                       "codec": item.settings.codec.fingerprint,
                       "family": item.monitor.fingerprint if item.monitor is not None else None,
                       "budget_matched": name != "full"}
                for name, item in plan.items()
            }
            if canonical(descriptors) != canonical(row["policies"]):
                raise ValueError("serialized policy bindings differ")
            scopes.append(Scope(profile, rate, threshold, reference_id, **families))
    if scope_rows or canonical(expected_plans) != canonical(plans["references"]):
        raise ValueError("missing, duplicate or foreign configuration")
    if sum(len(scope.deployment.comparisons) for scope in scopes) != pin["deployment_records"]:
        raise ValueError("deployment family record inventory differs")
    return tuple(scopes)


def load_fold(files, pin, settings, configuration, *, runtime, source):
    """Accept a sealed, same-fold TUNE20 input set, with no predictor/model inputs."""
    if set(files) != set(FILES) or artifact_index(files) != pin["files"]:
        raise PermissionError("unexpected or altered TUNE input inventory")
    seal = document(files["sealed.json"], "s2-c-seal-v1",
                    "authority stage fold scope consumed descriptor artifacts")
    if (seal["authority"], seal["stage"], seal["fold"], seal["scope"]) != (
        "trusted-researcher", "S2-TUNE", pin["fold"], pin["scope"],
    ):
        raise PermissionError("unexpected seal role or fold")
    for name in set(files) - {"sealed.json"}:
        if seal["artifacts"].get(name) != pin["files"][name]:
            raise ValueError("input does not bind to terminal seal")
    frozen = document(files["frozen-fold.json"], "s2-c-frozen-fold-v1",
                      "fold local_release upstream data selection config protected_plan code runtime artifacts")
    plan = document(files["tune-plan.json"], "s2-c-tune-plan-v1",
                    "fold data engines source local_plan model upstream oof settings profiles sender codec budget rules")
    selected = document(files["selected-thresholds.json"], "s2-c-selected-thresholds-v1",
                        "plan measurements thresholds reductions")
    policy = document(files["policy-config.json"], "s2-c-selected-policy-config-v1",
                      "selection thresholds reference_plans settings baseline_policies edge_alarm_threshold "
                      "budget periodic codec sender postreply timely")
    plans = document(files["reference-plans.json"], "s2-c-reference-plans-v1",
                     "selected_config grid cells paths references")
    family_doc = document(files["estimator-families.json"], "s2-c-estimator-families-v1",
                          "reference_plans scopes")
    thresholds = selected["thresholds"]
    if (
        frozen["fold"] != plan["fold"] or plan["fold"] != pin["fold"]
        or frozen["code"] != source or frozen["runtime"] != runtime
        or frozen["data"] != plan["data"] or frozen["local_release"] != plan["source"]
        or frozen["selection"] != identity(selected) or frozen["config"] != identity(policy)
        or frozen["artifacts"] != {k: v for k, v in seal["artifacts"].items() if k != "frozen-fold.json"}
        or selected["plan"] != identity(plan) or policy["selection"] != identity(selected)
        or policy["reference_plans"] != identity(plans) or policy["thresholds"] != thresholds
        or plan["settings"] != settings.fingerprint or policy["settings"] != settings.fingerprint
        or thresholds != {"A": {"numerator": 3, "denominator": 4}, "B": pin["threshold_b"]}
        or any(plan[k] != v for k, v in {
            "profiles": settings.s2["profiles"], "rules": settings.s2["tuning"],
            "sender": settings.s1["sender"], "codec": settings.s1["codec"],
            "budget": settings.s2["budget"],
        }.items())
        or any(policy[k] != v for k, v in {
            **{k: plan[k] for k in ("sender", "codec", "budget")},
            **{k: settings.s2[k] for k in ("baseline_policies", "edge_alarm_threshold", "periodic", "timely")},
            "postreply": "selected-threshold-once-or-wait",
        }.items())
    ):
        raise ValueError("sealed configuration, threshold or role binding differs")
    streams = document(files["tune-streams.json"], "s2-c-tune-streams-v1", "plan streams")
    engines = integer_ids(plan["engines"])
    if (len(engines) != 20 or engines != tuple(sorted(engines)) or streams["plan"] != identity(plan)
            or tuple(stream["engine"] for stream in streams["streams"]) != engines):
        raise ValueError("expected exact ordered TUNE20 membership")
    risks = []
    for stream in streams["streams"]:
        exact_fields(stream, "engine endpoint keys risks")
        engine, end = count(stream["engine"], 1), count(stream["endpoint"], 1)
        values = tuple(map(rational, stream["risks"]))
        if (len(values) != end or canonical(stream["keys"]) != canonical([[engine, t] for t in range(1, end + 1)])
                or any(not 0 <= x <= 1 or Fraction(float(x)) != x for x in values)):
            raise ValueError("invalid or incomplete sealed risk trajectory")
        risks.append(LocalRisks(engine, tuple(map(float, values)), pin["a1b_manifest"], identity(stream)))
    if sum(len(risk.values) for risk in risks) != pin["trajectory_cycles"]:
        raise ValueError("same-fold TUNE cycle inventory differs")
    scopes = load_scopes(family_doc, plans, pin=pin, settings=settings, thresholds=thresholds,
                         reference_configuration=configuration)
    binding = {"tune_plan": identity(plan), "local_plan": require_hash(plan["local_plan"]),
               "membership": identity(engines), "role": "tune", "selected_config": plans["selected_config"],
               "policy_config": identity(policy), "reference_plans": identity(plans)}
    return tuple(risks), scopes, binding
