"""Fabricated inputs only. No scientific runs, fits, real custody paths or VMs."""
from dataclasses import replace
from io import BytesIO
from pathlib import Path
import os
import sys
from types import SimpleNamespace

import pytest

from thesis_lab import data, s2_predictor, s2_protected as frozen, s2_scope as scope, s2_trusted as t
from thesis_lab.s1_scope import canonical, identity, parse, sha

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"tools"))
import prepare_s2_empirical_custody as custody
import s2_trusted_controller as host
import run_s2_trusted as worker
import run_s2_trusted_checks as checks

STAGE = "S2-SHIFT"
H = "a"*64
MODE = scope.EMPIRICAL_PROTECTED


def custody_guard(event, args, calls):
    if event == "open" and isinstance(args[0], (str, bytes, os.PathLike)):
        if checks.protected_open(args[0], ("/home/iot/",)):
            calls["protected_opens"] += 1
            raise AssertionError("real path")


@pytest.fixture(scope="module", autouse=True)
def guard():
    calls = dict(fits=0, protected_opens=0)
    active = True

    def audit(event, args):
        if active:
            custody_guard(event, args, calls)

    def denied(*args, **kwargs):
        calls["fits"] += 1
        raise AssertionError("fit")

    sys.addaudithook(audit)
    with pytest.MonkeyPatch.context() as m:
        m.setattr(s2_predictor, "_fit", denied)
        m.setattr(worker, "fit_predictors", denied)
        m.setattr(worker, "build_tune_outputs", denied)
        yield
    active = False
    print(calls)
    assert not any(calls.values())


@pytest.fixture(scope="module")
def mixed():
    return b"".join((f"{e} {c} " + " ".join([str(e/10)]*24) + "\n").encode()
                    for e in range(1, 101) for c in (1, 2))


def synthetic_reviews(subject):
    return {role: dict(name=role, status="PASS", subject=identity((role, subject)),
                       reference=identity(("SYNTHETIC ONLY", role, subject))) for role in ("eng", "res")}


@pytest.fixture
def local(tmp_path, monkeypatch, mixed):
    control = tmp_path/"private"
    control.mkdir(mode=0o700)
    monkeypatch.setattr(t, "EMPIRICAL_CONTROL", control)
    monkeypatch.setattr(t, "V1_EMPIRICAL_CONTROL", tmp_path/"old")
    monkeypatch.setattr(t, "DECISIONS", tmp_path/"decisions")
    monkeypatch.setattr(t, "V1_DECISIONS", tmp_path/"old-decisions")
    monkeypatch.setattr(data, "FD001_TRAIN_SHA256", sha(mixed))
    root = tmp_path/"private-shift"
    root.mkdir(mode=0o700)
    for i in range(5):
        (root/f"fold{i}").mkdir(mode=0o700)
    settings = scope.Settings(*((Path(__file__).resolve().parents[1]/"configs"/
                                 f"{s}_prospective_settings.json").read_bytes() for s in ("s2", "s1")))
    history = []
    pins = []
    for i in range(5):
        ids = [(j+20*i) % 100+1 for j in range(100)]
        manifest = dict(fold=i, predictor=ids[:40], tune=ids[40:60], shift=ids[60:80],
                        test=ids[80:], shift_plan=identity(i))
        history.append((None, manifest))
        pins.append((identity(manifest), H, H, H, identity((manifest["shift_plan"], manifest["test"]))))
    for module in (frozen, custody):
        monkeypatch.setattr(module, "HISTORICAL_FOLDS", pins)
    plans = custody.role_plans(history, "shift")
    path = tmp_path/"fabricated-rows.txt"
    path.write_bytes(mixed)
    path.chmod(0o400)
    source = dict(path=str(path), sha256=sha(mixed), decision_b=t.DECISION_B,
                  parser=sha(Path(data.__file__).read_bytes()))
    policy = dict(schema="s2-c-custody-policy-v1", source=source, extraction_code=sha(Path(custody.__file__).read_bytes()),
                  custodian="operator", researcher="owner", res="res", retention="private", boundary="trusted",
                  no_analysis=True, overlap="RATIFIED", conflict_acknowledged=True)
    resources = dict(vcpus=4, memory=12288, output_bytes=32*2**30, guests=1, seconds=1800, sizing="fixture only",
                     eng="eng", researcher="owner", base=H, platforms=dict(shift=sha(b"platform"), test=sha(b"test platform")))
    (root/"platform.json").write_bytes(b"platform")
    (root/"source.sha256").write_bytes(b"fixture")
    runtime = dict(code=sha(b"fixture"), settings=settings.fingerprint)
    (root/"runtime.json").write_bytes(canonical(runtime))
    pins1 = scope.PRODUCTION
    document = sha(b"fixture draft")
    # In-memory assertions only. No human attestations or decision files.
    def fabricated(purpose):
        return dict(purpose=purpose, attempt=2, document=document, status="ACCEPTED",
                    researcher="owner", eng="eng", res="res", reference="SYNTHETIC ONLY: "+purpose)
    v1_disposition = fabricated("v1_disposition")
    exposure = fabricated("exposure")
    resource_acceptance = fabricated("resource_acceptance")
    replacement = dict(schema="s2-c-replacement-authority-v2", status="APPROVED", attempt=2,
        previous_lock="45f15ebb1b488ed42c9ef5b45a872bbd44508ae109de73e28797a1f155d65833",
        previous_registry="0a7468619201b5f716a5513ed3e546901fe869b6b10ef95951d92bfdaba1cc23",
        previous_status="FAILED", supplement_candidate="7d7f5427f9aa8bedc0ce2adbedb8b426be1694fa",
        supplement_commit="a0ec954e41c73cb8e7deab2608fe41eb74881284",
        supplement_blob="ad99f34b6bb0c145cfa9e1453b571ee91339c08d",
        document=document, researcher="owner", eng="eng", res="res", no_v3=True, no_adaptation=True,
        v1_disposition=identity(v1_disposition), exposure=identity(exposure),
        resource_acceptance=identity(resource_acceptance))
    resource_acceptance["resource_policy"] = identity(resources)
    previous = tuple(replacement[k] for k in ("previous_lock", "previous_registry", "previous_status",
                                              "supplement_candidate", "supplement_commit",
                                              "supplement_blob"))
    for item in (v1_disposition, exposure, resource_acceptance):
        item["reviews"] = synthetic_reviews((previous, item))
        replacement[item["purpose"]] = identity(item)
    draft = dict(schema="s2-c-empirical-prereg-v2", state="LOCKED", study=scope.EMPIRICAL_STUDY,
                 replacement_authority=identity(replacement),
                 implementation="a"*40, source=runtime["code"], runtime=identity(runtime),
                 settings=settings.fingerprint, freeze=frozen.HISTORICAL_FREEZE,
                 historical_source=frozen.HISTORICAL_SOURCE, historical_runtime=frozen.HISTORICAL_RUNTIME,
                 confirmation=pins1.confirmation, historical_registry=pins1.registry, historical_ledger=pins1.ledger,
                 historical_terminal=pins1.terminal, scientific_contract="31abaa6c96dcea8d4f303932c0c2e941a14d9413",
                 technical_contract="532aa2809c28ffec6ed746b8f97668eef20e3e47", custody_policy=identity(policy),
                 role_plan_commitments=[f[4] for f in pins], reporting_registry=t.TUNE_REGISTRY,
                 resource_policy=identity(resources))
    decision = dict(schema="s2-c-lock-decision-v2", researcher="owner", status="APPROVED", draft=identity(draft),
                    document=document, date="fixture", eng="eng", res="res",
                    supplement_commit=replacement["supplement_commit"], supplement_blob=replacement["supplement_blob"])
    lock = dict(draft, researcher_approval=identity(decision))
    release = dict(schema="s2-c-custody-release-v1", status="APPROVED", stage=STAGE, study=scope.EMPIRICAL_STUDY,
                   prereg=identity(lock), policy=identity(policy), custodian="operator", researcher="owner",
                   res="res", eng="eng", reference="fixture", previous=H, destination=str(root), run="fixture")
    store = {"PREREG.md": b"fixture draft", "prereg.json": lock, "lock-decision.json": decision, "policy.json": policy,
             "resources.json": resources, "shift-custody.json": release, "replacement.json": replacement,
             "v1-disposition.json": v1_disposition, "exposure-attestations.json": exposure,
             "resource-acceptance.json": resource_acceptance}
    monkeypatch.setattr(t, "attested", store.__getitem__)
    monkeypatch.setattr(t, "historical_closure", lambda: (H, None, None))
    return SimpleNamespace(**locals())


def test_stream_and_partition(local, mixed):
    x = local
    packages = custody.read_source(x.source, x.plans)
    assert x.plans[0].role_engines == tuple(x.history[4][1]["test"])
    for plan, (rows, ends) in zip(x.plans, packages):
        frame, last = scope_validate(rows, ends, plan)
        assert tuple(last) == plan.role_engines and set(last.values()) == {2}
        assert frame.shape == (40, 26)
        assert frame["s21"].tolist() == [i/10 for i in plan.role_engines for _ in range(2)]
    with pytest.raises(PermissionError):
        custody.extract_stream(BytesIO(mixed), H, x.plans)
    for bad in (mixed.split(b"\n", 1)[1], mixed+mixed, mixed.replace(b"1 2 ", b"1 1 ", 1)):
        with pytest.raises((ValueError, PermissionError)):
            custody.extract_stream(BytesIO(bad), sha(bad), x.plans)
    x.history[0][1]["shift"][0] = 1
    with pytest.raises(PermissionError):
        custody.role_plans(x.history, "shift")


def scope_validate(rows, ends, plan):
    from thesis_lab.s1_scope import validate_rows
    return validate_rows(rows, ends, plan.role_engines)


def test_one_burn_even_interrupted(local):
    def interrupted():
        assert (local.control/"shift.custody").is_file()
        assert not (local.control/"shift.sqlite").exists()
        raise KeyboardInterrupt
    with pytest.raises(KeyboardInterrupt):
        custody.consume_custody(local.control, STAGE, local.release, H, interrupted)
    assert (local.control/"shift.failed").exists()
    with pytest.raises((FileExistsError, PermissionError)):
        custody.consume_custody(local.control, STAGE, dict(local.release, run="other"), H, interrupted)
    with pytest.raises(FileNotFoundError):
        t.custody_receipt(local.control, STAGE)


@pytest.mark.parametrize("key", ["state", "freeze", "source", "runtime", "reporting_registry",
                                 "role_plan_commitments", "researcher_approval", "custody_policy"])
def test_changed_lock(local, key):
    t.official_lock(local.root)
    local.lock[key] = "altered"
    with pytest.raises(PermissionError):
        t.official_lock(local.root)


def test_namespace_and_early_test(local):
    for control, mode in ((local.control, scope.GENERATED_PROTECTED), (local.root, MODE)):
        with pytest.raises(PermissionError):
            t.namespace(control, STAGE, mode)
    with pytest.raises(PermissionError, match="missing empirical SHIFT closure"):
        t.accepted_empirical_shift(local.control, local.lock)
    local.release["stage"] = "S2-TEST"
    with pytest.raises(PermissionError):
        t.custody_permission(local.control, STAGE)
    with pytest.raises(PermissionError):
        frozen.admit_historical_projections(b"{}", (), local.settings)


@pytest.fixture
def prepared(local, monkeypatch):
    x = local
    monkeypatch.setattr(custody, "HISTORY", x.tmp_path)
    (x.tmp_path/"custody").mkdir(mode=0o700)
    custody.publish(x.tmp_path/"custody", "DECISION_B_RESULT.json", b"fixture")
    monkeypatch.setattr(t, "DECISION_B", sha(b"fixture"))
    x.source["decision_b"] = t.DECISION_B
    x.lock["custody_policy"] = x.release["policy"] = identity(x.policy)
    x.decision["draft"] = identity({k: v for k, v in x.lock.items() if k != "researcher_approval"})
    x.lock["researcher_approval"] = identity(x.decision)
    x.release["prereg"] = identity(x.lock)
    _, _, _, _, prior = t.custody_permission(x.control, STAGE)
    monkeypatch.setattr(custody, "historical_admission", lambda *a: x.history)
    projections = [{k: canonical(dict(scope=identity(i), name=k)) for k in frozen.UPSTREAM_FILES} for i in range(5)]
    monkeypatch.setattr(custody, "historical_files", lambda s: projections)
    custody.consume_custody(x.control, STAGE, x.release, prior, lambda: custody.extract(
        x.control, STAGE, x.root, x.settings, x.policy, x.release, x.resources))
    assert not (x.tmp_path/"private-test").exists() and not (x.control/"shift.sqlite").exists()
    for i in range(5):
        folder = x.root/f"fold{i}"
        spec = parse((folder/"prepare.json").read_bytes())
        descriptor = dict(spec, sealed=str(folder/"sealed"), base_hash=H)
        custody.publish(folder, "descriptor.json", canonical(descriptor))
    monkeypatch.setattr(host, "check_descriptor", lambda root, d, r, *a, **k: root/f"fold{r.fold}")
    monkeypatch.setattr(custody, "admit_fold", lambda *args: None)
    custody.propose(x.control, STAGE, x.root, x.runtime, x.settings)
    records = x.control/"shift"
    x.registry = t.Registry.from_mapping(parse((records/"registry.json").read_bytes()))
    x.evidence = parse((records/"target-protocol.json").read_bytes())
    common = dict(registry=x.registry.fingerprint, target=x.registry.target, protocol=x.registry.protocol,
                  reference="fixture")
    eng = dict(schema="s2-c-review-v1", name="eng", role="independent-eng", status="PASS", **common)
    res = dict(schema="s2-c-decision-v1", name="owner", role="researcher", status="APPROVED",
               reviewer=identity(eng), **common)
    x.evidence.update(reviewer=eng, researcher=res)
    x.execution = dict(schema="s2-c-execution-decision-v1", stage=STAGE, status="APPROVED",
                       registry=x.registry.fingerprint, approvals=identity(x.evidence),
                       receipt=sha((x.control/"shift.complete").read_bytes()))
    return x


def test_certificate_and_v1_boundary(prepared):
    x = prepared
    r = x.registry.requests[0]
    plan = x.plans[0]
    header, rows, ends = [(x.root/"fold0/package"/n).read_bytes() for n in worker.PACKAGE_FILES]
    scope.protected_payload(r, x.settings, plan, header, rows, ends)
    assert scope.request_from_mapping(parse(canonical(r))) == r
    fields = parse(canonical(r))
    for k in ("custody", "source_manifest", "authorized_roster_sha256"):
        del fields[k]
    fields.update(schema="s2-c-protected-request-v1", mode=scope.GENERATED_PROTECTED, a1b_confirmation=H)
    assert scope.request_from_mapping(fields).scope == identity(fields)
    with pytest.raises(PermissionError):
        replace(r, mode=scope.GENERATED_PROTECTED)
    for field in ("source_sha256", "approval", "protected_plan", "data", "roster_sha256", "fold", "engine_count"):
        changed = parse(header)
        changed["custody"][field] = "foreign"
        with pytest.raises((ValueError, PermissionError)):
            scope.protected_payload(r, x.settings, plan, canonical(changed), rows, ends)
    for ids in (plan.role_engines[:-1], (*plan.role_engines, 81), tuple(range(1, 21))):
        bad = replace(plan, role_engines=ids)
        with pytest.raises((ValueError, PermissionError)):
            bad.verify(replace(r, plan=identity(bad)), x.settings)
    for name in ("selected-thresholds.json", "estimator-families.json", "full-model.json"):
        files = {k: (x.root/"fold0/upstream"/k).read_bytes() for k in frozen.UPSTREAM_FILES}
        files[name] = b"changed"
        with pytest.raises(PermissionError):
            frozen.admit_fold(files, r, x.settings, plan)
    with pytest.raises(PermissionError):
        host.execute_generated_logical(None, x.root, SimpleNamespace(request=r), None, None, None, x.settings)


def test_preparation_does_not_authorize(prepared):
    x = prepared
    with t.StageLedger(x.control, STAGE, mode=MODE) as ledger:
        with pytest.raises(KeyError):
            ledger.precommit(x.registry, x.evidence, verify_parent=lambda _: None)
        assert not ledger.path.exists()
        x.store["shift-execution.json"] = x.execution
        with pytest.raises(PermissionError):
            ledger.precommit(x.registry, dict(x.evidence, researcher=dict(x.evidence["researcher"], name="ENG")),
                             verify_parent=lambda _: None)
        ledger.precommit(x.registry, x.evidence, verify_parent=lambda _: None)
        with pytest.raises(PermissionError):
            ledger.precommit(x.registry, x.evidence, verify_parent=lambda _: None)
        release = ledger.release_for(0)
        with pytest.raises(PermissionError):
            ledger.require_live(t.Consumed.for_release(release), phase="consume")
        ledger.authorize(release)
        consumed = ledger.consume_once(release)
        ledger.require_live(consumed, phase="consume")
    with t.StageLedger(x.control, STAGE, mode=MODE) as ledger:
        with pytest.raises(PermissionError):
            ledger.authorize(release)
        assert ledger.close_batch()[0]["status"] == "STOP"


def fabricated_outputs(r, settings, plan, *unused):
    cohort = scope.request_cohort(plan, r)
    files = {n: b"{}" for n in frozen.PROTECTED_FILES if n != "protected-result.json"}
    files["protected-plan.json"] = canonical(dict(plan=plan, scope=r.scope, cohort=cohort, prereg=r.prereg,
                                                freeze=r.freeze))
    files["reporting-results.json"] = canonical(dict(cohort=cohort))
    files["protected-result.json"] = canonical(dict(schema="s2-c-protected-result-v1", stage=r.stage, fold=r.fold,
        role=r.role, scope=r.scope, code=r.code, runtime=r.runtime, structural="PASS", reporting="COMPLETE",
        fit_count=0, inventory=plan.inventory, cohort=cohort, artifacts=scope.artifact_index(files),
        a1c=dict(coverage_complete=True, mean=dict(numerator=-1, denominator=2))))
    return files


def test_physical_adapter_and_terminal_gate(prepared, monkeypatch):
    x = prepared
    x.store["shift-execution.json"] = x.execution
    for name in ("media_inventory", "media_binding", "_active_thesis"):
        monkeypatch.setattr(host.media, name, lambda *a, **k: None)
    monkeypatch.setattr(host, "headroom", lambda *a: {})
    monkeypatch.setattr(host, "BudgetTools", lambda **k: SimpleNamespace(**k))
    monkeypatch.setattr(host, "protected_outputs", fabricated_outputs)
    monkeypatch.setattr(t, "telemetry_index", lambda *a: {t.SIDECAR: b"{}", t.RESOURCE: canonical(
        dict(execution="physical", fixture=True))})
    launches = []

    def attach(ledger, release, consumed, descriptor, folder, settings, plan, tools, prior):
        ledger.require_live(consumed, phase="consume")
        inputs = [(folder/"package"/n).read_bytes() for n in worker.PACKAGE_FILES]
        rows, ends = scope.protected_payload(release.request, settings, plan, *inputs)
        ledger.seal_input(consumed, H)
        return H, rows, ends, {n: (folder/"upstream"/n).read_bytes() for n in frozen.UPSTREAM_FILES}

    def launch(ledger, consumed, descriptor, folder, digest, tools):
        ledger.launch_once(consumed, descriptor, digest)
        launches.append(consumed.request.fold)
        return {}

    def harvest(ledger, consumed, descriptor, folder, tools, rebuild, physical):
        assert physical["execution"] == "physical"
        return ledger.seal_rebuilt(consumed, rebuild({}), rebuild, metrics=physical, start=tools.start)

    monkeypatch.setattr(host, "attach", attach)
    monkeypatch.setattr(host, "observed_launch", launch)
    monkeypatch.setattr(host, "harvest", harvest)
    with t.StageLedger(x.control, STAGE, mode=MODE) as ledger:
        ledger.precommit(x.registry, x.evidence, verify_parent=lambda _: None)
        for i in range(5):
            folder = x.root/f"fold{i}"
            descriptor = parse((folder/"descriptor.json").read_bytes())
            host.execute_fold(ledger, x.root, ledger.release_for(i), descriptor, SimpleNamespace(), x.runtime,
                              x.settings, None)
        assert [e["status"] for e in ledger.close_batch()] == ["SEALED"]*5
    assert launches == list(range(5))
    events, chain = t.closed_events(x.control/"shift.sqlite")
    assert len(events) == 27
    hashes = [sha((x.root/f"fold{i}/sealed/protected-result.json").read_bytes()) for i in range(5)]
    acceptance = dict(schema="s2-c-empirical-shift-acceptance-v2", registry=x.registry.fingerprint,
                      prereg=identity(x.lock), freeze=x.lock["freeze"], chain=chain, results=hashes)
    acceptance["reviews"] = synthetic_reviews(acceptance)
    x.store["shift-acceptance.json"] = acceptance
    assert t.accepted_empirical_shift(x.control, x.lock) == identity(acceptance)
    for change in (dict(chain=H), dict(results=hashes[::-1]), dict(freeze=H), dict(reviews=dict(acceptance["reviews"], eng=acceptance["reviews"]["res"])),
                   dict(schema="s2-c-generated-shift-acceptance-v1")):
        x.store["shift-acceptance.json"] = dict(acceptance, **change)
        with pytest.raises(PermissionError):
            t.accepted_empirical_shift(x.control, x.lock)
    x.store["shift-acceptance.json"] = acceptance
    test = x.tmp_path/"private-test"
    test.mkdir(mode=0o700)
    for name in ("source.sha256", "runtime.json"):
        (test/name).write_bytes((x.root/name).read_bytes())
    (test/"platform.json").write_bytes(b"test platform")
    with pytest.raises(KeyError):
        t.custody_permission(x.control, "S2-TEST")
    release = dict(x.release, stage="S2-TEST", destination=str(test), run="final", previous=identity(acceptance))
    x.store["test-custody.json"] = release
    *_, prerequisite = t.custody_permission(x.control, "S2-TEST")
    assert prerequisite == identity(("s2-c-empirical-test-v1", identity(x.lock), x.lock["freeze"],
                                     identity(acceptance), identity(release)))
    assert not (x.control/"test.custody").exists()
    (x.root/"fold4/sealed/completion.json").unlink()
    with pytest.raises(PermissionError):
        t.accepted_empirical_shift(x.control, x.lock)


def test_no_pooled_rescue():
    results = [dict(fold=i, structural="PASS", reporting="COMPLETE",
                    a1c=dict(coverage_complete=True, mean=dict(numerator=-1, denominator=2))) for i in range(5)]
    assert frozen.shift_disposition(results[:-1]) == "INCONCLUSIVE"
    for value in (0, 1):
        results[1]["a1c"]["mean"] = dict(numerator=value, denominator=1)
        assert frozen.shift_disposition(results) == "FAIL"
    results[1]["a1c"]["coverage_complete"] = False
    assert frozen.shift_disposition(results) == "INCONCLUSIVE"
    results[1]["reporting"] = "INCOMPLETE"
    assert frozen.shift_disposition(results) == "STRUCTURAL-FAIL"


def test_missing_lock_document_and_foreign_receipt(prepared):
    x = prepared
    x.store["shift-execution.json"] = dict(x.execution, receipt=H)
    with pytest.raises(PermissionError):
        t.empirical_authority(x.control, x.registry, x.evidence)
    x.store["PREREG.md"] = b"changed document"
    with pytest.raises(PermissionError):
        t.official_lock(x.root)
    del x.store["prereg.json"]
    with pytest.raises(KeyError):
        t.official_lock(x.root)


def test_worker_rejects_foreign_inventory(prepared, monkeypatch):
    x = prepared
    r = x.registry.requests[0]
    release = t.Release(r, x.registry.fingerprint, H, H)
    folder = x.tmp_path/"iso"
    folder.mkdir()
    custody.publish(folder, "release.json", canonical(release))
    custody.publish(folder, "consumed.json", canonical(t.Consumed.for_release(release)))
    for name in ("plan.json", "package", "upstream", "foreign"):
        (folder/name).touch()
    monkeypatch.setattr(worker, "worker_snapshot", lambda: {})
    with pytest.raises(PermissionError, match="inventory"):
        worker.work(folder, x.tmp_path, x.settings, r.code, r.runtime)


def test_deadline_tightening_only(monkeypatch):
    monkeypatch.setattr(t, "monotonic_ns", lambda: 10*t.SECOND)
    token = t.SCOPE_SECONDS.set(5)
    try:
        with pytest.raises(TimeoutError):
            t.remaining(t.SECOND)
        t.SCOPE_SECONDS.set(3600)
        assert t.remaining(10*t.SECOND) == 1800
    finally:
        t.SCOPE_SECONDS.reset(token)


def test_test_only_routing_and_cross_role_rejection(local, mixed):
    x = local
    plans = custody.role_plans(x.history, "test")
    packages = custody.extract_stream(BytesIO(mixed), sha(mixed), plans)
    for plan, (rows, ends) in zip(plans, packages, strict=True):
        assert plan.role == "test" and plan.inventory == 640 and plan.assignment == ()
        assert set(plan.role_engines).isdisjoint(x.plans[plan.fold].role_engines)
        with pytest.raises(PermissionError):
            scope_validate(rows, ends, x.plans[plan.fold])
        cert = scope.certificate(plan, rows, ends, sha(mixed), identity(x.source), H, H)
        req = scope.EmpiricalRequest(scope.EMPIRICAL_STUDY, plan.fold, "final", MODE, "S2-TEST", "test",
            scope.PROTECTED_STAGES["S2-TEST"][1], scope.CONFIRMATION_HASH, plan.a1b_manifest, H, H,
            cert["data"], identity(plan), x.settings.fingerprint, H, H, H, H, freeze=frozen.HISTORICAL_FREEZE,
            prereg=identity(x.lock), historical_source=frozen.HISTORICAL_SOURCE,
            historical_runtime=frozen.HISTORICAL_RUNTIME, custody=identity(cert),
            authorized_roster_sha256=scope.roster_digest(plan), source_manifest=identity(x.source))
        header = scope.empirical_header(req, cert)
        scope.protected_payload(req, x.settings, plan, header, rows, ends)
        with pytest.raises(PermissionError):
            scope.protected_payload(req, x.settings, plan, header, rows+rows.splitlines(True)[1], ends)


def test_source_links_and_interrupted_claim(local):
    x = local
    alias = x.tmp_path/"alias"
    alias.symlink_to(x.path)
    with pytest.raises(PermissionError):
        custody.read_source(dict(x.source, path=str(alias)), x.plans)
    (x.tmp_path/"other").hardlink_to(x.path)
    with pytest.raises(PermissionError):
        custody.read_source(x.source, x.plans)
    (x.control/"shift.custody").touch()
    with pytest.raises(FileExistsError):
        custody.consume_custody(x.control, STAGE, x.release, H, lambda: pytest.fail("retry"))


def test_v2_replacement_authority_positive_and_fail_closed(local):
    x = local
    lock, _, resources, researcher = t.official_lock(x.root)
    assert lock["schema"] == "s2-c-empirical-prereg-v2"
    assert lock["replacement_authority"] == identity(x.store["replacement.json"])
    assert researcher == "owner"
    assert (resources["vcpus"], resources["memory"], resources["output_bytes"], resources["guests"]) == (4, 12288, 32*2**30, 1)

    saved = x.store["replacement.json"]
    del x.store["replacement.json"]
    with pytest.raises(KeyError):
        t.official_lock(x.root)
    x.store["replacement.json"] = saved

    for field, value in (("attempt", 1), ("previous_status", "ACCEPTED"),
                         ("previous_lock", H), ("previous_registry", H),
                         ("supplement_candidate", H), ("document", H),
                         ("researcher", "eng"), ("no_v3", False)):
        changed = dict(saved, **{field: value})
        x.store["replacement.json"] = changed
        with pytest.raises(PermissionError):
            t.official_lock(x.root)
    x.store["replacement.json"] = saved

    for name in ("v1-disposition.json", "exposure-attestations.json", "resource-acceptance.json"):
        evidence = x.store[name]
        x.store[name] = dict(evidence, reference="modified")
        with pytest.raises(PermissionError):
            t.official_lock(x.root)
        x.store[name] = evidence

    # A V1 lock/decision cannot be replayed as a V2 registration.
    x.store["prereg.json"] = dict(lock, schema="s2-c-empirical-prereg-v1")
    with pytest.raises(PermissionError):
        t.official_lock(x.root)
    x.store["prereg.json"] = lock
    decision = x.store["lock-decision.json"]
    x.store["lock-decision.json"] = dict(decision, document=H)
    with pytest.raises(PermissionError):
        t.official_lock(x.root)
    x.store["lock-decision.json"] = decision


def test_v2_namespace_and_test_before_shift_rejection(local, monkeypatch):
    x = local
    control, expected = t.namespace(x.control, STAGE, MODE)
    assert control == x.control and expected == x.root
    with pytest.raises(PermissionError):
        t.namespace(t.V1_EMPIRICAL_CONTROL, STAGE, MODE)
    with pytest.raises(PermissionError):
        t.namespace(x.control, STAGE, scope.GENERATED_PROTECTED)
    test_root = x.tmp_path/"private-test"
    test_root.mkdir(mode=0o700)
    (test_root/"source.sha256").write_bytes((x.root/"source.sha256").read_bytes())
    (test_root/"runtime.json").write_bytes((x.root/"runtime.json").read_bytes())
    (test_root/"platform.json").write_bytes(b"test platform")
    x.store["test-custody.json"] = dict(x.release, stage="S2-TEST", destination=str(test_root))
    monkeypatch.setattr(custody, "EMPIRICAL_CONTROL", x.control)
    monkeypatch.setattr(host, "EMPIRICAL_CONTROL", x.control)
    def snapshot():
        return {p: p.read_bytes() if p.is_file() else None for p in x.tmp_path.rglob("*")}
    before = snapshot()
    monkeypatch.setattr(os, "umask", lambda *_: pytest.fail("changed umask before acceptance"))
    for module, argv in ((custody, ["--stage", "S2-TEST", "propose"]),
                         (host, ["--control", str(x.control), "--stage", "S2-TEST",
                                 "prepare", "0", "--root", str(test_root)])):
        monkeypatch.setattr(sys, "argv", ["fixture", *argv])
        with pytest.raises(PermissionError, match="missing empirical SHIFT closure"):
            module.main()
        assert snapshot() == before


@pytest.mark.parametrize("name", ["lock-decision.json", "prereg.json", "PREREG.md", "replacement.json",
                                  "v1-disposition.json", "resource-acceptance.json", "exposure-attestations.json"])
def test_v2_missing_record(local, name):
    t.official_lock(local.root)
    del local.store[name]
    with pytest.raises(KeyError) as error:
        t.official_lock(local.root)
    assert error.value.args == (name,)


@pytest.mark.parametrize("field,name", [("exposure", "exposure-attestations.json"),
                                        ("resource_acceptance", "resource-acceptance.json"),
                                        ("v1_disposition", "v1-disposition.json")])
def test_v2_rebound_attestation(local, field, name):
    # Recompute the commitment so the semantic validation itself must fail.
    record = local.store[name]
    for change in (dict(attempt=1), dict(attempt=2.0), dict(document=H),
                   dict(purpose="another"), dict(eng="foreign"), dict(status="PENDING")):
        local.store[name] = dict(record, **change)
        local.replacement[field] = identity(local.store[name])
        with pytest.raises(PermissionError, match="missing accepted V2 prerequisite: "+field):
            t.replacement_authority(local.decision, identity(local.resources))
    local.store[name] = record
    local.replacement[field] = identity(record)
    assert t.replacement_authority(local.decision, identity(local.resources)) == identity(local.replacement)


def test_v2_replayed_decision(local):
    for change in (dict(schema="s2-c-lock-decision-v1"), dict(draft=H), dict(status="PENDING")):
        prior = dict(local.decision, **change)
        local.store["lock-decision.json"] = prior
        local.lock["researcher_approval"] = identity(prior)
        with pytest.raises(PermissionError, match="missing exact approved empirical lock"):
            t.official_lock(local.root)


@pytest.mark.parametrize("old", ["V1_EMPIRICAL_CONTROL", "V1_DECISIONS"])
@pytest.mark.parametrize("current", ["EMPIRICAL_CONTROL", "DECISIONS"])
def test_v2_overlap_and_alias(local, monkeypatch, old, current):
    previous = getattr(t, old)
    previous.mkdir()
    for path in (previous, previous/"nested", previous.parent):
        with monkeypatch.context() as m:
            m.setattr(t, current, path)
            with pytest.raises(PermissionError, match="overlapping"):
                t.namespace(t.EMPIRICAL_CONTROL, STAGE, MODE)
    alias = local.tmp_path/"alias"
    alias.symlink_to(previous, target_is_directory=True)
    monkeypatch.setattr(t, current, alias)
    with pytest.raises(PermissionError, match="aliased"):
        t.namespace(t.EMPIRICAL_CONTROL, STAGE, MODE)
    with pytest.raises(PermissionError, match="overlaps"):
        t.namespace(previous/"nested", STAGE, scope.GENERATED_PROTECTED)


@pytest.mark.parametrize("root", [t.EMPIRICAL_CONTROL, t.DECISIONS, t.V1_EMPIRICAL_CONTROL, t.V1_DECISIONS])
@pytest.mark.parametrize("encode", [str, os.fsencode])
def test_v2_guard_events(root, encode, tmp_path):
    # Direct audit callback inputs only. Never open or resolve production paths.
    attempts, calls = [], {"protected_opens": 0}
    for path in (root, root/"fixture", root/"sub"/".."/"record"):
        with pytest.raises(PermissionError, match="custody paths"):
            checks.guard_open("open", (encode(path),), attempts)
        with pytest.raises(AssertionError, match="real path"):
            custody_guard("open", (encode(path),), calls)
    checks.guard_open("open", (encode(tmp_path),), attempts)
    custody_guard("open", (encode(tmp_path),), calls)
    assert len(attempts) == calls["protected_opens"] == 3


def test_v2_completed_claim_is_final(local):
    calls = []
    def metadata():
        calls.append(True)
        return [{"fabricated": i} for i in range(5)]
    custody.consume_custody(local.control, STAGE, local.release, H, metadata)
    marker = local.control/"shift.custody"
    assert parse((local.control/"shift.complete").read_bytes())["claim"] == sha(marker.read_bytes())
    with pytest.raises(PermissionError, match="prior stage evidence"):
        custody.consume_custody(local.control, STAGE, local.release, H, metadata)
    assert calls == [True]


@pytest.mark.parametrize("stage,memory,output", [
    ("S2-SHIFT", 12288, 32*2**30), ("S2-TEST", 12288, 32*2**30),
    ("S2-PRED", 8192, 4*2**30), ("S2-TUNE", 8192, 4*2**30)])
def test_v2_resource_bounds(tmp_path, stage, memory, output):
    import xml.etree.ElementTree as ET
    mode = scope.GENERATED_PROTECTED if stage in scope.PROTECTED_STAGES else "synthetic-audit"
    control, root = t.namespace(tmp_path/"generated", stage, mode)
    root.mkdir(mode=0o700)
    folder = root/"fold0"
    folder.mkdir(mode=0o700)
    _, paths = host.media.media_paths(root, 0)
    runtime = dict(uid=2111, gid=2111)
    spec = dict(schema=host.SCHEMA, uuid="b0000000-0000-4000-8000-000000000002", fold=0, mode=mode,
                study="fixture", run="generated", data=H, memory=memory, output_bytes=output, vcpus=4)
    for change in ({}, dict(memory=memory+1), dict(output_bytes=output+1), dict(vcpus=5)):
        candidate = dict(spec, **change)
        (folder/"prepare.json").write_bytes(canonical(candidate))
        descriptor = dict(candidate, **paths, **runtime, name="s1c-fixture-generated", stage=stage,
                          template=host.media.file_hash(host.media.TEMPLATE), media_policy=H,
                          base_hash=H, overlay_hash=H, output_hash=H, code=H, runtime=H, config=H, plan=H)
        request = SimpleNamespace(**descriptor, descriptor=identity(descriptor))
        if change:
            with pytest.raises(PermissionError, match="descriptor exceeds"):
                host._prepare_spec(control, root, 0, stage, mode)
            with pytest.raises(PermissionError, match="invalid or foreign exact stage"):
                host._descriptor_metadata(root, descriptor, request, runtime)
        else:
            assert host._prepare_spec(control, root, 0, stage, mode) == candidate
            assert host._descriptor_metadata(root, descriptor, request, runtime) == (folder, paths)
            xml = ET.fromstring(host.media.render_domain(descriptor))
            for tag in ("memory", "currentMemory"):
                assert xml.find(tag).get("unit") == "MiB" and int(xml.findtext(tag)) == memory
            assert xml.findtext("vcpu") == "4"


@pytest.mark.parametrize("field,limit", [("memory", 12288), ("output_bytes", 32*2**30)])
def test_v2_lock_ceiling(local, field, limit):
    assert t.official_lock(local.root)[2][field] == limit
    local.resources[field] += 1
    with pytest.raises(PermissionError, match="unapproved capacity"):
        t.official_lock(local.root)


def test_v2_execution_decision_binding(local):
    # Synthetic metadata only, no execution registry or custody operation.
    registry = SimpleNamespace(stage=STAGE, requests=[SimpleNamespace(role="shift")],
                               fingerprint=identity("fabricated registry"))
    evidence = {"researcher": {"name": "owner"}, "reviewer": {"name": "synthetic reviewer"}}
    receipt = b"fabricated completion digest input"
    (local.control/"shift.complete").write_bytes(receipt)
    name = "shift-execution.json"
    with pytest.raises(KeyError) as missing:
        t.execution_decision(local.control, registry, evidence)
    assert missing.value.args == (name,)
    decision = dict(schema="s2-c-execution-decision-v1", stage=STAGE, status="APPROVED",
                    registry=registry.fingerprint, approvals=identity(evidence), receipt=sha(receipt))
    local.store[name] = decision
    t.execution_decision(local.control, registry, evidence)
    for change in (dict(status="PENDING"), dict(stage="S2-TEST"), dict(registry=H),
                   dict(approvals=H), dict(receipt=H)):
        local.store[name] = dict(decision, **change)
        with pytest.raises(PermissionError, match="separate registry execution authorization"):
            t.execution_decision(local.control, registry, evidence)


def test_v2_stale_document_and_cross_purpose_replay(local):
    local.store["PREREG.md"] = b"new synthetic draft"
    with pytest.raises(PermissionError, match="wrong official scientific document"):
        t.official_lock(local.root)
    local.store["PREREG.md"] = b"fixture draft"
    local.store["resource-acceptance.json"] = local.exposure
    local.replacement["resource_acceptance"] = identity(local.exposure)
    with pytest.raises(PermissionError, match="missing accepted V2 prerequisite: resource_acceptance"):
        t.official_lock(local.root)


def test_v2_mount_target_rejection(local, monkeypatch):
    # Synthetic mount inventory, no mount operation.
    for target in (t.DECISIONS, local.root/"fold0", local.control, local.tmp_path/"private-test-media"):
        monkeypatch.setattr(t, "_mount_targets", lambda: (target,))
        with pytest.raises(PermissionError, match="aliased V2"):
            t.namespace(local.control, STAGE, MODE)


def test_final_review_commitments(local):
    x = local
    assert t.official_lock(x.root)[0] == x.lock
    original = x.exposure["reviews"]
    for role in ("eng", "res"):
        other = "eng" if role == "res" else "res"
        review = original[role]
        for changed in (None, dict(review, name="unrelated"), dict(review, status="HOLD"),
                        dict(review, reference=""), dict(review, subject=H),
                        dict(review, reference=original[other]["reference"]),
                        x.v1_disposition["reviews"][role], original[other]):
            refs = original.copy()
            if changed is None:
                del refs[role]
            else:
                refs[role] = changed
            x.exposure["reviews"] = refs
            # Rebind the outer commitment to exercise the review gate itself.
            x.replacement["exposure"] = identity(x.exposure)
            with pytest.raises(PermissionError, match="acceptance reference"):
                t.official_lock(x.root)
    x.exposure["reviews"] = original
    x.replacement["exposure"] = identity(x.exposure)
    x.resources["sizing"] = "changed synthetic assessment"
    with pytest.raises(PermissionError, match="stale resource acceptance"):
        t.official_lock(x.root)


def test_final_review_subject(local):
    # Synthetic terminal commitment only. No journal, registry or result.
    body = dict(schema="s2-c-empirical-shift-acceptance-v2", registry=identity("fabricated"),
                prereg=identity(local.lock), freeze=H, chain=identity("synthetic chain"),
                results=[identity(i) for i in range(5)])
    reviews = synthetic_reviews(body)
    t._review_references(reviews, local.decision, body, set())
    for change in (dict(schema="s2-c-empirical-shift-acceptance-v1"),
                   dict(registry=H), dict(prereg=H), dict(chain=H), dict(results=body["results"][::-1])):
        with pytest.raises(PermissionError, match="acceptance reference"):
            t._review_references(reviews, local.decision, dict(body, **change), set())


def test_final_alias_audit(tmp_path, monkeypatch):
    # Substitute only temporary roots for symlink resolution. Never stat live paths.
    roots = (tmp_path/"v2-control", tmp_path/"v2-store")
    monkeypatch.setattr(checks, "GUARDED_ROOTS", checks.GUARDED_ROOTS + tuple(str(p)+"/" for p in roots))
    for root in roots:
        (root/"child").mkdir(parents=True)
        alias = tmp_path/(root.name+"-link")
        alias.symlink_to(root/"child")
        attempts, calls = [], {"protected_opens": 0}
        for path in (alias/"record", os.fsencode(alias/".."/"record")):
            with pytest.raises(PermissionError, match="custody paths"):
                checks.guard_open("open", (path,), attempts)
            with pytest.raises(AssertionError, match="real path"):
                custody_guard("open", (path,), calls)
        checks.guard_open("open", (tmp_path/"sibling",), attempts)
        assert len(attempts) == calls["protected_opens"] == 2


def test_final_v2_exact_resources(local):
    x = local
    spec = dict(schema=host.SCHEMA, uuid="b0000000-0000-4000-8000-000000000002",
                fold=0, mode=MODE, study="fixture", run="generated", data=H,
                memory=12288, output_bytes=32*2**30, vcpus=4)
    folder, paths = host.media.media_paths(x.root, 0)
    runtime = dict(uid=2111, gid=2111)
    for change in ({}, dict(vcpus=3), dict(memory=12287), dict(output_bytes=32*2**30-1)):
        candidate = dict(spec, **change)
        (folder/"prepare.json").write_bytes(canonical(candidate))
        d = dict(candidate, **paths, **runtime, name="s1c-fixture-generated", stage=STAGE,
                 template=host.media.file_hash(host.media.TEMPLATE), media_policy=H,
                 base_hash=H, overlay_hash=H, output_hash=H, code=H, runtime=H, config=H, plan=H)
        req = SimpleNamespace(**d, descriptor=identity(d))
        if not change:
            assert host._prepare_spec(x.control, x.root, 0, STAGE, MODE) == spec
            assert host._descriptor_metadata(x.root, d, req, runtime) == (folder, paths)
        else:
            with pytest.raises(PermissionError, match="wrong exact V2 allocation"):
                host._prepare_spec(x.control, x.root, 0, STAGE, MODE)
            with pytest.raises(PermissionError, match="wrong exact V2 allocation"):
                host._descriptor_metadata(x.root, d, req, runtime)
            with pytest.raises(PermissionError, match="wrong exact V2 allocation"):
                t.check_measurements(b"", dict(mode=MODE), d)


def test_final_single_guest(local):
    for change in (dict(guests=0), dict(guests=True), dict(guests=2), dict(vcpus=5)):
        local.store["resources.json"] = dict(local.resources, **change)
        with pytest.raises(PermissionError, match="unapproved capacity"):
            t.official_lock(local.root)
    # Construct only path metadata. Never enter, create or recover a ledger.
    locks = [t.StageLedger(local.control, stage, mode=MODE).lock_path for stage in scope.PROTECTED_STAGES]
    assert locks == [local.control/"s2.lock"]*2 and not locks[0].exists()
    listing = SimpleNamespace(vm=lambda *args: b"s1c-synthetic-busy\n")
    assert host.media._active_thesis(listing) == ["s1c-synthetic-busy"]


def test_supplement_digest_chain(local):
    assert t.replacement_authority(local.decision, identity(local.resources)) == identity(local.replacement)
    lock, *_ = t.official_lock(local.root)
    assert lock["replacement_authority"] == identity(local.replacement)
    assert local.decision["draft"] == identity(local.draft)
    assert lock["researcher_approval"] == identity(local.decision)
    for field in ("supplement_commit", "supplement_blob"):
        old = local.replacement.copy()
        del old[field]
        stale = dict(local.draft, replacement_authority=identity(old))
        assert identity(stale) != local.decision["draft"]
        decision = dict(local.decision, draft=identity(stale))
        local.store["lock-decision.json"] = decision
        local.lock["researcher_approval"] = identity(decision)
        with pytest.raises(PermissionError, match="missing exact approved empirical lock"):
            t.official_lock(local.root)


@pytest.mark.parametrize("change", [
    {"supplement_commit": "a"*40},
    {"supplement_blob": "4f926eb0f74d34304f7e3cf34f83c04aaa3f1ba9"},
    {"supplement_commit": None},
    {"supplement_blob": None},
    {"supplement_commit": None, "supplement_blob": None},
    {"supplement_commit": "7d7f5427f9aa8bedc0ce2adbedb8b426be1694fa"},
    {"supplement_candidate": "ad99f34b6bb0c145cfa9e1453b571ee91339c08d"},
    {"supplement_candidate": "f"*40},
    {"supplement_candidate": "a0ec954e41c73cb8e7deab2608fe41eb74881284"},
    {"supplement_commit": "ad99f34b6bb0c145cfa9e1453b571ee91339c08d",
     "supplement_blob": "a0ec954e41c73cb8e7deab2608fe41eb74881284"},
], ids=["wrong-commit", "old-blob", "missing-commit", "missing-blob", "legacy",
        "stale-candidate", "blob-as-candidate", "wrong-candidate", "relabelled-candidate", "swapped-objects"])
def test_supplement_exact_identity(local, change):
    for field, value in change.items():
        if value is None:
            del local.replacement[field]
        else:
            local.replacement[field] = value
            if field in local.decision:
                local.decision[field] = value
    # Reject at the authority gate itself, independently of downstream digest mismatches.
    if None in change.values():
        with pytest.raises(ValueError, match="expected exactly these record fields"):
            t.replacement_authority(local.decision, identity(local.resources))
    else:
        with pytest.raises(PermissionError, match="missing exact prospective V2 authority"):
            t.replacement_authority(local.decision, identity(local.resources))


def test_supplement_rejects_candidate_only_reviews(local):
    body = {k: v for k, v in local.exposure.items() if k != "reviews"}
    local.exposure["reviews"] = synthetic_reviews((local.previous[:4], body))
    local.replacement["exposure"] = identity(local.exposure)
    with pytest.raises(PermissionError, match="acceptance reference"):
        t.replacement_authority(local.decision, identity(local.resources))


@pytest.mark.parametrize("field", ["supplement_commit", "supplement_blob"])
def test_supplement_adoption(local, field):
    original = local.replacement[field]
    for record in (local.replacement, local.decision):
        record["unexpected"] = original
        with pytest.raises(ValueError, match="expected exactly these record fields"):
            t.official_lock(local.root)
        del record["unexpected"]
    del local.decision[field]
    with pytest.raises(ValueError, match="expected exactly these record fields"):
        t.official_lock(local.root)
    for value in (original[:12], "z"*40, original.upper(), "b"*40):
        local.decision[field] = value
        local.lock["researcher_approval"] = identity(local.decision)
        with pytest.raises(PermissionError, match="missing exact prospective V2 authority"):
            t.official_lock(local.root)
        local.replacement[field] = value
        with pytest.raises(PermissionError, match="missing exact prospective V2 authority"):
            t.replacement_authority(local.decision, identity(local.resources))
        local.replacement[field] = original


def test_supplement_separate_document(local):
    local.store["PREREG.md"] = b"changed fixture"
    with pytest.raises(PermissionError, match="wrong official scientific document"):
        t.official_lock(local.root)
    local.store["PREREG.md"] = b"fixture draft"
    local.decision["document"] = local.replacement["document"] = local.replacement["supplement_blob"]
    with pytest.raises(ValueError, match="expected SHA-256 identity"):
        t.official_lock(local.root)
