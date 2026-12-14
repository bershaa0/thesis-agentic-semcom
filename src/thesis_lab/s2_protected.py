"""Read-only admission of frozen S2 evidence and no-fit protected inference."""

from dataclasses import dataclass
from fractions import Fraction
from types import MappingProxyType, SimpleNamespace

from .access import mean
from .agent import Action
from .b1 import Contrast, Family, Forecast
from .policies import FixedAge
from .s1_pilot import reference_configuration
from .s1_scope import canonical, identity, integer_ids, parse, rational, require_hash, sha
from .s1_trusted import exact_fields
from .s2_policy import _family_json, policies
from .s2_predictor import MODELS, model_specs, predict, verify_models
from .s2_scope import EMPIRICAL_PROTECTED, PROTECTED_COHORT_SIZE, FoldPlan, Request, artifact_index, parse_document
from .s2_workflow import reporting_registry
from .scoring import Outcome

HISTORICAL_FREEZE = "bf3ca9a55976358930c0248ad749199dcf6bda0d7179f004cc61a17591ec4d72"
HISTORICAL_SOURCE = "fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30"
HISTORICAL_RUNTIME = "93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289"
# RES R2 contract §3: manifest, TUNE seal, frozen fold, registry, deferred plan.
HISTORICAL_FOLDS = (
    (
        "3503d56d2572c08b003e527731a594d6758bdf58f0f1fd5a942c15f23848bf81",
        "9637cfca30e5ed57ea7474511b952282ee0476981cdeaa19c7f49de8389b6026",
        "ed5a69e6c2cc041ad2b3a97e7c7e72c9d8b2b783bf708d28b187f56668f16939",
        "a86e6fc67ebf6f092b7dbe90705b4c148a3ca0222b17a2fa243e014f5ff77c0f",
        "32baace8b819c3101b6f00e6f8b1a8832f5b09f1d356de2f71ccd2c4b3d7a793",
    ),
    (
        "84bf4f2ac676a40741c6fcd6b5a5493d8dd2d7fe327347c19326b305cb86b1b5",
        "4c06b26fb76920a9ed47b42de666a4c6960bdc404db478e2f6c5ab4a7066f573",
        "c16ba2cdb05bd6377dad193cf5e17c028105f935256e921db52d77e2ab41a309",
        "c86a38845d3c2d9099a08ac317d2a6b37b467e69f2f05ddba54c4060e1f950fe",
        "42c482f9d4224cd59963d59d7d336b3a1b0674c514aa80b0323e07546b8e2501",
    ),
    (
        "3db29587a549e37c723e1be4e98971b0ae3e5c04353fafe635faea8e5614aea7",
        "75eef2016263f8e6b3e047ff0f523348a6d6e1736a298042e3baecbc7bdc3bde",
        "68cb76953403e3c2eb08201958dd2b31e6476e938048f7a4e203f3f88c270f24",
        "61c7856b752af4d30c3027c546177faa8d4663d9d5728d84c380c439ffb9eab4",
        "46dc4b95fffbf8f83568142259748f01c4ae8be9c7abc2e3492f5c3351a67822",
    ),
    (
        "3c390075cce78f1ac02c842dae08b039ca0ec97ce048b7498601429ae729ce4d",
        "af51b227b7f33dbdd9035891e8eb0213f1e57e172c52905465ca060704de2f49",
        "bc426b3d360426e32cea8a45cc8c750fd5629269db9d9f5bcef480f42d4cc533",
        "62c6ab9c0a05ee9872021e98945a61deb5d1a47a76af6b86a2a06404accfa0cf",
        "12b64b0aff41367a641a321af2d64b0b412c1714e04707adab6291cce048ec9b",
    ),
    (
        "7e1587c13680b9073e8051ed2ad05bd443bfb2a0d38fbec0062a18f79f449f6f",
        "fe84ca3472bb7e5bc721e18306774be1aab89fa6d948e6022fddfb5621a0869a",
        "c4aba78031c4924c1f432f423c64f15baa913d522304b2f0004c1d7fbfabd0cb",
        "9abc2623826b26192f420e9801886a248ce4131f654a5896da60e128c132441b",
        "a6553ab77527701bd762acecc91c34317f69277c2c1946fd417b0343ecbd8a2b",
    ),
)

# Reviewed PRED terminal inventory, ENG 7f97b73.
HISTORICAL_MODELS = (
    {
        "full-model.json": {"size": 22124, "sha256": "ac509108cb05d6dc832f0c124d87088d56b88e29f13f5a2e556ead460f159b33"},
        "inner0-model.json": {"size": 22189, "sha256": "d03762e0755e2d7a188f555ef49054b1bd990aa314593b3c54d1a4584cb60acc"},
        "inner1-model.json": {"size": 22181, "sha256": "692554a6e628ae7769b6c8ec2dcdba5a6139ce0133a387048be6d9a20fbabb54"},
    },
    {
        "full-model.json": {"size": 22096, "sha256": "5025333076e52b69e53ed206322d5521c1325c1b5c3e9cd70c3a6e2126362995"},
        "inner0-model.json": {"size": 22091, "sha256": "da8ab0f18696a99eded0ec8d117e141ddfb7f6f3e5105fa644bda9ea96cedbbf"},
        "inner1-model.json": {"size": 21995, "sha256": "118357f25bef6ca7948394969f8408705604174590b81edc0dffc3346894013f"},
    },
    {
        "full-model.json": {"size": 22220, "sha256": "24b9100d45dcc05319a5ec7d9ca71e64317b1a895d43a7dcb7240213ad047c0b"},
        "inner0-model.json": {"size": 22025, "sha256": "3409d59737d0e0f0b89065e1ecba2f4c3849907779b1f13443c6ae7f3a060937"},
        "inner1-model.json": {"size": 22242, "sha256": "8a397ceac8db9ba9fe19e2e013594ab1dc51187a484609d78c8c7f39c7cfbe97"},
    },
    {
        "full-model.json": {"size": 21959, "sha256": "b9a2cd175919e96b9f8cc182b24c27afdcbc4fa1f67e7c51dfcf8f8a83b64731"},
        "inner0-model.json": {"size": 22156, "sha256": "128c397b04c53196edddab031d7e752d183658b165c60347b43ba170a76ead51"},
        "inner1-model.json": {"size": 21776, "sha256": "eb8eb376239ed2038a2074867a131228134cfaa7b04886a6cd200037ad9a61f6"},
    },
    {
        "full-model.json": {"size": 22128, "sha256": "4414d8755082a835c9f56e6fc4cec849532c612d96309f46996576520d236bdd"},
        "inner0-model.json": {"size": 21886, "sha256": "d17bbb8ae770f2b66f80246282a0b6db3980ad2700605e3466e00fa103e07a44"},
        "inner1-model.json": {"size": 22250, "sha256": "09fd6109212e2e33a436d9edfdd0ca616064fd098d870fc2b5bd67ab02b7f060"},
    },
)
TUNE_PROJECTION = ("sealed.json", "frozen-fold.json", "policy-config.json", "selected-thresholds.json",
                   "reference-plans.json", "estimator-families.json", "reporting-registry.json",
                   "branch-evidence.json")
UPSTREAM_FILES = (*MODELS, "pred-request.json", "pred-plan.json", *TUNE_PROJECTION)
PROTECTED_FILES = ("protected-plan.json", "probability-streams.json", "replay-evidence.json",
                   "diagnostic-evidence.json", "reporting-results.json", "protected-result.json")


def historical_freeze(raw, ordered_metadata):
    """Authenticate documentary freeze and exact evidence pins without any role payload."""
    record = parse_document(raw, HISTORICAL_FREEZE)
    if record.get("schema") != "s2-documentary-freeze-acceptance-v1" or len(ordered_metadata) != 5:
        raise PermissionError("missing exact all-five historical freeze")
    names = ("sealed.json", "frozen-fold.json", "reporting-registry.json")
    for fold, (files, pins) in enumerate(zip(ordered_metadata, HISTORICAL_FOLDS, strict=True)):
        if set(files) != set(names) or tuple(sha(files[name]) for name in names) != pins[1:4]:
            raise PermissionError("historical TUNE seal, freeze or reporting registry substituted")
        frozen = parse(files["frozen-fold.json"])
        seal = parse(files["sealed.json"])
        if (
            (frozen["fold"], frozen["code"], frozen["runtime"], frozen["protected_plan"]) !=
            (fold, HISTORICAL_SOURCE, HISTORICAL_RUNTIME, pins[4])
            or (seal["stage"], seal["fold"]) != ("S2-TUNE", fold)
            or frozen["artifacts"] != {n: v for n, v in seal["artifacts"].items() if n != "frozen-fold.json"}
            or any(seal["artifacts"].get(n) != v for n, v in artifact_index({
                n: files[n] for n in ("frozen-fold.json", "reporting-registry.json")
            }).items())
            or any(frozen["upstream"].get(name) != item for name, item in HISTORICAL_MODELS[fold].items())
        ):
            raise PermissionError("historical source, runtime, protected plan or model index differs")
    return record


def integer(value, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError("invalid numeric family index or count")
    return value


def decode_family(raw, *, fold, manifest, grid, hierarchy, references, profile, minimum, predictor):
    """Decode the accepted family schema without observing or rebuilding branch rows."""
    exact_fields(raw, "identity contrasts forecasts support")
    parents = {parent for path in hierarchy.paths for parent in path}

    def key(items, length):
        if len(items) != length:
            raise ValueError("invalid estimator compound key")
        parent = tuple(integer(i) for i in items[0])
        if parent not in parents or hierarchy.cells[parent[0]].profile != profile:
            raise ValueError("foreign family hierarchy or profile")
        actions = tuple(map(Action, items[1:]))
        if not set(actions) <= set(hierarchy.cells[parent[0]].feasible):
            raise ValueError("infeasible family action")
        return (parent, *actions)

    def engine_pairs(rows, decoder):
        result = tuple((integer(engine, 1), decoder(value)) for engine, value in rows)
        ids = integer_ids(engine for engine, _ in result)
        if tuple(sorted(ids)) != ids or not set(ids) <= set(predictor):
            raise ValueError("unordered, duplicate or foreign family support")
        return result

    def add(mapping, index, value):
        if index in mapping:
            raise ValueError("duplicate estimator compound key")
        mapping[index] = value

    support, forecasts, contrasts, rows_by_stratum = {}, {}, {}, {}
    for raw_key, (counts, n, omitted) in raw["support"]:
        counts = engine_pairs(counts, lambda x: integer(x, 1))
        if not counts or sum(c for _, c in counts) != integer(n, 1):
            raise ValueError("invalid matched support denominator")
        add(support, key(raw_key, 2), (counts, n, integer(omitted)))

    for raw_key, record in raw["forecasts"]:
        exact_fields(record, "probabilities engine_rows parent reference feasible row_keys")
        parent, ref, action = key(raw_key, 3)
        counts, n, _ = support[parent, ref]
        signature = hierarchy.cells[parent[0]].feasible
        rows = tuple((integer(e, 1), integer(t, 1)) for e, t in record["row_keys"])
        row_counts = {}
        for engine, _ in rows:
            row_counts[engine] = row_counts.get(engine, 0) + 1
        probabilities = tuple(map(rational, record["probabilities"]))
        if (len(counts) < minimum or tuple(record["parent"]) != parent
                or Action(record["reference"]) is not ref or tuple(map(Action, record["feasible"])) != signature
                or engine_pairs(record["engine_rows"], lambda x: integer(x, 1)) != counts
                or len(rows) != n or len(set(rows)) != n or tuple(sorted(rows)) != rows
                or tuple(sorted(row_counts.items())) != counts
                or rows_by_stratum.setdefault((parent, ref), rows) != rows
                or len(probabilities) != 4 or any(not 0 <= p <= 1 for p in probabilities)
                or sum(probabilities) != 1):
            raise ValueError("invalid forecast or common support population")
        add(forecasts, (parent, ref, action), Forecast(probabilities, counts, parent, ref, signature, rows))

    for raw_key, record, average, worst, eligible in raw["contrasts"]:
        exact_fields(record, "by_engine matched_rows omitted_rows")
        parent, ref, action = key(raw_key, 3)
        counts, n, omitted = support[parent, ref]
        items = engine_pairs(record["by_engine"], rational)
        contrast = Contrast(items, integer(record["matched_rows"], 1), integer(record["omitted_rows"]))
        if (len(counts) < minimum or action is ref or tuple(e for e, _ in items) != tuple(e for e, _ in counts)
                or (contrast.matched_rows, contrast.omitted_rows) != (n, omitted)
                or contrast.average != rational(average) or contrast.worst != rational(worst)
                or type(eligible) is not bool or contrast.eligible != eligible):
            raise ValueError("invalid matched contrast or strict B1 veto")
        add(contrasts, (parent, ref, action), contrast)
    expected = {(parent, ref, action) for (parent, ref), (counts, _, _) in support.items()
                if len(counts) >= minimum for action in hierarchy.cells[parent[0]].feasible}
    if set(forecasts) != expected or set(contrasts) != {item for item in expected if item[1] != item[2]}:
        raise ValueError("incomplete supported family")
    family = Family(fold, manifest, grid, hierarchy, references, MappingProxyType(contrasts),
                    MappingProxyType(forecasts), MappingProxyType(support), require_hash(raw["identity"]))
    if canonical(_family_json(family)) != canonical(raw):
        raise ValueError("family serialization mismatch")
    return family


@dataclass(frozen=True)
class FrozenScope:
    reference: str
    deployment: Family
    post_debit: Family
    comparators: dict
    paid_free: dict


def registry_keys(registry, plan, selected, pred_plan, settings):
    keys = registry["keys"]
    counts = {role: sum(key["role"] == role for key in keys) for role in ("pred", "shift", "test")}
    selected_hash = identity(selected)
    if (
        registry["schema"] != "s2-c-reporting-registry-v2"
        or registry["protected_plan"] != plan.protected_plan or registry["selection"] != selected_hash
        or registry["cohorts"]["pred"]["engines"] != sorted(pred_plan.predictor)
        or canonical(registry) != canonical(reporting_registry(pred_plan, settings, selected))
        or counts != {"pred": 6, "shift": 3318, "test": 660} or len(keys) != sum(counts.values())
        or any(type(k["fold"]) is not int or k["fold"] != plan.fold for k in keys)
        or len({identity(k) for k in keys}) != len(keys)
        or len(registry["compound_metrics"]) != 16 or len(registry["threshold_bindings"]) != 12
        or registry["optional_intervals"] is not False
        or any(registry["cohorts"][role] != {"size": PROTECTED_COHORT_SIZE, "plan": plan.protected_plan,
                                           "keys": "deferred-until-authorized-release"}
               for role in ("shift", "test"))
    ):
        raise ValueError("invalid historical reporting registry or role partition")
    return tuple(key for key in keys if key["role"] == plan.role)


def admit_fold(files, request, settings, plan):
    plan.verify(request, settings)
    if request.mode == EMPIRICAL_PROTECTED:
        pins = HISTORICAL_FOLDS[request.fold]
        if (set(files) != set(UPSTREAM_FILES)
                or tuple(sha(files[k]) for k in ("sealed.json", "frozen-fold.json", "reporting-registry.json")) != pins[1:4]
                or artifact_index({k: files[k] for k in MODELS}) != HISTORICAL_MODELS[request.fold]):
            raise PermissionError("foreign empirical TUNE seal, reporting registry or model")
    return _decode_frozen_fold(files, request, settings, plan)


def admit_historical_projections(freeze_raw, ordered_files, settings):
    """Authenticate five retained PRED/TUNE projections without protected IDs or release authority."""
    metadata = ("sealed.json", "frozen-fold.json", "reporting-registry.json")
    historical_freeze(freeze_raw, tuple({name: files[name] for name in metadata} for files in ordered_files))
    from .s2_scope import CONFIRMATION_HASH

    accepted = []
    supported = 0
    for fold, (files, pins) in enumerate(zip(ordered_files, HISTORICAL_FOLDS, strict=True)):
        if set(files) != set(UPSTREAM_FILES) or artifact_index({n: files[n] for n in MODELS}) != HISTORICAL_MODELS[fold]:
            raise PermissionError("historical projection has a foreign inventory or numeric model")
        upstream = identity(artifact_index(files))
        lineage = SimpleNamespace(
            fold=fold, a1b_manifest=pins[0], a1b_confirmation=CONFIRMATION_HASH, config=settings.fingerprint,
            historical_source=HISTORICAL_SOURCE, historical_runtime=HISTORICAL_RUNTIME,
            parent_scope=parse(files["sealed.json"])["scope"], upstream_manifest=upstream,
        )
        projection = SimpleNamespace(fold=fold, role="shift", role_engines=(), protected_plan=pins[4])
        _, _, scopes, _, _ = _decode_frozen_fold(files, lineage, settings, projection)
        for scope in scopes.values():
            comparisons = scope.deployment.comparisons.values()
            supported += len(comparisons)
            if any(record.eligible for record in comparisons):
                raise ValueError("the accepted empirical freeze has no eligible deployment contrasts")
        accepted.append((upstream, tuple((scope.reference, scope.deployment.fingerprint) for scope in scopes.values())))
    if supported != 4498:
        raise ValueError("historical supported deployment inventory differs")
    return tuple(accepted)


def _decode_frozen_fold(files, request, settings, plan):
    if set(files) != set(UPSTREAM_FILES) or identity(artifact_index(files)) != request.upstream_manifest:
        raise PermissionError("protected upstream inventory or hashes differ")
    pred = Request.from_mapping(parse(files["pred-request.json"]))
    pred_plan = FoldPlan.from_bytes(files["pred-plan.json"])
    if (
        (pred.fold, pred.role, pred.a1b_manifest, pred.a1b_confirmation, pred.config, pred.code, pred.runtime)
        != (request.fold, "pred", request.a1b_manifest, request.a1b_confirmation, request.config,
            request.historical_source, request.historical_runtime)
        or set(plan.role_engines) & set(pred_plan.predictor)
        or plan.protected_plan != pred_plan.protected_plan
    ):
        raise PermissionError("protected role overlaps or uses foreign model lineage")
    models = verify_models(files, pred, settings, pred_plan)
    seal = parse(files["sealed.json"])
    frozen = parse(files["frozen-fold.json"])
    selected = parse(files["selected-thresholds.json"])
    policy = parse(files["policy-config.json"])
    registry = parse(files["reporting-registry.json"])
    plans = parse(files["reference-plans.json"])
    families = parse(files["estimator-families.json"])
    branches = parse(files["branch-evidence.json"])
    index = artifact_index(files)
    reference_hash = index["reference-plans.json"]["sha256"]
    thresholds = selected["thresholds"]
    if (
        (seal["schema"], seal["stage"], seal["fold"], seal["scope"]) !=
        ("s2-c-seal-v1", "S2-TUNE", request.fold, request.parent_scope)
        or frozen["schema"] != "s2-c-frozen-fold-v1"
        or (frozen["fold"], frozen["protected_plan"], frozen["code"], frozen["runtime"]) !=
        (request.fold, plan.protected_plan, request.historical_source, request.historical_runtime)
        or frozen["selection"] != identity(selected) or frozen["config"] != identity(policy)
        or any(seal["artifacts"].get(name) != index[name] for name in TUNE_PROJECTION if name != "sealed.json")
        or frozen["artifacts"] != {k: v for k, v in seal["artifacts"].items() if k != "frozen-fold.json"}
        or any(frozen["upstream"].get(name) != index[name] for name in MODELS)
        or any(reference_hash != x["reference_plans"] for x in (policy, families, branches))
        or plans["schema"] != "s2-c-reference-plans-v1"
        or families["schema"] != "s2-c-estimator-families-v1"
        or branches["schema"] != "s2-c-branch-evidence-v1"
        or selected["schema"] != "s2-c-selected-thresholds-v1"
        or policy["schema"] != "s2-c-selected-policy-config-v1"
        or policy["selection"] != identity(selected) or policy["thresholds"] != thresholds
        or policy["settings"] != settings.fingerprint
        or {p: rational(v) for p, v in thresholds.items()} !=
        {"A": Fraction(3, 4), "B": Fraction(5, 8) if request.fold % 2 else Fraction(1, 2)}
        or any(policy[k] != settings.s2[k] for k in ("timely", "budget", "periodic", "edge_alarm_threshold",
                                                     "baseline_policies"))
        or any(policy[k] != settings.s1[k] for k in ("codec", "sender"))
        or policy["postreply"] != "selected-threshold-once-or-wait"
    ):
        raise ValueError("protected frozen lineage, selection or policy configuration differs")
    keys = registry_keys(registry, plan, selected, pred_plan, settings)
    reference, grid, hierarchy = reference_configuration(settings.s1)
    selected_config = identity((settings.fingerprint, request.a1b_manifest, thresholds))
    if (plans["selected_config"] != selected_config
            or any(canonical(plans[k]) != canonical(v) for k, v in
                   (("grid", grid), ("cells", hierarchy.cells), ("paths", hierarchy.paths)))):
        raise ValueError("frozen hierarchy or selected configuration differs")
    refs = MappingProxyType({p: FixedAge(rational(thresholds[p]), reference[0].settings.reference.request_age)
                             for p in grid.profiles})
    planned = []
    output = {}
    family_rows = {row["reference"]: row for row in families["scopes"]}
    branch_rows = {row["reference"]: row for row in branches["scopes"]}
    for profile in grid.profiles:
        tau = rational(thresholds[profile])
        for rate in settings.s2["budget"]["matched_bytes_per_100"]:
            base = policies(settings, profile, tau, rate, reference=reference)["fixed_age"].settings
            scope = {"profile": profile, "threshold": tau, "rate": rate, "cap": base.cap,
                     "codec": base.codec.fingerprint, "selected_config": selected_config,
                     "sender": base.sender, "request_age": base.reference.request_age}
            reference_id = identity(scope)
            planned.append({**scope, "identity": reference_id})
            row = family_rows[reference_id]
            decoded = [decode_family(row[name], fold=request.fold, manifest=request.a1b_manifest,
                                     grid=grid, hierarchy=hierarchy, references=refs, profile=profile,
                                     minimum=settings.s1["coverage"]["min_branch_engines"],
                                     predictor=pred_plan.predictor)
                       for name in ("deployment", "diagnostics")]
            adapters = policies(settings, profile, tau, rate, decoded[0], reference=reference)
            descriptors = {
                name: {"threshold": (item.edge_threshold if name == "edge_alarm"
                                     else item.settings.reference.warning_threshold),
                       "rate": item.settings.rate, "cap": item.settings.cap, "period": item.period,
                       "codec": item.settings.codec.fingerprint,
                       "family": item.monitor.fingerprint if item.monitor is not None else None,
                       "budget_matched": name != "full"}
                for name, item in adapters.items()
            }
            if canonical(descriptors) != canonical(row["policies"]):
                raise ValueError("frozen policy descriptors differ")
            comparators = {}
            if set(row["comparators"]) != set(Action):
                raise ValueError("missing frozen OOF comparator")
            for action, comparator in row["comparators"].items():
                action = Action(action)
                if comparator == {"status": "UNAVAILABLE", "reason": "no feasible OOF branches"}:
                    comparators[action] = None
                else:
                    probs = tuple(map(rational, comparator["probabilities"]))
                    ids = integer_ids(comparator["engines"])
                    if (comparator["status"] != "AVAILABLE" or not ids or not set(ids) <= set(pred_plan.predictor)
                            or len(probs) != 4 or sum(probs) != 1 or any(not 0 <= p <= 1 for p in probs)):
                        raise ValueError("invalid frozen action comparator")
                    comparators[action] = probs
            pairs = {}
            for pair in branch_rows[reference_id]["paid_free"]:
                key = integer(pair["engine"], 1), integer(pair["cycle"], 1)
                if (key in pairs or key[0] not in pred_plan.predictor
                        or pair["debit"] != adapters["decision_aware"].costs[Action.REQUEST]):
                    raise ValueError("invalid same-prefix paid/free evidence")
                pairs[key] = (Outcome(pair["paid"]), Outcome(pair["free"]))
            if any(not set(item.row_keys) <= pairs.keys() for key, item in decoded[0].forecasts.items()
                   if key[-1] is Action.REQUEST):
                raise ValueError("missing frozen common-support paid/free rows")
            output[profile, rate] = FrozenScope(reference_id, *decoded, comparators, pairs)
    if (
        canonical(planned) != canonical(plans["references"])
        or len(families["scopes"]) != len(family_rows) or len(branches["scopes"]) != len(branch_rows)
        or set(family_rows) != {scope.reference for scope in output.values()} or set(branch_rows) != set(family_rows)
    ):
        raise ValueError("duplicate or foreign frozen configuration")
    return models, reference, output, keys, pred_plan


def infer_streams(rows, endpoints, plan, settings, models, pred_plan):
    expected = tuple((e, t) for e in plan.role_engines for t in range(1, endpoints[e] + 1))
    full = predict(models[0], rows, settings)
    if tuple(full.index) != expected:
        raise ValueError("incomplete or misaligned full-model predictions")
    streams = {"p_full": {key: Fraction(float(v)) for key, v in full.items()}}
    if plan.role == "shift":
        crossfit = {}
        for index, (_, training, evaluation) in enumerate(model_specs(pred_plan)[1:]):
            model = models[index + 1]
            if ((model["inner_index"], tuple(model["training_ids"]), tuple(model["evaluation_ids"]))
                    != (index, training, evaluation)):
                raise ValueError("ambiguous inner-model lineage")
            ids = {e for e, assigned in zip(plan.role_engines, plan.assignment) if assigned == index}
            if ids:
                local = rows[rows["unit"].isin(ids)]
                out = predict(model, local, settings)
                if tuple(out.index) != tuple(key for key in expected if key[0] in ids):
                    raise ValueError("incomplete assigned cross-fit predictions")
                crossfit.update((key, Fraction(float(v))) for key, v in out.items())
        streams["p_cf"] = {key: crossfit[key] for key in expected}
    if any(not 0 <= v <= 1 for stream in streams.values() for v in stream.values()):
        raise ValueError("invalid protected stream probability")
    return streams


def a1c(full, endpoints, engines, climatology, settings):
    if not 0 < climatology < 1:
        raise ValueError("invalid frozen climatology")
    expected = {(e, t) for e in engines for t in range(1, endpoints[e] + 1)}
    if not expected or set(full) != expected or any(not 0 <= p <= 1 for p in full.values()):
        raise ValueError("missing or invalid A1c score keys")
    horizon = settings.s1["predictor"]["horizon"]
    scores, classes, breadth = [], [0, 0], [set(), set()]
    for engine in engines:
        full_score, base_score = [], []
        for cycle in range(1, endpoints[engine] + 1):
            target = int(endpoints[engine] - cycle <= horizon)
            classes[target] += 1
            breadth[target].add(engine)
            full_score.append((full[engine, cycle] - target) ** 2)
            base_score.append((climatology - target) ** 2)
        b, c = mean(full_score), mean(base_score)
        scores.append((engine, b, c, b - c))
    coverage = {"engines": len(engines), "rows": len(expected), "class_rows": classes,
                "class_engines": list(map(len, breadth)), "replacement_sensitivity": Fraction(2, len(engines))}
    spec = settings.s1["coverage"]
    complete = (len(engines) == 20 and len(engines) >= spec["shift_min_engines"] and len(expected) >= 40
                and min(classes) >= 20 and min(map(len, breadth)) >= 10
                and coverage["replacement_sensitivity"] <= rational(spec["shift_eta"]))
    contrast = mean(row[-1] for row in scores)
    return {"by_engine": scores, "mean": contrast, "coverage": coverage,
            "full_mean": mean(row[1] for row in scores), "climatology_mean": mean(row[2] for row in scores),
            "contrast_range": (min(row[-1] for row in scores), max(row[-1] for row in scores)),
            "contrast_mean_squared_deviation": mean((row[-1] - contrast)**2 for row in scores),
            "coverage_complete": complete,
            "status": ("INCONCLUSIVE" if not complete else "PASS" if contrast < 0 else "FAIL")}


def shift_disposition(folds):
    records = {row["fold"]: row for row in folds}
    if len(records) != len(folds) or set(records) != set(range(5)):
        return "INCONCLUSIVE"
    if any(row["structural"] != "PASS" or row["reporting"] != "COMPLETE" for row in records.values()):
        return "STRUCTURAL-FAIL"
    scores = [row["a1c"] for row in records.values()]
    complete = [s for s in scores if s["coverage_complete"]]
    if any(rational(s["mean"]) >= 0 for s in complete):
        return "FAIL"
    return "PASS" if len(complete) == 5 else "INCONCLUSIVE"
