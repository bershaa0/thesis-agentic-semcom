import os
from pathlib import Path
import runpy
import subprocess
from types import SimpleNamespace
from unittest.mock import Mock, patch

import pytest

HERE = Path(__file__).parent
runner = runpy.run_path(str(HERE / "run_fd001_v2_generated_lifecycle.py"))
dispatch = runpy.run_path(str(HERE / "dispatch_fd001_attempt02.py"))
import fd001_attempt02 as contract


def test_shared_lane_contention_and_no_recreation(tmp_path):
    lock = tmp_path / "lock"
    with pytest.raises(FileNotFoundError):
        with contract.shared_lane(lock):
            pass
    assert not lock.exists()
    lock.touch(mode=0o660)
    original = os.fstat

    def approved_metadata(fd):
        st = original(fd)
        return SimpleNamespace(st_mode=0o100660, st_uid=0, st_gid=1000,
                               st_dev=st.st_dev, st_ino=st.st_ino, st_nlink=1, st_size=0)

    inode = lock.stat().st_ino
    with patch.object(contract.os, "fstat", approved_metadata):
        with contract.shared_lane(lock):
            with pytest.raises(BlockingIOError):
                with contract.shared_lane(lock):
                    pass
        with contract.shared_lane(lock):
            assert lock.stat().st_ino == inode
        (tmp_path / "alias").symlink_to(lock)
        with pytest.raises(OSError):
            with contract.shared_lane(tmp_path / "alias"):
                pass


def test_exclusive_claim_preserves_old_and_rejects_second_attempt(tmp_path):
    prior = tmp_path / "smoke-attempt.claim"
    prior.write_bytes(b"spent\n")
    contract.claim_once(tmp_path, "1" * 64)
    first = (tmp_path / contract.CLAIM).read_bytes()
    with pytest.raises(FileExistsError):
        contract.claim_once(tmp_path, "2" * 64)
    assert (tmp_path / contract.CLAIM).read_bytes() == first
    assert prior.read_bytes() == b"spent\n"


def test_manifest_mismatch_precedes_execution(tmp_path):
    manifest = tmp_path / "reviewed.sha256"
    manifest.write_text("changed")
    manifest.chmod(0o444)
    with patch.object(contract.subprocess, "run") as child:
        with pytest.raises(PermissionError, match="differs from release"):
            contract.verify_manifest(tmp_path, "0" * 64, None)
    child.assert_not_called()


def test_explicit_overlay_mapping_and_readback():
    good_map = (b"/dev/sda1: ext4\n/dev/sda15: vfat\n/dev/sda16: ext4\ncloudimg-rootfs\n"
                b"49f4dbbd-3903-43fd-a853-f3182dc12f52\nBOOT\n")
    identities = ("true\nfalse\ntrue\nfalse\nfalse\nfalse\n" + runner["WORKER_SHA"] + "\n").encode()
    tool = Mock()
    tool.call.side_effect = [good_map, identities, b"", runner["WORKER"].encode()]
    runner["wire_overlay"](tool, Path("/fixture/overlay.qcow2"))
    assert [entry.args[1] for entry in tool.call.call_args_list] == ["--ro", "--ro", "--rw", "--ro"]
    for bad_map, bad_identity in ((good_map.replace(b"BOOT", b"cloudimg-rootfs"), identities),
                                  (good_map, identities.replace(b"false", b"true", 1))):
        tool.reset_mock()
        tool.call.side_effect = [bad_map, bad_identity]
        with pytest.raises(PermissionError):
            runner["wire_overlay"](tool, Path("/fixture/overlay.qcow2"))
        assert all(entry.args[1] == "--ro" for entry in tool.call.call_args_list)


def test_failed_command_keeps_bounded_phase_diagnostic():
    diagnostic = runner["command_failure"](subprocess.CalledProcessError(
        1, ("/fixture/guestfish",), output=b"stdout", stderr=b"x" * 20000 + b"Permission denied"))
    assert diagnostic["exit_code"] == 1
    assert diagnostic["stdout"] == "stdout"
    assert len(diagnostic["stderr"]) == 16384
    assert diagnostic["stderr"].endswith("Permission denied")


def test_supervisor_reports_timeout_without_retry():
    command = dispatch["command"]
    with patch.object(subprocess, "run", side_effect=subprocess.TimeoutExpired(
            ["timeout"], 12, output=b"partial", stderr=b"cleanup blocked")) as child:
        receipt = command(["timeout"], 12)
    assert receipt["exit_code"] == 124
    assert receipt["stdout"] == "partial"
    assert receipt["stderr"] == "cleanup blocked"
    child.assert_called_once()


def test_early_failure_writes_terminal_and_blocks_repeat(tmp_path, monkeypatch):
    from contextlib import nullcontext
    import json

    deployment = tmp_path / "deployment"
    deployment.mkdir()
    media = tmp_path / "media"
    (media / "fold0").mkdir(parents=True)
    invoke = dispatch["dispatch"]
    env = invoke.__globals__
    monkeypatch.setitem(env, "os", SimpleNamespace(
        geteuid=lambda: 0, uname=lambda: SimpleNamespace(nodename="rancher-server"), path=os.path))
    monkeypatch.setitem(env, "DEPLOY", deployment)
    monkeypatch.setitem(env, "MEDIA", media)
    monkeypatch.setitem(env, "shared_lane", lambda: nullcontext(object()))
    monkeypatch.setitem(env, "verify_manifest", Mock())
    replies = Mock(side_effect=[
        dict(exit_code=0, stdout="not-found\n"),
        dict(exit_code=0),  # preflight
        dict(exit_code=1, stderr="entry failure"),
        dict(exit_code=0, stdout="Result=exit-code\n"),
        dict(exit_code=0),  # bounded stop
        dict(exit_code=0, stdout='{"cleanup":"PASS","pending":[]}'),
        dict(exit_code=0, stdout="MainPID=0\nControlGroup=\n"),
        dict(exit_code=0, stdout="early failure journal"),
        dict(exit_code=1, stdout="", stderr=""),
    ])
    monkeypatch.setitem(env, "command", replies)
    assert invoke("a" * 64) == 1
    terminal = json.loads((deployment / "terminal-status.json").read_bytes())
    assert terminal["unit_wait"]["stderr"] == "entry failure"
    assert terminal["cleanup"]["exit_code"] == 0
    assert (deployment / contract.CLAIM).exists()
    assert sum(call.args[0][0] == "systemd-run" for call in replies.call_args_list) == 1
    with pytest.raises(PermissionError, match="already used"):
        invoke("a" * 64)
    assert replies.call_count == 9
