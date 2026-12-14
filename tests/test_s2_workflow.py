import os
from dataclasses import replace
from pathlib import Path
import sys
from time import perf_counter

import pytest

from thesis_lab.s1_scope import canonical, identity, parse
from thesis_lab.s2_scope import load_local_payload
from thesis_lab.s2_trusted import Consumed, Release, seal_record
from thesis_lab.s2_workflow import TUNE_FILES, verify_tune_outputs

from test_s2_predictor import fitted
from test_s2_scope import ROOT, stage_fixture

sys.path.insert(0, str(ROOT/"tools"))
from run_s2_trusted import work


def test_s2_selected_families_once_and_deterministic_freeze(fitted, tmp_path):
    fitted_req, _, pred_plan, _, _, pred_files = fitted
    # Exercise the isolated worker projection. The all-five ledger test independently
    # verifies the actual host admission requirement for the upstream PRED closure.
    original_release = Release(fitted_req, "a"*64, "b"*64, "c"*64)
    pred_consumed = Consumed.for_release(original_release)
    seal = seal_record(pred_consumed, pred_files)
    request, settings, plan, header, raw, endpoints = stage_fixture("tune", parent=fitted_req.scope,
                                                                  upstream=identity(seal))
    input_dir, output_dir = tmp_path/"input", tmp_path/"output"
    input_dir.mkdir()
    output_dir.mkdir()
    for folder in ("package", "upstream"):
        (input_dir/folder).mkdir()
    release = Release(request, "a"*64, "b"*64, "c"*64)
    consumed = Consumed.for_release(release)
    for name, value in (("release.json", release), ("consumed.json", consumed), ("plan.json", plan),
                        ("upstream/pred-plan.json", pred_plan), ("upstream/pred-consumed.json", pred_consumed),
                        ("upstream/sealed.json", seal)):
        (input_dir/name).write_bytes(canonical(value))
    for name, content in pred_files.items():
        (input_dir/"upstream"/name).write_bytes(content)
    for name, content in zip(("header.json", "rows.csv", "endpoints.json"), (header, raw, endpoints)):
        (input_dir/"package"/name).write_bytes(content)
    extra = input_dir/"upstream/raw-pred.csv"
    extra.write_bytes(b"generated forbidden member")
    with pytest.raises(PermissionError, match="inventory"):
        work(input_dir, output_dir, settings, request.code, request.runtime)
    extra.unlink()
    assert not list(output_dir.iterdir())
    start = perf_counter()
    work(input_dir, output_dir, settings, request.code, request.runtime)
    guest_seconds = perf_counter() - start
    files = {path.name: path.read_bytes() for path in output_dir.iterdir()}
    assert set(files) == set(TUNE_FILES)
    assert len(parse(files["candidate-measurements.json"])["rows"]) == 80
    branches = parse(files["branch-evidence.json"])["scopes"]
    assert len(branches) == 6 and all(len(item["traces"]) == 40 for item in branches)
    assert all(1001 <= row["engine"] <= 1040 for scope in branches for row in scope["branches"])
    frozen = parse(files["frozen-fold.json"])
    assert "frozen-fold.json" not in frozen["artifacts"] and len(frozen["artifacts"]) == 9
    rows, ends = load_local_payload(request, settings, plan, header, raw, endpoints)
    args = (request, settings, plan, rows, ends, fitted_req, pred_plan, pred_files)
    other_world = replace(request, prerequisite="a"*64, upstream_manifest="b"*64)
    start = perf_counter()
    assert verify_tune_outputs(files, other_world, *args[1:]) == files
    reconstruction_seconds = perf_counter() - start
    with pytest.raises(ValueError, match="reconstruction"):
        verify_tune_outputs({name: blob for name, blob in files.items() if name != "policy-config.json"}, *args)
    output = os.environ.get("S2_MEASUREMENT_DIR")
    if output:
        evidence = Path(output)
        (evidence/"measurement.json").write_bytes(canonical({"generated_only": True,
            "tune_seconds": guest_seconds, "reconstruction_seconds": reconstruction_seconds,
            "input_bytes": sum(item.stat().st_size for item in input_dir.rglob("*") if item.is_file())}))
        for name, blob in {**pred_files, **files}.items():
            (evidence/name).write_bytes(blob)


def test_F04_reporting_required_metrics_and_cohorts():
    from fractions import Fraction
    from thesis_lab.s0_diagnostics import distribution_pair
    from thesis_lab.s1_scope import rational
    from thesis_lab.s2_workflow import REPORT_FIELDS, reporting_registry

    _, settings, plan, *_ = stage_fixture("tune", upstream="9"*64)
    selected = {"thresholds": {name: setting["thresholds"][1] for name, setting in settings.s2["profiles"].items()}}
    report = reporting_registry(plan, settings, selected)
    assert report["schema"] == "s2-c-reporting-registry-v2"
    assert report["selection"] == identity(selected)
    assert report["compound_metrics"] == REPORT_FIELDS
    assert {key["metric"] for key in report["keys"]} >= set(REPORT_FIELDS)
    assert len({identity(key) for key in report["keys"]}) == len(report["keys"])
    for role in ("shift", "test"):
        assert report["cohorts"][role] == {"size": 20, "plan": plan.protected_plan,
                                          "keys": "deferred-until-authorized-release"}
    assert report["cohorts"]["pred"]["engines"] == sorted(plan.predictor)
    assert report["applicability"]["A1c"]["folds_required"] == 5
    assert report["applicability"]["requests"]["denominator"] == "all-completed-transactions"
    assert report["applicability"]["availability"]["zero_required_decisions"] == "structural-stop"
    assert set(report["compound_metrics"]["lookup-status"][:-1]) == {
        "exact-deviation", "pooled-deviation", "reference-no-improvement",
        "unsupported-reference-fallback", "no-feasible-deviation",
    }
    for entry in report["threshold_bindings"]:
        threshold = rational(entry["threshold"])
        expected = Fraction(3, 4) if entry["policy"] == "edge_alarm" else rational(selected["thresholds"][entry["profile"]])
        assert threshold == expected
        assert entry["streams"] == ["p_full", "p_cf"]
        assert entry["rates"] == ([1600] if entry["policy"] == "full" else [80, 160, 320])
        full, cf = {(101, 1): threshold}, {(101, 1): threshold-Fraction(1, 16)}
        measured = distribution_pair(full, cf, (threshold,))
        assert measured["threshold_counts"] == ((threshold, 1, 0, 1),)
