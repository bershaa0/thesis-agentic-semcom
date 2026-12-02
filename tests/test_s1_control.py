from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from dataclasses import replace
import shutil

import pytest

from thesis_lab.s1_control import ExternalAnchor, Ledger, MOCK_STAGES, MockLaterStages, verify_receipt
from thesis_lab.s1_scope import identity, parse, sha

from test_s1_scope import (approvals_for, fixture_scope, generated_rows, generated_science, ledger_for, open_fixture,
                           request_for, signing)


def requests_for():
    return [request_for(config, schedule, *generated_rows(schedule.reserve))
            for config, schedule in (fixture_scope(k) for k in range(5))]


@pytest.mark.parametrize("change", ["forged", "wrong-signer", "wrong-purpose", "foreign", "synthetic-to-real"])
def test_O09_approval_receipt_rejects_tampering(tmp_path, signing, change):
    target, _, receipt, _ = open_fixture(tmp_path, signing)
    signers, trust = signing
    assert verify_receipt(receipt, trust) == target[-1]
    false = deepcopy(receipt)
    if change == "forged":
        false["consumed"]["signature"] = "0"*128
    elif change == "wrong-signer":
        false["anchor"] = false["approvals"][0]
    elif change == "wrong-purpose":
        false["request"]["role"] = "shift"
    elif change == "foreign":
        false["request"]["fold"] = 1
    else:
        false["request"]["mode"] = "empirical-pilot"
    with pytest.raises(PermissionError):
        verify_receipt(false, trust)


def seal_generated_input(ledger, receipt, descriptor):
    ledger.start_input(receipt, descriptor)
    return ledger.seal_input(receipt, descriptor, "a"*64)


def test_O10_concurrency_consumes_only_once_and_anchor_precedes_launch(tmp_path, signing):
    signers, trust = signing
    requests = requests_for()
    ledger = ledger_for(tmp_path / "host", signers, trust, requests)
    request = requests[0]
    approvals = approvals_for(request, signers)
    ledger.authorize(request, approvals)
    def attempt(_):
        try:
            return ledger.consume_once(request, approvals)
        except PermissionError:
            return None
    with ThreadPoolExecutor(max_workers=2) as pool:
        receipts = [receipt for receipt in pool.map(attempt, range(2)) if receipt]
    assert len(receipts) == 1
    assert ledger.anchor.current()["sequence"] == 3
    with pytest.raises(PermissionError):
        ledger.launch_once(receipts[0], {"fold": 1}, {})
    seal = seal_generated_input(ledger, receipts[0], {"fold": 0})
    ledger.launch_once(receipts[0], {"fold": 0}, seal)
    with pytest.raises(PermissionError):
        ledger.launch_once(receipts[0], {"fold": 0}, seal)
    with pytest.raises(PermissionError):
        ledger.record_terminal(request, "SEALED", "a"*64)
    ledger.start_harvest(receipts[0])
    ledger.record_terminal(request, "STOP")
    with pytest.raises(PermissionError):
        ledger.start_harvest(receipts[0])


@pytest.mark.parametrize("step", ["before-consume", "after-consume", "after-launch", "after-harvest"])
def test_O11_restart_irreversible_stop_no_replacement_or_foreign_feedback(tmp_path, signing, step):
    signers, trust = signing
    requests = requests_for()
    ledger = ledger_for(tmp_path / "host", signers, trust, requests)
    first, second = requests[:2]
    approvals = approvals_for(first, signers)
    ledger.authorize(first, approvals)
    receipt = ledger.consume_once(first, approvals) if step != "before-consume" else None
    if step in ("after-launch", "after-harvest"):
        seal = seal_generated_input(ledger, receipt, {"fold": 0})
        ledger.launch_once(receipt, {"fold": 0}, seal)
    if step == "after-harvest":
        ledger.start_harvest(receipt)
    restart = Ledger(ledger.path, ledger.anchor, trust, signers["custodian"])
    # Restart exposes only locally reconcileable scopes, never a new guest grant.
    assert bool(restart.reconcile()) == bool(receipt)
    if receipt is not None:
        with pytest.raises(PermissionError):
            restart.launch_once(receipt, {"fold": 0}, {})
    if step == "before-consume":
        with pytest.raises(PermissionError):
            restart.consume_once(first, approvals)
    else:
        with pytest.raises(PermissionError):
            restart.start_harvest(receipt)
        restart.record_terminal(first, "STOP")
    assert restart.seal_study()["status"] == "STOP"
    with pytest.raises(PermissionError):
        restart.consume_once(first, approvals)
    altered = replace(first, run="replacement")
    with pytest.raises(PermissionError):
        restart.authorize(altered, approvals_for(altered, signers))
    second_approvals = approvals_for(second, signers)
    restart.authorize(second, second_approvals)
    with pytest.raises(PermissionError):
        restart.consume_once(second, second_approvals)


def test_O11_external_anchor_detects_restored_ledger(tmp_path, signing):
    signers, trust = signing
    requests = requests_for()
    ledger = ledger_for(tmp_path / "host", signers, trust, requests)
    old = tmp_path / "image"
    shutil.copyfile(ledger.path, old)
    scope = requests[0]
    approvals = approvals_for(scope, signers)
    ledger.authorize(scope, approvals)
    ledger.consume_once(scope, approvals)
    shutil.copyfile(old, ledger.path)
    with pytest.raises(PermissionError, match="independent anchor"):
        ledger.consume_once(scope, approvals)


def test_O10_missing_independent_anchor_reply_prevents_release(tmp_path, signing, monkeypatch):
    signers, trust = signing
    requests = requests_for()
    ledger = ledger_for(tmp_path / "host", signers, trust, requests)
    scope = requests[0]
    approvals = approvals_for(scope, signers)
    ledger.authorize(scope, approvals)
    anchor = ledger.anchor
    ledger.anchor = ExternalAnchor(anchor.mode, trust, lambda: parse(anchor.path.read_bytes()),
                                   lambda *_: None)
    with pytest.raises(PermissionError, match="acknowledgement"):
        ledger.consume_once(scope, approvals)
    with pytest.raises(PermissionError, match="differs"):
        ledger.reconcile()


@pytest.fixture(scope="module")
def sealed_mock_study(tmp_path_factory):
    from thesis_lab.s1_control import OfflineAnchor

    directory = tmp_path_factory.mktemp("mock-chain")
    keys = signing.__wrapped__(directory)
    targets = []
    for fold in range(5):
        config, schedule = fixture_scope(fold)
        rows, ends = generated_rows(schedule.reserve)
        targets.append((config, schedule, rows, ends, request_for(config, schedule, rows, ends)))
    ledger = ledger_for(directory / "auth", *keys, [t[-1] for t in targets])
    for fold, target in enumerate(targets):
        assert generated_science(directory / f"fold-{fold}", ledger, keys, target)["science"]["selected"] == 40
    return ledger, keys, targets


@pytest.fixture
def mock_study(tmp_path, sealed_mock_study):
    from thesis_lab.s1_control import OfflineAnchor

    original, keys, targets = sealed_mock_study
    path = tmp_path / "host.sqlite"
    anchor = OfflineAnchor(tmp_path / "independent", keys[0]["anchor"], keys[1])
    shutil.copyfile(original.path, path)
    path.chmod(0o600)
    shutil.copyfile(original.anchor.path, anchor.path)
    ledger = Ledger(path, anchor, keys[1], keys[0]["custodian"])
    return MockLaterStages(ledger), keys[0], targets


def step(stages, signers, request, name, value):
    role = dict(MOCK_STAGES)[name]
    payload = stages.approval_payload(request, name, value)
    envelope = signers[role].sign(f"mock-{name}", payload)
    return stages.authorize(request, name, value, envelope)


def begin_mock(stages, signers, target, *, omit=None):
    config, schedule, _, _, request = target
    plan = schedule.candidates[0].shift
    manifest = stages.bind_plan(request, config, schedule, plan)
    rows, ends = generated_rows(plan.engines)
    release = identity([sha(rows), sha(ends)])
    values = (manifest, "b"*64, "c"*64, "d"*64, "e"*64, release)
    for (name, _), value in zip(MOCK_STAGES, values):
        if name == omit:
            return request
        step(stages, signers, request, name, value)
    return request, config, schedule, plan, rows, ends


def complete_mock(stages, signers, scope, **changes):
    ticket = stages.consume_shift(scope[0])
    with pytest.raises(PermissionError):
        stages.consume_shift(scope[0])
    observed = {"mean": {"numerator": -1, "denominator": 10}, "coverage": True,
                "report": True, "b1": "valid-reference-only"} | changes
    request, *inputs = scope
    evidence = stages.shift_evidence(request, ticket, *inputs, **observed)
    envelope = signers["custodian"].sign("mock-shift-result", evidence)
    with pytest.raises(PermissionError):
        stages.complete_shift(request, "f"*64, *inputs, envelope, **observed)
    stages.complete_shift(request, ticket, *inputs, envelope, **observed)
    with pytest.raises(PermissionError):
        stages.complete_shift(request, ticket, *inputs, envelope, **observed)


@pytest.mark.parametrize("failure", ["manifest", "fit", "prereg", "short", "mean", "coverage", "report",
                                     "b1", "test-clearance", "empirical"])
def test_O14_mock_later_gate_has_no_empirical_route(mock_study, failure):
    stages, signers, targets = mock_study
    if failure == "empirical":
        stages.ledger.signer = replace(stages.ledger.signer, mode="empirical-pilot")
        with pytest.raises(PermissionError):
            MockLaterStages(stages.ledger)
    elif failure in {"manifest", "fit", "prereg"}:
        request = begin_mock(stages, signers, targets[0], omit=failure)
        with pytest.raises(PermissionError):
            step(stages, signers, request, "shift-release", "a"*64)
        with pytest.raises(PermissionError):
            stages.consume_shift(request)
    elif failure == "test-clearance":
        # A researcher envelope cannot stand in for the independent ENG envelope.
        sign = signers["researcher"].sign("mock-test-clearance", {"seal": "a"*64})
        with pytest.raises(PermissionError):
            stages.consume_test("a"*64, sign, sign)
    else:
        change = {"mean": {"numerator": 0, "denominator": 1}, "b1": "invalid"}.get(failure, False)
        complete_mock(stages, signers, begin_mock(stages, signers, targets[0]),
                      **({failure: change} if failure != "short" else {}))
        with pytest.raises(PermissionError):
            stages.seal()


def test_O14_five_complete_generated_runs_permit_one_mock_test(mock_study):
    stages, signers, targets = mock_study
    for target in targets:
        complete_mock(stages, signers, begin_mock(stages, signers, target))
    seal = stages.seal()
    eng = signers["eng"].sign("mock-test-clearance", {"seal": seal})
    researcher = signers["researcher"].sign("mock-test-clearance", {"seal": seal})
    with pytest.raises(PermissionError):
        stages.consume_test("a"*64, eng, researcher)
    with pytest.raises(PermissionError):
        stages.consume_test(seal, eng, eng)
    with pytest.raises(PermissionError):
        stages.seal()
    assert stages.consume_test(seal, eng, researcher) == seal
    with pytest.raises(PermissionError):
        stages.consume_test(seal, eng, researcher)


def test_M02_reject_substituted_original_plan_and_stale_fit(mock_study):
    stages, signers, targets = mock_study
    config, schedule, _, _, request = targets[0]
    plan = schedule.candidates[0].shift
    with pytest.raises(PermissionError):
        stages.bind_plan(request, config, schedule, schedule.candidates[1].shift)
    different = replace(plan, engines=tuple(reversed(plan.engines)))
    with pytest.raises(PermissionError):
        stages.bind_plan(request, config, schedule, different)
    manifest = stages.bind_plan(request, config, schedule, plan)
    stale = stages.approval_payload(request, "fit", "b"*64)
    step(stages, signers, request, "manifest", manifest)
    with pytest.raises(PermissionError):
        stages.authorize(request, "fit", "b"*64, signers["researcher"].sign("mock-fit", stale))
    step(stages, signers, request, "fit", "b"*64)
    with pytest.raises(PermissionError):
        step(stages, signers, request, "fit", "b"*64)
