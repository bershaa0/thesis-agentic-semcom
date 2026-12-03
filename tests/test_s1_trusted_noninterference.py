"""Generated foreign-world paired test with earlier sealed evidence."""

from dataclasses import replace
from pathlib import Path

import pytest

from thesis_lab.s1_scope import canonical, parse
from thesis_lab.s1_trusted import TrustedLedger, TrustedReserve, run_trusted_pilot, validate_trusted_result
from test_s1_trusted import begin, direct_seal, initialize, package, study, with_destinations
from test_s1_scope import fixture_scope


def evaluate(ledger, root, target):
    config, schedule, _, _, request, descriptor = target
    _, consumed = begin(ledger, request.fold)
    reserve = TrustedReserve.open(package(root / f"package{request.fold}", target),
                                  config, schedule, consumed)
    result = run_trusted_pilot(config, schedule, reserve, consumed)
    validated = validate_trusted_result(result, config, schedule, reserve, consumed)
    direct_seal(ledger, consumed, descriptor, validated, result)
    return parse(result)


def test_G4_earlier_sealed_foreign_outcomes_do_not_change_target_science(tmp_path):
    _, earlier = fixture_scope(0)
    histories, target_results, foreign_results = [], [], []
    for world in ("passing", "inconclusive", "stop"):
        root = tmp_path / world
        root.mkdir(mode=0o700)
        # Keep the target fold's scientific and authority inputs fixed. The
        # exact filesystem destination belongs to the operational envelope.
        changes = {0: {"lengths": {i: 30 for i in earlier.holdout[7:]},
                       "invert": earlier.holdout[:7]}} if world == "inconclusive" else {}
        records, targets = study(changes=changes)
        records, targets = with_destinations(root, records, targets)
        with TrustedLedger(root / "host.sqlite") as ledger:
            initialize(ledger, records)
            target = targets[1]
            sentinel = root / "foreign-sentinel"
            sentinel.write_bytes(canonical({"availability": world, "parent_only": True}))
            if world == "stop":
                _, consumed = begin(ledger)
                ledger.quarantine(consumed.scope, "generated-interruption")
                release = ledger.release_for(1)
                with pytest.raises(PermissionError):
                    ledger.authorize(release)
                with pytest.raises(PermissionError):
                    ledger.consume_once(release)
                with pytest.raises(PermissionError):
                    ledger.authorize(replace(release, request=replace(release.request, run="changed-order")))
                assert not (root / "package1").exists()
                assert ledger.close_batch()[1]["status"] == "NOT_ATTEMPTED"
                continue
            foreign_results.append(evaluate(ledger, root, targets[0]))
            target_results.append(evaluate(ledger, root, target))
            histories.append(canonical(ledger._read()))
            assert (sentinel).is_file()
    first, other = (item["science"] for item in foreign_results)
    assert (first["s_plan"], other["s_plan"]) == ("PASS", "INCONCLUSIVE")
    fit_a, fit_b = (item["attempts"][0]["direct"][0] for item in (first, other))
    assert fit_a["evaluation"]["rows"] != fit_b["evaluation"]["rows"]
    assert fit_a["reference_profiles"][0]["support"] != fit_b["reference_profiles"][0]["support"]
    assert fit_a["reference_profiles"][0]["outcome_counts"] != fit_b["reference_profiles"][0]["outcome_counts"]
    assert histories[0] != histories[1]
    result_a, result_b = target_results
    assert (result_a["consumed"], result_a["scope"]) != (result_b["consumed"], result_b["scope"])
    assert result_a["scientific_hash"] == result_b["scientific_hash"]
    assert canonical(result_a["science"]) == canonical(result_b["science"])


def test_G4_sibling_sentinel_is_never_read_via_local_package(tmp_path, monkeypatch):
    records, targets = study()
    target = targets[0]
    config, schedule, *_ = target
    sibling = tmp_path / "sibling-sentinel"
    sibling.write_bytes(b"generated unrelated protected-like payload")
    with TrustedLedger(tmp_path / "host.sqlite") as ledger:
        initialize(ledger, records)
        _, consumed = begin(ledger)
        local = package(tmp_path / "local", target)
        (local / "reserve.csv").unlink()
        (local / "reserve.csv").symlink_to(sibling)
        import os
        open_real, observed = os.open, []
        def check_open(path, *args, **kwargs):
            if Path(path) == sibling:
                observed.append(path)
            return open_real(path, *args, **kwargs)
        monkeypatch.setattr(os, "open", check_open)
        with pytest.raises(OSError):
            TrustedReserve.open(local, config, schedule, consumed)
        assert not observed and sibling.read_bytes() == b"generated unrelated protected-like payload"
