from dataclasses import replace
from pathlib import Path
import sys

import unittest
from unittest.mock import patch, Mock
from tempfile import TemporaryDirectory
from time import monotonic_ns
from thesis_lab import s2_trusted as trusted
from thesis_lab.s1_scope import sha
from thesis_lab.s2_scope import artifact_index

from thesis_lab.s1_scope import canonical, identity, parse
from thesis_lab.s1_trusted import write_private
from thesis_lab.s2_protected import PROTECTED_FILES
from thesis_lab.s2_scope import GENERATED_PROTECTED
from thesis_lab.s2_trusted import (
    Registry, StageLedger, closed_events, namespace, protected_prerequisite,
)
if __name__ != "offline_telemetry":
    import pytest
    from test_s2_protected_scope import freeze, inputs, projections, settings

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import s2_trusted_controller as controller
from run_s2_trusted import work
import run_s2_trusted as worker
import prepare_s2_protected as generated


BOOT = "a0000000-0000-4000-8000-000000000001"
DOMAIN = "b0000000-0000-4000-8000-000000000002"


def snapshots():
    before = dict(pid=10, start_ticks=99, uid=2111, gid=2111, cgroup=trusted.SERVICE,
                  boot=BOOT, invocation="a"*32, children_cpu_ns=0, vcpus=4, affinity=4,
                  mem_total_bytes=7*2**30, cpu_max="max 100000", memory_max="max",
                  usage_usec=100, current_bytes=1000, peak_bytes=2000, rss_hwm_bytes=2048,
                  cpu_ns=100000, monotonic_ns=1000000,
                  events=dict(low=0, high=0, max=0, oom=0, oom_kill=0))
    return before, dict(before, usage_usec=200, cpu_ns=200000, monotonic_ns=2000000)


def physical(scope):
    target = dict(pid=23, start=54, boot=BOOT, uuid=DOMAIN, scope=scope)
    samples = [dict(target, at_ns=i*10**9, rss_bytes=4096, cpu_ticks=i, observed_hwm_bytes="unavailable")
               for i in (1, 2)]
    qemu = controller.coverage(target, samples, 1, 2, 3*10**9, 4*10**9)
    qemu.update(effective_xml_sha256="b"*64, process=dict(target, emulator_sha256="c"*64))
    missing = {"unavailable": "fixture"}
    room = dict(available_memory_bytes=10*2**30, media_free_bytes=20*2**30, evidence_free_bytes=20*2**30)
    return dict(execution="physical", headroom=room, launch_headroom=room, qemu=qemu,
                disk=dict(state="clean", logical_bytes=4*2**30, allocated_bytes=1000000,
                          capacity_bytes=4*2**30, free_bytes=2**30),
                restored={"intent": "a"*64}, worker_systemd=missing, qemu_systemd=missing)



def setup_authority(control, settings, projections, freeze, role="shift", size=1):
    stage = "S2-" + role.upper()
    control.mkdir(mode=0o700, exist_ok=True)
    records = control/role
    records.mkdir(mode=0o700, exist_ok=True)
    _, root = namespace(control, stage, GENERATED_PROTECTED)
    root.mkdir(mode=0o700)
    descriptors = [{"sealed": str(root/f"fold{i}"/"sealed"), "test_fixture": i,
                    "uuid": DOMAIN, "memory": 8192, "vcpus": 4, "output_bytes": 4 * 2**30} for i in range(5)]
    lock = dict(schema="s2-c-generated-prereg-v1", state="LOCKED", freeze=identity(freeze),
                settings=settings.fingerprint, code="c"*64, runtime="d"*64)
    bundles = [generated.generated_input(role, i, settings, p, freeze=identity(freeze),
                                         prereg=identity(lock), prerequisite=identity(lock), code=lock["code"],
                                         runtime=lock["runtime"], size=size, descriptor=identity(d))
               for i, (p, d) in enumerate(zip(projections, descriptors, strict=True))]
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
    monkeypatch.setattr(controller, "headroom", lambda _: {})
    monkeypatch.setattr(controller, "BudgetTools", lambda **kwargs: None)
    with StageLedger(control, registry.stage, mode=GENERATED_PROTECTED) as ledger:
        ledger.precommit(registry, evidence, verify_parent=lambda _: None)
        release = ledger.release_for(0)
        from thesis_lab.s2_trusted import Consumed
        with pytest.raises(PermissionError, match="no live"):
            ledger.require_live(Consumed.for_release(release), phase="consume")
        with pytest.raises(ValueError, match="partial attach"):
            controller.execute_fold(ledger, root, release, descriptor, Mock(), None, settings, None)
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
            started = monotonic_ns()
            with patch.object(worker, "worker_snapshot", side_effect=snapshots()):
                work(isolated, out, settings, release.request.code, release.request.runtime)
            files = {f.name: f.read_bytes() for f in out.iterdir()}
            sidecar = files.pop(trusted.SIDECAR)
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
            ledger.seal_rebuilt(consumed, files, lambda f: files, start=started, worker=sidecar,
                                metrics=physical(consumed.scope))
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


class TelemetryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from thesis_lab.s1_pilot import reference_configuration
        cls.settings = generated.approved_settings()
        reference = reference_configuration(cls.settings.s1)
        cls.projections = tuple(generated.fixture_projection(i, cls.settings, reference) for i in range(5))
        cls.freeze = generated.generated_freeze(cls.settings, cls.projections)

    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.control = Path(temp.name)/"control"
        self.root, self.registry, self.evidence, self.descriptors, self.bundles, _ = setup_authority(
            self.control, self.settings, self.projections, self.freeze)
        self.folder = self.root/"fold0"
        self.descriptor = self.descriptors[0]

    def ledger(self):
        ledger = self.enterContext(StageLedger(self.control, "S2-SHIFT", mode=GENERATED_PROTECTED))
        ledger.precommit(self.registry, self.evidence, verify_parent=lambda _: None)
        return ledger

    def launch_fixture(self):
        ledger = self.ledger()
        release = ledger.release_for(0)
        ledger.authorize(release)
        consumed = ledger.consume_once(release)
        ledger.seal_input(consumed, "e"*64)
        ledger.launch_once(consumed, self.descriptor, "e"*64)
        return ledger, release, consumed

    def test_quota_absence_is_distinct_from_unlimited_and_usage_is_required(self):
        group = self.folder
        absent = worker.cpu_limit(group)
        self.assertEqual(absent, {"unavailable": "cpu.max absent (ENOENT)"})
        before, after = [dict(row, cpu_max=absent) for row in snapshots()]
        record = trusted.measured_record({}, before, after)
        self.assertEqual(record["service_cpu_usec"], 100)
        for literal in ("max 100000", "200000 100000"):
            (group/"cpu.max").write_text(literal+"\n")
            self.assertEqual(worker.cpu_limit(group), literal)
            with self.assertRaises(ValueError):
                trusted.measured_record({}, before, dict(after, cpu_max=literal))
        for bad in ("", "unavailable", "max 0", "0 100000", {"unavailable": "unknown"}, None):
            with self.assertRaises(ValueError):
                trusted.measured_record({}, dict(before, cpu_max=bad), dict(after, cpu_max=bad))
        for key in ("usage_usec", "peak_bytes", "current_bytes", "events", "memory_max",
                    "cpu_ns", "rss_hwm_bytes", "monotonic_ns", "invocation", "boot"):
            with self.assertRaises(ValueError):
                trusted.measured_record({}, before, {k: v for k, v in after.items() if k != key})
        with self.assertRaises(ValueError):
            trusted.measured_record({}, before, dict(after, usage_usec=before["usage_usec"]))
        with self.assertRaises(FileNotFoundError):
            worker.counters(group/"cpu.stat")
        (group/"cpu.stat").write_text("usage_usec 10\nusage_usec 20\n")
        with self.assertRaises(ValueError):
            worker.counters(group/"cpu.stat")

    def test_code_only_launch_is_exclusive_and_rejects_mixed_inputs(self):
        token = controller.SmokeLaunch(self.folder, self.descriptor, "f"*64)
        with self.assertRaises(PermissionError):
            token.launch_once(token, self.descriptor, "e"*64)
        token.launch_once(token, self.descriptor, "f"*64)
        self.assertTrue(token.launch_recorded(token.scope, self.descriptor))
        self.assertFalse(token.launch_recorded("b"*64, self.descriptor))
        with self.assertRaises(PermissionError):
            token.launch_once(token, self.descriptor, "f"*64)
        challenge = dict(kind=trusted.SMOKE, scope=token.scope, code="a"*64, runtime="e"*64)
        inputs = self.folder/"input"
        inputs.mkdir()
        write_private(inputs/"smoke.json", canonical(challenge))
        write_private(inputs/"release.json", b"unexpected")
        with self.assertRaisesRegex(PermissionError, "inventory"):
            worker.smoke(inputs, self.folder, challenge["code"], challenge["runtime"])

    def test_recovery_requires_single_sibling_and_real_receipt(self):
        control = self.control.with_name("control-recovery02")
        self.assertEqual(trusted.recovery_parent(control), self.control)
        for invalid in (self.control, self.control.with_name("control-recovery02-recovery02")):
            with self.assertRaises(PermissionError):
                trusted.recovery_parent(invalid)
        with self.assertRaises(FileNotFoundError):
            trusted.verify_smoke(control, self.root)
        metrics = physical("scope")
        descriptor = dict(self.descriptor, uuid=DOMAIN)
        trusted.check_physical(metrics, "scope", descriptor)
        for change in (dict(unavailable=""), dict(unavailable="missing", cpu_ns=0), dict(cpu_ns=-1)):
            with self.assertRaises(ValueError):
                trusted.check_physical(dict(metrics, worker_systemd=change), "scope", descriptor)

    def test_worker_units_identity_oom_and_tamper(self):
        _, _, consumed = self.launch_fixture()
        files = {"example": b"data"}
        before, after = snapshots()
        record = trusted.worker_record(consumed, files, before, after)
        self.assertEqual((record["elapsed_ns"], record["process_cpu_ns"], record["service_cpu_usec"]),
                         (1000000, 100000, 100))
        self.assertEqual(trusted.check_worker(canonical(record), consumed, files, self.descriptor), after)
        for changes in (dict(pid=9), dict(boot=DOMAIN), dict(children_cpu_ns=1), dict(usage_usec=1),
                        dict(peak_bytes=2), dict(events=dict(after["events"], oom_kill=1)),
                        dict(events=dict(after["events"], oom=1)), dict(monotonic_ns=1)):
            with self.assertRaises(ValueError):
                trusted.worker_record(consumed, files, before, dict(after, **changes))
        for changes in (dict(schema="v1"), dict(scope="b"*64), dict(outputs={}), dict(service_cpu_usec=1)):
            with self.assertRaises(PermissionError):
                trusted.check_worker(canonical(dict(record, **changes)), consumed, files, self.descriptor)

    def test_observer_identity_gaps_exit_and_optional_cpu(self):
        q = physical("scope")["qemu"]
        samples = q["samples"]
        self.assertEqual(q["intervals_ns"], [10**9])
        self.assertEqual(q["teardown_blind_ns"], 2*10**9)
        self.assertEqual(controller.kib("VmRSS: 4 kB", "VmRSS"), 4096)
        for changes in (dict(start=55), dict(pid=24), dict(uuid=BOOT), dict(boot=DOMAIN),
                        dict(rss_bytes=0), dict(at_ns=3*10**9+1)):
            with self.assertRaises(ValueError):
                controller.coverage(q["target"], [samples[0], dict(samples[1], **changes)],
                                    1, 2, 4*10**9, 5*10**9)
        for series in ([], samples):
            with self.assertRaises(ValueError):
                controller.coverage(q["target"], series, 1, 2, 5*10**9, 6*10**9)
        self.assertIn("unavailable", controller.journal_cpu(1, BOOT, None))
        entry = dict(_PID="1", _UID="0", _BOOT_ID=BOOT.replace("-", ""), UNIT="guest.scope",
                     INVOCATION_ID="b"*32, CPU_USAGE_NSEC="12345")
        with patch.object(controller.subprocess, "run", return_value=Mock(stdout=canonical(entry))):
            self.assertEqual(controller.journal_cpu(monotonic_ns(), BOOT, ("guest.scope", "b"*32))["cpu_ns"], 12345)
            self.assertIn("unavailable", controller.journal_cpu(monotonic_ns(), BOOT, ("guest.scope", "a"*32)))

    def test_detached_inventory_clean_and_capacity(self):
        disk = self.folder/"output"
        disk.write_bytes(b"x"*4096)
        descriptor = dict(self.descriptor, output=str(disk), output_bytes=4096)
        tools = Mock()
        tools.call.return_value = (b"Filesystem state: clean\nFilesystem volume name: S1_OUTPUT\n"
                                   b"Filesystem features: has_journal\nBlock size: 1024\nBlock count: 4\nFree blocks: 1")
        self.assertEqual(controller.detached_disk(descriptor, tools)["free_bytes"], 1024)
        tools.call.assert_called_once_with("guestfish", "--ro", "--format=raw", "-a", disk,
                                           "run", ":", "tune2fs-l", "/dev/sda")
        tools.call.return_value = tools.call.return_value.replace(b"clean", b"dirty")
        with self.assertRaises(ValueError):
            controller.detached_disk(descriptor, tools)
        with patch.object(controller.shutil, "disk_usage", return_value=Mock(free=0)), \
                patch.object(controller, "kib", return_value=2**34), self.assertRaises(PermissionError):
            controller.headroom(descriptor)
        ledger, _, consumed = self.launch_fixture()
        with patch.object(controller.media, "verify_shutdown"), patch.object(controller.media, "restore_media"), \
                patch.object(controller.media, "record"), patch.object(controller.media, "_active_thesis", return_value=[]), \
                patch.object(controller, "detached_disk"):
            for extra in ([], [trusted.SIDECAR, "extra"]):
                tools.call.return_value = "\n".join([*PROTECTED_FILES, "lost+found", *extra]).encode()
                with self.assertRaisesRegex(PermissionError, "missing or extra"):
                    controller.harvest(ledger, consumed, descriptor, self.folder, tools, Mock(), {})

    def test_cleanup_failure_quarantines_and_joins(self):
        ledger = self.ledger()
        release = ledger.release_for(0)
        observer = controller.Observer(self.folder, self.descriptor, release.request.scope)
        tools = Mock(observer=observer, start=monotonic_ns())
        def launch(*args, **kwargs):
            self.assertTrue(observer.thread.is_alive())
            raise ValueError("failed launch")
        with patch.object(controller, "check_descriptor", return_value=self.folder), \
                patch.object(controller, "_plan"), patch.object(controller, "headroom"), \
                patch.object(controller, "BudgetTools", return_value=tools), \
                patch.object(controller, "attach", return_value=("e"*64, None, None, None)), \
                patch.object(controller.media, "media_inventory"), patch.object(controller.media, "media_binding"), \
                patch.object(controller.media, "_active_thesis", return_value=[]), \
                patch.object(controller.media, "launch", side_effect=launch), \
                patch.object(controller.media, "restore_media", side_effect=OSError("cleanup pending")) as restore:
            write_private(self.folder/controller.media.INTENT, canonical({"fixture": True}))
            with self.assertRaisesRegex(OSError, "cleanup pending"):
                controller.execute_fold(ledger, self.root, release, self.descriptor, Mock(), None, self.settings, None)
            self.assertTrue(restore.call_args.kwargs["stop"])
        self.assertFalse(observer.thread.is_alive())
        self.assertFalse((self.folder/"sealed").exists())
        with self.assertRaises(PermissionError):
            ledger.authorize(release)
        self.assertEqual(ledger._read()[-1]["event"], "quarantine")

    def test_smoke_worker_seal_logical_and_integrity(self):
        from thesis_lab import s2_predictor, s2_protected
        try:
            s2_predictor._assert_runtime(self.settings)
        except RuntimeError:
            # Exercise stream alignment, replay and reduction with fixed input
            # probabilities when this offline machine cannot run pinned inference.
            import pandas as pd
            def fixture_probabilities(model, rows, settings):
                index = pd.MultiIndex.from_frame(rows[["unit", "cycle"]])
                return pd.Series([0.75 if cycle >= 4 else 0.25 for _, cycle in index], index=index)
            self.enterContext(patch.object(s2_protected, "predict", fixture_probabilities))
            print("Offline smoke uses fixed probabilities. Pinned inference unavailable.")
        ledger, release, consumed = self.launch_fixture()
        start = monotonic_ns()
        request, plan, package, upstream = self.bundles[0]
        isolated, out = self.folder/"isolated", self.folder/"out"
        isolated.mkdir()
        out.mkdir()
        stage_worker(isolated, release, consumed, plan, package, upstream)
        with patch.object(worker, "worker_snapshot", side_effect=snapshots()):
            work(isolated, out, self.settings, request.code, request.runtime)
        files = {f.name: f.read_bytes() for f in out.iterdir()}
        sidecar = files.pop(trusted.SIDECAR)
        self.assertEqual(set(files), set(PROTECTED_FILES))
        self.assertEqual(parse(files["protected-result.json"])["fit_count"], 0)
        with self.assertRaises(PermissionError):
            ledger.seal_rebuilt(consumed, files, lambda _: files)
        with self.assertRaises(TimeoutError):
            ledger.seal_rebuilt(consumed, files, lambda _: files, start=start-1801*10**9)
        metrics = physical(consumed.scope)
        rows, ends = controller.protected_payload(request, self.settings, plan,
                                                 *(package[n] for n in controller.PACKAGE_FILES))
        def rebuild(_):
            return controller.protected_outputs(request, self.settings, plan, rows, ends, upstream)
        seal = ledger.seal_rebuilt(consumed, files, rebuild, start=start, metrics=metrics, worker=sidecar)
        self.assertEqual(seal["schema"], trusted.V2)
        self.assertEqual(seal["operational"][trusted.SIDECAR]["sha256"], sha(sidecar))
        self.assertEqual(seal["artifacts"], artifact_index(files))
        folder = self.root/"fold1"
        _, plan, package, upstream = self.bundles[1]
        write_private(folder/"plan.json", canonical(plan))
        for name, bundle in (("package", package), ("upstream", upstream)):
            (folder/name).mkdir()
            for filename, raw in bundle.items():
                write_private(folder/name/filename, raw)
        with patch.object(controller, "check_descriptor", return_value=folder), \
                patch.object(controller.media, "_active_thesis", return_value=[]):
            logical = controller.execute_generated_logical(ledger, self.root, ledger.release_for(1),
                                                            self.descriptors[1], None, None, self.settings)
        record = parse((folder/trusted.RESOURCE).read_bytes())
        self.assertEqual(record["execution"], "generated-logical")
        self.assertIn("process lifetime", record["method"])
        self.assertNotIn("qemu", record)
        self.assertEqual(set(logical["operational"]), {trusted.RESOURCE})
        for key in ("process_cpu_ns", "elapsed_ns", "rss_hwm_bytes", "scientific_output_bytes"):
            self.assertGreater(record[key], 0)
        trusted.terminal_events(super(StageLedger, ledger)._read(), verify=True)
        path = self.folder/trusted.SIDECAR
        path.unlink()
        write_private(path, sidecar+b" ")
        with self.assertRaisesRegex(PermissionError, "changed protected evidence"):
            ledger.close_batch()

    def test_late_commit_is_never_success(self):
        ledger, release, consumed = self.launch_fixture()
        start = monotonic_ns()
        original = ledger._append
        def delayed(*args):
            original(*args)
            clock.return_value = start + 1801*10**9
        with patch.object(trusted, "monotonic_ns", return_value=start+1) as clock, \
                patch.object(ledger, "_append", side_effect=delayed), \
                patch.object(trusted, "seal_record", return_value={}), \
                patch.object(trusted, "telemetry_index", return_value={}):
            with self.assertRaises(TimeoutError):
                ledger.seal_rebuilt(consumed, {}, lambda _: {}, start=start, metrics={})
        ledger.quarantine(consumed.scope, "late-seal")
        self.assertFalse((self.folder/"sealed").exists())
        with self.assertRaises(PermissionError):
            ledger.authorize(release)
        self.assertEqual(ledger.close_batch()[0]["status"], "STOP")

    def test_historical_shift_prerequisite_and_downgrade(self):
        first = self.registry.requests[0]
        old = dict(schema="s2-c-runtime-v1", settings=first.config, code=first.code, dependencies="f"*64)
        lock = dict(schema="s2-c-generated-prereg-v1", state="LOCKED", settings=first.config,
                    freeze=first.freeze, code=first.code, runtime=identity(old))
        self.registry = replace(self.registry, requests=tuple(
            replace(r, runtime=identity(old), prereg=identity(lock), prerequisite=identity(lock))
            for r in self.registry.requests))
        results, summary = [], []
        for r in self.registry.requests:
            folder = self.root/f"fold{r.fold}"/"sealed"
            folder.mkdir()
            result = dict(fold=r.fold, scope=r.scope, stage=r.stage, structural="PASS", reporting="COMPLETE",
                          a1c=dict(coverage_complete=True, mean=dict(numerator=-1, denominator=2)))
            files = {"protected-result.json": canonical(result)}
            seal = dict(schema="s2-c-seal-v1", scope=r.scope, artifacts=artifact_index(files))
            write_private(folder/"protected-result.json", canonical(result))
            write_private(folder/"sealed.json", canonical(seal))
            results.append(identity(result))
            summary.append(dict(fold=r.fold, status="SEALED", manifest=identity(seal)))
        first = self.registry.requests[0]
        chain = "a"*64
        review = dict(status="PASS", chain=chain, results=results)
        accepted = dict(schema="s2-c-generated-shift-acceptance-v1", registry=self.registry.fingerprint,
                        prereg=first.prereg, freeze=first.freeze, chain=chain, results=results,
                        eng=dict(review, name="ENG"), res=dict(review, name="RES"))
        (self.control/"test").mkdir()
        write_private(self.control/"test/shift-acceptance.json", canonical(accepted))
        events = [dict(event="precommit", registry=parse(canonical(self.registry)))]
        events.extend([dict(event="sealed")]*25)
        events.append(dict(event="close", summary=summary))
        with self.assertRaises(PermissionError):
            trusted.terminal_events([dict(events[0], protected_seal=trusted.V2), *events[1:]])
        with patch.object(trusted, "closed_events", return_value=(events, chain)):
            (self.control/"shift.sqlite").touch()
            self.assertEqual(protected_prerequisite(self.control, "S2-TEST"),
                             (identity(accepted), first.prereg, first.freeze))
            _, target = namespace(self.control, "S2-TEST", GENERATED_PROTECTED)
            target.mkdir()
            _, manifest = self.source_manifest()
            write_private(target/"source.sha256", manifest)
            runtime = dict(old, code=sha(manifest))
            write_private(target/"runtime.json", canonical(runtime))
            successor = dict(lock, code=sha(manifest), runtime=identity(runtime))
            with self.assertRaisesRegex(PermissionError, "unauthorized generated SHIFT"):
                generated.generated_prerequisite(self.control, "S2-TEST", successor)
            # Map only the two immutable deployment pins to this synthetic ledger.
            with patch.object(trusted, "ACCEPTED_SHIFT", (self.registry.fingerprint, chain)):
                transition = generated.generated_prerequisite(self.control, "S2-TEST", successor)
                self.assertEqual(transition, identity(("s2-c-generated-shift-test-v1", identity(accepted),
                                                       first.prereg, identity(successor))))
                for change in (dict(freeze="2"*64), dict(settings="3"*64), dict(code="4"*64),
                               dict(runtime="5"*64), dict(state="UNLOCKED"), lock):
                    with self.assertRaises(PermissionError):
                        generated.generated_prerequisite(self.control, "S2-TEST", dict(successor, **change))
                requests = tuple(replace(r, stage="S2-TEST", role="test",
                                         purpose=generated.PROTECTED_STAGES["S2-TEST"][1],
                                         code=successor["code"], runtime=successor["runtime"],
                                         prereg=identity(successor), prerequisite=transition)
                                 for r in self.registry.requests)
                registry = replace(self.registry, stage="S2-TEST", requests=requests)
                authority = dict(schema="s2-c-generated-protected-authority-v1",
                                 freeze=self.freeze, prereg=successor)
                write_private(self.control/"test/protected-authority.json", canonical(authority))
                evidence = {"protocol": {"reference": identity(successor)}}
                self.assertEqual(controller.protected_authority(self.control, registry, evidence), authority)
                for field in ("prerequisite", "code", "runtime", "freeze"):
                    wrong = replace(requests[-1], **{field: "1"*64})
                    with self.assertRaises(PermissionError):
                        controller.protected_authority(self.control, replace(
                            registry, requests=(*requests[:-1], wrong)), evidence)
                for change in (dict(dependencies="0"*64), dict(settings="1"*64), dict(code="2"*64), old):
                    with self.assertRaises(PermissionError):
                        with patch.object(trusted, "regular_file", side_effect=[canonical(dict(runtime, **change)), manifest]):
                            trusted._test_transition(target, accepted, lock)
                altered = b"0"*64 + manifest[64:]
                with patch.object(trusted, "regular_file", side_effect=[
                        canonical(dict(runtime, code=sha(altered))), altered]), self.assertRaises(PermissionError):
                    trusted._test_transition(target, accepted, lock)
                with patch.object(trusted, "closed_events", return_value=(events, "0"*64)), self.assertRaises(PermissionError):
                    protected_prerequisite(self.control, "S2-TEST")
                seal = self.root/"fold4/sealed/sealed.json"
                seal.unlink()
                write_private(seal, canonical({"schema": "s2-c-seal-v1"}))
                with self.assertRaisesRegex(PermissionError, "closed seal"):
                    protected_prerequisite(self.control, "S2-TEST")

    def source_manifest(self):
        root = Path(__file__).resolve().parents[1]
        names = set((root/"src/thesis_lab").glob("*.py"))
        for stage in ("s1", "s2"):
            names.update(root/"tools"/f"{stem}.py" for stem in (f"run_{stage}_trusted", f"{stage}_trusted_controller"))
            names.update((root/f"operational/{stage}/architecture_c").glob("*"))
            names.add(root/f"configs/{stage}_prospective_settings.json")
        names.update(root/name for name in ("tools/run_s1_pilot.py", "tools/s1_controller.py", "pyproject.toml",
                                            "handoffs/CDX_phase_2_correction_constraints.txt"))
        self.assertEqual(len(names), 45)
        raw = "".join(f"{sha(p.read_bytes())}  {p.relative_to(root)}\n" for p in sorted(names)).encode()
        return root, raw

    def test_exact_source_inventory(self):
        import platform
        root, raw = self.source_manifest()
        deps = worker.runpy.run_path(str(root/"tools/run_s1_trusted.py"))["dependency_inventory"]()
        local = dict(python=platform.python_version(), dependencies=sha(deps), code=sha(raw))
        worker.verify_code_runtime(local, root, raw)
        print("45-member GNU source manifest SHA-256", sha(raw))
        with self.assertRaises(PermissionError):
            worker.verify_code_runtime(local, root, raw.split(b"\n", 1)[1])


def test_v2_shared_scope_claim_without_journal(tmp_path, monkeypatch):
    for interrupt in (False, True):
        base = tmp_path/str(interrupt)
        base.mkdir(mode=0o700)
        with monkeypatch.context() as patches:
            _check_marker(base, patches, interrupt)


def _check_marker(tmp_path, monkeypatch, interrupt):
    """Unit check of exclusive marker and recovery with a fabricated journal view."""
    from test_s2_trusted import records
    registry, evidence = records(tmp_path)
    ledger = StageLedger(tmp_path, registry.stage)
    events = [dict(event="precommit", registry=parse(canonical(registry)), evidence=evidence)]
    monkeypatch.setattr(ledger, "_read", lambda: events)
    release = ledger.release_for(0)
    scope = release.request.scope
    events.append(dict(event="authorize", scope=scope, release=release.fingerprint))
    ledger._authorized.add(scope)
    ledger.claims.mkdir(mode=0o700)
    write_private(ledger.claims/"registry", canonical(registry.fingerprint))
    stops = []
    monkeypatch.setattr(ledger, "quarantine", lambda s, reason: stops.append((s, reason)))

    def append(event, check):
        check(events)
        assert event["event"] == "consume"
        assert parse((ledger.claims/scope).read_bytes()) == event["consumed"]
        if interrupt:
            raise KeyboardInterrupt

    monkeypatch.setattr(ledger, "_append", append)
    if interrupt:
        with pytest.raises(KeyboardInterrupt):
            ledger.consume_once(release)
        assert stops == [(scope, "uncertain-consume")]
        with pytest.raises(FileExistsError):
            ledger.consume_once(release)
    else:
        consumed = ledger.consume_once(release)
        with pytest.raises(PermissionError, match="one-use consume"):
            ledger.consume_once(release)
        events.append(dict(event="consume", scope=scope, consumed=consumed.fingerprint))
    ledger._recover()
    assert stops[-1] == (scope, "restart-or-uncertain-consumption")
    assert not ledger.path.exists()


def test_v2_effective_worker_memory_limit():
    limit = 12288 * 2**20
    descriptor = dict(memory=12288, vcpus=4)
    for field in ("mem_total_bytes", "peak_bytes"):
        for delta in (0, 1):
            before, after = [dict(row, **{field: limit+delta}) for row in snapshots()]
            raw = canonical(trusted.measured_record({}, before, after))
            if delta:
                with pytest.raises(PermissionError, match="wrong guest envelope"):
                    trusted.check_measurements(raw, {}, descriptor)
            else:
                assert trusted.check_measurements(raw, {}, descriptor)[field] == limit
