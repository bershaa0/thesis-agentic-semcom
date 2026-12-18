from copy import deepcopy
from pathlib import Path
import runpy
from types import SimpleNamespace
from unittest.mock import patch

import pytest

import s2_resource_admission as admission
import s2_trusted_controller as controller
import s2_watchdog_dispatch as dispatch

HERE = Path(__file__).resolve().parent


def setup_proof(role):
    contract = admission.policy()
    binding = {"role": role, "fold": 0, "scope": "a" * 64, "release": "b" * 64,
               "code": "c" * 64, "runtime": "d" * 64, "descriptor": "e" * 64,
               "base": "f" * 64, "policy_sha256": admission.POLICY_SHA256}
    proof = {"schema": "fd001-v2-prospective-fold-proof-v1", "binding": dict(binding),
             "evidence_sha256": "1" * 64, "bounds": deepcopy(contract["roles"][role]),
             "input_bytes": deepcopy(contract["input_bytes_upper"])}
    result = admission.calculate(contract, role, proof["bounds"])
    observed = {"shared": True, "memavailable": result["required_memavailable_bytes"],
                "free": result["required_free_bytes"]}
    return proof, binding, contract, observed


def all_leaves(tree):
    for key, value in tree.items():
        if isinstance(value, dict):
            for path in all_leaves(value):
                yield (key, *path)
        else:
            yield (key,)


@pytest.mark.parametrize("role", ("shift", "test"))
def test_every_dimension_at_cap_and_one_over(role):
    proof, binding, policy, observed = setup_proof(role)
    outcome = admission.verify(proof, binding, policy, **observed)
    assert outcome.scope == binding["scope"]
    for field in ("bounds", "input_bytes"):
        for path in all_leaves(proof[field]):
            over = deepcopy(proof)
            node = over[field]
            for key in path[:-1]:
                node = node[key]
            node[path[-1]] += 1
            with pytest.raises(admission.Rejected, match="outside declared cap"):
                admission.verify(over, binding, policy, **observed)


def test_build_matches_pinned_policy_and_schema():
    import json
    from jsonschema import Draft202012Validator

    policy = admission.policy()
    assert runpy.run_path(str(HERE / "build_policy.py"))["build"]() == policy
    policy_schema = json.loads((HERE / "policy.schema.json").read_text())
    Draft202012Validator(policy_schema).validate(policy)
    proof_schema = json.loads((HERE / "fold-proof.schema.json").read_text())
    for role in policy["roles"]:
        proof, *_ = setup_proof(role)
        Draft202012Validator(proof_schema).validate(proof)


def test_exact_proof_and_live_reserve_required():
    proof, binding, policy, observed = setup_proof("shift")
    for key in binding:
        other = dict(binding)
        other[key] = "test" if key == "role" else 1 if key == "fold" else "0" * 64
        with pytest.raises(admission.Rejected, match="exact fold"):
            admission.verify(proof, other, policy, **observed)
    for pool in observed["free"]:
        smaller = {**observed, "free": dict(observed["free"])}
        smaller["free"][pool] -= 1
        with pytest.raises(admission.Rejected, match="host reserve"):
            admission.verify(proof, binding, policy, **smaller)
    observed["memavailable"] -= 1
    with pytest.raises(admission.Rejected, match="host reserve"):
        admission.verify(proof, binding, policy, **observed)


def test_bounded_input_reads_and_mutations(tmp_path):
    path = tmp_path / "input"
    path.write_bytes(b"123")
    admission.check_inventory(tmp_path, {"input": 3})
    assert admission.bound_read(tmp_path, "input", 3) == b"123"
    path.write_bytes(b"1234")
    with pytest.raises(admission.Rejected):
        admission.check_inventory(tmp_path, {"input": 3})
    with pytest.raises(admission.Rejected):
        admission.bound_read(tmp_path, "input", 3)
    path.unlink()
    path.symlink_to(tmp_path / "unknown")
    with pytest.raises(OSError):
        admission.bound_read(tmp_path, "input", 3)


def test_empirical_execute_requires_admission_before_authorize():
    from unittest.mock import Mock

    ledger = Mock()
    release = SimpleNamespace(request=SimpleNamespace(
        stage="S2-SHIFT", mode=controller.EMPIRICAL_PROTECTED, scope="x"))
    with pytest.raises(PermissionError, match="missing exact prospective"):
        controller.execute_fold(ledger, None, release, {}, None, None, None, None)
    ledger.authorize.assert_not_called()
    ledger.consume_once.assert_not_called()


def test_dispatch_persists_rejection_and_never_retries(tmp_path, monkeypatch):
    from unittest.mock import Mock

    rid = "a" * 32
    invocation = "b" * 32
    lease, receipt = tmp_path / "lease", tmp_path / "receipt"
    req = {"request_id": rid, "stage": "S2-SHIFT", "fold": 0, "created_ns": dispatch.time.time_ns()}
    raw = b"exact request"
    fd = dispatch.os.open(tmp_path / "lock", dispatch.os.O_CREAT | dispatch.os.O_RDWR)
    monkeypatch.setattr(dispatch.sys, "argv", ["dispatch", "--request-id", rid])
    monkeypatch.setenv("INVOCATION_ID", invocation)
    policy = {"lock_path": "lock", "source_root": "/src", "tools_root": "/tools",
              "python": "/python", "controller": "/controller", "control": "/control"}
    runner = Mock(return_value=SimpleNamespace(returncode=admission.REJECTED_EXIT))
    def write(path, data, create=False):
        path.write_bytes(dispatch.state_bytes(data))
    with patch.multiple(dispatch, load_policy=lambda: (policy, b"policy"), secure_dir=lambda *_: None,
                        read_request=lambda *_: (req, raw), cgroup_unit=lambda: dispatch.unit_for(rid),
                        acquire_lock=lambda *a, **k: fd, lease_path=lambda _: lease,
                        pending_leases=lambda **_: [], state_write=write, receipt_path=lambda _: receipt), \
         patch.object(dispatch.subprocess, "run", runner):
        assert dispatch.main() == admission.REJECTED_EXIT
    persisted = admission.closed_json(lease.read_bytes())
    assert persisted["state"] == "rejected"
    assert persisted["terminal_receipt_sha256"] == dispatch.digest(receipt.read_bytes())
    assert admission.closed_json(receipt.read_bytes())["status"] == "REJECTED_BEFORE_CONSUME"
    runner.assert_called_once()


def test_stale_dispatch_records_terminal_refusal_without_start(tmp_path, monkeypatch):
    from unittest.mock import Mock

    rid = "c" * 32
    request = {"request_id": rid, "stage": "S2-TEST", "fold": 1, "created_ns": 1}
    monkeypatch.setattr(dispatch.sys, "argv", ["dispatch", "--request-id", rid])
    monkeypatch.setenv("INVOCATION_ID", "d" * 32)
    runner = Mock()
    locker = Mock()
    with patch.multiple(dispatch, load_policy=lambda: ({"lock_path": "lock"}, b"policy"),
                        secure_dir=lambda *_: None, read_request=lambda *_: (request, b"raw"),
                        cgroup_unit=lambda: dispatch.unit_for(rid), acquire_lock=locker,
                        lease_path=lambda _: tmp_path / "lease", receipt_path=lambda _: tmp_path / "receipt"), \
         patch.object(dispatch.subprocess, "run", runner):
        with pytest.raises(PermissionError, match="stale"):
            dispatch.main()
        with pytest.raises(PermissionError, match="already terminal"):
            dispatch.main()
    runner.assert_not_called()
    locker.assert_not_called()
    assert not (tmp_path / "lease").exists()
    assert admission.closed_json((tmp_path / "receipt").read_bytes())["status"] == "REJECTED_BEFORE_DISPATCH"


def test_cleanup_refuses_pending_intent_for_another_fold(tmp_path, monkeypatch):
    from unittest.mock import Mock
    import s2_watchdog_cleanup as cleanup

    rid = "a" * 32
    unit = cleanup.unit_for(rid)
    request = {"stage": "S2-TEST", "fold": 1}
    lease = {"request_id": rid, "request_sha256": cleanup.digest(b"request"), "unit": unit,
             "stage": "S2-TEST", "fold": 1, "state": "running", "invocation_id": "b" * 32}
    lease_file = tmp_path / "lease"
    lease_file.touch()
    fd = cleanup.os.open(tmp_path / "lock", cleanup.os.O_CREAT | cleanup.os.O_RDWR)
    monkeypatch.setattr(cleanup.sys, "argv", ["cleanup", "--request-id", rid])
    writer, runner = Mock(), Mock()
    props = {"Id": unit, "MainPID": "0", "ActiveState": "failed", "InvocationID": "b" * 32,
             "NRestarts": "0", "RuntimeMaxUSec": "40min", "KillMode": "control-group",
             "Restart": "no", "SendSIGKILL": "yes", "User": "iot", "Result": "timeout"}
    with patch.multiple(cleanup, load_policy=lambda: ({"lock_path": "lock"}, b"policy"),
                        secure_dir=lambda *_: None, read_request=lambda *_: (request, b"request"),
                        lease_path=lambda _: lease_file, state_read=lambda _: (lease, b"lease"),
                        show_unit=lambda *_: props, require_empty_cgroup=lambda _: None,
                        acquire_lock=lambda *a, **k: fd, pending_leases=lambda **_: [],
                        receipt_path=lambda _: tmp_path / "receipt", state_write=writer,
                        _probe=lambda *_: {"pending_folds": [2], "active_guest": True}), \
         patch.object(cleanup.subprocess, "run", runner):
        with pytest.raises(PermissionError, match="pending intents differ"):
            cleanup.main()
    runner.assert_not_called()
    writer.assert_called_once()
    assert writer.call_args.args[1]["state"] == "cleanup_required"
    assert not (tmp_path / "receipt").exists()


def test_signed_complete_input_attestation(tmp_path):
    import hashlib
    import json
    from pathlib import Path
    import shutil
    import subprocess

    import s2_admission_attestation as attestation

    binary = shutil.which("openssl")
    if binary is None:
        pytest.skip("OpenSSL required for the prospective Ed25519 verifier")
    binary = Path(binary).resolve()
    private = tmp_path / "private.pem"
    public = tmp_path / "public.pem"
    raw = tmp_path / "message"
    sig = tmp_path / "signature"
    subprocess.run([binary, "genpkey", "-algorithm", "ED25519", "-out", private], check=True)
    subprocess.run([binary, "pkey", "-in", private, "-pubout", "-out", public], check=True)
    proof, binding, policy, observed = setup_proof("shift")
    inputs = {group: {name: b"x" * size for name, size in members.items()}
              for group, members in proof["input_bytes"].items()}
    families = {"schema": "s2-c-estimator-families-v1", "scopes": []}
    family = json.dumps(families).encode()
    inputs["upstream"]["estimator-families.json"] = family
    proof["input_bytes"]["upstream"]["estimator-families.json"] = len(family)
    claim = "7" * 64
    signed = dict(schema="fd001-v2-consumed-custody-attestation-v1", claim=claim, proof=proof,
                  input_sha256={group: {name: hashlib.sha256(value).hexdigest()
                                        for name, value in members.items()}
                                for group, members in inputs.items()})
    raw.write_text(json.dumps(signed))
    subprocess.run([binary, "pkeyutl", "-sign", "-rawin", "-inkey", private,
                    "-in", raw, "-out", sig], check=True)
    key = public.read_bytes()
    options = dict(expected_claim=claim, binding=binding, contract=policy, inputs=inputs,
                   issuer=dict(public_key=key, public_key_sha256=hashlib.sha256(key).hexdigest(),
                               openssl=binary, openssl_sha256=hashlib.sha256(binary.read_bytes()).hexdigest()),
                   observed=observed)
    assert attestation.verify_attestation(raw.read_bytes(), sig.read_bytes(), **options).scope == binding["scope"]
    with pytest.raises(admission.Rejected, match="signature"):
        attestation.verify_attestation(raw.read_bytes() + b" ", sig.read_bytes(), **options)
    with pytest.raises(admission.Rejected, match="consumed claim"):
        attestation.verify_attestation(raw.read_bytes(), sig.read_bytes(), **dict(options, expected_claim="8" * 64))
    members = inputs["package"]
    member = next(iter(members))
    members[member] = b"y" * len(members[member])
    with pytest.raises(admission.Rejected, match="input bytes changed"):
        attestation.verify_attestation(raw.read_bytes(), sig.read_bytes(), **options)


def test_support_encoding_bound_is_checked_against_frozen_rows():
    import json
    from s2_admission_attestation import check_support

    rows = [[2**32 - 1, 2**32 - 1]]
    family = {"forecasts": [[[], {"row_keys": rows}]]}
    snapshot = {"schema": "s2-c-estimator-families-v1",
                "scopes": [{"deployment": family, "diagnostics": family}]}
    bounds = {"rows_per_array_upper": 1, "row_pair_encoded_bytes_upper": 23}
    check_support(json.dumps(snapshot).encode(), bounds)
    for changed in (dict(bounds, row_pair_encoded_bytes_upper=22),
                    dict(bounds, rows_per_array_upper=0)):
        with pytest.raises(admission.Rejected):
            check_support(json.dumps(snapshot).encode(), changed)
    rows[0][1] += 1
    with pytest.raises(admission.Rejected, match="uint32"):
        check_support(json.dumps(snapshot).encode(), bounds)
