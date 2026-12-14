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


# Researcher-supplied captured fixture, retained byte-for-byte for the pinned hash.
_OBSERVED_XML = b"""<domain type='kvm' id='1'>
  <name>s1c-acl-probe-8a77c8d5b27c</name>
  <uuid>074c225c-1d38-454f-a666-827926f51f81</uuid>
  <memory unit='KiB'>8388608</memory>
  <currentMemory unit='KiB'>8388608</currentMemory>
  <vcpu placement='static'>4</vcpu>
  <resource>
    <partition>/machine</partition>
  </resource>
  <os>
    <type arch='x86_64' machine='pc-q35-noble'>hvm</type>
    <boot dev='hd'/>
  </os>
  <cpu mode='host-passthrough' check='none' migratable='on'/>
  <clock offset='utc'/>
  <on_poweroff>destroy</on_poweroff>
  <on_reboot>destroy</on_reboot>
  <on_crash>destroy</on_crash>
  <devices>
    <emulator>/usr/bin/qemu-system-x86_64</emulator>
    <disk type='file' device='disk'>
      <driver name='qemu' type='qcow2' cache='none'/>
      <source file='/home/iot/thesis-s1-c/libvirt-access-probe.ydo11sm3/fold0/overlay.qcow2' index='3'/>
      <backingStore type='file' index='4'>
        <format type='qcow2'/>
        <source file='/home/iot/thesis-s1-c/libvirt-access-probe.ydo11sm3/base.qcow2'/>
        <backingStore/>
      </backingStore>
      <target dev='vda' bus='virtio'/>
      <alias name='virtio-disk0'/>
      <address type='pci' domain='0x0000' bus='0x01' slot='0x00' function='0x0'/>
    </disk>
    <disk type='file' device='disk'>
      <driver name='qemu' type='raw' cache='none'/>
      <source file='/home/iot/thesis-s1-c/libvirt-access-probe.ydo11sm3/fold0/output.raw' index='2'/>
      <backingStore/>
      <target dev='vdb' bus='virtio'/>
      <alias name='virtio-disk1'/>
      <address type='pci' domain='0x0000' bus='0x02' slot='0x00' function='0x0'/>
    </disk>
    <disk type='file' device='cdrom'>
      <driver name='qemu' type='raw'/>
      <source file='/home/iot/thesis-s1-c/libvirt-access-probe.ydo11sm3/fold0/input.iso' index='1'/>
      <backingStore/>
      <target dev='sda' bus='sata'/>
      <readonly/>
      <alias name='sata0-0-0'/>
      <address type='drive' controller='0' bus='0' target='0' unit='0'/>
    </disk>
    <controller type='usb' index='0' model='none'>
      <alias name='usb'/>
    </controller>
    <controller type='sata' index='0'>
      <alias name='ide'/>
      <address type='pci' domain='0x0000' bus='0x00' slot='0x1f' function='0x2'/>
    </controller>
    <controller type='pci' index='0' model='pcie-root'>
      <alias name='pcie.0'/>
    </controller>
    <controller type='pci' index='1' model='pcie-root-port'>
      <model name='pcie-root-port'/>
      <target chassis='1' port='0x8'/>
      <alias name='pci.1'/>
      <address type='pci' domain='0x0000' bus='0x00' slot='0x01' function='0x0' multifunction='on'/>
    </controller>
    <controller type='pci' index='2' model='pcie-root-port'>
      <model name='pcie-root-port'/>
      <target chassis='2' port='0x9'/>
      <alias name='pci.2'/>
      <address type='pci' domain='0x0000' bus='0x00' slot='0x01' function='0x1'/>
    </controller>
    <controller type='pci' index='3' model='pcie-root-port'>
      <model name='pcie-root-port'/>
      <target chassis='3' port='0xa'/>
      <alias name='pci.3'/>
      <address type='pci' domain='0x0000' bus='0x00' slot='0x01' function='0x2'/>
    </controller>
    <input type='mouse' bus='ps2'>
      <alias name='input0'/>
    </input>
    <input type='keyboard' bus='ps2'>
      <alias name='input1'/>
    </input>
    <audio id='1' type='none'/>
    <video>
      <model type='none'/>
      <alias name='video0'/>
    </video>
    <watchdog model='itco' action='reset'>
      <alias name='watchdog0'/>
    </watchdog>
    <memballoon model='none'/>
  </devices>
  <seclabel type='static' model='dac' relabel='yes'>
    <label>+1000:+1000</label>
    <imagelabel>+1000:+1000</imagelabel>
  </seclabel>
  <seclabel type='dynamic' model='apparmor' relabel='yes'>
    <label>libvirt-074c225c-1d38-454f-a666-827926f51f81</label>
    <imagelabel>libvirt-074c225c-1d38-454f-a666-827926f51f81</imagelabel>
  </seclabel>
</domain>

"""


# Retain the previous probe bytes above as historical evidence.
_FINAL_OBSERVED_XML = b"""<domain type='kvm' id='1'>
  <name>s1c-dac-src-d5ed872bfeef</name>
  <uuid>22625f59-ace6-419e-87ad-0df810bcfa19</uuid>
  <memory unit='KiB'>8388608</memory>
  <currentMemory unit='KiB'>8388608</currentMemory>
  <vcpu placement='static'>4</vcpu>
  <resource>
    <partition>/machine</partition>
  </resource>
  <os>
    <type arch='x86_64' machine='pc-q35-noble'>hvm</type>
    <boot dev='hd'/>
  </os>
  <cpu mode='host-passthrough' check='none' migratable='on'/>
  <clock offset='utc'/>
  <on_poweroff>destroy</on_poweroff>
  <on_reboot>destroy</on_reboot>
  <on_crash>destroy</on_crash>
  <devices>
    <emulator>/usr/bin/qemu-system-x86_64</emulator>
    <disk type='file' device='disk'>
      <driver name='qemu' type='qcow2' cache='none'/>
      <source file='/home/iot/s1c-dac-source-probe-b534632a-media/fold0/overlay.qcow2' index='3'>
        <seclabel model='dac' relabel='no'/>
      </source>
      <backingStore type='file' index='4'>
        <format type='qcow2'/>
        <source file='/home/iot/s1c-dac-source-probe-b534632a-media/base.qcow2'>
          <seclabel model='dac' relabel='no'/>
        </source>
        <backingStore/>
      </backingStore>
      <target dev='vda' bus='virtio'/>
      <alias name='virtio-disk0'/>
      <address type='pci' domain='0x0000' bus='0x01' slot='0x00' function='0x0'/>
    </disk>
    <disk type='file' device='disk'>
      <driver name='qemu' type='raw' cache='none'/>
      <source file='/home/iot/s1c-dac-source-probe-b534632a-media/fold0/output.raw' index='2'>
        <seclabel model='dac' relabel='no'/>
      </source>
      <backingStore/>
      <target dev='vdb' bus='virtio'/>
      <alias name='virtio-disk1'/>
      <address type='pci' domain='0x0000' bus='0x02' slot='0x00' function='0x0'/>
    </disk>
    <disk type='file' device='cdrom'>
      <driver name='qemu' type='raw'/>
      <source file='/home/iot/s1c-dac-source-probe-b534632a-media/fold0/input.iso' index='1'>
        <seclabel model='dac' relabel='no'/>
      </source>
      <backingStore/>
      <target dev='sda' bus='sata'/>
      <readonly/>
      <alias name='sata0-0-0'/>
      <address type='drive' controller='0' bus='0' target='0' unit='0'/>
    </disk>
    <controller type='usb' index='0' model='none'>
      <alias name='usb'/>
    </controller>
    <controller type='sata' index='0'>
      <alias name='ide'/>
      <address type='pci' domain='0x0000' bus='0x00' slot='0x1f' function='0x2'/>
    </controller>
    <controller type='pci' index='0' model='pcie-root'>
      <alias name='pcie.0'/>
    </controller>
    <controller type='pci' index='1' model='pcie-root-port'>
      <model name='pcie-root-port'/>
      <target chassis='1' port='0x8'/>
      <alias name='pci.1'/>
      <address type='pci' domain='0x0000' bus='0x00' slot='0x01' function='0x0' multifunction='on'/>
    </controller>
    <controller type='pci' index='2' model='pcie-root-port'>
      <model name='pcie-root-port'/>
      <target chassis='2' port='0x9'/>
      <alias name='pci.2'/>
      <address type='pci' domain='0x0000' bus='0x00' slot='0x01' function='0x1'/>
    </controller>
    <controller type='pci' index='3' model='pcie-root-port'>
      <model name='pcie-root-port'/>
      <target chassis='3' port='0xa'/>
      <alias name='pci.3'/>
      <address type='pci' domain='0x0000' bus='0x00' slot='0x01' function='0x2'/>
    </controller>
    <input type='mouse' bus='ps2'>
      <alias name='input0'/>
    </input>
    <input type='keyboard' bus='ps2'>
      <alias name='input1'/>
    </input>
    <audio id='1' type='none'/>
    <video>
      <model type='none'/>
      <alias name='video0'/>
    </video>
    <watchdog model='itco' action='reset'>
      <alias name='watchdog0'/>
    </watchdog>
    <memballoon model='none'/>
  </devices>
  <seclabel type='dynamic' model='apparmor' relabel='yes'>
    <label>libvirt-22625f59-ace6-419e-87ad-0df810bcfa19</label>
    <imagelabel>libvirt-22625f59-ace6-419e-87ad-0df810bcfa19</imagelabel>
  </seclabel>
  <seclabel type='dynamic' model='dac' relabel='yes'>
    <label>+64055:+993</label>
    <imagelabel>+64055:+993</imagelabel>
  </seclabel>
</domain>

"""
_FINAL_OBSERVED_SHA256 = "a8c846ec38def6f3aaf5d9ef038a1e4ed1f29a199644d3a76abdbd72ddc50b41"


def _contract_effective_xml(descriptor, *, dac=True):
    """Adapt only generated name, UUID, media paths and the default DAC shape."""
    from xml.etree import ElementTree as ET

    assert sha(_OBSERVED_XML) == "ec15fbfd352b8348d9b8b28e33a11e9ddf66c1b15d47469be2654154743fd9f7"
    assert sha(_FINAL_OBSERVED_XML) == _FINAL_OBSERVED_SHA256
    tree = ET.fromstring(_FINAL_OBSERVED_XML)
    tree.find("name").text = descriptor["name"]
    tree.find("uuid").text = descriptor["uuid"]
    for disk in tree.findall("devices/disk"):
        media = {"vda": "overlay", "vdb": "output", "sda": "input"}[disk.find("target").get("dev")]
        disk.find("source").set("file", descriptor[media])
        if media == "overlay":
            disk.find("backingStore/source").set("file", descriptor["base"])
    for node in tree.findall("seclabel"):
        if node.get("model") == "apparmor":
            value = f'libvirt-{descriptor["uuid"]}'
        elif dac:
            node.set("type", "dynamic")
            value = "+64055:+993"
        else:
            tree.remove(node)
            continue
        node.find("label").text = value
        node.find("imagelabel").text = value
    return ET.tostring(tree)


class _GeneratedMediaTools:
    """Host syscalls against temporary ACL fixtures, simulated libvirt and image tools."""

    def __init__(self):
        self.events = []
        self.failure = None
        self.phase = None
        self.result = None
        self.writes = 0
        self.emulator_sha256 = "e"*64

    def acl(self, path):
        import subprocess
        raw = subprocess.check_output(("/usr/bin/getfacl", "-cpnE", "--", str(path))).decode()
        # The isolated Linux uid namespace maps only the test user. Translate
        # the named ACL at the test boundary, exercising real mode/mask layout.
        return raw.replace(f"user:{os.getuid()}:", "user:64055:")

    def set_acl(self, path, entries):
        import subprocess
        self.events.append(("acl", Path(path), tuple(entries)))
        if self.failure == "partial" and self.writes == 2:
            raise OSError("generated partial ACL failure")
        if self.failure == "revoke" and not any("user:64055:" in entry for entry in entries):
            raise OSError("generated cleanup failure")
        self.writes += 1
        assert controller.record(self.folder, controller.INTENT)["payload"]["scope"] == self.consumed.scope
        assert self.ledger._local(self.ledger._read(), self.consumed.scope)[-1]["event"] in {"launch", "quarantine"}
        mapped = ",".join(entries).replace("user:64055:", f"user:{os.getuid()}:")
        subprocess.run(("/usr/bin/setfacl", "--no-mask", "--set", mapped, "--", str(path)), check=True)
        if self.failure == "interrupt-grant" and self.writes == 1:
            raise KeyboardInterrupt("generated interruption after the first grant")

    def call(self, kind, *args):
        import json
        self.events.append((kind, *args[:1]))
        if kind == "xorriso":
            assert self.ledger._local(self.ledger._read(), self.consumed.scope)[-1]["event"] == "consume"
            path, staging = map(Path, args[-2:])
            assert {p.name for p in staging.iterdir()} == {"release.json", "consumed.json", "package", "schedule.json"}
            assert parse((staging / "consumed.json").read_bytes()) == parse(canonical(self.consumed))
            assert staging.is_relative_to(self.folder)
            path.write_bytes(b"generated ISO")
            return b""
        if kind == "qemu_img":
            return json.dumps([{"filename": self.descriptor["overlay"], "format": "qcow2"},
                               {"filename": self.descriptor["base"], "format": "qcow2"}]).encode()
        assert kind == "guestfish" and "--ro" in args
        assert (self.folder / controller.RESTORED).is_file()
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
        import subprocess
        command = args[0]
        descriptor = self.descriptor
        self.events.append(("vm", command, *args[1:]))
        if command == "list":
            if self.phase == "paused":
                value = descriptor["name"] if "--name" in args else descriptor["uuid"]
            else:
                value = "unrelated-vm" if "--name" in args else "01992211-2345-6677-8888-901298765432"
            return (value+"\n").encode()
        if command == "create":
            assert args[-1] == "--paused"
            assert self.ledger._local(self.ledger._read(), self.consumed.scope)[-1]["event"] == "launch"
            if self.failure == "create":
                raise subprocess.CalledProcessError(1, "generated")
            self.phase = "paused"
            if self.failure == "interrupt-create":
                raise KeyboardInterrupt("generated interruption during launch")
        if command == "domstate":
            return self.phase.encode()
        if command == "domuuid":
            return (descriptor["uuid"] if self.failure != "ambiguous" else "invalid-uuid").encode()
        if command == "domname":
            return descriptor["name"].encode()
        if command == "dumpxml":
            raw = _contract_effective_xml(descriptor)
            return raw if self.failure != "xml" else raw.replace(b'type="none"', b'type="spice"', 1)
        if command == "resume":
            assert self.phase == "paused"
            assert (self.folder / controller.PROCESS).exists()
            self.phase = "shutdown"
        if command == "destroy":
            assert args[1] == descriptor["uuid"]
            self.phase = "shutdown"
        return b""


actual_pinned_tools = controller.pinned_tools
actual_observe_process = controller.observe_process


@pytest.fixture
def pi_media(tmp_path, monkeypatch):
    root, sibling = (tmp_path / "project", tmp_path / "project-media")
    for directory in (root, sibling):
        directory.mkdir(mode=0o700)
        for k in range(5):
            (directory / f"fold{k}").mkdir(mode=0o700)
    # The test runner's temporary ancestors are not the approved target's
    # already traversable /home components. No ACL there is modified.
    monkeypatch.setattr(controller, "_ancestor_traversable", lambda info: True)
    monkeypatch.setattr(controller, "OPERATOR", (os.getuid(), os.getgid()))
    policy = {"schema": "s1-c-media-policy-v1", "root": str(sibling),
              "operator_uid": os.getuid(), "operator_gid": os.getgid(), "qemu_uid": 64055, "qemu_gid": 993}
    (root / "media-policy.json").write_bytes(canonical(policy))
    write_private(sibling / "base.qcow2", b"generated base")
    _, schedule = fixture_scope()
    records, targets = study(changes={0: {"lengths": {i: 30 for i in schedule.pool}}})
    updated = []
    runtime = {"uid": 2111, "gid": 2111}
    for config, schedule, rows, ends, request, _ in targets:
        k = request.fold
        folder, paths = controller.media_paths(root, k)
        for role in ("overlay", "output"):
            write_private(Path(paths[role]), role.encode(), mode=0o600)
        descriptor = {**paths, **runtime, "uuid": f"f4e5353f-c455-431f-8f77-c75346c28c7{k}",
                      "name": f"s1c-fixture-run{k}", "memory": 8192, "vcpus": 4,
                      "output_bytes": len(b"output"), "template": controller.file_hash(controller.TEMPLATE),
                      "schema": "s1-c-descriptor-v2", "media_policy": identity(policy)}
        descriptor.update({name: getattr(request, name) for name in (
            "fold", "mode", "data", "study", "run", "code", "runtime", "config", "schedule",
        )})
        descriptor.update({f"{role}_hash": controller.file_hash(paths[role]) for role in ("base", "overlay", "output")})
        write_private(folder / "descriptor.json", canonical(descriptor))
        write_private(folder / "schedule.json", canonical(schedule))
        updated.append((config, schedule, rows, ends, replace(request, descriptor=identity(descriptor)), descriptor))
    records = records_for(updated, records[1]["protocol"])
    write_private(root / "registry.json", canonical(records[0]))
    write_private(root / "approvals.json", canonical(records[1]))
    tools = _GeneratedMediaTools()
    tools.folder = root / "fold0"
    tools.descriptor = updated[0][-1]

    def pid(_):
        if tools.phase != "paused":
            raise FileNotFoundError("no simulated libvirt PID")
        return 900001

    def proc_start(_):
        if tools.phase != "paused":
            raise FileNotFoundError("no simulated QEMU process")
        return 100

    def process(descriptor, binding, live_xml, emulator_sha256):
        controller.effective_domain(live_xml, descriptor)
        assert emulator_sha256 == tools.emulator_sha256
        actual = "complain" if tools.failure == "process" else "enforce"
        profile = f'libvirt-{descriptor["uuid"]} ({actual})'
        controller.verify_process("Uid: 64055 64055 64055 64055\nGid: 993 993 993 993\nGroups: 993",
                                  profile, [controller.EMULATOR, "-name", f'guest={descriptor["name"]}', "-uuid", descriptor["uuid"]],
                                  controller.EMULATOR, descriptor, {993})
        return binding

    monkeypatch.setattr(controller, "_domain_pid", pid)
    monkeypatch.setattr(controller, "_proc_start", proc_start)
    monkeypatch.setattr(controller, "observe_process", process)
    monkeypatch.setattr(controller, "runtime_config", lambda *args: (updated[0][0], runtime))
    monkeypatch.setattr(controller, "pinned_tools", lambda root: (tools, "a"*64))
    return root, records, updated, tools, runtime


def test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files(pi_media):
    root, records, targets, tools, _ = pi_media
    config, schedule, _, _, _, descriptor = targets[0]
    folder = root / "fold0"
    package(folder / "package", targets[0])
    sibling = controller.media_inventory(root, tools, exclude=0)
    with TrustedLedger(root / "host.sqlite") as ledger:
        initialize(ledger, records)
        release, consumed = begin(ledger)
        tools.ledger, tools.consumed = ledger, consumed
        reserve, iso = controller.attach(ledger, release, consumed, descriptor, folder, config, schedule, tools)
        with pytest.raises(PermissionError):
            controller.attach(ledger, release, consumed, descriptor, folder, config, schedule, tools)
        controller.launch(ledger, consumed, descriptor, folder, iso, tools)
        tools.result = run_trusted_pilot(config, schedule, reserve, consumed)
        controller.harvest(ledger, consumed, descriptor, folder, config, schedule, reserve, tools)
        assert parse((Path(descriptor["sealed"]) / "result.json").read_bytes())["science"]["s_plan"] == "INCONCLUSIVE"
        assert controller.media_inventory(root, tools, exclude=0) == sibling
        assert controller.file_hash(descriptor["input"]) == iso
        assert controller.file_hash(descriptor["base"]) == descriptor["base_hash"]
        assert not controller.pending_media(root)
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


@pytest.mark.parametrize("change", ["policy", "schema", "escaped", "symlink", "link", "fifo",
                                    "owner", "default-acl", "unexpected", "mount", "external-data"])
def test_PI01_exact_policy_descriptor_and_disjoint_private_media(pi_media, monkeypatch, change):
    import subprocess
    from types import SimpleNamespace
    root, _, targets, tools, runtime = pi_media
    config, schedule, _, _, request, descriptor = targets[0]
    assert len(controller.media_inventory(root, tools)) == 15
    controller.validate_descriptor(root, descriptor, request, config, runtime, tools)
    base = Path(descriptor["base"])
    writable = Path(descriptor["overlay"])
    with pytest.raises((ValueError, PermissionError)):
        if change == "policy":
            path = root / "media-policy.json"
            value = parse(path.read_bytes())
            path.write_bytes(canonical({**value, "root": str(root.parent / "other")}))
        elif change in {"schema", "escaped"}:
            fields = {"schema": "s1-c-descriptor-v1"} if change == "schema" else {"overlay": str(root / "overlay.qcow2")}
            forged = {**descriptor, **fields}
            controller.validate_descriptor(root, forged, replace(request, descriptor=identity(forged)),
                                           config, runtime, tools)
        elif change == "symlink":
            saved = writable.rename(root / "original")
            writable.symlink_to(saved)
        elif change == "link":
            os.link(writable, Path(targets[1][-1]["overlay"]).with_name("input.iso"))
        elif change == "fifo":
            writable.unlink()
            os.mkfifo(writable)
        elif change == "owner":
            owner = SimpleNamespace(st_uid=0, st_gid=0, st_mode=0o600)
            controller.check_acl(owner, "\n".join(controller.acl_entries("overlay")), "overlay")
        elif change == "default-acl":
            subprocess.run(("/usr/bin/setfacl", "-m", f"d:u:{os.getuid()}:rwx", str(writable.parent)), check=True)
        elif change == "external-data":
            monkeypatch.setattr(controller, "backing", lambda *_: [
                {"filename": str(base), "format": "qcow2",
                 "format-specific": {"data": {"data-file": "/foreign/storage"}}}])
            controller.exact_backing(tools, base)
        elif change == "mount":
            monkeypatch.setattr(controller, "_mountpoints", lambda: {str(base.parent)})
        else:
            (base.parent / "unknown").touch()
        controller.media_inventory(root, tools)


def test_PI01_pinned_platform_tools_and_policy_are_exact(pi_media, monkeypatch):
    root, _, _, _, _ = pi_media
    _, digest = controller.policy_record(root)
    names = (*controller.TOOL_NAMES, *controller.ACL_TOOLS)
    programs = {name: {"path": controller.ACL_TOOLS.get(name, f"/usr/bin/{name}"), "sha256": "a"*64} for name in names}
    platform = {"schema": "s1-c-platform-v1", "tools": programs,
                "versions": {"media_policy_sha256": digest, "qemu_emulator_sha256": "a"*64}}
    monkeypatch.setattr(controller, "file_hash", lambda _: "a"*64)
    assert set(controller.platform_spec(canonical(platform), digest)) == set(names)
    write_private(root / "platform.json", canonical(platform))
    tools, platform_hash = actual_pinned_tools(root)
    assert tools.emulator_sha256 == "a"*64
    assert platform_hash == identity(platform)
    with pytest.raises(PermissionError):
        controller.platform_spec(canonical(platform), "b"*64)
    with pytest.raises(PermissionError):
        controller.platform_spec(canonical({**platform, "tools": {**programs, "getfacl":
                                 {"path": "/tmp/getfacl", "sha256": "a"*64}}}), digest)
    with pytest.raises(PermissionError):
        controller.platform_spec(canonical({**platform, "versions":
                                 {**platform["versions"], "qemu_emulator_sha256": "b"*64}}), digest)


@pytest.mark.parametrize("role", list(controller.MEDIA_ROLES))
def test_PI02_exact_acl_mask_owner_group_and_named_user(role):
    from types import SimpleNamespace
    mode, perm = controller.MEDIA_ROLES[role]
    bits = {"--x": 0o010, "r--": 0o040, "rw-": 0o060}[perm]
    info = SimpleNamespace(st_uid=1000, st_gid=1000, st_mode=mode)
    rest = "\n".join(controller.acl_entries(role))
    active = "\n".join(controller.acl_entries(role, active=True))
    assert controller.check_acl(info, rest, role) == rest.splitlines()
    info.st_mode |= bits
    assert controller.check_acl(info, active, role, active=True) == active.splitlines()
    variants = [active.replace("64055", "1001"), active.replace("group::---", "group::r--"),
                active.replace(f"mask::{perm}", "mask::---"), active+"\nother::---",
                active+"\ndefault:user:64055:rwx", active+"\ngroup:993:rw-"]
    for raw in variants:
        with pytest.raises(PermissionError):
            controller.check_acl(info, raw, role, active=True)
    info.st_gid = 993
    with pytest.raises(PermissionError):
        controller.check_acl(info, active, role, active=True)
    info.st_uid = 64055
    for live in (True, False):
        with pytest.raises(PermissionError):
            controller.check_acl(info, active, role, active=True, live=live)


def test_PI03_consume_burn_grants_pause_and_exact_immutable_media(pi_media):
    root, records, targets, tools, _ = pi_media
    descriptor = targets[0][-1]
    package(tools.folder / "package", targets[0])
    with TrustedLedger(root / "host.sqlite") as ledger:
        initialize(ledger, records)
        tools.ledger = ledger
        release = ledger.release_for(0)
        with pytest.raises(PermissionError):
            controller.grant_media(tools.folder, release.request.scope, descriptor, "a"*64, ledger, tools)
        assert not tools.events
        _, tools.consumed = begin(ledger)
        config, schedule, *_ = targets[0]
        _, iso = controller.attach(ledger, release, tools.consumed, descriptor, tools.folder, config, schedule, tools)
        controller.launch(ledger, tools.consumed, descriptor, tools.folder, iso, tools)
        assert ("vm", "resume", descriptor["uuid"]) in tools.events
        granted = {path for verb, path, *rest in tools.events if verb == "acl"}
        assert granted == set(controller._media_targets(descriptor).values())
        controller.restore_media(tools.folder, tools.consumed.scope, descriptor, ledger, tools)
        assert not controller.pending_media(root)


@pytest.mark.parametrize("failure", ["partial", "create", "xml", "process", "interrupt-grant",
                                     "interrupt-create", "revoke", "ambiguous"])
def test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state(pi_media, monkeypatch, failure):
    root, records, targets, tools, _ = pi_media
    target = targets[0]
    descriptor = target[-1]
    package(tools.folder / "package", target)
    actual_attach = controller.attach
    def track(ledger, release, consumed, *args):
        tools.ledger, tools.consumed = ledger, consumed
        return actual_attach(ledger, release, consumed, *args)
    actual_restore = controller.restore_media
    def track_restore(folder, scope, descriptor, ledger, *args, **kwargs):
        tools.ledger = ledger
        return actual_restore(folder, scope, descriptor, ledger, *args, **kwargs)
    monkeypatch.setattr(controller, "restore_media", track_restore)
    monkeypatch.setattr(controller, "attach", track)
    monkeypatch.setattr(os, "umask", lambda _: None)
    tools.failure = failure
    if failure == "ambiguous":
        # Bad XML forces cleanup, then the domain name resolves to a foreign UUID.
        normal = tools.vm
        def ambiguous(*args):
            if args[0] == "dumpxml":
                return b"<unexpected/>"
            return normal(*args)
        monkeypatch.setattr(tools, "vm", ambiguous)
    import subprocess
    with TrustedLedger(root / "host.sqlite") as ledger:
        initialize(ledger, records)
        with pytest.raises((OSError, PermissionError, KeyboardInterrupt, subprocess.CalledProcessError)):
            controller.consume(root, 0, ledger, tools, "synthetic-audit")
        events = ledger._local(ledger._read(), target[4].scope)
        assert [e["event"] for e in events][-1] == "quarantine"
        with pytest.raises(PermissionError):
            ledger.authorize(ledger.release_for(0))
        with pytest.raises(PermissionError):
            ledger.authorize(ledger.release_for(1))
    commands = [event[1] for event in tools.events if event[0] == "vm"]
    if failure != "revoke":
        assert "resume" not in commands
    if failure == "ambiguous":
        assert "destroy" not in commands
    if failure in {"xml", "process", "interrupt-create"}:
        assert ("vm", "destroy", descriptor["uuid"]) in tools.events
    pending = failure in {"revoke", "ambiguous", "partial"}
    assert bool(controller.pending_media(root)) == pending
    if pending:
        for command in ("close", "prepare"):
            argv = ["test", "--root", str(root), "--mode", "synthetic-audit", command]
            if command == "prepare":
                argv.append("0")
            monkeypatch.setattr(sys, "argv", argv)
            with pytest.raises((OSError, PermissionError)):
                controller.main()
        tools.failure = None  # reconcile permissions only; do not retry compute or boot
        monkeypatch.setattr(sys, "argv", ["test", "--root", str(root), "--mode", "synthetic-audit", "close"])
        controller.main()
        assert not controller.pending_media(root)
        assert sum(event[:2] == ("vm", "create") for event in tools.events) <= 1
    assert controller.media_inventory(root, tools, exclude=0)
    assert controller.file_hash(descriptor["base"]) == descriptor["base_hash"]


def test_PI05_pending_acl_intent_prevents_a01_journal_only_close(pi_media, monkeypatch):
    root, records, targets, tools, _ = pi_media
    with TrustedLedger(root / "host.sqlite") as ledger:
        initialize(ledger, records)
        ledger.abort_before_consume(0, records[0].fingerprint, targets[0][4].scope)
        assert ledger.has_preconsume_abort()
    write_private(tools.folder / controller.INTENT, canonical({"generated": "unresolved-intent"}))
    monkeypatch.setattr(os, "umask", lambda _: None)
    monkeypatch.setattr(sys, "argv", ["test", "--root", str(root), "--mode", "synthetic-audit", "close"])
    with pytest.raises(PermissionError, match="exact recorded launch"):
        controller.main()
    with TrustedLedger(root / "host.sqlite") as ledger:
        assert all(e["event"] != "close" for e in ledger._read())
    assert controller.pending_media(root) == [0]


@pytest.mark.parametrize("dac", [True, False], ids=["default-dac", "omit-dac-require-pin"])
def test_PI06_contract_q35_shape_and_exact_process_identity(pi_media, dac):
    _, _, targets, _, _ = pi_media
    descriptor = targets[0][-1]
    controller.effective_domain(_contract_effective_xml(descriptor, dac=dac), descriptor)
    controller.verify_process("Uid: 64055 64055 64055 64055\nGid: 993 993 993 993\nGroups: 993",
                              f'libvirt-{descriptor["uuid"]} (enforce)',
                              [controller.EMULATOR, "-name", f'guest={descriptor["name"]}', "-uuid", descriptor["uuid"]],
                              controller.EMULATOR, descriptor, {993})


@pytest.mark.parametrize("mutation", [
    "ps2-missing", "ps2-duplicate", "ps2-other-bus", "ps2-source", "ps2-attribute", "audio-alsa", "audio-duplicate",
    "watchdog-none", "watchdog-child", "bad-index", "duplicate-index", "foreign-source", "extra-backing", "alias",
    "address", "usb", "pci", "emulator", "boot", "mac-none", "image-profile", "operator-dac", "missing-readonly",
    "interface", "graphics", "console", "channel", "filesystem", "hostdev", "extension", "shared-memory",
])
def test_PI07_closed_effective_xml_declines_unobserved_variants(pi_media, mutation):
    from xml.etree import ElementTree as ET
    descriptor = pi_media[2][0][-1]
    pristine = _contract_effective_xml(descriptor)
    controller.effective_domain(pristine, descriptor)
    root = ET.fromstring(pristine)
    devices = root.find("devices")
    mouse = devices.find("input")
    audio = devices.find("audio")
    watchdog = devices.find("watchdog")
    disks = {disk.find("target").get("dev"): disk for disk in devices.findall("disk")}
    overlay = disks["vda"]
    source = overlay.find("source")
    cases = {
        "ps2-missing": lambda: devices.remove(mouse),
        "ps2-duplicate": lambda: devices.append(deepcopy(mouse)),
        "ps2-other-bus": lambda: mouse.set("bus", "usb"),
        "ps2-source": lambda: ET.SubElement(mouse, "source", {"evdev": "/host/event"}),
        "ps2-attribute": lambda: mouse.set("raw", "on"),
        "audio-alsa": lambda: audio.set("type", "alsa"),
        "audio-duplicate": lambda: devices.append(deepcopy(audio)),
        "watchdog-none": lambda: watchdog.set("action", "none"),
        "watchdog-child": lambda: ET.SubElement(watchdog, "backend"),
        "bad-index": lambda: source.set("index", "01"),
        "duplicate-index": lambda: source.set("index", overlay.find("backingStore").get("index")),
        "foreign-source": lambda: source.set("file", "/foreign/input"),
        "extra-backing": lambda: ET.SubElement(overlay.find("backingStore/backingStore"), "source"),
        "alias": lambda: overlay.find("alias").set("name", "input0"),
        "address": lambda: overlay.find("address").attrib.update(disks["vdb"].find("address").attrib),
        "usb": lambda: devices.find("controller").set("model", "qemu-xhci"),
        "pci": lambda: ET.SubElement(devices, "controller", {"type": "pci", "index": "4"}),
        "emulator": lambda: setattr(devices.find("emulator"), "text", "/tmp/qemu"),
        "boot": lambda: root.find("os/boot").set("dev", "network"),
        "mac-none": lambda: root.find("seclabel[@model='apparmor']").set("type", "none"),
        "image-profile": lambda: setattr(root.find("seclabel[@model='apparmor']/imagelabel"), "text", "foreign"),
        "operator-dac": lambda: setattr(root.find("seclabel[@model='dac']/label"), "text", "+1000:+1000"),
        "missing-readonly": lambda: disks["sda"].remove(disks["sda"].find("readonly")),
        "extension": lambda: ET.SubElement(root, "{http://libvirt.org/schemas/domain/qemu/1.0}commandline"),
        "shared-memory": lambda: ET.SubElement(root, "memoryBacking"),
    }
    if mutation in cases:
        cases[mutation]()
    else:
        ET.SubElement(devices, mutation)
    with pytest.raises(PermissionError):
        controller.effective_domain(ET.tostring(root), descriptor)


@pytest.mark.parametrize("change", ["uid", "gid", "groups", "complain", "unconfined", "uuid"])
def test_PI07_reject_wrong_actual_process_identity(pi_media, change):
    descriptor = pi_media[2][0][-1]
    status = "Uid: 64055 64055 64055 64055\nGid: 993 993 993 993\nGroups: 993"
    profile = f'libvirt-{descriptor["uuid"]} (enforce)'
    args = [controller.EMULATOR, "-name", f'guest={descriptor["name"]}', "-uuid", descriptor["uuid"]]
    if change == "uid":
        status = status.replace("64055", "1000")
    elif change == "gid":
        status = status.replace("993", "1000")
    elif change == "groups":
        status += " 27 1000"
    elif change == "complain":
        profile = profile.replace("enforce", "complain")
    elif change == "unconfined":
        profile = "unconfined"
    else:
        args[-1] = "foreign"
    with pytest.raises(PermissionError):
        controller.verify_process(status, profile, args, controller.EMULATOR, descriptor, {993})


@pytest.mark.parametrize("marker", ["host.sqlite", "host.claims", "fold0/input.iso", "fold1/sealed",
                                    "fold2/media-acl-intent.json"])
def test_PI08_migration_rejects_journal_or_uncertain_historical_media(pi_media, marker):
    root = pi_media[0]
    controller.migration_check(root)
    (root / marker).touch()
    with pytest.raises(PermissionError):
        controller.migration_check(root)


def test_PI08_new_identities_reject_old_registry_schedule_and_header(pi_media):
    from thesis_lab.s1_scope import compile_schedule, load_schedule
    root, records, targets, tools, runtime = pi_media
    old_config, old_schedule, rows, ends, old_request, old_descriptor = targets[0]
    config = replace(old_config, code="1"*64, runtime="2"*64)
    schedule = compile_schedule(config, old_schedule.outer)
    assert schedule.outer == old_schedule.outer
    assert schedule.reserve == old_schedule.reserve
    assert (config.fingerprint, schedule.fingerprint) != (old_config.fingerprint, old_schedule.fingerprint)
    with pytest.raises(PermissionError):
        load_schedule(config, canonical(old_schedule))
    descriptor = {**old_descriptor, "code": config.code, "runtime": config.runtime,
                  "config": config.fingerprint, "schedule": schedule.fingerprint}
    request = replace(old_request, code=config.code, runtime=config.runtime,
                      config=config.fingerprint, schedule=schedule.fingerprint, descriptor=identity(descriptor))
    with pytest.raises(PermissionError):
        controller.validate_descriptor(root, descriptor, old_request, config, runtime, tools)
    controller.validate_descriptor(root, descriptor, request, config, runtime, tools)
    old_package = package(root / "old-package", targets[0])
    new_release = TrustedRelease(request, "a"*64, "b"*64, "c"*64)
    with pytest.raises(PermissionError):
        TrustedReserve.open(old_package, config, schedule, Consumed.for_release(new_release))
    assert (old_package / "reserve.csv").read_bytes() == rows
    assert (old_package / "endpoints.json").read_bytes() == ends
    assert old_request.scope != request.scope
    rebound = []
    for _, prior_schedule, prior_rows, prior_ends, entry, prior_descriptor in targets:
        new_schedule = compile_schedule(config, prior_schedule.outer)
        new_descriptor = {**prior_descriptor, "code": config.code, "runtime": config.runtime,
                          "config": config.fingerprint, "schedule": new_schedule.fingerprint}
        new_request = replace(entry, code=config.code, runtime=config.runtime,
                              config=config.fingerprint, schedule=new_schedule.fingerprint,
                              descriptor=identity(new_descriptor))
        rebound.append((config, new_schedule, prior_rows, prior_ends, new_request, new_descriptor))
    rebound_records = records_for(rebound, records[1]["protocol"])
    with TrustedLedger(root / "host.sqlite") as ledger:
        with pytest.raises(PermissionError, match="approval target"):
            ledger.precommit(rebound_records[0], records[1])
        assert not ledger.path.exists()
        ledger.precommit(*rebound_records)
        assert ledger.release_for(0).request == request


def _source_nodes(tree):
    return {**{disk.find("target").get("dev"): disk.find("source") for disk in tree.findall("devices/disk")},
            "base": tree.find("devices/disk/backingStore/source")}


def test_CP04_render_and_observed_source_dac(pi_media):
    from xml.etree import ElementTree as ET

    descriptor = pi_media[2][0][-1]
    rendered = ET.fromstring(controller.render_domain(descriptor))
    paths = {"vda": "overlay", "vdb": "output", "sda": "input", "base": "base"}
    store = rendered.find("devices/disk/backingStore")
    assert store.attrib == {"type": "file"}
    assert store.find("format").attrib == {"type": "qcow2"}
    assert ET.tostring(store.find("backingStore")).strip() == b"<backingStore />"
    assert not rendered.findall("seclabel")
    raw = _contract_effective_xml(descriptor)
    controller.effective_domain(raw, descriptor)
    observed = ET.fromstring(raw)
    for tree in (rendered, observed):
        sources = _source_nodes(tree)
        assert set(sources) == paths.keys()
        for role, source in sources.items():
            assert source.get("file") == descriptor[paths[role]]
            assert len(source) == 1
            label = source[0]
            assert label.tag == "seclabel" and label.attrib == {"model": "dac", "relabel": "no"}
            assert not len(label) and not (label.text or "").strip()
    assert {node.get("model"): (node.get("type"), node.get("relabel"))
            for node in observed.findall("seclabel")} == {"apparmor": ("dynamic", "yes"), "dac": ("dynamic", "yes")}


def test_CP04_reject_source_dac_variants(pi_media):
    from xml.etree import ElementTree as ET

    descriptor = pi_media[2][0][-1]
    raw = _contract_effective_xml(descriptor)
    controller.effective_domain(raw, descriptor)
    mutations = {
        "missing": lambda node: node.remove(node[0]),
        "duplicate": lambda node: node.append(deepcopy(node[0])),
        "model": lambda node: node[0].set("model", "apparmor"),
        "relabel": lambda node: node[0].set("relabel", "yes"),
        "type": lambda node: node[0].set("type", "static"),
        "label": lambda node: node[0].set("label", "+1000:+1000"),
        "text": lambda node: setattr(node[0], "text", "foreign"),
        "child": lambda node: ET.SubElement(node[0], "imagelabel"),
        "sibling": lambda node: ET.SubElement(node, "host"),
        "source text": lambda node: setattr(node, "text", "foreign"),
    }
    for role in ("vda", "vdb", "sda", "base"):
        for name, mutate in mutations.items():
            tree = ET.fromstring(raw)
            mutate(_source_nodes(tree)[role])
            try:
                controller.effective_domain(ET.tostring(tree), descriptor)
            except PermissionError:
                continue
            pytest.fail(f"{role} source accepted {name}")

    for case in ("moved-label", "missing-backing", "extra-backing", "label-on-backing"):
        tree = ET.fromstring(raw)
        overlay = tree.find("devices/disk")
        store = overlay.find("backingStore")
        source = overlay.find("source")
        if case == "moved-label":
            label = source[0]
            source.remove(label)
            overlay.append(label)
        elif case == "missing-backing":
            overlay.remove(store)
        elif case == "extra-backing":
            ET.SubElement(store.find("backingStore"), "backingStore", {"type": "file"})
        else:
            store.append(deepcopy(source[0]))
        with pytest.raises(PermissionError):
            controller.effective_domain(ET.tostring(tree), descriptor)


@pytest.fixture
def cp_observation(pi_media, monkeypatch):
    _, _, targets, tools, _ = pi_media
    descriptor = targets[0][-1]
    pid_path = Path("/proc/900001")
    argv = [controller.EMULATOR, "-name", f'guest={descriptor["name"]}', "-uuid", descriptor["uuid"]]
    state = {
        "status": "Uid: 64055 64055 64055 64055\nGid: 993 993 993 993\nGroups: 993 64055",
        "attr/current": f'libvirt-{descriptor["uuid"]} (enforce)\n',
        "cmdline": ("\0".join(argv) + "\0").encode(),
        "link": controller.EMULATOR,
        "error": None,
        "reads": [],
        "hash": tools.emulator_sha256,
        "hashes": 0,
        "pid": 900001,
        "start": 100,
    }
    read_text, read_bytes, readlink, file_hash = Path.read_text, Path.read_bytes, os.readlink, controller.file_hash

    def read(path, kind, delegate, *args, **kwargs):
        if not path.is_relative_to(pid_path):
            return delegate(path, *args, **kwargs)
        name = str(path.relative_to(pid_path))
        state["reads"].append((kind, name))
        value = state[name]
        if isinstance(value, OSError):
            raise value
        return value

    def exe_link(path, *args, **kwargs):
        if Path(path) != pid_path / "exe":
            return readlink(path, *args, **kwargs)
        state["reads"].append(("readlink", str(path)))
        if state["error"] is not None:
            raise state["error"]
        return state["link"]

    def emulator_hash(path):
        if path != controller.EMULATOR:
            return file_hash(path)
        state["hashes"] += 1
        return state["hash"]() if callable(state["hash"]) else state["hash"]

    def pid(bound_descriptor):
        assert bound_descriptor == descriptor
        if tools.phase != "paused":
            raise FileNotFoundError("no simulated libvirt PID")
        value = state["pid"]
        if isinstance(value, OSError):
            raise value
        return value() if callable(value) else value

    def proc_start(bound_pid):
        if tools.phase != "paused":
            raise FileNotFoundError("no simulated QEMU process")
        value = state["start"]
        return value() if callable(value) else value

    monkeypatch.setattr(Path, "read_text", lambda path, *a, **k: read(path, "text", read_text, *a, **k))
    monkeypatch.setattr(Path, "read_bytes", lambda path, *a, **k: read(path, "bytes", read_bytes, *a, **k))
    monkeypatch.setattr(os, "readlink", exe_link)
    monkeypatch.setattr(controller, "file_hash", emulator_hash)
    monkeypatch.setattr(controller, "_domain_pid", pid)
    monkeypatch.setattr(controller, "_proc_start", proc_start)
    monkeypatch.setattr(controller, "_service_groups", lambda: {993, 64055})
    monkeypatch.setattr(controller, "observe_process", actual_observe_process)
    return state


def test_CP05_kernel_exe_preferred(pi_media, cp_observation):
    _, _, targets, tools, _ = pi_media
    descriptor = targets[0][-1]
    tools.phase = "paused"
    binding = controller.process_binding(descriptor)
    raw = _contract_effective_xml(descriptor)
    evidence = controller.observe_process(descriptor, binding, raw, tools.emulator_sha256)
    assert evidence["method"] == "kernel-exe" and evidence["kernel_link"] == controller.EMULATOR
    assert evidence["argv0"] == controller.EMULATOR and evidence["emulator_sha256"] == tools.emulator_sha256
    assert cp_observation["hashes"] == 2
    for wrong in ("", "qemu-system-x86_64", "/foreign/qemu", controller.EMULATOR + " (deleted)"):
        cp_observation["link"] = wrong
        with pytest.raises(PermissionError):
            controller.observe_process(descriptor, binding, raw, tools.emulator_sha256)


def test_CP05_permission_denied_fallback(pi_media, cp_observation):
    import errno

    _, _, targets, tools, _ = pi_media
    descriptor = targets[0][-1]
    tools.phase = "paused"
    state = cp_observation
    binding = controller.process_binding(descriptor)
    raw = _contract_effective_xml(descriptor)

    def observe(xml=raw):
        return controller.observe_process(descriptor, binding, xml, tools.emulator_sha256)

    for number in (errno.EACCES, errno.EPERM):
        state["error"] = PermissionError(number, "generated readlink denial")
        evidence = observe()
        assert evidence == {**binding, "uid": 64055, "gid": 993, "groups": [993, 64055],
                            "profile": state["attr/current"].strip(), "argv0": controller.EMULATOR,
                            "emulator": controller.EMULATOR, "emulator_sha256": tools.emulator_sha256,
                            "method": "permission-denied-argv0", "readlink_errno": number,
                            "readlink_path": "/proc/900001/exe"}
    cmdline = state["cmdline"]
    status = state["status"]
    profile = state["attr/current"]
    for field, value in (
        ("cmdline", cmdline.replace(controller.EMULATOR.encode(), b"qemu")),
        ("cmdline", cmdline.replace(b"-uuid", b"-wrong")),
        ("cmdline", cmdline.replace(descriptor["uuid"].encode(), b"foreign")),
        ("cmdline", cmdline.replace(b"-name", b"-wrong")),
        ("cmdline", cmdline.replace(descriptor["name"].encode(), b"foreign")),
        ("status", status.replace("Uid: 64055", "Uid: 1000")),
        ("status", status.replace("Gid: 993", "Gid: 1000")),
        ("status", status + " 1000"),
        ("attr/current", "unconfined"),
        ("attr/current", profile.replace("enforce", "complain")),
        ("pid", 900002),
        ("start", 101),
        ("pid", lambda: 900002 if state["reads"][-1][0] == "readlink" else 900001),
        ("start", lambda: 101 if state["reads"][-1][0] == "readlink" else 100),
        ("hash", "0"*64),
        ("hash", lambda: "0"*64 if state["reads"][-1][0] == "readlink" else tools.emulator_sha256),
    ):
        original = state[field]
        state[field] = value
        state["reads"].clear()
        state["reads"].append(("before", "observation"))
        with pytest.raises(PermissionError):
            observe()
        state[field] = original

    state["reads"].clear()
    with pytest.raises(PermissionError):
        observe(raw.replace(controller.EMULATOR.encode(), b"/foreign/qemu"))
    assert not state["reads"]


def test_CP05_no_fallback_other_failures(pi_media, cp_observation):
    import errno

    _, _, targets, tools, _ = pi_media
    descriptor = targets[0][-1]
    tools.phase = "paused"
    binding = controller.process_binding(descriptor)
    raw = _contract_effective_xml(descriptor)

    def observe():
        return controller.observe_process(descriptor, binding, raw, tools.emulator_sha256)

    for number in (errno.ENOENT, errno.ESRCH, errno.EIO):
        cp_observation["error"] = OSError(number, "generated nonpermission readlink failure")
        with pytest.raises(OSError) as exc:
            observe()
        assert exc.value.errno == number
    cp_observation["error"] = PermissionError(errno.EACCES, "generated readlink denial")
    for field in ("status", "attr/current", "cmdline", "pid"):
        original = cp_observation[field]
        cp_observation[field] = PermissionError(errno.EACCES, "generated non-executable read denial")
        cp_observation["reads"].clear()
        with pytest.raises(PermissionError, match="non-executable read denial"):
            observe()
        assert all(kind != "readlink" for kind, _ in cp_observation["reads"])
        cp_observation[field] = original
    for field, value in (("status", ""), ("attr/current", ""), ("cmdline", b""), ("cmdline", b"no-NUL")):
        original = cp_observation[field]
        cp_observation[field] = value
        with pytest.raises(PermissionError):
            observe()
        cp_observation[field] = original
    assert not (tools.folder / controller.PROCESS).exists()
    assert not tools.events


@pytest.mark.parametrize("case", ["valid", "wrong-argv", "owner-drift", "nonpaused"])
def test_CP05_launch_fallback_and_terminal_rejection(pi_media, cp_observation, monkeypatch, case):
    import errno
    from types import SimpleNamespace

    root, records, targets, tools, _ = pi_media
    descriptor = targets[0][-1]
    _contract_effective_xml(descriptor)  # Authenticate before starting the generated run.
    cp_observation["error"] = PermissionError(errno.EACCES, "generated exe link denial")
    if case == "wrong-argv":
        cp_observation["cmdline"] = cp_observation["cmdline"].replace(controller.EMULATOR.encode(), b"/foreign/qemu")
    normal_safe_path = controller.safe_media_path
    normal_vm = tools.vm

    def media(sibling, path, **kwargs):
        info = normal_safe_path(sibling, path, **kwargs)
        if case == "owner-drift" and tools.phase == "paused" and str(path) == descriptor["overlay"]:
            return SimpleNamespace(**{key: getattr(info, key) for key in ("st_dev", "st_ino", "st_mode")},
                                   st_uid=64055, st_gid=993)
        return info

    def vm(*args):
        if case == "nonpaused" and args[0] == "domstate" and tools.phase == "paused":
            return b"running"
        if args[0] == "resume":
            evidence = controller.record(tools.folder, controller.PROCESS)
            assert evidence["method"] == "permission-denied-argv0"
            assert evidence["scope"] == tools.consumed.scope
        return normal_vm(*args)

    real_attach = controller.attach

    def attach(ledger, release, consumed, folder_descriptor, folder, config, schedule, media_tools):
        tools.ledger, tools.consumed = ledger, consumed
        reserve, digest = real_attach(ledger, release, consumed, folder_descriptor, folder,
                                      config, schedule, media_tools)
        if case == "valid":
            tools.result = run_trusted_pilot(config, schedule, reserve, consumed)
        return reserve, digest

    monkeypatch.setattr(controller, "safe_media_path", media)
    monkeypatch.setattr(controller, "attach", attach)
    monkeypatch.setattr(tools, "vm", vm)
    package(tools.folder / "package", targets[0])
    with TrustedLedger(root / "host.sqlite") as ledger:
        initialize(ledger, records)
        if case == "valid":
            controller.consume(root, 0, ledger, tools, "synthetic-audit")
            assert (tools.folder / "sealed/result.json").is_file()
            assert ("vm", "resume", descriptor["uuid"]) in tools.events
        else:
            with pytest.raises(PermissionError):
                controller.consume(root, 0, ledger, tools, "synthetic-audit")
            assert not (tools.folder / controller.PROCESS).exists()
            assert ("vm", "resume", descriptor["uuid"]) not in tools.events
            assert ("vm", "destroy", descriptor["uuid"]) in tools.events
            events = ledger._local(ledger._read(), tools.consumed.scope)
            assert events[-1]["event"] == "quarantine"
        with pytest.raises(PermissionError):
            ledger.authorize(ledger.release_for(0))
    assert not controller.pending_media(root)
    assert (tools.folder / controller.RESTORED).is_file()
