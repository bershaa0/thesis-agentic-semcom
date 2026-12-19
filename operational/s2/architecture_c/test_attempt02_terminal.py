from pathlib import Path
import runpy

import pytest

HERE = Path(__file__).parent
module = runpy.run_path(str(HERE / "dispatch_fd001_attempt02.py"))
UNIT = module["UNIT"]
ARGV = ["/usr/bin/timeout", "--kill-after=2s", "12s", "/fixture/python", "--cleanup-only"]
EXPECTED = "a" * 64


def operation(stdout="", rc=0, stderr=""):
    return {"exit_code": rc, "stdout": stdout, "stderr": stderr}


def unit_record(argv=ARGV):
    entry = ("{ path=/usr/bin/timeout ; argv[]=" + " ".join(argv) +
             " ; ignore_errors=no ; start_time=[Sat 2026-12-19 13:47:27 +0330]"
             " ; stop_time=[Sat 2026-12-19 13:47:29 +0330] ; pid=25549 ; code=exited ; status=0 }")
    return (f"Id={UNIT}\nLoadState=loaded\nActiveState=inactive\nSubState=dead\nResult=success\n"
            f"ExecMainCode=1\nExecMainStatus=0\nExecStopPost={entry}\nMainPID=0\nControlGroup=\n")


@pytest.mark.parametrize("old,new", [
    ("Result=success", "Result=exit-code"), ("ActiveState=inactive", "ActiveState=failed"),
    ("ExecMainStatus=0", "ExecMainStatus=1"), ("status=0 }", "status=1 }"),
    ("LoadState=loaded", "LoadState=not-found"), ("MainPID=0", "MainPID=100"),
    ("ControlGroup=", "ControlGroup=/system.slice/other.service"),
    ("Result=success\n", ""), ("Result=success", "Result=success\nResult=success"),
    ("--cleanup-only", "--run-once"),
])
def test_unit_rejects_contradictory_or_missing_values(old, new):
    assert not module["unit_success"](operation(unit_record().replace(old, new)), ARGV)


@pytest.mark.parametrize("stdout", [
    '{"cleanup":"FAIL","pending":[0]}', '{"cleanup":"PASS","pending":[0]}',
    '{"cleanup":"PASS","pending":[],"cleanup":"FAIL"}', "", '{"cleanup":"PASS","pending":null}',
])
def test_cleanup_rejects_zero_exit_without_exact_pass(stdout):
    assert not module["cleanup_success"](operation(stdout))


def test_coherent_terminal_and_independent_presence_checks(tmp_path):
    ok = module["unit_success"](operation(unit_record()), ARGV)
    assert ok
    terminal = dict(unit_wait=operation(), initial_unit_success=ok, final_unit_success=ok,
                    cleanup=operation('{"cleanup":"PASS","pending":[]}'), media_handles_absent=True,
                    initial_cgroup_absent=True, cgroup_absent=True, media_inventory_complete=True, journal=operation(), lifecycle={"sha256": EXPECTED})
    assert module["terminal_success"](terminal)
    for check in ("initial_unit_success", "final_unit_success", "cgroup_absent", "media_handles_absent", "media_inventory_complete"):
        assert not module["terminal_success"](dict(terminal, **{check: False}))
    del terminal["lifecycle"]
    assert not module["terminal_success"](terminal)
    path = tmp_path / "cgroup"
    assert module["absent"](path)
    path.mkdir()
    assert not module["absent"](path)


def test_lifecycle_rejects_changed_identity_with_otherwise_coherent_evidence(tmp_path, monkeypatch):
    fn = module["lifecycle_receipt"]
    env = fn.__globals__
    bind = {key: value * 64 for key, value in zip(("master", "source", "runtime", "platform"), "bcde")}
    descriptor = dict(base_hash=bind["master"], code=bind["source"], runtime=bind["runtime"],
                      platform=bind["platform"], fold=0, name="s1c-fd001-v2-generated-attempt02",
                      vcpus=4, memory=12288, output_bytes=32 * 2**30)
    scope = module["fingerprint"](descriptor)
    payload = dict(descriptor=scope, scope=scope, immutable=dict(base=bind["master"], input="f"*64))
    intent = dict(payload=payload, sha256=module["fingerprint"](payload))
    restored = dict(intent=module["fingerprint"](intent))
    common = dict(candidate="attempt02", unit=UNIT)
    result = dict(common, status="PASS", schema="fd001-v2-generated-full-lifecycle-v1",
                  reviewed_manifest_sha256=EXPECTED, descriptor_scope=scope, host="rancher-server",
                  uid=1000, gid=1000, base_sha256=bind["master"], runtime_sha256=bind["runtime"],
                  source_code_sha256=bind["source"], source_manifest_sha256=bind["source"],
                  platform_sha256=bind["platform"], worker={"output_index": {"probe.bin": {}}},
                  cleanup=dict(active_thesis_guest=[], pending_media=[], acl_restored=restored),
                  boundaries=dict(generated_only=True, protected_data=False, shift_or_test_executed=False))
    files = {"generated-lifecycle-result.json": result,
             "smoke-launch.json": dict(descriptor=descriptor, scope=scope, iso="f"*64),
             "media-acl-intent.json": intent, "media-acl-restored.json": restored,
             "smoke-attempt02.claim": dict(common, manifest_sha256=EXPECTED)}
    monkeypatch.setitem(env, "DEPLOY", tmp_path)
    monkeypatch.setitem(env, "ROOT", tmp_path)
    (tmp_path / "candidate-binding.json").write_text(__import__("json").dumps(bind))
    monkeypatch.setitem(env, "evidence", lambda path, *args: (b"fixture", files[path.name]))
    assert fn(EXPECTED)["scope"] == scope
    result["runtime_sha256"] = "9" * 64
    with pytest.raises(ValueError, match="identity mismatch"):
        fn(EXPECTED)

@pytest.mark.parametrize("stop_exit", [0, 1, None], ids=["stop-succeeds", "stop-fails", "coherent-success"])
def test_dispatch_initial_cgroup_residual(tmp_path, monkeypatch, stop_exit):
    from contextlib import nullcontext
    import json
    from types import SimpleNamespace
    from unittest.mock import Mock

    invoke = module["dispatch"]
    env = invoke.__globals__
    deployment = tmp_path / "deployment"
    deployment.mkdir()
    media = tmp_path / "media"
    (media / "fold0").mkdir(parents=True)
    for name in ("overlay.qcow2", "input.iso", "output.raw"):
        (media / "fold0" / name).touch()
    (media / "base.qcow2").touch()
    cgroup = tmp_path / "cgroup"
    if stop_exit is not None:
        cgroup.mkdir()
    monkeypatch.setitem(env, "os", SimpleNamespace(
        geteuid=lambda: 0, uname=lambda: SimpleNamespace(nodename="rancher-server"), path=__import__("os").path))
    for key, value in dict(DEPLOY=deployment, ROOT=tmp_path / "control", MEDIA=media, CGROUP=cgroup,
                           shared_lane=lambda: nullcontext(object()), verify_manifest=Mock(),
                           lifecycle_receipt=lambda expected: {"sha256": expected}).items():
        monkeypatch.setitem(env, key, value)

    cleanup_argv = None
    stops = []

    def command(args, seconds):
        nonlocal cleanup_argv
        if args[:2] == ["systemctl", "show"]:
            return operation("not-found\n" if "--value" in args else unit_record(cleanup_argv))
        if args[0] == "systemd-run":
            cleanup_argv = next(arg.removeprefix("ExecStopPost=").split() for arg in args
                                if arg.startswith("ExecStopPost="))
            return operation()
        if args[:2] == ["systemctl", "stop"]:
            stops.append(seconds)
            return operation(rc=stop_exit)
        if args[0] == "timeout":
            if cgroup.is_dir():
                cgroup.rmdir()
            return operation('{"cleanup":"PASS","pending":[]}')
        if args[0] == "lsof":
            return operation(rc=1)
        return operation()

    monkeypatch.setitem(env, "command", command)
    assert invoke(EXPECTED) == int(stop_exit is not None)
    terminal = json.loads((deployment / "terminal-status.json").read_bytes())
    claim = json.loads((deployment / "smoke-attempt02.claim").read_bytes())
    assert claim["manifest_sha256"] == EXPECTED
    assert terminal["initial_cgroup_absent"] is (stop_exit is None)
    assert terminal["cgroup_absent"] is True
    assert terminal["cleanup"]["exit_code"] == 0
    if stop_exit is None:
        assert not stops and "stop" not in terminal
    else:
        assert stops == [20]
        assert terminal["stop"]["exit_code"] == stop_exit
