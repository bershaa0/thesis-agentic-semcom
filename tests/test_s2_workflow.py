import os
from dataclasses import replace
from pathlib import Path

import pytest

from thesis_lab.s1_scope import parse
from thesis_lab.s2_scope import load_local_payload
from thesis_lab.s2_workflow import TUNE_FILES, build_tune_outputs, verify_tune_outputs

from test_s2_predictor import fitted
from test_s2_scope import stage_fixture


def test_s2_selected_families_once_and_deterministic_freeze(fitted):
    pred, _, pred_plan, _, _, pred_files = fitted
    request, settings, plan, header, raw, endpoints = stage_fixture("tune", parent=pred.scope, upstream="9"*64)
    rows, ends = load_local_payload(request, settings, plan, header, raw, endpoints)
    args = (request, settings, plan, rows, ends, pred, pred_plan, pred_files)
    files = build_tune_outputs(*args)
    assert set(files) == set(TUNE_FILES)
    assert len(parse(files["candidate-measurements.json"])["rows"]) == 80
    branches = parse(files["branch-evidence.json"])["scopes"]
    assert len(branches) == 6 and all(len(item["traces"]) == 40 for item in branches)
    assert all(1001 <= row["engine"] <= 1040 for scope in branches for row in scope["branches"])
    frozen = parse(files["frozen-fold.json"])
    assert "frozen-fold.json" not in frozen["artifacts"] and len(frozen["artifacts"]) == 9
    other_world = replace(request, prerequisite="a"*64, upstream_manifest="b"*64)
    assert verify_tune_outputs(files, other_world, *args[1:]) == files
    with pytest.raises(ValueError, match="reconstruction"):
        verify_tune_outputs({name: raw for name, raw in files.items() if name != "policy-config.json"}, *args)
    output = os.environ.get("S2_MEASUREMENT_DIR")
    if output:
        evidence = Path(output)
        for name, raw in {**pred_files, **files}.items():
            (evidence/name).write_bytes(raw)
