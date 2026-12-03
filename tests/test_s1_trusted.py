"""Architecture C generated approval, isolation and evidence regression."""

from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from dataclasses import asdict, replace
import importlib
import os
from pathlib import Path
import sys

import pytest

from thesis_lab.s1_pilot import run_pilot, validate_pilot_result
from thesis_lab.s1_scope import CertifiedReservePackage, canonical, identity, parse, sha
from thesis_lab.s1_trusted import (
    AUTHORITY, CHECKS, REVIEWER, Consumed, TrustedLedger, TrustedRegistry, TrustedRelease, TrustedReserve,
    run_trusted_pilot, sync_directory, validate_trusted_result, write_private,
)
from test_s1_scope import (
    ROOT, fixture_scope, generated_rows, offline_run, package_at, request_for, signing,
)

sys.path.insert(0, str(ROOT / "tools"))
controller = importlib.import_module("s1_trusted_controller")
sys.path.pop(0)


def study(*, changes=None, mode="synthetic-audit"):
    kind = "generated" if mode == "synthetic-audit" else "empirical"
    study_id = "fixture"
    mk = lambda piece: {"schema": f"s1-c-{piece}-record-v1", "study": study_id, "kind": kind,
                        "status": "APPROVED", "reference": f"generated {piece} record"}
    protocol = {"schema": "s1-c-protocol-v1", "authority": AUTHORITY, "study": study_id, "mode": mode,
                "purpose": kind, "protocol_record": mk("protocol"), "custody_record": mk("custody")}
    targets = []
    for fold in range(5):
        config, schedule = fixture_scope(fold, mode)
        rows, ends = generated_rows(schedule.reserve, **((changes or {}).get(fold, {})))
        data = identity([sha(rows), sha(ends)])
        descriptor = {"fold": fold, "input": f"/generated/fold{fold}/input.iso", "data": data}
        request = replace(request_for(config, schedule, rows, ends, descriptor), prerequisite=identity(protocol))
        targets.append((config, schedule, rows, ends, request, descriptor))
    return records_for(targets, protocol), targets


def records_for(targets, protocol):
    requests = tuple(target[4] for target in targets)
    first = requests[0]
    kind = protocol["purpose"]
    target = {"schema": "s1-c-target-v1", "kind": kind, "code": first.code, "runtime": first.runtime,
              "platform": "a"*64}
    registry = TrustedRegistry(first.study, first.mode, identity(target), identity(protocol), requests)
    reviewer = {"schema": "s1-c-review-v1", "authority": REVIEWER, "name": "generated reviewer",
                "registry": registry.fingerprint, "target": identity(target), "code": first.code,
                "runtime": first.runtime, "kind": kind, "status": "PASS", "checks": list(CHECKS),
                "evidence": {"schema": "s1-c-review-evidence-v1", "kind": kind,
                             "target": identity(target), "reference": "generated fixture evidence"}}
    researcher = {"schema": "s1-c-decision-v1", "authority": AUTHORITY, "name": "generated researcher",
                  "registry": registry.fingerprint, "target": identity(target), "reviewer": identity(reviewer),
                  "protocol": identity(protocol), "kind": kind, "status": "APPROVED",
                  "reference": "generated fixture decision"}
    return registry, {"target": target, "protocol": protocol, "reviewer": reviewer, "researcher": researcher}


def package(root, target):
    _, _, rows, ends, request, _ = target
    root.mkdir(mode=0o700)
    header = {"schema": "s1-c-reserve-v1", "authority": AUTHORITY, "scope": request.scope,
              "source": "generated", "rows": sha(rows), "endpoints": sha(ends)}
    for name, blob in (("header.json", canonical(header)), ("reserve.csv", rows), ("endpoints.json", ends)):
        (root / name).write_bytes(blob)
    return root


def initialize(ledger, records):
    ledger.precommit(*records)


def begin(ledger, fold=0):
    release = ledger.release_for(fold)
    ledger.authorize(release)
    return release, ledger.consume_once(release)


def direct_seal(ledger, consumed, descriptor, validated, raw):
    ledger.seal_input(consumed, "a"*64)
    ledger.launch_once(consumed, descriptor, "a"*64)
    sealed = Path(descriptor["sealed"])
    sealed.mkdir(mode=0o700)
    write_private(sealed / "result.json", raw)
    write_private(sealed / "sealed.json", canonical(validated.manifest))
    sync_directory(sealed)
    ledger.seal_result(consumed, validated, validated.manifest)


def with_destinations(root, records, targets):
    updated = []
    for config, schedule, rows, ends, request, desc in targets:
        desc = {**desc, "sealed": str(root / f"sealed{request.fold}")}
        updated.append((config, schedule, rows, ends, replace(request, descriptor=identity(desc)), desc))
    return records_for(updated, records[1]["protocol"]), updated


@pytest.mark.parametrize("short", [False, True])
def test_G1_exact_scientific_payload_equivalence(tmp_path, signing, short):
    _, schedule = fixture_scope()
    changes = {0: {"lengths": {i: 30 for i in schedule.pool}}} if short else None
    records, targets = study(changes=changes)
    target = targets[0]
    config, schedule, rows, ends, request, _ = target
    with TrustedLedger(tmp_path / "host.sqlite") as ledger:
        initialize(ledger, records)
        release, consumed = begin(ledger)
        reserve = TrustedReserve.open(package(tmp_path / "trusted", target), config, schedule, consumed)
        new_raw = run_trusted_pilot(config, schedule, reserve, consumed)
        valid = validate_trusted_result(new_raw, config, schedule, reserve, consumed)
        signers, trust = signing
        _, receipt = offline_run(tmp_path / "signed-ledger", signers, trust, target[:5])
        signed = CertifiedReservePackage.open(package_at(tmp_path / "signed", signers, *target[:5]),
                                              config, schedule, receipt, trust)
        baseline_raw = run_pilot(config, schedule, signed, receipt, trust)
        checked = validate_pilot_result(baseline_raw, config, schedule, signed, receipt, trust)
        before, after = parse(baseline_raw), parse(new_raw)
        assert before["schema"] != after["schema"]
        assert canonical(before["science"]) == canonical(after["science"])
        assert checked.scientific == valid.scientific == before["scientific_hash"] == after["scientific_hash"]
        assert after["science"]["s_plan"] == ("INCONCLUSIVE" if short else "PASS")
        assert len(after["science"]["attempts"]) == 3
        assert valid.selected == (None if short else 40)


@pytest.mark.parametrize("field,value", [
    ("study", "foreign"), ("run", "retry"), ("fold", 1), ("mode", "empirical-pilot"),
    ("descriptor", "a"*64), ("config", "a"*64), ("runtime", "a"*64), ("code", "a"*64),
    ("schedule", "a"*64), ("data", "a"*64),
])
def test_G2_foreign_release_denied_before_consumption(tmp_path, field, value):
    records, _ = study()
    with TrustedLedger(tmp_path / "host.sqlite") as ledger:
        initialize(ledger, records)
        release = ledger.release_for(0)
        foreign = replace(release, request=replace(release.request, **{field: value}))
        with pytest.raises(PermissionError):
            ledger.authorize(foreign)
        with pytest.raises(PermissionError):
            ledger.consume_once(foreign)
        assert {file.name for file in ledger.claims.iterdir()} == {"registry"}


def test_G2_approval_hash_does_not_replace_actual_local_records(tmp_path):
    records, _ = study()
    registry, approvals = records
    with TrustedLedger(tmp_path / "wrong.sqlite") as ledger:
        for record, field, replaced in (
            ("researcher", "reviewer", "0"*64), ("researcher", "target", "0"*64),
            ("reviewer", "checks", []), ("reviewer", "status", "INCONCLUSIVE"),
            ("protocol", "purpose", "empirical"), ("target", "kind", "empirical"),
        ):
            wrong = deepcopy(approvals)
            wrong[record][field] = replaced
            with pytest.raises(PermissionError):
                ledger.precommit(registry, wrong)
        with pytest.raises(ValueError):
            ledger.precommit(registry, {"target": "a"*64})
        with pytest.raises(PermissionError):
            replace(registry, requests=(registry.requests[1], registry.requests[0], *registry.requests[2:]))
    real, _ = study(mode="empirical-pilot")
    with TrustedLedger(tmp_path / "real.sqlite") as ledger:
        with pytest.raises(PermissionError):
            ledger.precommit(real[0], approvals)
        with pytest.raises(PermissionError):
            ledger.precommit(*real)  # no actual T1–T3 approval


def test_G2_distinct_schema_stage_role_and_no_signed_fallback():
    records, _ = study()
    request = records[0].requests[0]
    good = parse(canonical(TrustedRelease(request, "a"*64, "b"*64, "c"*64)))
    for field, value in (("stage", "S2"), ("role", "shift"), ("purpose", "other")):
        bad = deepcopy(good)
        bad["request"][field] = value
        with pytest.raises(PermissionError):
            TrustedRelease.from_mapping(bad)
    with pytest.raises(ValueError):
        Consumed.from_mapping({"request": asdict(request), "approvals": [], "signature": "fake"})
    with pytest.raises(ValueError):
        TrustedRelease.from_mapping({"request": asdict(request), "trusted": True})


@pytest.mark.parametrize("change", ["header", "extra", "symlink", "rows", "endpoint", "foreign-config", "fake-consume"])
def test_G2_reject_wrong_input_without_foreign_read(tmp_path, change):
    records, targets = study()
    target = targets[0]
    config, schedule, *_ = target
    with TrustedLedger(tmp_path / "host.sqlite") as ledger:
        initialize(ledger, records)
        _, consumed = begin(ledger)
        path = package(tmp_path / "package", target)
        if change == "header":
            header = parse((path / "header.json").read_bytes())
            (path / "header.json").write_bytes(canonical({**header, "source": "certified-reserve"}))
        elif change == "extra":
            (path / "foreign").touch()
        elif change == "symlink":
            (path / "reserve.csv").unlink()
            (path / "reserve.csv").symlink_to(tmp_path / "must-not-read")
        elif change in {"rows", "endpoint"}:
            name = "reserve.csv" if change == "rows" else "endpoints.json"
            (path / name).write_bytes(b"substitution")
        elif change == "foreign-config":
            config = replace(config, runtime="e"*64)
        else:
            consumed = {"scope": consumed.scope}
        with pytest.raises((OSError, PermissionError, ValueError)):
            TrustedReserve.open(path, config, schedule, consumed)


def test_G2_tampered_result_still_fails_with_consistent_outer_digest(tmp_path):
    _, schedule = fixture_scope()
    records, targets = study(changes={0: {"lengths": {i: 30 for i in schedule.pool}}})
    target = targets[0]
    config, schedule, *_ = target
    with TrustedLedger(tmp_path / "host.sqlite") as ledger:
        initialize(ledger, records)
        _, consumed = begin(ledger)
        reserve = TrustedReserve.open(package(tmp_path / "package", target), config, schedule, consumed)
        raw = run_trusted_pilot(config, schedule, reserve, consumed)
        valid = validate_trusted_result(raw, config, schedule, reserve, consumed)
        assert valid.selected is None
        for changes in ({"attempts": []}, {"selected": 40, "s_plan": "PASS"}, {"deferred": {}},
                        {"local_reserve": "0"*64}, {"schema": "foreign"}):
            edited = parse(raw)
            edited["science"].update(changes)
            edited["scientific_hash"] = identity(edited["science"])
            with pytest.raises((PermissionError, ValueError)):
                validate_trusted_result(canonical(edited), config, schedule, reserve, consumed)


def test_G3_concurrent_consume_and_duplicate_attach_launch(tmp_path):
    records, targets = study()
    with TrustedLedger(tmp_path / "host.sqlite") as ledger:
        initialize(ledger, records)
        release = ledger.release_for(0)
        ledger.authorize(release)
        with pytest.raises(BlockingIOError):
            with TrustedLedger(ledger.path):
                pytest.fail("another live controller must not obtain the lock")
        def attempt(_):
            try:
                return ledger.consume_once(release)
            except PermissionError:
                return None
        with ThreadPoolExecutor(max_workers=2) as pool:
            successes = [result for result in pool.map(attempt, range(2)) if result]
        assert len(successes) == 1
        consumed = successes[0]
        descriptor = targets[0][-1]
        assert ledger.claims.joinpath(consumed.scope).exists()
        with pytest.raises(PermissionError):
            ledger.launch_once(consumed, descriptor, "b"*64)
        ledger.seal_input(consumed, "b"*64)
        with pytest.raises(PermissionError):
            ledger.seal_input(consumed, "b"*64)
        ledger.launch_once(consumed, descriptor, "b"*64)
        with pytest.raises(PermissionError):
            ledger.launch_once(consumed, descriptor, "b"*64)
    with TrustedLedger(tmp_path / "host.sqlite") as reopened:
        terminal = reopened.close_batch()
        assert terminal[0]["status"] == "STOP" and terminal[1]["status"] == "NOT_ATTEMPTED"


@pytest.mark.parametrize("stage", ["consume", "launch", "after-result-files", "restored-db"])
def test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope(tmp_path, stage):
    records, targets = study()
    records, targets = with_destinations(tmp_path, records, targets)
    path = tmp_path / "host.sqlite"
    ledger = TrustedLedger(path).__enter__()
    try:
        initialize(ledger, records)
        old_db = path.read_bytes()
        release, consumed = begin(ledger)
        descriptor = targets[0][-1]
        if stage in {"launch", "after-result-files"}:
            ledger.seal_input(consumed, "b"*64)
            ledger.launch_once(consumed, descriptor, "b"*64)
        if stage == "after-result-files":
            private = Path(descriptor["sealed"])
            private.mkdir(mode=0o700)
            write_private(private / "result.json", b"uncommitted generated report")
            write_private(private / "sealed.json", b"uncommitted generated manifest")
            sync_directory(private)
        if stage == "restored-db":
            path.write_bytes(old_db)
    finally:
        # Simulate controller process loss without an orderly close.
        os.close(ledger._lock)
    with TrustedLedger(path) as restored:
        with pytest.raises(PermissionError):
            restored.authorize(release)
        with pytest.raises(PermissionError):
            restored.consume_once(release)
        with pytest.raises(PermissionError):
            restored.consume_once(replace(release, request=replace(release.request, run="replacement")))
        with pytest.raises(PermissionError):
            restored.launch_once(consumed, descriptor, "b"*64)
        assert restored.close_batch()[0] == {"fold": 0, "status": "STOP", "manifest": None}


def test_G3_never_open_package_before_durable_consume(tmp_path, monkeypatch):
    records, targets = study()
    config, schedule, _, _, _, descriptor = targets[0]
    with TrustedLedger(tmp_path / "host.sqlite") as ledger:
        initialize(ledger, records)
        release = ledger.release_for(0)
        consumed = Consumed.for_release(release)
        def blocked(*_):
            pytest.fail("reserve path inspected before durable consume")
        monkeypatch.setattr(TrustedReserve, "open", blocked)
        with pytest.raises(PermissionError):
            controller.attach(ledger, release, consumed, descriptor, tmp_path, config, schedule, None)


def test_G3_validated_result_sealed_once_with_actual_private_files(tmp_path):
    _, schedule = fixture_scope()
    records, targets = study(changes={0: {"lengths": {i: 30 for i in schedule.pool}}})
    records, targets = with_destinations(tmp_path, records, targets)
    target = targets[0]
    config, schedule, _, _, _, descriptor = target
    with TrustedLedger(tmp_path / "host.sqlite") as ledger:
        initialize(ledger, records)
        _, consumed = begin(ledger)
        reserve = TrustedReserve.open(package(tmp_path / "package", target), config, schedule, consumed)
        raw = run_trusted_pilot(config, schedule, reserve, consumed)
        validated = validate_trusted_result(raw, config, schedule, reserve, consumed)
        with pytest.raises(PermissionError):
            ledger.seal_result(consumed, validated, validated.manifest)
        direct_seal(ledger, consumed, descriptor, validated, raw)
        assert ledger._local(ledger._read(), consumed.scope)[-1]["manifest"] == identity(validated.manifest)
        with pytest.raises(PermissionError):
            ledger.seal_result(consumed, validated, validated.manifest)


def test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files(tmp_path):
    import json
    from xml.etree import ElementTree as ET

    _, schedule = fixture_scope()
    records, targets = study(changes={0: {"lengths": {i: 30 for i in schedule.pool}}})
    target = targets[0]
    config, schedule, rows, ends, request, _ = target
    folder = tmp_path / "fold0"
    folder.mkdir(mode=0o700)
    descriptor = {"uuid": "f4e5353f-c455-431f-8f77-c75346c28c72", "name": "s1c-fixture-run0",
                  "memory": 8192, "vcpus": 4, "template": controller.file_hash(controller.TEMPLATE),
                  "base": str(tmp_path / "base.qcow2"), "overlay": str(folder / "overlay.qcow2"),
                  "output": str(folder / "output.raw"), "input": str(folder / "input.iso"),
                  "sealed": str(folder / "sealed")}
    Path(descriptor["output"]).write_bytes(b"generated mock output")
    target = (config, schedule, rows, ends, replace(request, descriptor=identity(descriptor)), descriptor)
    records = records_for([target, *targets[1:]], records[1]["protocol"])
    package(folder / "package", target)

    class GeneratedTools:
        phase = None
        result = None

        def call(self, kind, *args):
            if kind == "xorriso":
                assert ledger._local(ledger._read(), consumed.scope)[-1]["event"] == "consume"
                path, staging = map(Path, args[-2:])
                assert {p.name for p in staging.iterdir()} == {"release.json", "consumed.json", "package", "schedule.json"}
                assert parse((staging / "consumed.json").read_bytes()) == parse(canonical(consumed))
                path.write_bytes(b"generated ISO")
                return b""
            if kind == "qemu_img":
                return json.dumps([{"filename": descriptor["overlay"], "format": "qcow2"},
                                   {"filename": descriptor["base"], "format": "qcow2"}]).encode()
            assert kind == "guestfish" and "--ro" in args
            command, path = args[6:8]
            if command == "ls":
                return b"result.json\nlost+found\n" if path == "/" else b""
            if command == "is-file":
                return b"true"
            if command == "is-symlink":
                return b"false"
            assert command == "download"
            Path(args[-1]).write_bytes(self.result)
            return b""

        def vm(self, *args):
            command = args[0]
            if command == "list":
                return (descriptor["name"]+"\n").encode() if self.phase == "paused" else b"unrelated-vm\n"
            if command == "create":
                assert args[-1] == "--paused"
                assert ledger._local(ledger._read(), consumed.scope)[-1]["event"] == "launch"
                self.phase = "paused"
            if command == "domstate":
                return self.phase.encode()
            if command == "dumpxml":
                tree = ET.fromstring(controller.render_domain(descriptor))
                label = ET.SubElement(tree, "seclabel", {"model": "apparmor", "type": "dynamic"})
                ET.SubElement(label, "label").text = "libvirt-generated"
                return ET.tostring(tree)
            if command == "resume":
                assert self.phase == "paused"
                self.phase = "shutdown"
            return b""

    with TrustedLedger(tmp_path / "host.sqlite") as ledger:
        initialize(ledger, records)
        release, consumed = begin(ledger)
        tools = GeneratedTools()
        reserve, iso = controller.attach(ledger, release, consumed, descriptor, folder, config, schedule, tools)
        with pytest.raises(PermissionError):
            controller.attach(ledger, release, consumed, descriptor, folder, config, schedule, tools)
        controller.launch(ledger, consumed, descriptor, folder, iso, tools)
        tools.result = run_trusted_pilot(config, schedule, reserve, consumed)
        controller.harvest(ledger, consumed, descriptor, folder, config, schedule, reserve, tools)
        assert parse((Path(descriptor["sealed"]) / "result.json").read_bytes())["science"]["s_plan"] == "INCONCLUSIVE"
        with pytest.raises(PermissionError):
            controller.harvest(ledger, consumed, descriptor, folder, config, schedule, reserve, tools)
        live = (folder / "effective-domain.xml").read_bytes()
        for device in (b"<interface type='network'/>", b"<channel type='unix'/>", b"<filesystem/>"):
            with pytest.raises(PermissionError):
                controller.effective_domain(live.replace(b"</devices>", device+b"</devices>"), descriptor)


def test_G2_runtime_digest_and_precommit_records_are_rechecked(tmp_path):
    import run_s1_trusted

    config, _ = fixture_scope()
    manifest = f"{sha((ROOT / 'pyproject.toml').read_bytes())}  pyproject.toml\n".encode()
    runtime = {"python": "3.13.5", "code": sha(manifest),
               "dependencies": sha(run_s1_trusted.dependency_inventory())}
    run_s1_trusted.verify_runtime(runtime, ROOT, manifest)
    for field, value in (("python", "3.12.14"), ("code", config.code), ("dependencies", config.runtime)):
        with pytest.raises(PermissionError):
            run_s1_trusted.verify_runtime({**runtime, field: value}, ROOT, manifest)
    records, _ = study()
    with TrustedLedger(tmp_path / "host.sqlite") as ledger:
        initialize(ledger, records)
        ledger.verify_precommit(*records)
        changed = deepcopy(records[1])
        changed["researcher"]["name"] = "replacement decision"
        with pytest.raises(PermissionError):
            ledger.verify_precommit(records[0], changed)


@pytest.mark.parametrize("authorized_only", [True, False], ids=["interrupted-authorization", "failed-preflight"])
def test_A01_exact_preconsume_abort_closes_with_earlier_seal(tmp_path, monkeypatch, capsys, authorized_only):
    records, targets = study()
    records, targets = with_destinations(tmp_path, records, targets)
    registry, approvals = records
    path = tmp_path / "host.sqlite"
    ledger = TrustedLedger(path).__enter__()
    try:
        initialize(ledger, records)
        config, schedule, _, _, _, descriptor = targets[0]
        _, consumed = begin(ledger)
        reserve = TrustedReserve.open(package(tmp_path / "package", targets[0]), config, schedule, consumed)
        raw = run_trusted_pilot(config, schedule, reserve, consumed)
        validated = validate_trusted_result(raw, config, schedule, reserve, consumed)
        direct_seal(ledger, consumed, descriptor, validated, raw)
        earlier = Path(descriptor["sealed"])
        saved = ((earlier / "result.json").read_bytes(), (earlier / "sealed.json").read_bytes())
        release = ledger.release_for(1)
        if authorized_only:
            ledger.authorize(release)
        assert not (ledger.claims / release.request.scope).exists()
    finally:
        # Simulate process loss without transferring the in-memory authorization.
        os.close(ledger._lock)

    write_private(tmp_path / "registry.json", canonical(registry))
    write_private(tmp_path / "approvals.json", canonical(approvals))
    def unavailable(*_):
        raise FileNotFoundError("generated platform-tool failure")
    def forbidden(*_):
        pytest.fail("worker, media or platform touched after the pre-consume stop")
    monkeypatch.setattr(controller, "pinned_tools", unavailable)
    monkeypatch.setattr(controller, "attach", forbidden)
    monkeypatch.setattr(controller, "launch", forbidden)
    monkeypatch.setattr(TrustedReserve, "open", forbidden)
    monkeypatch.setattr(os, "umask", lambda _: None)

    def cli(*args):
        monkeypatch.setattr(sys, "argv", ["controller", "--root", str(tmp_path),
                            "--mode", "synthetic-audit", *args])
        controller.main()

    if not authorized_only:
        with pytest.raises(FileNotFoundError):
            cli("consume", "1", "attach", "launch", "harvest")
    with TrustedLedger(path) as restored:
        assert [e["event"] for e in restored._local(restored._read(), release.request.scope)] == (
            ["authorize"] if authorized_only else []
        )
        with pytest.raises(PermissionError, match="no terminal batch disposition"):
            restored.close_batch()

    monkeypatch.setattr(controller, "pinned_tools", forbidden)
    def abort(fold=1, digest=registry.fingerprint, scope=release.request.scope):
        cli("abort", str(fold), "--registry-sha256", digest, "--scope-sha256", scope)

    for fold, digest, scope in (
        (1, "0"*64, release.request.scope),
        (1, registry.fingerprint, "0"*64),
        (0, registry.fingerprint, registry.requests[0].scope),
        (2, registry.fingerprint, registry.requests[2].scope),
    ):
        with pytest.raises(PermissionError):
            abort(fold, digest, scope)
    approvals_file = tmp_path / "approvals.json"
    approvals_file.chmod(0o600)
    approvals_file.write_bytes(canonical({**approvals, "researcher": {**approvals["researcher"], "name": "substituted"}}))
    with pytest.raises(PermissionError, match="approvals differ"):
        abort()
    approvals_file.write_bytes(canonical(approvals))
    approvals_file.chmod(0o400)

    abort()
    capsys.readouterr()
    with pytest.raises(PermissionError):
        abort()
    with TrustedLedger(path) as stopped:
        assert [e["event"] for e in stopped._local(stopped._read(), release.request.scope)] == (
            ["authorize", "quarantine"] if authorized_only else ["quarantine"]
        )
        assert not (stopped.claims / release.request.scope).exists()
        for candidate in (release, stopped.release_for(2), replace(release, request=replace(release.request, run="retry"))):
            with pytest.raises(PermissionError):
                stopped.authorize(candidate)
            with pytest.raises(PermissionError):
                stopped.consume_once(candidate)
    cli("close")
    result = parse(capsys.readouterr().out.strip().encode())
    assert result[:2] == [{"fold": 0, "status": "SEALED", "manifest": identity(validated.manifest)},
                          {"fold": 1, "status": "STOP", "manifest": None}]
    assert [entry["status"] for entry in result[2:]] == ["NOT_ATTEMPTED"] * 3
    assert ((earlier / "result.json").read_bytes(), (earlier / "sealed.json").read_bytes()) == saved


def test_A01_abort_cannot_replace_consumed_quarantine(tmp_path):
    records, _ = study()
    registry, _ = records
    path = tmp_path / "host.sqlite"
    with TrustedLedger(path) as ledger:
        initialize(ledger, records)
        release, _ = begin(ledger)
        with pytest.raises(PermissionError, match="known pre-consume state"):
            ledger.abort_before_consume(0, registry.fingerprint, release.request.scope)
        assert not ledger.has_preconsume_abort()
    with TrustedLedger(path) as stopped:
        with pytest.raises(PermissionError, match="terminal batch"):
            stopped.abort_before_consume(0, registry.fingerprint, release.request.scope)
        assert not stopped.has_preconsume_abort()
