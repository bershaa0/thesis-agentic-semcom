from hashlib import sha256
import json
from pathlib import Path
import runpy
from types import SimpleNamespace

import pytest

import run_s1_trusted
import run_s2_trusted as worker
from thesis_lab.s1_scope import canonical
from thesis_lab.s2_scope import Settings

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]


def runtime_record():
    config = REPO / "configs"
    settings = Settings(*((config / f"{stage}_prospective_settings.json").read_bytes()
                          for stage in ("s2", "s1")))
    return dict(schema="s2-c-runtime-v2", code="a"*64, settings=settings.fingerprint,
                python="3.13.5", dependencies=worker.FD001_DEPENDENCIES,
                wheels=worker.FD001_WHEEL_LOCK, uid=2111, gid=2111, os="ubuntu-24.04-amd64",
                mounts="fixed-iso9660-ro-ext4-rw")


def test_exact_runtime_and_legacy_distinction():
    record = runtime_record()
    assert worker.local_runtime(canonical(record), REPO)[0] == record
    assert worker.local_runtime(canonical(dict(record, schema="s2-c-runtime-v1",
                                                wheels=run_s1_trusted.WHEEL_BUNDLE)), REPO)[0]["schema"] == "s2-c-runtime-v1"
    for updates in (dict(wheels=run_s1_trusted.WHEEL_BUNDLE), dict(dependencies="b"*64),
                    dict(python="3.13.4"), dict(uid=0), dict(mounts="foreign"), dict(os="foreign"),
                    dict(schema="s2-c-runtime-v1"), dict(schema="future")):
        with pytest.raises(PermissionError):
            worker.local_runtime(canonical(dict(record, **updates)), REPO)


def test_wrong_executable_fails_before_source_verification(tmp_path, monkeypatch):
    executable = tmp_path / "python"
    executable.write_bytes(b"foreign executable")
    monkeypatch.setattr(worker, "sys", SimpleNamespace(executable=str(executable)))
    with pytest.raises(PermissionError, match="pinned artifact"):
        worker.verify_code_runtime(runtime_record(), REPO, b"")


def test_published_wheels_inventory_and_payload_contract():
    profile = json.loads((HERE / "build-inputs.json").read_bytes())
    wheels = json.loads((HERE / "wheels.json").read_bytes())
    assert len({w["project"] for w in wheels}) == len(wheels) == 20
    lock = (HERE / "requirements.lock").read_text().splitlines()
    assert lock == [f'{w["project"]}=={w["version"]} --hash=sha256:{w["sha256"]}' for w in wheels]
    assert profile["wheel_index_sha256"] == sha256((HERE / "wheels.json").read_bytes()).hexdigest()
    assert profile["wheel_lock_sha256"] == worker.FD001_WHEEL_LOCK == sha256((HERE / "requirements.lock").read_bytes()).hexdigest()
    assert profile["dependency_inventory_sha256"] == worker.FD001_DEPENDENCIES == sha256((HERE / "dependencies.json").read_bytes()).hexdigest()
    assert profile["cpython"]["executable_sha256"] == worker.FD001_PYTHON


def test_storage_budget_uses_available_and_rounds_up_host_reserve():
    project = runpy.run_path(str(HERE / "storage.py"))["project"]
    total, available = 982240026624, 684307226624
    result = project(total, available)
    assert result["minimum_root_available_bytes"] == 196448005325
    assert result["root_available_after_charges_bytes"] == 251131338752
    assert result["planning_margin_bytes"] == 54683333427
    assert result["fits_readback"]
    bound = result["minimum_initial_available_bytes"]
    assert project(total, bound)["fits_readback"]
    assert not project(total, bound - 1)["fits_readback"]
    with pytest.raises(ValueError):
        project(total, total + 1)


def test_runtime_transfer_allowlist_keeps_path_guards():
    allowed = runpy.run_path(str(HERE.parent / "qualification/source_transfer.py"))["allowed"]
    assert allowed("operational/s2/guest-runtime/requirements.lock")
    assert allowed("operational/s2/guest-runtime/rootfs/etc/cloud/cloud-init.disabled")
    assert not allowed("operational/s2/guest-runtime/../requirements.lock")
    assert not allowed("data/requirements.lock")


def test_staged_payload_tamper_fails(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(HERE))
    verify = runpy.run_path(str(HERE / "verify_payload.py"))["verify"]
    test_file = tmp_path / "test-file"
    test_file.write_bytes(b"synthetic offline payload")
    test_file.chmod(0o444)
    manifest = json.dumps([{"path": "test-file", "mode": "0444",
                            "sha256": sha256(test_file.read_bytes()).hexdigest()}]).encode()
    (tmp_path / "payload.json").write_bytes(manifest)
    digest = sha256(manifest).hexdigest()
    assert verify(tmp_path, digest) == 1
    test_file.unlink()
    test_file.write_bytes(b"changed")
    test_file.chmod(0o444)
    with pytest.raises(ValueError, match="changed file"):
        verify(tmp_path, digest)
