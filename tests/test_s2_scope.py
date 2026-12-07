from dataclasses import replace
from pathlib import Path
import re

import pandas as pd
import pytest

from thesis_lab.data import COLS
from thesis_lab.s1_scope import canonical, encode_rows, identity, parse, sha
from thesis_lab.s2_scope import (
    CONFIRMATION_HASH, PRODUCTION, FoldPlan, Request, Settings, load_local_payload, parse_document,
)

ROOT = Path(__file__).resolve().parents[1]
# ENG S1 terminal acceptance da01a7450db8eabc0d36ae0f0aab34ca1dbe5f2d, fold 1.
ACCEPTED_FOLD1_RESULT = "d627314d023221b1214e35615fa2efe60befe58722b42f35c229b895ac38805a"
# ENG S2 implementation contract 6a94c14faf39d731a12d379a7716c4c6d571f78f, Section 2.
ACCEPTED_A1B_CONFIRMATION = "35c9a2f133739c85b871b09e0da6e7b40f2d51e62ab28ebe8d4f0af182676159"


def settings_for_test():
    return Settings((ROOT/"configs/s2_prospective_settings.json").read_bytes(),
                    (ROOT/"configs/s1_prospective_settings.json").read_bytes())


def generated_frame(engines, length=34):
    return pd.DataFrame(
        [(engine, cycle, *[float(cycle + (engine % 7) * sensor/10) for sensor in range(len(COLS)-2)])
         for engine in sorted(engines) for cycle in range(1, length+1)],
        columns=COLS,
    )


def stage_fixture(role="pred", fold=0, *, parent="1"*64, upstream=None, length=34):
    settings = settings_for_test()
    predictor = tuple(range(1040, 1000, -1))
    engines = predictor if role == "pred" else tuple(range(1041, 1061))
    plan = FoldPlan(fold, engines, predictor, (predictor[:20], predictor[20:]), "2"*64)
    rows = encode_rows(generated_frame(engines, length))
    ends = canonical([(engine, length) for engine in sorted(engines)])
    request = Request("fixture", fold, f"{role}{fold}", "synthetic-audit",
                      "S2-PRED" if role == "pred" else "S2-TUNE", role,
                      "final-fit-oof-build" if role == "pred" else "tune-freeze", "3"*64,
                      "4"*64, parent, "5"*64, identity([sha(rows), sha(ends)]), identity(plan),
                      settings.fingerprint, "6"*64, "7"*64, "8"*64, upstream)
    header = canonical({"schema": "s2-c-payload-v1", "authority": "trusted-researcher",
                        "scope": request.scope, "role": role, "source": "generated",
                        "data": request.data, "parent": parent, "rows": sha(rows), "endpoints": sha(ends)})
    return request, settings, plan, header, rows, ends


def test_s2_scope_exact_payload_and_role():
    request, settings, plan, header, rows, ends = stage_fixture()
    frame, endpoints = load_local_payload(request, settings, plan, header, rows, ends)
    assert len(frame) == 40*34 and endpoints == {engine: 34 for engine in plan.predictor}
    with pytest.raises(PermissionError):
        load_local_payload(request, settings, plan, header, rows, ends[:-1])
    with pytest.raises(PermissionError):
        load_local_payload(request, settings, plan, canonical({**parse(header), "role": "shift"}), rows, ends)
    with pytest.raises(PermissionError):
        replace(request, a1b_confirmation=CONFIRMATION_HASH)
    with pytest.raises(PermissionError):
        replace(request, mode="empirical-development")
    with pytest.raises(PermissionError):
        replace(request, stage="S2-TUNE")
    with pytest.raises(ValueError):
        replace(plan, inner=plan.inner[::-1])


def test_s2_document_raw_pin_precedes_decode():
    raw = b'{ "field": 1 }'
    assert parse_document(raw, sha(raw)) == {"field": 1}
    with pytest.raises(PermissionError):
        parse_document(b'{"field":1}', sha(raw))
    raw = b'{"field":1, "field":2}'
    with pytest.raises(ValueError, match="duplicate"):
        parse_document(raw, sha(raw))


def test_s2_production_history_matches_independent_eng_identities():
    assert PRODUCTION.folds[1][2] == ACCEPTED_FOLD1_RESULT
    assert PRODUCTION.confirmation == CONFIRMATION_HASH == ACCEPTED_A1B_CONFIRMATION


def test_s2_production_history_pins_have_canonical_digest_format():
    assert len(PRODUCTION.folds) == len(PRODUCTION.membership) == 5
    assert all(len(fold) == 4 for fold in PRODUCTION.folds)
    named_pins = {name: getattr(PRODUCTION, name) for name in ("confirmation", "registry", "ledger", "terminal")}
    named_pins.update({
        f"fold{n}.{field}": digest
        for n, fold in enumerate(PRODUCTION.folds)
        for field, digest in zip(("manifest", "schedule", "result", "seal"), fold)
    })
    named_pins.update({f"fold{n}.membership": digest for n, digest in enumerate(PRODUCTION.membership)})
    for name, digest in named_pins.items():
        assert re.fullmatch(r"[0-9a-f]{64}", digest), name
    # Review references are Git commit identities.
    assert re.fullmatch(r"[0-9a-f]{40}", PRODUCTION.eng)
    assert re.fullmatch(r"[0-9a-f]{40}", PRODUCTION.res)


def test_s2_historical_exact_five_and_reject_replacement():
    from types import SimpleNamespace
    from thesis_lab.data import outer_folds
    from thesis_lab.s1_scope import PilotConfig, compile_schedule
    from thesis_lab.s2_scope import HistoricalPins, historical_confirmation, historical_fold

    settings = settings_for_test()
    pilot = PilotConfig("synthetic-audit", "a"*64, "b"*64, settings.inherited)
    original, allocations = [], []
    for fold, outer in enumerate(outer_folds(range(1001, 1101))):
        schedule = compile_schedule(pilot, outer)
        candidate = schedule.candidates[0]
        request = SimpleNamespace(config=pilot.fingerprint, fold=fold, study="generated-s1",
                                  scope=identity(("generated-scope", fold)), data=identity(("generated-reserve", fold)),
                                  schedule=schedule.fingerprint)
        result = canonical({"scope": request.scope, "science": {"selected": 40, "s_plan": "PASS",
            "attempts": [{"p": size, "status": status} for size, status in (
                (40, "PASS"), (42, "NOT_RUN_FIRST_ADMISSIBLE"), (44, "NOT_RUN_FIRST_ADMISSIBLE"))]}})
        seal = canonical({"scope": request.scope, "selected": 40, "result": sha(result)})
        membership = canonical({"fold": fold, "reserve": schedule.reserve})
        manifest = {"schema": "a1b-selected-manifest-v1", "config": request.config, "fold": fold,
                    "holdout": schedule.holdout, "inner": candidate.inner, "membership": sha(membership),
                    "pilot_excluded": sorted(set(range(1001, 1101))-set(schedule.reserve)), "pilot_pool": schedule.pool,
                    "predictor": candidate.predictor, "reserve": schedule.reserve, "reserve_data": request.data,
                    "schedule": schedule.fingerprint, "scope": request.scope, "seal": sha(seal),
                    "selection_result": sha(result), "shift": candidate.shift.engines, "shift_plan": identity(candidate.shift),
                    "study": request.study, "test": outer.test, "tune": outer.tune}
        raw = canonical(manifest)
        original.append((raw, schedule, request, result, seal, membership))
        allocations.append((sha(raw), schedule.fingerprint, sha(result), sha(seal)))
    confirmation = canonical({"authority": "generated named fixture", "eng": "a"*40, "res": "b"*40,
        "manifests": [{"fold": fold, "manifest": manifest, "schedule": schedule, "result": result,
                       "seal": seal, "counts": {"pred": 40, "shift": 20, "tune": 20, "test": 20}}
                      for fold, (manifest, schedule, result, seal) in enumerate(allocations)],
        "no_fit_authority": True, "no_protected_access_authority": True, "no_reallocation": True,
        "registry": "3"*64, "schema": "a1b-researcher-confirmation-v1", "status": "IRREVERSIBLY_CONFIRMED",
        "study": "generated-s1", "terminal_ledger": "4"*64})
    pins = HistoricalPins(sha(confirmation), "generated-s1", "3"*64, "4"*64, "5"*64,
                          "a"*40, "b"*40, tuple(allocations))
    historical_confirmation(confirmation, pins)
    for k, (raw, schedule, request, result, seal, membership) in enumerate(original):
        assert historical_fold(raw, pins, k, schedule, request, result, seal, membership)["fold"] == k
        if k == 1:
            with pytest.raises(PermissionError):
                historical_fold(raw, pins, k, schedule, request, result + b"\n", seal, membership)
        other = parse(raw)
        other["predicted"] = other.pop("predictor")
        with pytest.raises(PermissionError):
            historical_fold(canonical(other), pins, k, schedule, request, result, seal, membership)
        other["predictor"] = other.pop("predicted")[::-1]
        substituted = canonical(other)
        changed = (sha(substituted), *pins.folds[k][1:])
        alternative = replace(pins, folds=pins.folds[:k] + (changed,) + pins.folds[k+1:])
        with pytest.raises(PermissionError):
            historical_fold(substituted, alternative, k, schedule, request, result, seal, membership)
    wrong = parse(confirmation)
    wrong["eng"] = "0"*40
    with pytest.raises(PermissionError):
        historical_confirmation(canonical(wrong), replace(pins, confirmation=identity(wrong)))

    # Use the published result digest in an otherwise generated confirmation.
    fixture = parse(confirmation)
    fixture["manifests"][1]["result"] = ACCEPTED_FOLD1_RESULT
    raw = canonical(fixture)
    manifest, schedule, _, seal = pins.folds[1]
    fold1 = (manifest, schedule, PRODUCTION.folds[1][2], seal)
    exact = replace(pins, confirmation=sha(raw), folds=(pins.folds[0], fold1, *pins.folds[2:]))
    assert historical_confirmation(raw, exact) == fixture
    with pytest.raises(PermissionError):
        historical_confirmation(raw + b"\n", exact)
    fixture["manifests"][1]["result"] = allocations[1][2]
    substituted = canonical(fixture)
    with pytest.raises(PermissionError, match="unapproved historical confirmation"):
        historical_confirmation(substituted, replace(exact, confirmation=sha(substituted)))
