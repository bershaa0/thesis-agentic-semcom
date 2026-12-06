from dataclasses import replace

import pytest

from thesis_lab.s1_scope import canonical, identity, parse
from thesis_lab.s2_predictor import PRED_FILES
from thesis_lab.s2_trusted import Consumed, Registry, StageLedger, approvals, closed_events, seal_record, verify_upstream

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
