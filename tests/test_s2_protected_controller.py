from dataclasses import replace
from pathlib import Path
import sys

import pytest

from thesis_lab.s1_scope import canonical, identity, parse
from thesis_lab.s1_trusted import write_private
from thesis_lab.s2_protected import PROTECTED_FILES
from thesis_lab.s2_scope import GENERATED_PROTECTED
from thesis_lab.s2_trusted import (
    Registry, StageLedger, closed_events, namespace, protected_prerequisite,
)
from test_s2_protected_scope import freeze, inputs, projections, settings

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import s2_trusted_controller as controller
from run_s2_trusted import work


def setup_authority(control, settings, projections, freeze, role="shift", size=1):
    stage = "S2-" + role.upper()
    control.mkdir(mode=0o700, exist_ok=True)
    records = control/role
    records.mkdir(mode=0o700, exist_ok=True)
    _, root = namespace(control, stage, GENERATED_PROTECTED)
    root.mkdir(mode=0o700)
    descriptors = [{"sealed": str(root/f"fold{i}"/"sealed"), "test_fixture": i, "output_bytes": 4 * 2**30} for i in range(5)]
    bundles = [inputs(settings, p, freeze, role, size=size, descriptor=identity(d))
               for p, d in zip(projections, descriptors, strict=True)]
    if role == "test":
        prerequisite = protected_prerequisite(control, stage)[0]
        updated = []
        for request, plan, package, upstream in bundles:
            request = replace(request, prerequisite=prerequisite)
            package = {**package, "header.json": canonical({
                **parse(package["header.json"]), "scope": request.scope,
            })}
            updated.append((request, plan, package, upstream))
        bundles = updated
    requests = tuple(bundle[0] for bundle in bundles)
    first = requests[0]
    target = {"schema": "s2-c-target-v1", "stage": stage, "mode": GENERATED_PROTECTED,
              "code": first.code, "runtime": first.runtime, "config": settings.fingerprint,
              "platform": "a"*64, "control": str(control), "root": str(root)}
    protocol = {"schema": "s2-c-protocol-v1", "study": first.study, "stage": stage,
                "mode": GENERATED_PROTECTED, "reference": first.prereg}
    registry = Registry(first.study, stage, GENERATED_PROTECTED, identity(target), identity(protocol),
                        first.a1b_confirmation, requests, schema="s2-c-protected-registry-v1")
    common = {"registry": registry.fingerprint, "target": registry.target, "protocol": registry.protocol}
    reviewer = {"schema": "s2-c-review-v1", "role": "independent-eng", "name": "Generated ENG",
                "status": "PASS", "reference": "generated target", **common}
    researcher = {"schema": "s2-c-decision-v1", "role": "researcher", "name": "Generated researcher",
                  "status": "APPROVED", "reference": "generated target", "reviewer": identity(reviewer), **common}
    evidence = {"target": target, "protocol": protocol, "reviewer": reviewer, "researcher": researcher}
    authority = {"schema": "s2-c-generated-protected-authority-v1", "freeze": freeze,
                 "prereg": {"schema": "s2-c-generated-prereg-v1", "state": "LOCKED",
                            "freeze": first.freeze, "settings": first.config, "code": first.code,
                            "runtime": first.runtime}}
    write_private(records/"protected-authority.json", canonical(authority))
    for fold in range(5):
        (root/f"fold{fold}").mkdir(mode=0o700)
    return root, registry, evidence, descriptors, bundles, authority


def test_precommit_wrong_lock_approval_and_premature_test(tmp_path, settings, projections, freeze):
    control = tmp_path/"control"
    _, registry, evidence, _, _, authority = setup_authority(control, settings, projections, freeze)
    with StageLedger(control, registry.stage, mode=GENERATED_PROTECTED) as ledger:
        missing = {**evidence, "researcher": {**evidence["researcher"], "status": "HOLD"}}
        with pytest.raises(PermissionError):
            ledger.precommit(registry, missing, verify_parent=lambda _: None)
        path = control/"shift/protected-authority.json"
        path.unlink()
        write_private(path, canonical({**authority, "prereg": {**authority["prereg"], "state": "UNLOCKED"}}))
        with pytest.raises(PermissionError, match="unlocked"):
            ledger.precommit(registry, evidence, verify_parent=lambda _: None)
        assert not ledger.path.exists()
    with pytest.raises((PermissionError, OSError)):
        protected_prerequisite(control, "S2-TEST")


def stage_worker(folder, release, consumed, plan, package, upstream):
    for name, value in (("release.json", release), ("consumed.json", consumed), ("plan.json", plan)):
        write_private(folder/name, canonical(value))
    for prefix, files in (("upstream", upstream), ("package", package)):
        local = folder/prefix
        local.mkdir(mode=0o700)
        for name, raw in files.items():
            write_private(local/name, raw)


def test_require_durable_consume_before_access_and_quarantine(tmp_path, monkeypatch, settings, projections, freeze):
    control = tmp_path/"control"
    root, registry, evidence, descriptors, bundles, _ = setup_authority(control, settings, projections, freeze)
    descriptor, (_, plan, _, _) = descriptors[0], bundles[0]
    path = root/"fold0"
    monkeypatch.setattr(controller, "check_descriptor", lambda *args, **kwargs: path)
    monkeypatch.setattr(controller, "_plan", lambda *args: plan)
    monkeypatch.setattr(controller.media, "media_inventory", lambda *args: None)
    monkeypatch.setattr(controller.media, "media_binding", lambda *args, **kwargs: "generated")
    monkeypatch.setattr(controller.media, "_active_thesis", lambda *args: False)
    monkeypatch.setattr(controller.media, "_optional_record", lambda *args: None)

    def verify_consume(ledger, release, consumed, *args):
        assert ledger.claims.joinpath(consumed.scope).exists()
        ledger.require_live(consumed, phase="consume")
        raise ValueError("simulated partial attach failure")
    monkeypatch.setattr(controller, "attach", verify_consume)
    with StageLedger(control, registry.stage, mode=GENERATED_PROTECTED) as ledger:
        ledger.precommit(registry, evidence, verify_parent=lambda _: None)
        release = ledger.release_for(0)
        from thesis_lab.s2_trusted import Consumed
        with pytest.raises(PermissionError, match="no live"):
            ledger.require_live(Consumed.for_release(release), phase="consume")
        with pytest.raises(ValueError, match="partial attach"):
            controller.execute_fold(ledger, root, release, descriptor, None, None, settings, None)
        assert not (path/"sealed").exists()
        with pytest.raises(PermissionError):
            ledger.authorize(release)
        close = ledger.close_batch()
        assert [row["status"] for row in close] == ["STOP", *("NOT_ATTEMPTED",)*4]


def test_five_fold_dispatch_and_terminal_inventory(tmp_path, monkeypatch, settings, projections, freeze):
    control = tmp_path/"control"
    monkeypatch.setattr(controller, "check_descriptor", lambda root, _, request, *args: root/f"fold{request.fold}")
    monkeypatch.setattr(controller.media, "_active_thesis", lambda tools: False)
    root, registry, evidence, descriptors, bundles, _ = setup_authority(
        control, settings, projections, freeze, size=20)
    run_generated_batch(tmp_path, control, settings, registry, evidence, descriptors, bundles)
    events, chain = closed_events(control/"shift.sqlite")
    assert len(events) == 27 and all(item["status"] == "SEALED" for item in events[-1]["summary"])
    (control/"test").mkdir(mode=0o700)
    results = [identity(parse((root/f"fold{i}"/"sealed"/"protected-result.json").read_bytes())) for i in range(5)]
    review = {"status": "PASS", "chain": chain, "results": results}
    write_private(control/"test/shift-acceptance.json", canonical({
        "schema": "s2-c-generated-shift-acceptance-v1", "registry": registry.fingerprint,
        "prereg": registry.requests[0].prereg, "freeze": registry.requests[0].freeze,
        "chain": chain, "results": results, "eng": {**review, "name": "ENG"}, "res": {**review, "name": "RES"},
    }))
    assert protected_prerequisite(control, "S2-TEST")[1:] == (
        registry.requests[0].prereg, registry.requests[0].freeze,
    )
    _, test_registry, test_evidence, test_descriptors, test_bundles, _ = setup_authority(
        control, settings, projections, freeze, role="test")
    run_generated_batch(tmp_path, control, settings, test_registry, test_evidence, test_descriptors, test_bundles)
    assert len(closed_events(control/"test.sqlite")[0]) == 27


def run_generated_batch(tmp_path, control, settings, registry, evidence, descriptors, bundles):
    root = Path(descriptors[0]["sealed"]).parent.parent
    for i, (_, plan, _, upstream) in enumerate(bundles):
        folder = root/f"fold{i}"
        write_private(folder/"plan.json", canonical(plan))
        (folder/"upstream").mkdir(mode=0o700)
        for name, raw in upstream.items():
            write_private(folder/"upstream"/name, raw)
    with StageLedger(control, registry.stage, mode=GENERATED_PROTECTED) as ledger:
        ledger.precommit(registry, evidence, verify_parent=lambda r:
                         controller.verify_parent(control, root, r, settings, evidence, precommit=True))
        for i, (_, plan, package, upstream) in enumerate(bundles):
            release = ledger.release_for(i)
            if i > 0:
                folder = Path(descriptors[i]["sealed"]).parent
                (folder/"package").mkdir(mode=0o700)
                for name, raw in package.items():
                    write_private(folder/"package"/name, raw)
                resource = folder/"protected-resource.json"
                controller.execute_generated_logical(ledger, folder.parent, release, descriptors[i], None, None,
                                                      settings)
                assert parse(resource.read_bytes())["execution"] == "generated-logical"
                result = parse((folder/"sealed"/"protected-result.json").read_bytes())
                assert (result["fold"], result["inventory"]) == (i, plan.inventory)
                if plan.role == "shift":
                    assert result["a1c"]["status"] == "PASS"
                continue
            ledger.authorize(release)
            consumed = ledger.consume_once(release)
            worker = tmp_path/f"worker-{plan.role}-{i}"
            worker.mkdir(mode=0o700)
            isolated, out = worker/"input", worker/"output"
            isolated.mkdir(mode=0o700)
            out.mkdir(mode=0o700)
            stage_worker(isolated, release, consumed, plan, package, upstream)
            ledger.seal_input(consumed, "a"*64)
            ledger.launch_once(consumed, descriptors[i], "a"*64)
            if i == 0:
                wrong = isolated/"consumed.json"
                original = wrong.read_bytes()
                wrong.unlink()
                write_private(wrong, canonical({**parse(original), "release": "b"*64}))
                with pytest.raises(PermissionError):
                    work(isolated, out, settings, release.request.code, release.request.runtime)
                assert not list(out.iterdir())
                wrong.unlink()
                write_private(wrong, original)
            work(isolated, out, settings, release.request.code, release.request.runtime)
            files = {f.name: f.read_bytes() for f in out.iterdir()}
            assert set(files) == set(PROTECTED_FILES)
            result = parse(files["protected-result.json"])
            assert (result["fold"], result["inventory"]) == (i, plan.inventory)
            if plan.role == "shift":
                assert result["a1c"]["status"] == "PASS"
            else:
                assert result["a1c"] is None
            if i == 0:
                with pytest.raises(PermissionError, match="worker output files"):
                    ledger.seal_rebuilt(consumed, {"partial": b""}, lambda files: files)
            ledger.seal_rebuilt(consumed, files, lambda f: files)
        assert len(ledger.close_batch()) == 5


def test_foreign_fold_evidence_does_not_change_science(settings, projections, freeze):
    from thesis_lab.s2_protected_workflow import protected_outputs
    from test_s2_protected_scope import frame

    request, plan, package, upstream = inputs(settings, projections[0], freeze, role="test", size=1)
    rows, ends = frame(request, settings, plan, package)
    result = protected_outputs(request, settings, plan, rows, ends, upstream)
    changed_freeze = {**freeze, "folds": [freeze["folds"][0]] + list(reversed(freeze["folds"][1:]))}
    altered, _, changed_package, _ = inputs(settings, projections[0], changed_freeze, role="test", size=1)
    changed_rows, changed_ends = frame(altered, settings, plan, changed_package)
    changed = protected_outputs(altered, settings, plan, changed_rows, changed_ends, upstream)
    for name in ("probability-streams.json", "replay-evidence.json", "diagnostic-evidence.json",
                 "reporting-results.json"):
        assert changed[name] == result[name]


def test_full_generated_test_qualification(tmp_path, monkeypatch, settings, projections, freeze):
    """Reuse the original generated SHIFT prerequisite without running SHIFT."""
    from os import environ
    from thesis_lab.s1_scope import sha

    retained = environ.get("R3_RETAINED_GENERATED_MANIFEST")
    if retained is None:
        pytest.skip("requires a retained, verified generated SHIFT prerequisite")
    record = parse(Path(retained).read_bytes().rstrip(b"\n"))
    assert record["schema"] == "r3-original-generated-readback-v1"
    assert record["implementation"] == "8dea817c7ee3da22f5388b23f82902f8e00490bc"
    source = Path(record["origin"])
    inventory = record["stages"]["shift"]
    original = source/"control"/"shift.sqlite"
    assert sha(original.read_bytes()) == inventory["ledger_sha256"]
    events, chain = closed_events(original)
    prior = Registry.from_mapping(events[0]["registry"])
    assert chain == inventory["terminal_chain"] and prior.mode == GENERATED_PROTECTED
    assert identity(freeze) == prior.requests[0].freeze
    control = tmp_path/"control"
    control.mkdir(mode=0o700)
    write_private(control/"shift.sqlite", original.read_bytes())
    (control/"test").mkdir(mode=0o700)
    write_private(control/"test/shift-acceptance.json", (source/"control/test/shift-acceptance.json").read_bytes())
    for i, fold in enumerate(inventory["folds"]):
        sealed = tmp_path/"control-shift"/f"fold{i}"/"sealed"
        sealed.mkdir(parents=True, mode=0o700)
        old = source/"control-shift"/f"fold{i}"/"sealed"
        for name, digest in (("protected-result.json", fold["seal"]["artifacts"]["protected-result.json"]["sha256"]),
                             ("sealed.json", fold["seal_sha256"])):
            raw = (old/name).read_bytes()
            assert sha(raw) == digest
            write_private(sealed/name, raw)
    protected_prerequisite(control, "S2-TEST")
    monkeypatch.setattr(controller, "check_descriptor", lambda root, _, request, *args: root/f"fold{request.fold}")
    monkeypatch.setattr(controller.media, "_active_thesis", lambda tools: False)
    root, registry, evidence, descriptors, bundles, _ = setup_authority(
        control, settings, projections, freeze, role="test", size=20)
    run_generated_batch(tmp_path, control, settings, registry, evidence, descriptors, bundles)
    terminal, _ = closed_events(control/"test.sqlite")
    assert len(terminal) == 27 and [r["status"] for r in terminal[-1]["summary"]] == ["SEALED"] * 5
    for fold in range(5):
        sealed = root/f"fold{fold}"/"sealed"
        result = parse((sealed/"protected-result.json").read_bytes())
        assert (result["inventory"], result["cohort"]["engines"], result["cohort"]["kind"]) == (
            640, 20, "generated-full",
        )
        assert (result["structural"], result["reporting"]) == ("PASS", "COMPLETE")
        assert result["cohort"]["registry_cohort_complete"]
        reports = parse((sealed/"reporting-results.json").read_bytes())
        assert reports["cohort"] == result["cohort"] and len(reports["records"]) == 660
        replay = parse((sealed/"replay-evidence.json").read_bytes())["groups"]
        assert len(replay) == 32 and all(len(group["runs"]) == 20 for group in replay)
        assert sum(len(group["runs"]) for group in replay) == 640
