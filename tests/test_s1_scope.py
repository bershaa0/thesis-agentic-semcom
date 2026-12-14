from dataclasses import asdict, replace
from fractions import Fraction
from pathlib import Path
import shutil
import subprocess

import numpy as np
import pandas as pd
import pytest

from thesis_lab.data import COLS, outer_folds
from thesis_lab.s1_control import Ledger, OfflineAnchor, ReleaseRequest, Signer, Trust, public_fingerprint
from thesis_lab.s1_scope import (PilotConfig, CertifiedReservePackage, canonical, compile_schedule, encode_rows,
                                  identity, protected_mock_bind, rational, sha, validate_rows, verify_schedule)

ROOT = Path(__file__).resolve().parents[1]
SETTINGS = ROOT / "configs/s1_prospective_settings.json"
GENERATED_IDS = tuple(range(1001, 1101))


def fixture_scope(fold=0, mode="synthetic-audit"):
    config = PilotConfig(mode, "c"*64, "d"*64, SETTINGS.read_bytes())
    return config, compile_schedule(config, tuple(outer_folds(GENERATED_IDS))[fold])


def generated_rows(ids, *, lengths=None, invert=False):
    lengths = {} if lengths is None else lengths
    ends = sorted((unit, lengths.get(unit, 34)) for unit in ids)
    inverted = set(ids) if invert is True else (set(invert) if invert else set())
    frame = pd.DataFrame([
        (unit, cycle, 0.0, 0.0, 0.0, *(((-cycle if unit in inverted else cycle) / 10,) * 21))
        for unit, last in ends for cycle in range(1, last+1)
    ], columns=COLS)
    return encode_rows(frame), canonical(ends)


@pytest.fixture
def signing(tmp_path):
    exe = Path(shutil.which("openssl")).resolve()
    pinned = (str(exe), sha(exe.read_bytes()))
    signers, keys = {}, []
    for principal in ("researcher", "eng", "custodian", "anchor"):
        private, public = (tmp_path / f"{principal}.{kind}.pem" for kind in ("private", "public"))
        subprocess.run([exe, "genpkey", "-algorithm", "Ed25519", "-out", private], check=True)
        subprocess.run([exe, "pkey", "-in", private, "-pubout", "-out", public], check=True)
        fingerprint = public_fingerprint(pinned, public)
        signers[principal] = Signer(pinned, principal, "synthetic-audit", private, fingerprint)
        keys.append(("synthetic-audit", principal, fingerprint, public))
    return signers, Trust(pinned, tuple(keys))


def request_for(config, schedule, rows, ends, descriptor=None):
    k = schedule.outer.fold_id
    return ReleaseRequest("fixture", k, f"run{k}", config.mode, identity([sha(rows), sha(ends)]),
                          config.fingerprint, schedule.fingerprint, config.code, config.runtime,
                          identity(descriptor if descriptor is not None else {"fold": k}), "f"*64)


def approvals_for(request, signers):
    return [signers[name].sign("S1-release", asdict(request)) for name in ("researcher", "eng")]


def ledger_for(root, signers, trust, requests):
    root.mkdir()
    anchor = OfflineAnchor(root / "offline-checkpoint", signers["anchor"], trust)
    anchor.initialize()
    ledger = Ledger(root / "host.sqlite", anchor, trust, signers["custodian"])
    ledger.precommit(requests, signers["researcher"].sign("study-order", [asdict(r) for r in requests]))
    return ledger


def offline_run(root, signers, trust, target, foreign_variant=False):
    scope = []
    for k in range(5):
        config, schedule = fixture_scope(k)
        changed = foreign_variant and k != 0
        lengths = {unit: 25 + k for unit in schedule.reserve} if changed else None
        rows, ends = generated_rows(schedule.reserve, invert=changed, lengths=lengths)
        scope.append((config, schedule, rows, ends, request_for(config, schedule, rows, ends)))
    scope[0] = target
    ledger = ledger_for(root, signers, trust, [item[-1] for item in scope])
    request = target[-1]
    approvals = approvals_for(request, signers)
    ledger.authorize(request, approvals)
    return ledger, ledger.consume_once(request, approvals)


def package_at(root, signers, config, schedule, rows, ends, request):
    root.mkdir()
    header = {"schema": 1, "scope": request.scope, "source": "generated",
              "rows": sha(rows), "endpoints": sha(ends)}
    (root / "certificate.json").write_bytes(canonical(signers["custodian"].sign("reserve-certificate", header)))
    (root / "reserve.csv").write_bytes(rows)
    (root / "endpoints.json").write_bytes(ends)
    return root


def open_fixture(tmp_path, signing, *, short_training=False, inverted=False):
    signers, trust = signing
    config, schedule = fixture_scope()
    lengths = {unit: 30 for unit in schedule.pool} if short_training else None
    rows, ends = generated_rows(schedule.reserve, lengths=lengths, invert=inverted)
    target = (config, schedule, rows, ends, request_for(config, schedule, rows, ends))
    ledger, receipt = offline_run(tmp_path / "ledger", signers, trust, target)
    package = package_at(tmp_path / "package", signers, *target)
    return target, ledger, receipt, package


@pytest.mark.parametrize("bad", [{"numerator": 2, "denominator": 30}, {"numerator": True, "denominator": 15},
                                 {"numerator": 1, "denominator": 0}, 0.125, "2/15"])
def test_O07_exact_rational_encoding(bad):
    assert rational({"numerator": 2, "denominator": 15}) == Fraction(2, 15)
    with pytest.raises(ValueError):
        rational(bad)


def test_O07_nested_schedule_is_frozen_and_has_no_protected_keys():
    config, s = fixture_scope(3)
    permutation = np.random.Generator(np.random.PCG64(np.random.SeedSequence([42, 3])))
    expected = tuple(map(int, permutation.permutation(np.array(s.outer.residual, dtype=np.uint32))))
    assert s.reserve == expected[:40]
    assert s.holdout == expected[:15]
    assert s.pool == expected[15:40]
    for c, p, overlap in zip(s.candidates, (40, 42, 44), (15, 17, 19)):
        assert c.predictor == expected[:p] and len(c.shift.engines) == 60-p
        assert set(s.reserve).isdisjoint(c.shift.engines)
        assert not hasattr(c.shift, "keys")
        a, b = [set(instance.training) for instance in c.fits]
        assert len(a) == len(b) == p//2 and len(a & b) == overlap
        assert (a | b).isdisjoint(s.holdout)
    with pytest.raises(PermissionError):
        verify_schedule(config, replace(s, candidates=s.candidates[::-1]))
    with pytest.raises(PermissionError):
        verify_schedule(config, replace(s, reserve=s.reserve[:-1] + (s.candidates[0].shift.engines[0],)))
    with pytest.raises(PermissionError):
        PilotConfig("empirical-pilot", config.code, config.runtime, b"{}")


def test_O08_protected_keys_bind_exact_generated_subset_only():
    config, s = fixture_scope()
    plan = s.candidates[0].shift
    raw, ends = generated_rows(plan.engines)
    before = canonical(plan)
    binding = protected_mock_bind(plan, raw, ends, config, schedule=s)
    assert len(binding["keys"]) == 20*34
    assert canonical(plan) == before
    with pytest.raises(PermissionError):
        protected_mock_bind(plan, raw, ends, replace(config, mode="empirical-pilot"), schedule=s)
    with pytest.raises(PermissionError):
        protected_mock_bind(plan, *generated_rows(s.reserve), config, schedule=s)


@pytest.mark.parametrize("alter", ["extra", "modified", "symlink", "unsigned", "wrong-role", "wrong-receipt"])
def test_O06_package_denies_unsafe_or_unbound_inputs(tmp_path, signing, alter):
    target, _, receipt, package = open_fixture(tmp_path, signing)
    config, schedule, rows, _, _ = target
    trust = signing[1]
    assert CertifiedReservePackage.open(package, config, schedule, receipt, trust).rows_bytes == rows
    if alter == "extra":
        (package / "other.json").write_text("{}")
    elif alter == "modified":
        (package / "reserve.csv").write_bytes(rows + b"\n")
    elif alter == "symlink":
        (package / "reserve.csv").unlink()
        external = tmp_path / "foreign-sentinel"
        external.write_bytes(rows)
        (package / "reserve.csv").symlink_to(external)
    elif alter == "unsigned":
        (package / "certificate.json").write_bytes(b"{}")
    elif alter == "wrong-role":
        signed = signing[0]["custodian"].sign("reserve-certificate", {
            "schema": 1, "scope": receipt["consumed"]["payload"]["scope"], "source": "shift",
            "rows": sha(rows), "endpoints": sha(target[3]),
        })
        (package / "certificate.json").write_bytes(canonical(signed))
    else:
        receipt = dict(receipt, consumed={})
    with pytest.raises((ValueError, PermissionError, OSError)):
        CertifiedReservePackage.open(package, config, schedule, receipt, trust)


@pytest.mark.parametrize("alter", ["truncated", "gap", "duplicate", "bad-schema", "nonfinite", "wrong-end"])
def test_O06_complete_canonical_trajectory_negative_cases(alter):
    ids = (1001, 1002)
    raw, ends = generated_rows(ids)
    lines = raw.splitlines(keepends=True)
    if alter == "truncated":
        lines.pop()
    elif alter == "gap":
        lines.pop(12)
    elif alter == "duplicate":
        lines.insert(3, lines[2])
    elif alter == "bad-schema":
        lines[0] = b"unit,cycle\n"
    elif alter == "nonfinite":
        lines[1] = lines[1].replace(b",0.0,", b",inf,", 1)
    else:
        ends = canonical([[1001, 33], [1002, 34]])
    with pytest.raises(ValueError):
        validate_rows(b"".join(lines), ends, ids)


def generated_science(root, ledger, keys, target):
    """Complete an actual generated pilot through the same scientific seal boundary."""
    from thesis_lab.s1_pilot import run_pilot, validate_pilot_result
    from thesis_lab.s1_scope import parse

    signers, trust = keys
    config, schedule, rows, ends, request = target
    approvals = approvals_for(request, signers)
    ledger.authorize(request, approvals)
    receipt = ledger.consume_once(request, approvals)
    descriptor = {"fold": request.fold}
    ledger.start_input(receipt, descriptor)
    iso = ledger.seal_input(receipt, descriptor, "a"*64)
    ledger.launch_once(receipt, descriptor, iso)
    root.mkdir(mode=0o700)
    path = package_at(root / "certified", signers, *target)
    reserve = CertifiedReservePackage.open(path, config, schedule, receipt, trust)
    raw = run_pilot(config, schedule, reserve, receipt, trust)
    validated = validate_pilot_result(raw, config, schedule, reserve, receipt, trust)
    manifest = ledger.signer.sign("S1-sealed-output", {**validated.seal_payload,
                                   "descriptor": request.descriptor})
    sealed = root / "sealed"
    sealed.mkdir(mode=0o700)
    for name, blob in (("result.json", raw), ("sealed.json", canonical(manifest))):
        (sealed / name).write_bytes(blob)
        (sealed / name).chmod(0o400)
    ledger.start_harvest(receipt)
    ledger.record_terminal(request, "SEALED", manifest, validated=validated, directory=sealed)
    return parse(raw)
