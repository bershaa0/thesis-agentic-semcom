"""Portable full and retained inner predictors and certified derived OOF streams."""

from fractions import Fraction
import math
import platform
from types import SimpleNamespace

import numpy as np
import pandas as pd
import sklearn

from .access import mean
from .predictor import _fit
from .s1_pilot import _encode_tree, _predict_from_prior, labels_for
from .s1_scope import canonical, identity, parse, rational, require_hash, sha
from .s1_trusted import exact_fields

MODELS = ("full-model.json", "inner0-model.json", "inner1-model.json")
PRED_FILES = (*MODELS, "oof-replay.json", "pred-evidence.json")
MODEL_FIELDS = (
    "schema fold model_role inner_index a1b_manifest config source_data training_ids evaluation_ids "
    "training_keys_hash training_labels_hash feature_spec predictor_params training_prior "
    "binary_climatology trees lineage fit_receipt"
)


def _assert_runtime(settings):
    inherited = settings.s1
    if (platform.python_version(), np.__version__, sklearn.__version__) != (
        inherited["python"], inherited["numpy"], inherited["scikit_learn"],
    ):
        raise RuntimeError("incorrect pinned S2 Python, NumPy or scikit-learn")


def model_specs(plan):
    return ((None, plan.predictor, ()), (0, plan.inner[1], plan.inner[0]), (1, plan.inner[0], plan.inner[1]))


def _model_context(request, settings, spec):
    index, training, evaluation = spec
    predict = settings.s1["predictor"]
    return {
        "schema": "s2-c-numeric-model-v1", "fold": request.fold,
        "model_role": "full" if index is None else "inner", "inner_index": index,
        "a1b_manifest": request.a1b_manifest, "config": request.config, "source_data": request.data,
        "training_ids": list(training), "evaluation_ids": list(evaluation),
        "feature_spec": {k: v for k, v in predict.items() if k != "model"},
        "predictor_params": predict["model"],
    }


def _seal_metadata(model, request):
    metadata = {k: v for k, v in model.items() if k not in {"lineage", "fit_receipt"}}
    lineage = identity([request.code, request.runtime, metadata])
    return {"lineage": lineage, "fit_receipt": identity([request.scope, lineage])}


def _training_evidence(rows, endpoints, settings, training):
    frame = rows[rows["unit"].isin(training)]
    labels = labels_for(frame, endpoints, settings.s1["predictor"]["horizon"])
    if set(labels.values()) != {0, 1}:
        raise ValueError("both training classes required for each retained fit")
    counts = {engine: [0, 0] for engine in training}
    for (engine, _), value in labels.items():
        counts[engine][value] += 1
    return frame, {
        "training_keys_hash": identity(list(labels)),
        "training_labels_hash": identity(list(labels.items())),
        "training_prior": Fraction(sum(labels.values()), len(labels)),
        "binary_climatology": mean(Fraction(positive, negative + positive)
                                   for negative, positive in counts.values()),
    }, counts


def _verify_trees(trees, params):
    def node(value, level):
        if type(value) is not list:
            raise ValueError("invalid numeric tree record")
        if (len(value) == 2 and value[0] == "leaf" and type(value[1]) is float
                and math.isfinite(value[1])):
            return
        if (len(value) != 5 or value[0] != "split" or level >= params["max_depth"]
                or type(value[1]) is not int or not 0 <= value[1] < 63
                or type(value[2]) is not float or not math.isfinite(value[2])):
            raise ValueError("invalid tree split, feature or depth")
        node(value[3], level+1)
        node(value[4], level+1)

    if type(trees) is not list or len(trees) != params["n_estimators"]:
        raise ValueError("incorrect fitted stage count")
    for tree in trees:
        node(tree, 0)


def verify_models(files, request, settings, plan):
    plan.verify(request, settings)
    models = []
    for name, spec in zip(MODELS, model_specs(plan)):
        model = exact_fields(parse(files[name]), MODEL_FIELDS)
        bound = _model_context(request, settings, spec)
        if any(model[k] != value for k, value in bound.items()) or any(
            model[k] != value for k, value in _seal_metadata(model, request).items()
        ):
            raise PermissionError("foreign or changed retained model")
        for field in ("training_prior", "binary_climatology"):
            if not 0 < rational(model[field]) < 1:
                raise ValueError("two-class training baseline must be interior")
        require_hash(model["training_keys_hash"])
        require_hash(model["training_labels_hash"])
        _verify_trees(model["trees"], model["predictor_params"])
        models.append(model)
    return tuple(models)


def predict(model, rows, settings):
    _assert_runtime(settings)
    return _predict_from_prior(rows, settings.s1["predictor"], float(rational(model["training_prior"])), model["trees"])


def _bundle(request, files, models, rows, endpoints, settings):
    streams = []
    for index, (name, model) in enumerate(zip(MODELS[1:], models[1:])):
        evaluated = rows[rows["unit"].isin(model["evaluation_ids"])]
        risk = predict(model, evaluated, settings)
        for engine in model["evaluation_ids"]:
            local = risk.xs(engine, level="unit")
            streams.append({"engine": engine, "inner_index": index, "model_sha256": sha(files[name]),
                            "lineage_sha256": model["lineage"], "endpoint": endpoints[engine],
                            "keys": [(engine, int(cycle)) for cycle in local.index],
                            "risks": [Fraction(float(value)) for value in local]})
    return {**_bundle_context(request, files, models), "streams": sorted(streams, key=lambda x: x["engine"])}


def _bundle_context(request, files, models):
    return {"schema": "s2-c-oof-replay-v1", "fold": request.fold, "role": "pred-oof-derived",
            "a1b_confirmation": request.a1b_confirmation, "a1b_manifest": request.a1b_manifest,
            "source_data": request.data, "config": request.config, "code": request.code,
            "runtime": request.runtime, "pred_scope": request.scope,
            "models": [{"sha256": sha(files[name]), "lineage_sha256": model["lineage"]}
                       for name, model in zip(MODELS[1:], models[1:])]}


def _represented_probability(raw):
    value = rational(raw)
    return 0 <= value <= 1 and Fraction(float(value)) == value


def verify_oof(files, request, settings, plan):
    models = verify_models(files, request, settings, plan)
    bundle = exact_fields(parse(files["oof-replay.json"]),
                          "schema fold role a1b_confirmation a1b_manifest source_data config code runtime pred_scope models streams")
    if any(bundle[k] != value for k, value in _bundle_context(request, files, models).items()):
        raise PermissionError("derived OOF bundle has foreign provenance")
    if type(bundle["streams"]) is not list or len(bundle["streams"]) != 40:
        raise ValueError("all 40 OOF engines required")
    for stream, engine in zip(bundle["streams"], sorted(plan.predictor)):
        exact_fields(stream, "engine inner_index model_sha256 lineage_sha256 endpoint keys risks")
        index = 0 if engine in plan.inner[0] else 1
        model = models[index+1]
        endpoint = stream["endpoint"]
        if (type(stream["engine"]) is not int or type(stream["inner_index"]) is not int
                or (stream["engine"], stream["inner_index"], stream["model_sha256"], stream["lineage_sha256"])
                != (engine, index, sha(files[MODELS[index+1]]), model["lineage"])
                or engine in model["training_ids"] or type(endpoint) is not int or endpoint < 1
                or type(stream["risks"]) is not list or len(stream["risks"]) != endpoint
                or type(stream["keys"]) is not list or len(stream["keys"]) != endpoint
                or any(type(pair) is not list or len(pair) != 2 or any(type(v) is not int for v in pair)
                       or pair != [engine, cycle] for cycle, pair in enumerate(stream["keys"], 1))
                or any(not _represented_probability(risk) for risk in stream["risks"])):
            raise ValueError("OOF keys, held-out model or complete trajectory changed")
    if "pred-evidence.json" in files:
        evidence = exact_fields(parse(files["pred-evidence.json"]),
                                "schema scope data fit_inventory oof portable_equivalence final_family")
        supports = evidence["fit_inventory"]
        if type(supports) is not list or len(supports) != 3 or evidence != _evidence(request, files, supports):
            raise PermissionError("missing or foreign retained-fit certification")
        for support, name, model in zip(supports, MODELS, models):
            exact_fields(support, "model class_support fit_receipt")
            shown = support["class_support"]
            if (support["model"] != name or support["fit_receipt"] != model["fit_receipt"]
                    or type(shown) is not list or len(shown) != len(model["training_ids"])):
                raise PermissionError("retained-fit provenance mismatch")
            for pair, engine in zip(shown, sorted(model["training_ids"])):
                if (type(pair) is not list or len(pair) != 2 or pair[0] != engine or type(pair[1]) is not list
                        or len(pair[1]) != 2 or any(type(n) is not int or n < 0 for n in pair[1])
                        or not sum(pair[1])):
                    raise ValueError("invalid own-training support")
            if (rational(model["binary_climatology"]) != mean(Fraction(y, x+y) for _, (x, y) in shown)
                    or rational(model["training_prior"]) !=
                    Fraction(sum(y for _, (_, y) in shown), sum(x+y for _, (x, y) in shown))):
                raise ValueError("retained fit climatology differs from own-training support")
    return models, bundle


def fit_predictors(request, settings, plan, rows, endpoints):
    _assert_runtime(settings)
    plan.verify(request, settings)
    if request.role != "pred":
        raise PermissionError("model fitting requires the PRED role")
    files = {}
    supports = []
    for name, spec in zip(MODELS, model_specs(plan)):
        index, training, evaluation = spec
        frame, evidence, counts = _training_evidence(rows, endpoints, settings, training)
        params = settings.s1["predictor"]
        scope = SimpleNamespace(outer=SimpleNamespace(fold_id=request.fold), fingerprint=request.a1b_manifest)
        fitted = _fit(frame, pd.Series({e: endpoints[e] for e in training}), scope, index,
                      evaluation, params["window"], params["model"])
        if list(fitted._model.classes_) != [0, 1]:
            raise ValueError("unexpected binary class order")
        trees = [_encode_tree(stage[0].tree_) for stage in fitted._model.estimators_]
        model = {**_model_context(request, settings, spec), **evidence, "trees": trees}
        model.update(_seal_metadata(model, request))
        files[name] = canonical(model)
        evaluate = rows[rows["unit"].isin(evaluation)] if evaluation else frame
        portable = predict(parse(files[name]), evaluate, settings)
        live = fitted.predict_risk(evaluate)
        if not portable.index.equals(live.index) or not np.array_equal(portable.to_numpy(), live.to_numpy()):
            raise ValueError("portable numeric predictions differ from the live fit")
        supports.append({"model": name, "class_support": [(e, counts[e]) for e in sorted(counts)],
                         "fit_receipt": model["fit_receipt"]})
    models = verify_models(files, request, settings, plan)
    files["oof-replay.json"] = canonical(_bundle(request, files, models, rows, endpoints, settings))
    files["pred-evidence.json"] = canonical(_evidence(request, files, supports))
    return files


def _evidence(request, files, supports):
    return {"schema": "s2-c-pred-evidence-v1", "scope": request.scope, "data": request.data,
            "fit_inventory": supports, "oof": sha(files["oof-replay.json"]),
            "portable_equivalence": "EXACT", "final_family": "DEFERRED_UNTIL_TUNE_SELECTION"}


def rebuild_predictor_evidence(request, settings, plan, rows, endpoints, files):
    if request.role != "pred" or set(files) != set(PRED_FILES):
        raise PermissionError("unexpected predictor output inventory or reconstruction role")
    models, _ = verify_oof(files, request, settings, plan)
    supports = []
    for name, spec, model in zip(MODELS, model_specs(plan), models):
        _, evidence, counts = _training_evidence(rows, endpoints, settings, spec[1])
        if any(canonical(model[key]) != canonical(value) for key, value in evidence.items()):
            raise ValueError("training keys, labels or comparator differ from certified data")
        supports.append({"model": name, "class_support": [(e, counts[e]) for e in sorted(counts)],
                         "fit_receipt": model["fit_receipt"]})
    if (files["oof-replay.json"] != canonical(_bundle(request, files, models, rows, endpoints, settings))
            or files["pred-evidence.json"] != canonical(_evidence(request, files, supports))):
        raise ValueError("pred outputs differ from independent no-fit reconstruction")
    return files
