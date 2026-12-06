import pytest

from thesis_lab import s2_predictor
from thesis_lab.s1_scope import canonical, parse
from thesis_lab.s2_scope import load_local_payload

from test_s2_scope import stage_fixture


@pytest.fixture
def fitted(monkeypatch):
    request, settings, plan, header, rows, ends = stage_fixture()
    frame, endpoints = load_local_payload(request, settings, plan, header, rows, ends)
    real_fit = s2_predictor._fit
    calls = []

    def fit(frame, *args, **kwargs):
        calls.append(tuple(sorted(set(frame["unit"]))))
        return real_fit(frame, *args, **kwargs)

    monkeypatch.setattr(s2_predictor, "_fit", fit)
    files = s2_predictor.fit_predictors(request, settings, plan, frame, endpoints)
    assert calls == [tuple(sorted(ids)) for ids in (plan.predictor, plan.inner[1], plan.inner[0])]
    def forbidden(*args, **kwargs):
        pytest.fail("reconstruction or tuning attempted to fit")
    monkeypatch.setattr(s2_predictor, "_fit", forbidden)
    return request, settings, plan, frame, endpoints, files


def test_s2_exact_three_fits_and_no_refit_complete_oof(fitted):
    request, settings, plan, rows, ends, files = fitted
    assert s2_predictor.rebuild_predictor_evidence(request, settings, plan, rows, ends, files) == files
    models, oof = s2_predictor.verify_oof(files, request, settings, plan)
    assert len(oof["streams"]) == 40
    assert all(len(item["keys"]) == 34 for item in oof["streams"])
    assert all(model["binary_climatology"] == {"numerator": 31, "denominator": 34} for model in models)
    assert set(files) == set(s2_predictor.PRED_FILES)


@pytest.mark.parametrize("damage", ["missing", "duplicate-cycle", "wrong-model", "endpoint", "nonprobability", "foreign-role"])
def test_s2_derived_oof_rejects_substitution(fitted, damage):
    request, settings, plan, _, _, files = fitted
    bundle = parse(files["oof-replay.json"])
    item = bundle["streams"][0]
    if damage == "missing":
        bundle["streams"].pop()
    elif damage == "duplicate-cycle":
        item["keys"][1] = item["keys"][0]
    elif damage == "wrong-model":
        item["inner_index"] = 1 - item["inner_index"]
    elif damage == "endpoint":
        item["endpoint"] += 1
    elif damage == "nonprobability":
        item["risks"][0] = {"numerator": 2, "denominator": 1}
    else:
        bundle["role"] = "tune"
    with pytest.raises((ValueError, PermissionError)):
        s2_predictor.verify_oof({**files, "oof-replay.json": canonical(bundle)}, request, settings, plan)


def test_s2_training_rejects_single_class():
    request, settings, plan, header, raw, ends = stage_fixture(length=30)
    rows, endpoints = load_local_payload(request, settings, plan, header, raw, ends)
    with pytest.raises(ValueError, match="both training classes"):
        s2_predictor.fit_predictors(request, settings, plan, rows, endpoints)
