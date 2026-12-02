from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
import shutil

import pytest

from thesis_lab.s1_control import ExternalAnchor, Ledger, mock_later_clearance, verify_receipt
from thesis_lab.s1_scope import identity, parse

from test_s1_scope import (approvals_for, fixture_scope, generated_rows, ledger_for, open_fixture,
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
    ledger.start_harvest(request)
    ledger.record_terminal(request, "SEALED", "a"*64)
    with pytest.raises(PermissionError):
        ledger.start_harvest(request)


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
        ledger.start_harvest(first)
    restart = Ledger(ledger.path, ledger.anchor, trust, signers["custodian"])
    # Restart exposes only locally reconcileable scopes, never a new guest grant.
    assert bool(restart.reconcile()) == bool(receipt)
    if receipt is not None:
        with pytest.raises(PermissionError):
            restart.launch_once(receipt, {"fold": 0}, {})
    with pytest.raises(PermissionError):
        restart.start_harvest(first)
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


def mock_chain():
    return {"manifest": "a"*64, "fit": "b"*64, "artifact": "c"*64, "prereg": "d"*64, "test": "e"*64,
            "shift": [{"fold": fold, "mean": {"numerator": -1, "denominator": 10}, "coverage": True,
                       "report": True, "b1": "valid-reference-only"} for fold in range(5)]}


def mock_approvals(chain, signers):
    return [signers[role].sign(purpose, identity(chain)) for role, purpose in (
        ("researcher", "manifest-confirmation"), ("researcher", "fit-approval"),
        ("eng", "shift-clearance"), ("researcher", "shift-release"), ("researcher", "test-clearance"),
    )]


@pytest.mark.parametrize("failure", ["manifest", "fit", "prereg", "short", "mean", "coverage", "report",
                                     "b1", "test-clearance", "empirical"])
def test_O14_mock_later_gate_has_no_empirical_route(signing, failure):
    signers, trust = signing
    chain = mock_chain()
    assert mock_later_clearance("synthetic-audit", chain, mock_approvals(chain, signers), trust) == identity(chain)
    mode = "synthetic-audit"
    if failure in ("manifest", "fit", "prereg"):
        del chain[failure]
    elif failure == "short":
        chain["shift"].pop()
    elif failure == "mean":
        chain["shift"][0]["mean"] = {"numerator": 0, "denominator": 1}
    elif failure == "b1":
        chain["shift"][0]["b1"] = "invalid"
    elif failure == "empirical":
        mode = "empirical-pilot"
    elif failure != "test-clearance":
        chain["shift"][0][failure] = False
    approvals = mock_approvals(chain, signers)
    with pytest.raises(PermissionError):
        mock_later_clearance(mode, chain, approvals[:-1] if failure == "test-clearance" else approvals, trust)


def test_O14_five_complete_generated_runs_permit_one_mock_test(tmp_path, signing):
    signers, trust = signing
    requests = requests_for()
    ledger = ledger_for(tmp_path / "host", signers, trust, requests)
    chain = mock_chain()
    approvals = mock_approvals(chain, signers)
    with pytest.raises(PermissionError):
        ledger.consume_mock_test(chain, approvals)
    for k, request in enumerate(requests):
        release = approvals_for(request, signers)
        ledger.authorize(request, release)
        receipt = ledger.consume_once(request, release)
        descriptor = {"fold": k}
        seal = seal_generated_input(ledger, receipt, descriptor)
        ledger.launch_once(receipt, descriptor, seal)
        ledger.start_harvest(request)
        ledger.record_terminal(request, "SEALED", identity({"generated": k}))
    assert ledger.seal_study()["status"] == "REPORT_ONLY"
    assert ledger.consume_mock_test(chain, approvals) == identity(chain)
    with pytest.raises(PermissionError):
        ledger.consume_mock_test(chain, approvals)
