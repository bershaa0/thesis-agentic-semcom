from dataclasses import asdict, replace
import importlib.util
import os
from pathlib import Path
import sys

import pytest

from thesis_lab.s1_pilot import run_pilot
from thesis_lab.s1_scope import CertifiedReservePackage, canonical, identity, parse, sha

from test_s1_scope import (ROOT, approvals_for, fixture_scope, generated_rows, offline_run, package_at,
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

    def vm(self, *args):
        self.events.append(args[0])
        if args[0] == "list":
            return (self.descriptor["name"] + "\n").encode() if self.active else b""
        if args[0] == "create":
            assert self.ledger.reconcile() == (self.request.scope,)
            assert self.ledger.anchor.current()["sequence"] == 6
            self.active = True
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
        system = {"generated": "probe"}
        Path(args[-1]).write_bytes(canonical({"schema": 1, "scope": self.request.scope,
            "receipt": identity(self.receipt), "scientific_hash": identity(system), "science": system}))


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
        controller.harvest_sealed_output(ledger, receipt, descriptor, root, hypervisor, sealed)
    hypervisor.active = False
    hypervisor.extras = extra
    if extra:
        with pytest.raises(PermissionError):
            controller.harvest_sealed_output(ledger, receipt, descriptor, root, hypervisor, sealed)
        assert ledger.seal_study()["status"] == "STOP"
    else:
        seal = controller.harvest_sealed_output(ledger, receipt, descriptor, root, hypervisor, sealed)
        assert trust.verify(seal, "custodian", "synthetic-audit", "S1-sealed-output")["scope"] == target[-1].scope
        assert (sealed / "result.json").stat().st_mode & 0o777 == 0o400
    with pytest.raises(PermissionError):
        controller.harvest_sealed_output(ledger, receipt, descriptor, root, hypervisor, sealed)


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
