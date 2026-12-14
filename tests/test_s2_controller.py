import sys

import pytest

from thesis_lab.s1_scope import canonical
from thesis_lab.s2_trusted import Consumed, StageLedger

from test_s2_scope import ROOT, stage_fixture
from test_s2_trusted import records

sys.path.insert(0, str(ROOT/"tools"))
from run_s2_trusted import work
import s2_trusted_controller as controller


def test_s2_worker_refuses_bad_consume_before_reading_role_payload(tmp_path, monkeypatch):
    stage, authority = records(tmp_path)
    request, settings, plan, _, _, _ = stage_fixture(parent=stage.requests[0].parent_scope)
    output = tmp_path/"output"
    output.mkdir()
    with StageLedger(tmp_path, stage.stage) as ledger:
        ledger.precommit(stage, authority, verify_parent=lambda r: None)
        release = ledger.release_for(0)
        (tmp_path/"release.json").write_bytes(canonical(release))
        (tmp_path/"consumed.json").write_bytes(canonical({"schema": "s1-c-consumed-v1"}))
        reads = []
        import run_s2_trusted
        regular = run_s2_trusted.regular_file
        def guarded(root, member):
            reads.append(member)
            return regular(root, member)
        monkeypatch.setattr(run_s2_trusted, "regular_file", guarded)
        with pytest.raises(ValueError):
            work(tmp_path, output, settings, request.code, request.runtime)
        assert reads == ["release.json", "consumed.json"]


def test_s2_attach_never_reads_or_constructs_iso_before_consume(tmp_path, monkeypatch):
    registry, evidence = records(tmp_path)
    _, settings, plan, *_ = stage_fixture()
    with StageLedger(tmp_path, "S2-PRED") as ledger:
        ledger.precommit(registry, evidence, verify_parent=lambda r: None)
        release = ledger.release_for(0)
        proposed = Consumed.for_release(release)
        monkeypatch.setattr(controller, "inventory", lambda *_: pytest.fail("payload opened before consume"))
        with pytest.raises(PermissionError, match="no live"):
            controller.attach(ledger, release, proposed, {}, tmp_path, settings, plan, None, None)


def test_s2_guest_unit_retains_fixed_worker_and_output_rule():
    architecture = ROOT/"operational/s2/architecture_c"
    guest = (architecture/"build_guest_base.sh").read_text()
    unit = (architecture/"s2-trusted.service").read_text()
    assert "d /run/s1/input 0755 root root -\nd /run/s1/output - - - -\n" in guest
    assert "--uid 2111 --gid 2111" in guest
    assert {"NoNewPrivileges=yes", "PrivateNetwork=yes", "CapabilityBoundingSet=", "User=s1-worker",
            "RequiresMountsFor=/run/s1/input /run/s1/output"} <= set(unit.splitlines())


def test_s2_pred_worker_and_readonly_harvest_match_without_refit(tmp_path, monkeypatch):
    from dataclasses import replace
    from thesis_lab.s1_scope import identity
    from thesis_lab.s2_predictor import PRED_FILES, rebuild_predictor_evidence
    from thesis_lab.s2_scope import load_local_payload

    registry, evidence = records(tmp_path)
    request, settings, plan, _, data, ends = stage_fixture(parent=registry.requests[0].parent_scope)
    descriptor = {"sealed": str(tmp_path/"sealed"), "output": str(tmp_path/"mock-output")}
    request = replace(request, descriptor=identity(descriptor))
    registry = replace(registry, requests=(request, *registry.requests[1:]))
    evidence["reviewer"]["registry"] = registry.fingerprint
    evidence["researcher"].update(registry=registry.fingerprint, reviewer=identity(evidence["reviewer"]))
    guest_input, guest_output = tmp_path/"input", tmp_path/"output"
    guest_input.mkdir()
    guest_output.mkdir()
    (guest_input/"package").mkdir()
    with StageLedger(tmp_path, "S2-PRED") as ledger:
        ledger.precommit(registry, evidence, verify_parent=lambda r: None)
        release = ledger.release_for(0)
        ledger.authorize(release)
        consumed = ledger.consume_once(release)
        header = canonical({"schema": "s2-c-payload-v1", "authority": "trusted-researcher",
                            "scope": request.scope, "role": request.role, "source": "generated",
                            "data": request.data, "parent": request.parent_scope,
                            "rows": controller.sha(data), "endpoints": controller.sha(ends)})
        for name, value in (("release.json", release), ("consumed.json", consumed), ("plan.json", plan)):
            (guest_input/name).write_bytes(canonical(value))
        for name, raw in zip(("header.json", "rows.csv", "endpoints.json"), (header, data, ends)):
            (guest_input/"package"/name).write_bytes(raw)
        ledger.seal_input(consumed, "a"*64)
        ledger.launch_once(consumed, descriptor, "a"*64)
        work(guest_input, guest_output, settings, request.code, request.runtime)
        assert PRED_FILES == tuple(name for name in PRED_FILES if (guest_output/name).exists())
        rows, endpoints = load_local_payload(request, settings, plan, header, data, ends)
        import thesis_lab.s2_predictor as predictor
        monkeypatch.setattr(predictor, "_fit", lambda *a, **k: pytest.fail("harvest refitted"))
        timeline = []
        monkeypatch.setattr(controller.media, "verify_shutdown", lambda *a, **k: timeline.append("detached"))
        monkeypatch.setattr(controller.media, "restore_media", lambda *a, **k: timeline.append("restored"))

        class Image:
            def call(self, kind, *args):
                assert kind == "guestfish" and args[0] == "--ro" and timeline[:2] == ["detached", "restored"]
                cmd, file, *rest = args[6:]
                if cmd == "ls":
                    return b"" if file == "/lost+found" else ("\n".join((*PRED_FILES, "lost+found"))).encode()
                if cmd == "is-file":
                    return b"true"
                if cmd == "is-symlink":
                    return b"false"
                assert cmd == "download"
                rest[0].write_bytes((guest_output/file[1:]).read_bytes())
                return b""

        manifest = controller.harvest(ledger, consumed, descriptor, tmp_path, Image(),
            lambda files: rebuild_predictor_evidence(request, settings, plan, rows, endpoints, files))
        assert set(manifest["artifacts"]) == set(PRED_FILES)
        assert (tmp_path/"sealed/sealed.json").is_file()


def test_s2_runtime_refuses_partial_source_manifest():
    from run_s2_trusted import verify_code_runtime
    with pytest.raises(PermissionError, match="43-member"):
        verify_code_runtime({}, ROOT, b"0000  tools/run_s2_trusted.py\n")


def test_F02_prepare_rejects_aliases_and_mode_before_lock(tmp_path, monkeypatch):
    from thesis_lab.s2_trusted import namespace

    control = tmp_path/"control"
    control.mkdir(mode=0o700)
    named = control.with_name("control-pred")
    named.mkdir(mode=0o700)
    (named/"fold0").mkdir(mode=0o700)
    (named/"fold0"/"prepare.json").write_bytes(canonical({
        "schema": controller.SCHEMA, "fold": 0, "mode": "empirical-development",
        "study": "fixture", "run": "pred0", "uuid": "f4e5353f-c455-431f-8f77-c75346c28c70",
        "vcpus": 1, "memory": 1024, "output_bytes": 64, "data": "a"*64,
    }))
    for raw_root in (str(named), str(named)+"/../control-pred", str(control), str(named/"nested")):
        monkeypatch.setattr(sys, "argv", ["controller", "--control", str(control), "--stage", "S2-PRED",
                                        "prepare", "0", "--root", raw_root])
        with pytest.raises(PermissionError):
            controller.main()
        assert not (control/"s2.lock").exists()
    alias = tmp_path/"alias"
    alias.symlink_to(control, target_is_directory=True)
    with pytest.raises(PermissionError, match="aliases"):
        namespace(alias, "S2-PRED", "synthetic-audit")
    with pytest.raises(PermissionError, match="overlaps"):
        namespace(named/"nested", "S2-PRED", "synthetic-audit")
    media_alias = named.with_name(named.name+"-media")
    media_alias.symlink_to(named, target_is_directory=True)
    with pytest.raises(PermissionError, match="aliases"):
        namespace(control, "S2-PRED", "synthetic-audit")


def test_F01_F04_combined_mocked_controller_pair_and_terminal_stop(tmp_path, monkeypatch):
    from dataclasses import replace
    from fractions import Fraction
    import os
    from pathlib import Path
    from shutil import copytree
    from uuid import UUID

    import thesis_lab.s2_predictor as predictor
    import thesis_lab.s2_workflow as workflow
    from thesis_lab.data import SENSORS
    from thesis_lab.s0_diagnostics import distribution_pair
    from thesis_lab.s1_scope import encode_rows, identity, parse, rational, sha
    from thesis_lab.s2_trusted import Release, closed_events, namespace
    from test_s2_scope import generated_frame

    import run_s2_trusted as worker

    world = tmp_path/"world"
    control = world/"control"
    runtime = {"code": "6"*64, "uid": 2111, "gid": 2111}
    runtime_hash, platform_hash = "7"*64, "a"*64
    real_fit = predictor._fit
    fit_log = []
    activity = {"stage": None, "fitting": False}
    original_open = os.open

    def scoped_open(path, flags, *args, **kwargs):
        path = Path(os.fsdecode(path))
        if (activity["stage"] == "S2-TUNE" and path.name in {"rows.csv", "endpoints.json"}
                and (path.is_relative_to(world/"control-pred")
                     or path.is_relative_to(world/"mock-isos/control-pred-media"))):
            pytest.fail("TUNE attempted to reopen raw PRED data")
        return original_open(path, flags, *args, **kwargs)

    def counted_fit(*args, **kwargs):
        assert activity["stage"] == "S2-PRED" and activity["fitting"]
        fit_log.append(tuple(sorted(set(args[0]["unit"]))))
        return real_fit(*args, **kwargs)

    monkeypatch.setattr(predictor, "_fit", counted_fit)
    monkeypatch.setattr(os, "open", scoped_open)
    monkeypatch.setattr(controller.os, "umask", lambda _: None)
    monkeypatch.setattr(controller.media, "_ancestor_traversable", lambda _: True)
    monkeypatch.setattr(controller.media, "media_inventory", lambda *args: None)
    monkeypatch.setattr(controller.media, "media_check", lambda *args: None)
    monkeypatch.setattr(controller.media, "_active_thesis", lambda _: ())
    monkeypatch.setattr(controller.media, "pending_media", lambda _: ())
    monkeypatch.setattr(controller.media, "exact_backing", lambda *args: None)

    class Tools:
        def __init__(self):
            self.inputs = {}
            self.outputs = {}
            self.events = []

        def call(self, kind, *args):
            if kind == "qemu_img":
                assert args[0] == "create"
                Path(args[-1]).write_bytes(b"generated overlay")
            elif kind == "mkfs_ext4":
                assert "root_owner=2111:2111" in args
                assert Path(args[-1]).stat().st_size == 256
            elif kind == "xorriso":
                image, source = map(Path, args[-2:])
                assert not image.exists()
                projected = world/"mock-isos"/image.parent.parent.name/image.parent.name
                projected.parent.mkdir(parents=True, exist_ok=True)
                release = Release.from_mapping(parse((source/"release.json").read_bytes()))
                consumed = Consumed.from_mapping(parse((source/"consumed.json").read_bytes()))
                claims = control/("pred.claims" if release.request.role == "pred" else "tune.claims")
                assert parse((claims/consumed.scope).read_bytes()) == consumed.fingerprint
                copytree(source, projected)
                image.write_bytes(canonical({"generated_only": True, "scope": consumed.scope}))
                self.inputs[str(image)] = projected
                self.events.append(("attach", release.request.stage, release.request.fold))
            else:
                assert kind == "guestfish" and args[0] == "--ro"
                directory = self.outputs[args[3]]
                assert ("restored", directory.parent.name, directory.name) in self.events
                action, member, *destination = args[6:]
                if action == "ls":
                    return b"" if member == "/lost+found" else "\n".join(
                        sorted(p.name for p in directory.iterdir()) + ["lost+found"]).encode()
                if action == "is-file":
                    return b"true"
                if action == "is-symlink":
                    return b"false"
                assert action == "download"
                destination[0].write_bytes((directory/member[1:]).read_bytes())

        def launch(self, ledger, consumed, descriptor, folder, digest, tools, *, schema):
            assert schema == controller.SCHEMA and tools is self
            ledger.launch_once(consumed, descriptor, digest)
            role, fold = consumed.request.role, consumed.request.fold
            output = world/"mock-results"/consumed.request.stage/f"fold{fold}"
            output.mkdir(parents=True, mode=0o700)
            activity["fitting"] = role == "pred"
            self.events.append(("worker", consumed.request.stage, fold))
            try:
                worker.work(self.inputs[descriptor["input"]], output, settings, runtime["code"], runtime_hash)
            finally:
                activity["fitting"] = False
            self.outputs[descriptor["output"]] = output

        def detached(self, descriptor, tools, **kwargs):
            assert tools is self and descriptor["output"] in self.outputs

        def restore(self, folder, scope, descriptor, ledger, tools, *, schema):
            assert ledger.launch_recorded(scope, descriptor)
            output = self.outputs[descriptor["output"]]
            self.events.append(("restored", output.parent.name, output.name))

    def command(stage, *args):
        activity["stage"] = stage
        monkeypatch.setattr(sys, "argv", ["controller", "--control", str(control), "--stage", stage, *map(str, args)])
        controller.main()

    def install_authority(registry, evidence):
        evidence["reviewer"]["registry"] = registry.fingerprint
        evidence["researcher"].update(registry=registry.fingerprint, reviewer=identity(evidence["reviewer"]))
        folder = control/registry.requests[0].role
        folder.mkdir(mode=0o700)
        (folder/"registry.json").write_bytes(canonical(registry))
        (folder/"approvals.json").write_bytes(canonical(evidence))

    def named_stage(stage, requests, plans, payloads, *, pred=None):
        _, root = namespace(control, stage, "synthetic-audit")
        root.mkdir(mode=0o700)
        sibling = root.with_name(root.name + "-media")
        sibling.mkdir(mode=0o700)
        (sibling/"base.qcow2").write_bytes(b"generated base")
        owner, group = controller.media.OPERATOR
        (root/"media-policy.json").write_bytes(canonical({"schema": "s1-c-media-policy-v1", "root": str(sibling),
            "operator_uid": owner, "operator_gid": group, "qemu_uid": 64055, "qemu_gid": 993}))
        for k in range(5):
            (root/f"fold{k}").mkdir(mode=0o700)
            (sibling/f"fold{k}").mkdir(mode=0o700)
        exact = []
        for k, (request, plan, payload) in enumerate(zip(requests, plans, payloads)):
            folder = root/f"fold{k}"
            (folder/"plan.json").write_bytes(canonical(plan))
            (folder/"prepare.json").write_bytes(canonical({"schema": controller.SCHEMA, "fold": k,
                "mode": "synthetic-audit", "study": request.study, "run": request.run,
                "uuid": str(UUID(int=k+1+(0 if request.role == "pred" else 5))), "vcpus": 1,
                "memory": 1024, "output_bytes": 256, "data": request.data}))
            command(stage, "prepare", k, "--root", root)
            descriptor = parse((folder/"descriptor.json").read_bytes())
            request = replace(request, descriptor=identity(descriptor))
            exact.append(request)
            rows, ends = payload
            package = folder/"package"
            package.mkdir(mode=0o700)
            header = {"schema": "s2-c-payload-v1", "authority": "trusted-researcher", "scope": request.scope,
                      "role": request.role, "source": "generated", "data": request.data, "parent": request.parent_scope,
                      "rows": sha(rows), "endpoints": sha(ends)}
            (package/"header.json").write_bytes(canonical(header))
            (package/"rows.csv").write_bytes(rows)
            (package/"endpoints.json").write_bytes(ends)
        template, evidence = records(control, stage, pre=pred)
        registry = replace(template, requests=tuple(exact), confirmation=exact[0].a1b_confirmation)
        install_authority(registry, evidence)
        return root, registry

    def generated_payload(plan, *, tune):
        lengths = {engine: 40 if tune else (32 if engine % 2 else 38)
                   for engine in plan.role_engines}
        frame = generated_frame(plan.role_engines, max(lengths.values()))
        frame = frame[frame.cycle <= frame.unit.map(lengths)].copy()
        values = (frame.cycle > 10).astype(float) if tune else (frame.unit % 2).astype(float)
        for column in SENSORS:
            frame[column] = values
        return encode_rows(frame), canonical(sorted(lengths.items()))

    def run_world(variation, fail_next):
        world.mkdir(mode=0o700)
        control.mkdir(mode=0o700)
        tools = Tools()
        monkeypatch.setattr(controller, "config", lambda _: (runtime_hash, runtime, settings))
        monkeypatch.setattr(controller.media, "pinned_tools", lambda _: (tools, platform_hash))
        monkeypatch.setattr(controller.media, "launch", tools.launch)
        monkeypatch.setattr(controller.media, "verify_shutdown", tools.detached)
        monkeypatch.setattr(controller.media, "restore_media", tools.restore)
        pred_specs = [stage_fixture(fold=k, parent=hex(k+1)[2:]*64) for k in range(5)]
        tune_specs = [stage_fixture("tune", fold=k, upstream="9"*64) for k in range(5)]
        pred_plans = [v[2] for v in pred_specs]
        tune_plans = [v[2] for v in tune_specs]
        pred_payloads = [generated_payload(p, tune=False) for p in pred_plans]
        tune_payloads = [generated_payload(p, tune=True) for p in tune_plans]
        if variation:
            _, ends = tune_payloads[1]
            # Change a lawful generated sibling TUNE input and its resulting
            # reference evidence without modifying the target fold.
            frame = generated_frame(tune_plans[1].role_engines, 40)
            for column in SENSORS:
                frame[column] = 1.0
            tune_payloads[1] = (encode_rows(frame), ends)
        data_ids = [identity([sha(part) for part in payload]) for payload in pred_payloads]
        generated = {"schema": "s2-c-generated-confirmation-v1", "folds": [
            {"fold": k, "manifest": sample[0].a1b_manifest, "parent": sample[0].parent_scope,
             "pred_plan": identity(pred_plans[k]), "tune_plan": identity(tune_plans[k]), "pred_data": data_ids[k]}
            for k, sample in enumerate(pred_specs)]}
        confirmation = identity(generated)
        (control/"generated-confirmation.json").write_bytes(canonical(generated))
        pred_requests = [replace(sample[0], a1b_confirmation=confirmation, prerequisite=confirmation,
                                 data=data_ids[k], run=("pred1-other" if k == 1 and variation else sample[0].run))
                         for k, sample in enumerate(pred_specs)]
        pred_root, pred_registry = named_stage("S2-PRED", pred_requests, pred_plans, pred_payloads)
        first = len(fit_log)
        command("S2-PRED", "precommit")
        for fold in range(5):
            command("S2-PRED", "execute", fold)
        assert [len(ids) for ids in fit_log[first:]] == [40, 20, 20]*5
        command("S2-PRED", "close")
        events, chain = closed_events(control/"pred.sqlite")
        dispositions = events[-1]["summary"]
        assert [item["status"] for item in dispositions] == ["SEALED"]*5
        authority = parse((control/"pred/approvals.json").read_bytes())
        reviewer, researcher = controller.approvals(pred_registry, authority, control)
        acceptance = {"schema": "s2-c-pred-acceptance-v1", "reviewer": "generated ENG", "res": "generated RES",
                      "status": "PASS", "confirmation": confirmation, "registry": pred_registry.fingerprint,
                      "journal": chain, "seals": [item["manifest"] for item in dispositions]}
        (control/"pred-acceptance.json").write_bytes(canonical(acceptance))
        tune_requests = [replace(sample[0], a1b_confirmation=confirmation,
            parent_scope=pred.scope, prerequisite=identity(acceptance), upstream_manifest=acceptance["seals"][k],
            data=identity([sha(part) for part in tune_payloads[k]]))
            for k, (sample, pred) in enumerate(zip(tune_specs, pred_registry.requests))]
        tune_root, tune_registry = named_stage("S2-TUNE", tune_requests, tune_plans, tune_payloads, pred=pred_registry)
        for k, pred in enumerate(pred_registry.requests[:2]):
            folder = tune_root/f"fold{k}"/"upstream"
            folder.mkdir(mode=0o700)
            con = Consumed.for_release(Release(pred, pred_registry.fingerprint, reviewer, researcher))
            (folder/"pred-consumed.json").write_bytes(canonical(con))
            (folder/"pred-plan.json").write_bytes(canonical(pred_plans[k]))
            for name in (*controller.PRED_FILES, "sealed.json"):
                (folder/name).write_bytes((pred_root/f"fold{k}"/"sealed"/name).read_bytes())
        # Produce actual alternate sibling candidate outcomes from its own
        # generated stream. The target worker has no read path to this evidence.
        sibling = tune_registry.requests[1]
        local_risk = Fraction(15, 16) if variation else Fraction(1, 2)
        streams = [{"engine": e, "endpoint": 40, "keys": [[e, t] for t in range(1, 41)],
                    "risks": [parse(canonical(local_risk))]*40} for e in sorted(tune_plans[1].role_engines)]
        sibling_result = canonical(workflow.candidate_measurements(sibling, settings, tune_plans[1], streams))
        (tune_root/"fold1/generated-sibling-outcomes.json").write_bytes(sibling_result)
        command("S2-TUNE", "precommit")
        command("S2-TUNE", "execute", 0)
        sealed = tune_root/"fold0/sealed"
        files = {path.name: path.read_bytes() for path in sealed.iterdir() if path.name != "sealed.json"}
        manifest = parse((sealed/"sealed.json").read_bytes())
        assert manifest["artifacts"] == {name: {"sha256": sha(raw), "size": len(raw)} for name, raw in files.items()}
        assert len(fit_log) == first + 15
        assert {name for name in tools.inputs if "/control-tune-media/" in name} == {
            str(tune_root.with_name(tune_root.name+"-media")/"fold0/input.iso")}
        if fail_next:
            def fail_after_selection(settings_arg, request, plan, streams, selected):
                assert request.fold == 1 and selected["schema"] == "s2-c-selected-thresholds-v1"
                raise RuntimeError("generated stop after selection before freeze")
            with monkeypatch.context() as local:
                local.setattr(workflow, "final_families", fail_after_selection)
                with pytest.raises(RuntimeError, match="stop after selection"):
                    command("S2-TUNE", "execute", 1)
            assert not (tune_root/"fold1/sealed").exists()
            with pytest.raises(PermissionError, match="terminal"):
                command("S2-TUNE", "execute", 1)
            command("S2-TUNE", "close")
            final, _ = closed_events(control/"tune.sqlite")
            assert [item["status"] for item in final[-1]["summary"]] == ["SEALED", "STOP"] + ["NOT_ATTEMPTED"]*3
            failed = tune_registry.requests[1]
            assert [e["event"] for e in final if e.get("scope") == failed.scope] == [
                "authorize", "consume", "input-sealed", "launch", "quarantine"]
            assert (control/"tune.claims"/failed.scope).exists()
        else:
            command("S2-TUNE", "abort", 1, tune_registry.fingerprint, tune_registry.requests[1].scope)
            command("S2-TUNE", "close")
        return files, identity(manifest), sha(sibling_result), acceptance

    settings = stage_fixture()[1]
    first, first_seal, first_sibling, first_acceptance = run_world(0, True)
    world.rename(tmp_path/"archived-generated-world")
    second, second_seal, second_sibling, second_acceptance = run_world(1, False)
    assert first_sibling != second_sibling and first_acceptance != second_acceptance and first_seal != second_seal
    assert first == second
    selected = parse(first["selected-thresholds.json"])
    assert [row["winner"] for row in selected["reductions"]] == [1, 0]
    table, branches, families = (parse(first[name]) for name in (
        "reference-plans.json", "branch-evidence.json", "estimator-families.json"))
    assert branches["reference_plans"] == families["reference_plans"] == identity(table)
    for reference, family, branch in zip(table["references"], families["scopes"], branches["scopes"], strict=True):
        assert reference["identity"] == family["reference"] == branch["reference"]
        assert reference["identity"] == identity({k: v for k, v in reference.items() if k != "identity"})
        assert family["deployment"]["forecasts"]
        required = {(engine, cycle) for engine, cycle, _ in branch["required"]}
        reference_rows = {(row["engine"], row["cycle"]): row for row in branch["branches"]}
        for (_, actual, action), forecast in family["deployment"]["forecasts"]:
            assert set(map(tuple, forecast["row_keys"])) <= required
            assert sum(map(rational, forecast["probabilities"])) == 1
            for key in forecast["row_keys"]:
                row = reference_rows[tuple(key)]
                assert row["reference"] == forecast["reference"] == actual
                assert action in dict(row["outcomes"])

        for model in family["policies"].values():
            assert model["codec"] == reference["codec"]
    reporting = parse(first["reporting-registry.json"])
    frozen = parse(first["frozen-fold.json"])
    assert frozen["artifacts"]["reporting-registry.json"]["sha256"] == sha(first["reporting-registry.json"])
    assert frozen["selection"] == reporting["selection"] == identity(selected)
    for binding in reporting["threshold_bindings"]:
        if binding["profile"] == "A" and binding["policy"] in {"fixed_age", "decision_aware"}:
            tau = rational(binding["threshold"])
            assert tau == Fraction(7, 8) and binding["streams"] == ["p_full", "p_cf"] and binding["postreply"]
            assert distribution_pair({(101, 1): tau}, {(101, 1): Fraction(3, 4)}, (tau,))["threshold_counts"] == (
                (tau, 1, 0, 1),)

    evidence_dir = os.environ.get("S2_CORRECTION_EVIDENCE_DIR")
    if evidence_dir:
        (Path(evidence_dir)/"combined.json").write_bytes(canonical({
            "generated_only": True, "mocked_physical_boundaries": True,
            "fit_counts": {"pred": len(fit_log), "tune_and_reconstruction": 0},
            "tune_selection": selected["thresholds"], "reference_scopes": len(table["references"]),
            "whole_artifacts_byte_identical": first == second, "artifact_inventory": {
                name: {"bytes": len(raw), "sha256": sha(raw)} for name, raw in sorted(first.items())},
            "sibling_outcome_hashes": [first_sibling, second_sibling],
            "upstream_acceptance_hashes": [identity(first_acceptance), identity(second_acceptance)],
            "separate_stage_seals": [first_seal, second_seal],
            "failure_events": ["authorize", "consume", "input-sealed", "launch", "quarantine"],
            "failure_terminal": ["SEALED", "STOP"] + ["NOT_ATTEMPTED"]*3,
        }))
