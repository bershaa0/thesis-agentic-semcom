from dataclasses import replace
from fractions import Fraction
from pathlib import Path
import runpy

import pytest

from thesis_lab.s1_pilot import reference_configuration
from thesis_lab.s1_scope import canonical, identity, parse
from thesis_lab.s2_protected import a1c, admit_fold, historical_freeze, infer_streams, shift_disposition
from thesis_lab.s2_scope import (CONFIRMATION_HASH, EMPIRICAL_PROTECTED, Request,
                                 artifact_index, protected_payload, request_from_mapping)
from test_s2_scope import stage_fixture

HELPER = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/prepare_s2_protected.py"))


@pytest.fixture(scope="session")
def settings():
    return HELPER["approved_settings"]()


@pytest.fixture(scope="session")
def projections(settings):
    reference = reference_configuration(settings.s1)
    return tuple(HELPER["fixture_projection"](fold, settings, reference) for fold in range(5))


@pytest.fixture(scope="session")
def freeze(settings, projections):
    return HELPER["generated_freeze"](settings, projections)


def inputs(settings, projection, freeze, role="shift", size=20, descriptor=None):
    lock = {"schema": "s2-c-generated-prereg-v1", "state": "LOCKED", "freeze": identity(freeze),
            "settings": settings.fingerprint, "code": "c" * 64, "runtime": "d" * 64}
    return HELPER["generated_input"](
        role, projection[1].fold, settings, projection, code=lock["code"], runtime=lock["runtime"],
        descriptor=descriptor or identity(("descriptor", role, projection[1].fold)),
        freeze=identity(freeze), prereg=identity(lock), prerequisite=identity(lock), size=size,
    )


def frame(request, settings, plan, package):
    return protected_payload(request, settings, plan,
                             *(package[name] for name in ("header.json", "rows.csv", "endpoints.json")))


def test_protected_version_and_historical_compatibility(settings, projections, freeze):
    history, *_ = stage_fixture()
    assert Request.from_mapping(parse(canonical(history))) == history
    assert request_from_mapping(parse(canonical(history))) == history
    request, plan, package, _ = inputs(settings, projections[0], freeze)
    assert request_from_mapping(parse(canonical(request))) == request
    for changes in ({"mode": EMPIRICAL_PROTECTED}, {"mode": "synthetic-audit"}, {"stage": "S2-TEST"},
                    {"role": "test"}, {"a1b_confirmation": CONFIRMATION_HASH}):
        with pytest.raises(PermissionError):
            replace(request, **changes)
    for changes in ({"assignment": plan.assignment[::-1]}, {"inventory": plan.inventory + 1}):
        wrong = replace(plan, **changes)
        with pytest.raises(ValueError):
            wrong.verify(replace(request, plan=identity(wrong)), settings)
    wrong = {**package, "header.json": canonical({**parse(package["header.json"]), "role": "test"})}
    with pytest.raises(PermissionError):
        frame(request, settings, plan, wrong)


@pytest.mark.parametrize("file", ["frozen-fold.json", "full-model.json", "selected-thresholds.json"])
def test_content_substitution(settings, projections, freeze, file):
    request, plan, _, upstream = inputs(settings, projections[0], freeze)
    foreign = {**upstream, file: projections[1][0][file]}
    with pytest.raises(PermissionError):
        admit_fold(foreign, request, settings, plan)
    with pytest.raises((PermissionError, ValueError)):
        admit_fold(foreign, replace(request, upstream_manifest=identity(artifact_index(foreign))), settings, plan)


def test_portable_predictor_and_exact_lineage(settings, projections, freeze):
    request, plan, package, upstream = inputs(settings, projections[0], freeze)
    rows, ends = frame(request, settings, plan, package)
    models, _, _, keys, pred = admit_fold(upstream, request, settings, plan)
    first = infer_streams(rows, ends, plan, settings, models, pred)
    assert first == infer_streams(rows, ends, plan, settings, models, pred)
    assert first["p_full"].keys() == first["p_cf"].keys()
    even, odd = plan.role_engines[:2]
    assert first["p_full"][even, 34] == first["p_cf"][even, 34]
    assert first["p_full"][odd, 34] < first["p_cf"][odd, 34]
    assert len(keys) == 3318
    with pytest.raises(ValueError, match="ambiguous"):
        infer_streams(rows, ends, plan, settings, (models[0], models[2], models[1]), pred)


@pytest.mark.parametrize(("prediction", "status"), [("ideal", "PASS"), ("neutral", "FAIL"), ("inverted", "FAIL")])
def test_a1c_direction_and_no_pooling(settings, prediction, status):
    engines = tuple(range(1001, 1021))
    ends = dict.fromkeys(engines, 34)
    equality = Fraction(1, 2)
    full = {(e, cycle): (Fraction(int(cycle >= 4)) if prediction == "ideal" else
                         Fraction(int(cycle < 4)) if prediction == "inverted" else equality)
            for e in engines for cycle in range(1, 35)}
    observed = a1c(full, ends, engines, equality, settings)
    best = a1c({(e, t): Fraction(int(t >= 4)) for e, t in full}, ends, engines, equality, settings)
    folds = [{"fold": f, "structural": "PASS", "reporting": "COMPLETE",
              "a1c": parse(canonical(observed if f == 4 else best))} for f in range(5)]
    assert shift_disposition(folds) == status
    assert shift_disposition(folds[:-1]) == "INCONCLUSIVE"
    full.pop(next(iter(full)))
    with pytest.raises(ValueError, match="score keys"):
        a1c(full, ends, engines, equality, settings)


def test_generated_record_cannot_authenticate_historical_freeze(freeze):
    with pytest.raises(PermissionError, match="pinned raw hash"):
        historical_freeze(canonical(freeze), ())
