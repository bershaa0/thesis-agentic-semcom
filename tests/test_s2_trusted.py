from dataclasses import replace
import sqlite3
import thesis_lab.s2_scope as scope

import pytest

from thesis_lab.s1_scope import canonical, identity, parse, sha
from thesis_lab.s2_predictor import PRED_FILES
from thesis_lab.s2_trusted import Consumed, Registry, StageLedger, approvals, closed_events, seal_record, verify_upstream

from thesis_lab.s1_trusted import Consumed as S1Consumed
from thesis_lab.s1_trusted import TARGET_CHECKS, TrustedRelease, check_evidence, write_private
from thesis_lab.s2_scope import HistoricalPins
from thesis_lab.s2_trusted import CONTROL, ROOTS, Release, accepted_pred_closure, historical_admission
from test_s1_trusted import study
from test_s2_scope import stage_fixture


def records(control, stage="S2-PRED", *, pre=None):
    if stage == "S2-PRED":
        local = [stage_fixture(fold=k, parent=hex(k+1)[2:]*64)[0] for k in range(5)]
    else:
        local = [stage_fixture("tune", fold=k, parent=r.scope, upstream=hex(k+1)[2:]*64)[0]
                 for k, r in enumerate(pre.requests)]
    first = local[0]
    target = {"schema": "s2-c-target-v1", "stage": stage, "mode": first.mode, "code": first.code,
              "runtime": first.runtime, "config": first.config, "platform": "a"*64, "control": str(control),
              "root": str(control.with_name(control.name + ("-pred" if stage == "S2-PRED" else "-tune")))}
    protocol = {"schema": "s2-c-protocol-v1", "study": first.study, "stage": stage,
                "mode": first.mode, "reference": "generated approved fixture"}
    registry = Registry(first.study, stage, first.mode, identity(target), identity(protocol),
                        first.a1b_confirmation, tuple(local))
    binding = {"registry": registry.fingerprint, "target": identity(target), "protocol": identity(protocol),
               "reference": "generated local test authority"}
    reviewer = {**binding, "schema": "s2-c-review-v1", "role": "independent-eng",
                "name": "fixture reviewer", "status": "PASS"}
    researcher = {**binding, "schema": "s2-c-decision-v1", "role": "researcher",
                  "name": "fixture researcher", "status": "APPROVED", "reviewer": identity(reviewer)}
    return registry, {"target": target, "protocol": protocol, "reviewer": reviewer, "researcher": researcher}


def test_s2_stage_consumption_and_restart_quarantine(tmp_path):
    registry, evidence = records(tmp_path)
    with StageLedger(tmp_path, "S2-PRED") as ledger:
        ledger.precommit(registry, evidence, verify_parent=lambda r: r == registry)
        release = ledger.release_for(0)
        with pytest.raises(PermissionError):
            ledger.consume_once(release)
        ledger.authorize(release)
        consumed = ledger.consume_once(release)
        assert parse((ledger.claims/consumed.scope).read_bytes()) == consumed.fingerprint
        with pytest.raises(PermissionError):
            ledger.consume_once(release)
    with StageLedger(tmp_path, "S2-PRED") as ledger:
        with pytest.raises(PermissionError):
            ledger.authorize(ledger.release_for(0))
        summary = ledger.close_batch()
        assert [x["status"] for x in summary] == ["STOP"] + ["NOT_ATTEMPTED"]*4
        with pytest.raises(PermissionError):
            ledger.precommit(registry, evidence, verify_parent=lambda r: r == registry)
    assert closed_events(tmp_path/"pred.sqlite")[0][-1]["event"] == "close"


def test_s2_tune_requires_separate_closed_pred_and_approval(tmp_path):
    pred, pred_authority = records(tmp_path)
    tune, tune_authority = records(tmp_path, "S2-TUNE", pre=pred)
    with StageLedger(tmp_path, "S2-TUNE") as ledger:
        with pytest.raises(FileNotFoundError):
            ledger.precommit(tune, tune_authority, verify_parent=lambda r: None)
    with pytest.raises(PermissionError):
        approvals(tune, pred_authority, tmp_path)
    with pytest.raises(PermissionError):
        Registry(pred.study, "S2-TUNE", pred.mode, pred.target, pred.protocol, pred.confirmation, pred.requests)
    with pytest.raises(PermissionError):
        approvals(pred, pred_authority, tmp_path/"alternate")


def test_s2_preconsume_abort_no_retry(tmp_path):
    registry, evidence = records(tmp_path)
    with StageLedger(tmp_path, "S2-PRED") as ledger:
        ledger.precommit(registry, evidence, verify_parent=lambda r: None)
        release = ledger.release_for(0)
        ledger.authorize(release)
    with StageLedger(tmp_path, "S2-PRED") as ledger:
        with pytest.raises(PermissionError):
            ledger.abort_before_consume(0, registry.fingerprint, "0"*64)
        ledger.abort_before_consume(0, registry.fingerprint, release.request.scope)
        assert ledger.has_preconsume_abort()
        assert ledger.close_batch()[0]["status"] == "STOP"


def test_s2_upstream_inventory_and_consume_bindings(tmp_path):
    pred, authority = records(tmp_path)
    with StageLedger(tmp_path, "S2-PRED") as ledger:
        ledger.precommit(pred, authority, verify_parent=lambda r: None)
        release = ledger.release_for(0)
        ledger.authorize(release)
        consumed = ledger.consume_once(release)
    files = {path: canonical({"generated": path}) for path in PRED_FILES}
    seal = seal_record(consumed, files)
    tune = stage_fixture("tune", parent=release.request.scope, upstream=identity(seal))[0]
    verify_upstream(tune, release.request, consumed, seal, files)
    for wrong in ({**files, "raw-pred.csv": b"generated"},
                  {**files, PRED_FILES[0]: canonical({"substituted": True})}):
        with pytest.raises(PermissionError):
            verify_upstream(tune, release.request, consumed, seal, wrong)
    with pytest.raises(PermissionError):
        verify_upstream(replace(tune, fold=1), release.request, consumed, seal, files)
    with pytest.raises(PermissionError):
        verify_upstream(tune, release.request, consumed, {**seal, "consumed": "0"*64}, files)


@pytest.mark.parametrize("valid", [False, True])
def test_s2_atomic_seal_requires_actual_reconstruction(tmp_path, valid):
    registry, evidence = records(tmp_path)
    destination = tmp_path/"private-seal"
    descriptor = {"sealed": str(destination)}
    first = replace(registry.requests[0], descriptor=identity(descriptor))
    registry = replace(registry, requests=(first, *registry.requests[1:]))
    evidence["reviewer"]["registry"] = registry.fingerprint
    evidence["researcher"].update(registry=registry.fingerprint, reviewer=identity(evidence["reviewer"]))
    with StageLedger(tmp_path, "S2-PRED") as ledger:
        ledger.precommit(registry, evidence, verify_parent=lambda r: None)
        release = ledger.release_for(0)
        ledger.authorize(release)
        consumed = ledger.consume_once(release)
        ledger.seal_input(consumed, "a"*64)
        ledger.launch_once(consumed, descriptor, "a"*64)
        files = {name: canonical({"fixture": name}) for name in PRED_FILES}
        if valid:
            manifest = ledger.seal_rebuilt(consumed, files, lambda value: files.copy())
            assert set(p.name for p in destination.iterdir()) == {*PRED_FILES, "sealed.json"}
            assert parse((destination/"sealed.json").read_bytes()) == manifest
        else:
            with pytest.raises(ValueError):
                ledger.seal_rebuilt(consumed, files, lambda value: {})
            assert not destination.exists()


def test_s2_five_real_generated_pred_seals_bind_tune_registry(tmp_path):
    from thesis_lab.s2_predictor import fit_predictors, rebuild_predictor_evidence
    from thesis_lab.s2_scope import load_local_payload
    from thesis_lab.s2_trusted import accepted_pred_closure

    pred, authority = records(tmp_path)
    descriptors = tuple({"sealed": str(tmp_path/f"seal{k}")} for k in range(5))
    pred = replace(pred, requests=tuple(replace(r, descriptor=identity(d)) for r, d in zip(pred.requests, descriptors)))
    authority["reviewer"]["registry"] = pred.fingerprint
    authority["researcher"].update(registry=pred.fingerprint, reviewer=identity(authority["reviewer"]))
    manifests = []
    with StageLedger(tmp_path, "S2-PRED") as ledger:
        ledger.precommit(pred, authority, verify_parent=lambda r: None)
        for k, (request, descriptor) in enumerate(zip(pred.requests, descriptors)):
            release = ledger.release_for(k)
            ledger.authorize(release)
            consumed = ledger.consume_once(release)
            _, settings, plan, _, csv, ends = stage_fixture(fold=k, parent=request.parent_scope)
            from thesis_lab.s1_scope import sha
            header = canonical({"schema": "s2-c-payload-v1", "authority": "trusted-researcher",
                "scope": request.scope, "role": "pred", "source": "generated", "data": request.data,
                "parent": request.parent_scope, "rows": sha(csv), "endpoints": sha(ends)})
            rows, endpoints = load_local_payload(request, settings, plan, header, csv, ends)
            ledger.seal_input(consumed, "a"*64)
            ledger.launch_once(consumed, descriptor, "a"*64)
            files = fit_predictors(request, settings, plan, rows, endpoints)
            seal = ledger.seal_rebuilt(consumed, files, lambda actual:
                                      rebuild_predictor_evidence(request, settings, plan, rows, endpoints, actual))
            manifests.append(identity(seal))
        assert [x["status"] for x in ledger.close_batch()] == ["SEALED"]*5
    _, journal = closed_events(tmp_path/"pred.sqlite")
    review = {"schema": "s2-c-pred-acceptance-v1", "reviewer": "generated-eng", "res": "generated-res",
              "status": "PASS", "confirmation": pred.confirmation, "registry": pred.fingerprint,
              "journal": journal, "seals": manifests}
    (tmp_path/"pred-acceptance.json").write_bytes(canonical(review))
    tune, tune_authority = records(tmp_path, "S2-TUNE", pre=pred)
    tune = replace(tune, requests=tuple(replace(r, prerequisite=identity(review), upstream_manifest=seal)
                                        for r, seal in zip(tune.requests, manifests)))
    tune_authority["reviewer"]["registry"] = tune.fingerprint
    tune_authority["researcher"].update(registry=tune.fingerprint, reviewer=identity(tune_authority["reviewer"]))
    with pytest.raises(PermissionError):
        accepted_pred_closure(tmp_path, {**review, "seals": manifests[::-1]}, tune)
    with StageLedger(tmp_path, "S2-TUNE") as ledger:
        ledger.precommit(tune, tune_authority, verify_parent=lambda r: None)
        release = ledger.release_for(0)
        ledger.authorize(release)
        consumed = ledger.consume_once(release)
        ledger.quarantine(consumed.scope, "failure-after-selection")
        assert ledger.close_batch()[0]["status"] == "STOP"
        with pytest.raises(PermissionError):
            ledger.authorize(release)


def write_journal(path, events):
    db = sqlite3.connect(path)
    try:
        db.execute("CREATE TABLE events(seq INTEGER PRIMARY KEY,digest TEXT UNIQUE NOT NULL,data BLOB NOT NULL)")
        prev = "0"*64
        for seq,event in enumerate(events, 1):
            prev = identity((seq,prev,event))
            db.execute("INSERT INTO events VALUES(?,?,?)",(seq,prev,canonical(event)))
        db.commit()
    finally:
        db.close()
    return prev


def generated_history(tmp_path, monkeypatch):
    # Simulated historical documentary inputs with generated IDs/metadata only.
    # The empirical-pilot string exercises the historical decoder; no real release,
    # worker, source, fit or production ledger is accessed or used.
    root=tmp_path/"generated-history"
    root.mkdir(mode=0o700)
    custody=root/"custody"
    custody.mkdir(mode=0o700)
    confirm=custody/"a1b-confirmed"
    confirm.mkdir(mode=0o700)
    claims=root/"host.claims"
    claims.mkdir(mode=0o700)
    (registry,authority), targets=study(mode="empirical-pilot")
    authority["reviewer"]["checks"]=list(TARGET_CHECKS)
    authority["researcher"]["reviewer"]=identity(authority["reviewer"])
    researcher,reviewer=check_evidence(registry,authority)
    write_private(claims/"registry", canonical(registry.fingerprint))
    events=[{"event":"precommit","registry":parse(canonical(registry)),"evidence":authority}]
    pins=[]
    membership_pins=[]
    summary=[]
    for config,schedule,_,_,request,descriptor in targets:
        k=request.fold
        folder=root/f"fold{k}"
        folder.mkdir(mode=0o700)
        sealed=folder/"sealed"
        sealed.mkdir(mode=0o700)
        release=TrustedRelease(request,researcher,reviewer,registry.fingerprint)
        con=S1Consumed.for_release(release)
        write_private(claims/request.scope, canonical(con.fingerprint))
        result=canonical({"scope":request.scope,"science":{"selected":40,"s_plan":"PASS","attempts":[
            {"p":40,"status":"PASS"},{"p":42,"status":"NOT_RUN_FIRST_ADMISSIBLE"},
            {"p":44,"status":"NOT_RUN_FIRST_ADMISSIBLE"}]}})
        seal=canonical({"schema":"s1-c-seal-v1","authority":"trusted-researcher","scope":request.scope,
                        "consumed":con.fingerprint,"reserve":request.data,"config":request.config,
                        "descriptor":request.descriptor,"schedule":request.schedule,
                        "result":sha(result),"selected":40,"scientific":"a"*64})
        write_private(sealed/"result.json", result)
        write_private(sealed/"sealed.json", seal)
        write_private(folder/"schedule.json", canonical(schedule))
        candidate=schedule.candidates[0]
        membership=canonical({"fold": k, "reserve": schedule.reserve, "schedule": schedule.fingerprint,
                              "sealed_complement": candidate.shift.engines, "tune": schedule.outer.tune,
                              "test": schedule.outer.test})
        write_private(custody/f"fold{k}-membership.json", membership)
        membership_pins.append(sha(membership))
        universe=set(schedule.outer.residual+schedule.outer.tune+schedule.outer.test)
        manifest=canonical({"schema":"a1b-selected-manifest-v1","config":request.config,"fold":k,
          "holdout":schedule.holdout,"inner":candidate.inner,"membership":sha(membership),
          "pilot_excluded":sorted(universe-set(schedule.reserve)),"pilot_pool":schedule.pool,
          "predictor":candidate.predictor,"reserve":schedule.reserve,"reserve_data":request.data,
          "schedule":schedule.fingerprint,"scope":request.scope,"seal":sha(seal),
          "selection_result":sha(result),"shift":candidate.shift.engines,"shift_plan":identity(candidate.shift),
          "study":request.study,"test":schedule.outer.test,"tune":schedule.outer.tune})
        write_private(confirm/f"fold{k}-manifest.json", manifest)
        pins.append((sha(manifest),schedule.fingerprint,sha(result),sha(seal)))
        events += [{"event":"authorize","scope":request.scope,"release":release.fingerprint},
                   {"event":"consume","scope":request.scope,"consumed":con.fingerprint},
                   {"event":"input-sealed","scope":request.scope,"iso":"a"*64},
                   {"event":"launch","scope":request.scope,"descriptor":descriptor,"iso":"a"*64},
                   {"event":"sealed","scope":request.scope,"fold":k,"manifest":sha(seal)}]
        summary.append({"fold":k,"status":"SEALED","manifest":sha(seal)})
    events.append({"event":"close","summary":summary})
    ledger=root/"host.sqlite"
    ledger.touch(mode=0o600)
    write_journal(ledger,events)
    terminal=root/"accepted-s1-terminal.json"
    write_private(terminal, canonical({"generated_only":True,"ledger":sha(ledger.read_bytes())}))
    confirmation=canonical({"authority":"generated documentary fixture","eng":"a"*40,"res":"b"*40,
        "manifests":[{"fold":k,"manifest":m,"schedule":s,"result":r,"seal":z,
                      "counts":{"pred":40,"shift":20,"tune":20,"test":20}}
                     for k,(m,s,r,z) in enumerate(pins)],"no_fit_authority":True,
        "no_protected_access_authority":True,"no_reallocation":True,
        "registry":registry.fingerprint,"schema":"a1b-researcher-confirmation-v1",
        "status":"IRREVERSIBLY_CONFIRMED","study":registry.study,"terminal_ledger":sha(ledger.read_bytes())})
    write_private(confirm/"confirmation.json", confirmation)
    monkeypatch.setattr(scope,"PRODUCTION",HistoricalPins(sha(confirmation),registry.study,registry.fingerprint,
        sha(ledger.read_bytes()),sha(terminal.read_bytes()),"a"*40,"b"*40,tuple(pins),tuple(membership_pins)))
    return root,confirm,terminal,stage_fixture()[1].inherited


def test_E01_actual_documentary_filename_shape(tmp_path,monkeypatch):
    root,confirm,terminal,settings=generated_history(tmp_path,monkeypatch)
    assert len(historical_admission(root,confirm,terminal,settings))==5


@pytest.mark.parametrize("damage", ["changed", "missing", "terminal"])
def test_E02_historical_membership_artifact_mismatch_rejected(tmp_path, monkeypatch, damage):
    root, confirm, terminal, settings = generated_history(tmp_path, monkeypatch)
    assert len(historical_admission(root, confirm, terminal, settings)) == 5
    member = root/"custody/fold0-membership.json"
    if damage == "missing":
        member.unlink()
    elif damage == "terminal":
        terminal.unlink()
        write_private(terminal, canonical({"generated_only": True, "ledger": "0"*64}))
    else:
        member.unlink()
        write_private(member, canonical({"changed": True}))
    with pytest.raises(FileNotFoundError if damage == "missing" else PermissionError):
        historical_admission(root, confirm, terminal, settings)


@pytest.mark.parametrize("control", [CONTROL, ROOTS["S2-PRED"], ROOTS["S2-TUNE"],
                                    ROOTS["S2-PRED"].with_name(ROOTS["S2-PRED"].name + "-media"),
                                    CONTROL/"extra"])
def test_E03_generated_authority_cannot_admit_empirical_control_namespace(control):
    registry, evidence = records(control)
    with pytest.raises(PermissionError):
        approvals(registry, evidence, control)
    with pytest.raises(PermissionError):
        StageLedger(control, registry.stage)


def test_E04_normalized_same_principal_denied(tmp_path):
    registry, evidence = records(tmp_path)
    evidence["reviewer"]["name"] = "same named principal"
    evidence["researcher"]["name"] = " SAME NAMED PRINCIPAL "
    evidence["researcher"]["reviewer"] = identity(evidence["reviewer"])
    with pytest.raises(PermissionError):
        approvals(registry, evidence, tmp_path)


@pytest.mark.parametrize("reference", ["", " \t"])
def test_E05_empty_protocol_reference_denied(tmp_path, reference):
    registry, evidence = records(tmp_path)
    evidence["protocol"]["reference"] = reference
    registry = replace(registry, protocol=identity(evidence["protocol"]))
    evidence["reviewer"].update(registry=registry.fingerprint, protocol=registry.protocol)
    evidence["researcher"].update(registry=registry.fingerprint, protocol=registry.protocol,
                                  reviewer=identity(evidence["reviewer"]))
    with pytest.raises(PermissionError):
        approvals(registry, evidence, tmp_path)


@pytest.mark.parametrize("change", ["none", "release", "consume", "descriptor", "iso", "event-order",
                                    "summary", "extra-event", "blank-ref", "same-ref", "claim", "parent"])
def test_E06_prior_release_digest_mismatch_denied(tmp_path, change):
    pred, authority = records(tmp_path)
    descriptors = [{"generated": k} for k in range(5)]
    pred = replace(pred, requests=tuple(replace(r, descriptor=identity(d)) for r, d in zip(pred.requests, descriptors)))
    authority["reviewer"]["registry"] = pred.fingerprint
    authority["researcher"].update(registry=pred.fingerprint, reviewer=identity(authority["reviewer"]))
    reviewer, researcher = approvals(pred, authority, tmp_path)
    claims = tmp_path/"pred.claims"
    claims.mkdir(mode=0o700)
    (claims/"registry").write_bytes(canonical(pred.fingerprint))
    events = [{"event": "precommit", "registry": parse(canonical(pred)), "evidence": authority}]
    seals = []
    summary = []
    for r, descriptor in zip(pred.requests, descriptors):
        release = Release(r, pred.fingerprint, reviewer, researcher)
        con = Consumed.for_release(release)
        manifest = identity(("generated-seal", r.fold))
        seals.append(manifest)
        observed = "0"*64 if change == "consume" and r.fold == 0 else con.fingerprint
        claim = "0"*64 if change == "claim" and r.fold == 0 else observed
        (claims/r.scope).write_bytes(canonical(claim))
        local = [
            {"event": "authorize", "scope": r.scope, "release": release.fingerprint},
            {"event": "consume", "scope": r.scope, "consumed": observed},
            {"event": "input-sealed", "scope": r.scope, "iso": "a"*64},
            {"event": "launch", "scope": r.scope, "descriptor": descriptor, "iso": "a"*64},
            {"event": "sealed", "scope": r.scope, "fold": r.fold, "manifest": manifest},
        ]
        if r.fold == 0:
            if change == "release":
                local[0]["release"] = "0"*64
            elif change == "descriptor":
                local[3]["descriptor"] = {"generated": "foreign"}
            elif change == "iso":
                local[3]["iso"] = "b"*64
            elif change == "event-order":
                local[1], local[2] = local[2], local[1]
        events.extend(local)
        summary.append({"fold": r.fold, "status": "SEALED", "manifest": manifest})
    if change == "summary":
        summary[0]["extra"] = True
    if change == "extra-event":
        events.append({"event": "unproved"})
    events.append({"event": "close", "summary": summary})
    journal = write_journal(tmp_path/"pred.sqlite", events)
    assert closed_events(tmp_path/"pred.sqlite")[1] == journal
    record = {"schema": "s2-c-pred-acceptance-v1", "reviewer": "generated-eng", "res": "generated-res",
              "status": "PASS", "confirmation": pred.confirmation, "registry": pred.fingerprint,
              "journal": journal, "seals": seals}
    if change == "blank-ref":
        record["res"] = " "
    elif change == "same-ref":
        record["res"] = " GENERATED-ENG "
    tune, _ = records(tmp_path, "S2-TUNE", pre=pred)
    tune = replace(tune, requests=tuple(replace(r, prerequisite=identity(record), upstream_manifest=z)
                                        for r, z in zip(tune.requests, seals)))
    if change == "parent":
        tune = replace(tune, requests=(replace(tune.requests[0], parent_scope="0"*64), *tune.requests[1:]))
    if change == "none":
        assert accepted_pred_closure(tmp_path, record, tune)[0] == pred
    else:
        with pytest.raises(PermissionError):
            accepted_pred_closure(tmp_path, record, tune)
