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
