from dataclasses import asdict, replace
import importlib.util
import os
from pathlib import Path
import sys

import pytest

from thesis_lab.s1_pilot import run_pilot
from thesis_lab.s1_scope import CertifiedReservePackage, canonical, identity, parse, sha

from test_s1_scope import (ROOT, approvals_for, fixture_scope, generated_rows, generated_science,
                           ledger_for, offline_run, package_at,
                           request_for, signing)

spec = importlib.util.spec_from_file_location("s1_controller", ROOT / "tools/s1_controller.py")
controller = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = controller
spec.loader.exec_module(controller)


def test_O12_paired_worlds_foreign_data_administrative_history_no_local_feedback(tmp_path, signing):
    signers, trust = signing
    config, schedule = fixture_scope()
    rows, ends = generated_rows(schedule.reserve)
    scope = (config, schedule, rows, ends, request_for(config, schedule, rows, ends))
    evidence, anchors = [], []
    for world in (False, True):
        base = tmp_path / str(world)
        base.mkdir()
        foreign = base / "foreign-sentinel.json"
        if world:
            foreign.write_bytes(canonical({"status": "STOP", "states": 0, "data": "unavailable"}))
        else:
            foreign.write_bytes(canonical({"status": "PASS", "states": 12, "data": "available"}))
        ledger, receipt = offline_run(base / "ledger", signers, trust, scope, foreign_variant=world)
        root = package_at(base / "package", signers, *scope)
        reserve = CertifiedReservePackage.open(root, config, schedule, receipt, trust)
        result = parse(run_pilot(config, schedule, reserve, receipt, trust))
        evidence.append((result["scientific_hash"], canonical(result["science"])))
        anchors.append(ledger.anchor.current()["head"])
    assert anchors[0] != anchors[1]
    assert evidence[0] == evidence[1]


def vm_fixture(tmp_path):
    root = tmp_path / "vm"
    root.mkdir(mode=0o700)
    template = ROOT / "operational/s1/domain.xml.template"
    config, schedule = fixture_scope()
    rows, ends = generated_rows(schedule.reserve)
    descriptor = {"schema": 1, "uuid": "f4e5353f-c455-431f-8f77-c75346c28c72",
                  "name": "s1-fixture-run0", "study": "fixture", "fold": 0, "stage": "S1", "run": "run0",
                  "label_model": "selinux", "label": "system_u:system_r:svirt_t:s0:c1,c2",
                  "service_uid": os.getuid() or 1, "uid": 1201, "gid": 1201, "vcpus": 2, "memory": 4096,
                  "output_bytes": 4096, "runtime": config.runtime, "code": config.code,
                  "config": config.fingerprint, "schedule": schedule.fingerprint,
                  "domain_template": sha(template.read_bytes()), "native_hash": sha(b"fixed generated command"),
                  "policy": "offline-kvm-readonly-iso-v1"}
    for kind in ("base", "overlay", "input", "output", "serial"):
        path = root / kind
        descriptor[kind] = str(path)
        if kind != "serial":
            path.write_bytes(kind.encode())
            path.chmod(0o400 if kind in {"base", "input"} else 0o600)
            if os.getuid() == 0 and kind in ("overlay", "output"):
                os.chown(path, 1, 1)
            descriptor[f"{kind}_hash"] = sha(kind.encode())
    base = controller.build_base_manifest(root, descriptor["base"], config.runtime, config.code)
    descriptor["input_hash"] = identity([sha(rows), sha(ends)])
    request = request_for(config, schedule, rows, ends, descriptor)
    return root, descriptor, base, template, (config, schedule, rows, ends, request)


def test_O02_O03_O04_default_deny_domain_boundary(tmp_path):
    root, descriptor, base, template, target = vm_fixture(tmp_path)
    controller.validate_launch_descriptor(descriptor, root, target[-1], base)
    xml = controller.render_domain(template, descriptor)
    assert "<readonly" in xml and "<interface" not in xml
    altered = tmp_path / "template"
    altered.write_text(template.read_text().replace("<memballoon", '<interface type="network"/><memballoon'))
    with pytest.raises(PermissionError):
        controller.render_domain(altered, dict(descriptor, domain_template=sha(altered.read_bytes())))
    path = Path(descriptor["input"])
    moved = path.with_name("foreign-sentinel")
    path.rename(moved)
    path.symlink_to(moved)
    with pytest.raises(PermissionError):
        controller.validate_launch_descriptor(descriptor, root, target[-1], base)


class GeneratedHypervisor:
    def __init__(self, descriptor, ledger, request, receipt):
        self.descriptor, self.ledger, self.request, self.receipt = descriptor, ledger, request, receipt
        self.active = False
        self.extras = False
        self.events = []
        self.result = None
        self.fail_witness = False

    def vm(self, *args):
        self.events.append(args[0])
        if args[0] == "list":
            if self.active and self.fail_witness:
                self.fail_witness = False
                return b""
            return (self.descriptor["name"] + "\n").encode() if self.active else b""
        if args[0] == "create":
            assert self.ledger.reconcile() == (self.request.scope,)
            assert self.ledger.anchor.current()["sequence"] == 6
            self.active = True
        if args[0] == "domuuid":
            return self.descriptor["uuid"].encode()
        if args[0] == "destroy":
            assert args[1] == self.descriptor["uuid"]
            self.active = False
        return b"fixed generated command"

    def call(self, kind, *args):
        if kind == "qemu_img":
            from json import dumps
            return dumps([{"filename": self.descriptor["overlay"], "format": "qcow2"},
                          {"filename": self.descriptor["base"], "format": "qcow2"}]).encode()
        assert kind == "guestfish" and "--ro" in args
        command, path = args[6:8]
        if command == "ls":
            return (b"foreign.tmp\n" if self.extras else b"result.json\nlost+found\n") if path == "/" else b""
        if command == "is-symlink":
            return b"false\n"
        if command == "is-file":
            return b"true\n"
        assert command == "download"
        Path(args[-1]).write_bytes(self.result)



@pytest.mark.parametrize("extra", [False, True])
def test_O10_O15_attach_after_anchor_and_shutdown_before_readonly_harvest(tmp_path, signing, extra):
    root, descriptor, base, template, target = vm_fixture(tmp_path)
    signers, trust = signing
    ledger, receipt = offline_run(tmp_path / "ledger", signers, trust, target)
    hypervisor = GeneratedHypervisor(descriptor, ledger, target[-1], receipt)
    sealed = root / "sealed"
    sealed.mkdir(mode=0o700)
    ledger.start_input(receipt, descriptor)
    iso = ledger.seal_input(receipt, descriptor, sha(b"input"))
    controller.launch_once(ledger, receipt, descriptor, base, root, template, hypervisor,
                           iso_seal=iso, domain_file=root / "domain.xml", verify_platform=lambda: None)
    with pytest.raises(PermissionError):
        controller.verify_shutdown(descriptor, hypervisor)
    config, schedule, *_ = target
    root_package = package_at(root / "certified", signers, *target)
    reserve = CertifiedReservePackage.open(root_package, config, schedule, receipt, trust)
    hypervisor.active = False
    hypervisor.extras = extra
    bounds = {"config": config, "schedule": schedule, "reserve": reserve}
    if extra:
        with pytest.raises(PermissionError):
            controller.harvest_sealed_output(ledger, receipt, descriptor, root, hypervisor, sealed, **bounds)
        assert ledger.seal_study()["status"] == "STOP"
    else:
        hypervisor.result = run_pilot(config, schedule, reserve, receipt, trust)
        seal = controller.harvest_sealed_output(ledger, receipt, descriptor, root, hypervisor, sealed, **bounds)
        assert trust.verify(seal, "custodian", "synthetic-audit", "S1-sealed-output")["scope"] == target[-1].scope
        assert (sealed / "result.json").stat().st_mode & 0o777 == 0o400
    with pytest.raises(PermissionError):
        controller.harvest_sealed_output(ledger, receipt, descriptor, root, hypervisor, sealed, **bounds)


def test_O13_unit_forbids_restart_interactive_input_and_implicit_launch():
    unit = (ROOT / "operational/s1/s1-worker.service").read_text()
    assert all(line in unit.splitlines() for line in (
        "Restart=no", "StandardInput=null", "PrivateNetwork=yes", "User=s1-worker",
    ))


def test_O06_O10_iso_package_and_seal_follow_consume(tmp_path, signing):
    root, descriptor, base, template, target = vm_fixture(tmp_path)
    signers, trust = signing
    config, schedule, rows, ends, request = target
    ledger, receipt = offline_run(tmp_path / "ledger", signers, trust, target)
    package = package_at(root / "certified", signers, *target)
    Path(descriptor["input"]).unlink()

    class IsoBuilder:
        def call(self, kind, *args):
            assert kind == "xorriso"
            assert ledger.anchor.current()["sequence"] == 4
            output, source = map(Path, args[-2:])
            assert parse((source / "consumed.json").read_bytes()) == receipt
            assert (source / "package/reserve.csv").read_bytes() == rows
            assert (source / "schedule.json").read_bytes() == canonical(schedule)
            output.write_bytes(b"generated iso")

    with pytest.raises(PermissionError):
        controller.prepare_input_iso(ledger, {}, descriptor, root, IsoBuilder(), package, config, schedule)
    assert not Path(descriptor["input"]).exists()
    seal = controller.prepare_input_iso(ledger, receipt, descriptor, root, IsoBuilder(), package, config, schedule)
    assert trust.verify(seal, "custodian", config.mode, "S1-input-iso")["iso"] == sha(b"generated iso")
    assert ledger.anchor.current()["sequence"] == 5
    with pytest.raises(PermissionError):
        controller.prepare_input_iso(ledger, receipt, descriptor, root, IsoBuilder(), package, config, schedule)


def setup_launch(tmp_path, signing):
    root, descriptor, base, template, target = vm_fixture(tmp_path)
    ledger, receipt = offline_run(tmp_path / "ledger", *signing, target)
    ledger.start_input(receipt, descriptor)
    seal = ledger.seal_input(receipt, descriptor, sha(b"input"))
    tools = GeneratedHypervisor(descriptor, ledger, target[-1], receipt)
    args = (ledger, receipt, descriptor, base, root, template, tools)
    return args, target, seal


@pytest.mark.parametrize("failure", ["platform", "descriptor", "disk", "hash", "template", "active", "iso"])
def test_C02_preflight_failure_burns_consumed_receipt(tmp_path, signing, failure):
    args, target, seal = setup_launch(tmp_path, signing)
    ledger, _, descriptor, _, root, template, tools = args
    attempt = list(args)
    verify = lambda: None
    original = None
    if failure == "platform":
        def verify():
            raise PermissionError("generated network interface still up")
    elif failure == "descriptor":
        attempt[2] = dict(descriptor, vcpus=3)
    elif failure == "disk":
        original = Path(descriptor["output"])
        original.chmod(0o644)
    elif failure in {"hash", "iso"}:
        original = Path(descriptor["input" if failure == "iso" else "overlay"])
        original.chmod(0o600)
        original.write_bytes(b"tampered")
        original.chmod(0o400 if failure == "iso" else 0o600)
    elif failure == "template":
        modified = root / "bad.xml"
        modified.write_bytes(b"<foreign/>")
        attempt[5] = modified
    else:
        tools.active = True
    with pytest.raises(PermissionError):
        controller.launch_once(*attempt, iso_seal=seal, domain_file=root / "domain.xml", verify_platform=verify)
    assert ledger.seal_study()["status"] == "STOP"
    if original is not None:
        original.chmod(0o600)
        original.write_bytes(original.name.encode())
        original.chmod(0o400 if failure == "iso" else 0o600)
    tools.active = False
    with pytest.raises(PermissionError):
        controller.launch_once(*args, iso_seal=seal, domain_file=root / "retry.xml", verify_platform=lambda: None)
    assert "create" not in tools.events


def test_C02_input_preparation_failure_is_terminal(tmp_path, signing):
    root, descriptor, _, _, target = vm_fixture(tmp_path)
    ledger, receipt = offline_run(tmp_path / "ledger", *signing, target)
    config, schedule, *_ = target
    path = package_at(root / "certified", signing[0], *target)
    with pytest.raises(PermissionError, match="existing input"):
        controller.prepare_input_iso(ledger, receipt, descriptor, root, None, path, config, schedule)
    Path(descriptor["input"]).unlink()
    with pytest.raises(PermissionError):
        controller.prepare_input_iso(ledger, receipt, descriptor, root, None, path, config, schedule)
    assert ledger.seal_study()["status"] == "STOP"


def test_C02_created_but_unwitnessed_domain_can_be_cleaned_after_stop(tmp_path, signing):
    args, target, seal = setup_launch(tmp_path, signing)
    ledger, receipt, descriptor, _, root, _, tools = args
    tools.fail_witness = True
    with pytest.raises(PermissionError, match="unwitnessed"):
        controller.launch_once(*args, iso_seal=seal, domain_file=root / "domain.xml", verify_platform=lambda: None)
    assert tools.active and ledger.seal_study()["status"] == "STOP"
    with pytest.raises(PermissionError):
        controller.shutdown_stopped_run(ledger, receipt, dict(descriptor, name="foreign"), tools)
    assert tools.active
    controller.shutdown_stopped_run(ledger, receipt, descriptor, tools)
    assert not tools.active and ledger.seal_study()["status"] == "STOP"
    with pytest.raises(PermissionError):
        controller.launch_once(*args, iso_seal=seal, domain_file=root / "retry.xml", verify_platform=lambda: None)


@pytest.mark.parametrize("checkpoint", ["result.json", "sealed.json", "sealed"])
def test_M01_crash_before_result_manifest_directory_sync_stops(tmp_path, signing, monkeypatch, checkpoint):
    from thesis_lab.s1_control import Ledger

    root, descriptor, base, template, old = vm_fixture(tmp_path)
    config, schedule, *_ = old
    # Actual INCONCLUSIVE output with no possible class-diverse fit. It
    # exercises full validation without repeatedly fitting for durability tests.
    rows, ends = generated_rows(schedule.reserve, lengths={unit: 30 for unit in schedule.pool})
    descriptor["input_hash"] = identity([sha(rows), sha(ends)])
    request = request_for(config, schedule, rows, ends, descriptor)
    target = (config, schedule, rows, ends, request)
    ledger, receipt = offline_run(tmp_path / "ledger", *signing, target)
    seal_dir = root / "sealed"
    seal_dir.mkdir(mode=0o700)
    path = package_at(root / "certified", signing[0], *target)
    reserve = CertifiedReservePackage.open(path, config, schedule, receipt, signing[1])
    tools = GeneratedHypervisor(descriptor, ledger, request, receipt)
    ledger.start_input(receipt, descriptor)
    iso = ledger.seal_input(receipt, descriptor, sha(b"input"))
    controller.launch_once(ledger, receipt, descriptor, base, root, template, tools,
                           iso_seal=iso, domain_file=root / "domain.xml", verify_platform=lambda: None)
    tools.active = False
    tools.result = run_pilot(config, schedule, reserve, receipt, signing[1])
    assert parse(tools.result)["science"]["s_plan"] == "INCONCLUSIVE"
    real_fsync, observed = os.fsync, []
    def fail_sync(fd):
        path = Path(os.readlink(f"/proc/self/fd/{fd}"))
        if path in {seal_dir, seal_dir / "result.json", seal_dir / "sealed.json"}:
            observed.append(path.name)
            if path.name == checkpoint:
                raise KeyboardInterrupt("generated crash")
        real_fsync(fd)
    monkeypatch.setattr(os, "fsync", fail_sync)
    with pytest.raises(KeyboardInterrupt):
        controller.harvest_sealed_output(ledger, receipt, descriptor, root, tools, seal_dir,
                                         config=config, schedule=schedule, reserve=reserve)
    order = ["result.json", "sealed.json", "sealed"]
    assert observed == order[:order.index(checkpoint)+1]
    restarted = Ledger(ledger.path, ledger.anchor, signing[1], signing[0]["custodian"])
    assert restarted.seal_study()["status"] == "STOP"


def test_M03_earlier_sealed_outcomes_only_affect_administrative_history(tmp_path, signing):
    certs = []
    for fold in range(5):
        config, schedule = fixture_scope(fold)
        rows, ends = generated_rows(schedule.reserve)
        certs.append((config, schedule, rows, ends, request_for(config, schedule, rows, ends)))
    target = certs[1]
    results = []
    for world in ("eligible-pass", "eligible-inconclusive", "stop"):
        root = tmp_path / world
        root.mkdir()
        entries = list(certs)
        if world == "eligible-inconclusive":
            config, schedule, *_ = entries[0]
            lengths = {unit: 30 for unit in schedule.holdout[7:]}
            rows, ends = generated_rows(schedule.reserve, lengths=lengths, invert=schedule.holdout[:7])
            entries[0] = (config, schedule, rows, ends, request_for(config, schedule, rows, ends))
        ledger = ledger_for(root / "ledger", *signing, [entry[-1] for entry in entries])
        if world == "stop":
            ledger.record_terminal(entries[0][-1], "STOP")
            request = target[-1]
            approvals = approvals_for(request, signing[0])
            ledger.authorize(request, approvals)
            with pytest.raises(PermissionError):
                ledger.consume_once(request, approvals)
            with pytest.raises(PermissionError):
                ledger.consume_once(request, approvals)
            replacement = replace(request, run="retry")
            with pytest.raises(PermissionError):
                ledger.authorize(replacement, approvals_for(replacement, signing[0]))
            assert not (root / "target").exists()
            assert ledger.seal_study()["status"] == "STOP"
            continue
        earlier = generated_science(root / "earlier", ledger, signing, entries[0])
        later = generated_science(root / "target", ledger, signing, target)
        results.append((earlier, later, ledger.anchor.current()["head"]))
    left, right = results
    assert [item[0]["science"]["s_plan"] for item in results] == ["PASS", "INCONCLUSIVE"]
    earlier_fits = [item[0]["science"]["attempts"][0]["direct"][0] for item in results]
    assert earlier_fits[0]["evaluation"]["rows"] != earlier_fits[1]["evaluation"]["rows"]
    left_reference, right_reference = [fit["reference_profiles"][0] for fit in earlier_fits]
    assert left_reference["outcome_counts"] != right_reference["outcome_counts"]
    assert left_reference["support"] != right_reference["support"]
    assert left[0]["scientific_hash"] != right[0]["scientific_hash"]
    assert left[2] != right[2]
    assert left[1]["scientific_hash"] == right[1]["scientific_hash"]
    assert canonical(left[1]["science"]) == canonical(right[1]["science"])


def test_C02_uncertain_anchor_stays_quarantined_after_checkpoint_returns(tmp_path, signing):
    args, target, seal = setup_launch(tmp_path, signing)
    ledger, receipt, _, _, root, _, tools = args
    checkpoint = ledger.anchor.path
    raw = checkpoint.read_bytes()
    checkpoint.unlink()
    with pytest.raises(OSError):
        controller.launch_once(*args, iso_seal=seal, domain_file=root / "domain.xml", verify_platform=lambda: None)
    assert ledger.quarantine_path.is_file()
    checkpoint.write_bytes(raw)
    with pytest.raises(PermissionError):
        controller.launch_once(*args, iso_seal=seal, domain_file=root / "retry.xml", verify_platform=lambda: None)
    assert "create" not in tools.events


@pytest.mark.parametrize("file", ["result.json", "sealed.json"])
def test_M01_durable_pair_rejects_a_changed_result_or_manifest(tmp_path, file):
    from thesis_lab.s1_control import _sync_result_pair

    directory = tmp_path / "sealed"
    directory.mkdir(mode=0o700)
    for name in ("result.json", "sealed.json"):
        path = directory / name
        path.write_bytes(b"substitution" if name == file else name.encode())
        path.chmod(0o400)
    with pytest.raises(PermissionError, match=file):
        _sync_result_pair(directory, sha(b"result.json"), b"sealed.json")
