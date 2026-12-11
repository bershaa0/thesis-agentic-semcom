"""Focused offline F01–F03 checks. No TASKSTATS, privilege changes or workloads."""

import json
import os
from pathlib import Path
import runpy
import socket
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
L = runpy.run_path(str(ROOT/"stage_b_launch.py"))
P = runpy.run_path(str(ROOT/"stage_b_probe.py"))
S = runpy.run_path(str(ROOT/"stage_b_supervisor.py"))
H = "a"*64


class LaunchTests(unittest.TestCase):
    def test_exact_argv_and_policy(self):
        review = {"python_path": "/approved/python3", "collector_launcher": {
            "path": "/approved/launcher", "sha256": H, "policy_path": "/approved/policy", "policy_sha256": H}}
        expected = ["/approved/launcher", "/approved/python3", "-I", "-S", str(ROOT/"stage_b_collector.py"), "0", H]
        self.assertEqual(L["launcher_argv"](review, ROOT, H), expected)
        with self.assertRaises(RuntimeError):
            L["launcher_argv"]({**review, "collector_launcher": {"path": "/some/launcher"}}, ROOT, H)

    def test_pinned_launcher_bytes(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work)/"launcher"
            path.write_bytes(b"fixture launcher")
            path.chmod(0o500)
            with self.assertRaises(RuntimeError):
                L["protected_path"](path)
            with patch.dict(L["pinned_file"].__globals__, protected_path=lambda p: p.stat()):
                fd = L["pinned_file"](path, L["sha"](path.read_bytes()), executable=True)
                os.close(fd)
                with self.assertRaisesRegex(RuntimeError, "SHA-256"):
                    L["pinned_file"](path, H, executable=True)

    def test_kernel_packet_sender_and_foreign_pid(self):
        a, b = socket.socketpair(socket.AF_UNIX, socket.SOCK_SEQPACKET)
        with a, b:
            a.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
            b.send(b'{"operation":"sample"}')
            self.assertEqual(L["packet"](a, os.getpid()), ({"operation": "sample"}, os.getpid()))
            b.send(b'{"operation":"sample"}')
            with self.assertRaisesRegex(RuntimeError, "foreign"):
                L["packet"](a, os.getpid() + 1)

    def test_capability_isolation(self):
        status = dict(CapEff="1000", CapPrm="1000", CapBnd="1000", CapInh="0", CapAmb="1000", NoNewPrivs="1")
        L["collector_caps"](status)
        for key in ("CapEff", "CapPrm", "CapBnd", "CapInh", "CapAmb", "NoNewPrivs"):
            with self.subTest(key=key), self.assertRaises(RuntimeError):
                L["collector_caps"]({**status, key: "2000" if key != "NoNewPrivs" else "0"})

    def test_foreign_namespace_or_capability_blocks_before_registration(self):
        class Channel:
            def __init__(self):
                self.sent = []
            def getsockopt(self, _level, key):
                return socket.SOCK_SEQPACKET if key == socket.SO_TYPE else 1
            def settimeout(self, _seconds):
                pass
            def send(self, raw):
                self.sent.append(json.loads(raw))
                return len(raw)
            def close(self):
                pass

        review = dict(namespaces={"user": "user:[1]"}, boot_id="fake", python_sha256=H, python_path="/approved/python3",
                      collector_launcher={"sha256": H})
        identity = dict(event="collector_identity", pid=42, boot_id="fake", namespaces=review["namespaces"],
                        uid_map="0 0 4294967295", python_sha256=H, python_path=review["python_path"], script_sha256=H,
                        argv=[str(ROOT/"stage_b_collector.py"), "0", H],
                        status="CapEff: 1000\nCapPrm: 1000\nCapBnd: 1000\nCapInh: 0\nCapAmb: 0\nNoNewPrivs: 1")
        records = [identity, {"event": "netlink_ack", "sequence": 1, "errno": 0},
                   {"event": "netlink_ack", "sequence": 2, "errno": 0}, {"event": "registered"}]
        for updated in ({"namespaces": {"user": "other"}}, {"python_path": "/other/python3"},
                        {"status": identity["status"].replace("1000", "8000")}, {}):
            channel = Channel()
            iterator = iter([{**records[0], **updated}, *records[1:]])
            helpers = {**L, "packet": lambda *_: (next(iterator), 42)}
            with patch("os.pidfd_open", side_effect=lambda _: os.open("/dev/null", os.O_RDONLY)):
                args = (channel, 42, SimpleNamespace(finish=100, read=lambda *a, **k: True),
                        SimpleNamespace(put=lambda *a, **k: None), review, H, {}, {},
                        {"stage_b_collector.py": H}, helpers)
                if updated:
                    with self.assertRaises(RuntimeError):
                        P["Peer"](*args)
                    self.assertEqual(len(channel.sent), 1)
                else:
                    peer = P["Peer"](*args)
                    os.close(peer.pidfd)
                    self.assertEqual(channel.sent[-1], {"operation": "register", "review": H})


class SupervisionTests(unittest.TestCase):
    def test_final_persistence_includes_deadline_and_deletes_late_candidate(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work)
            ticks = iter((1, 120))
            with self.assertRaisesRegex(RuntimeError, "during final persistence"):
                S["publish"](path, {"verdict": "PASS"}, 120, clock=lambda: next(ticks))
            self.assertFalse((path/"supervisor-result.json").exists())
            self.assertEqual(S["publish"](path, {"verdict": "HOLD"}, 120, clock=lambda: 1), 1)

    def test_failed_fsync_leaves_no_pass_candidate(self):
        def fail(path, result):
            path.write_text(json.dumps(result))
            raise OSError("fsync failed")
        with tempfile.TemporaryDirectory() as work:
            path = Path(work)
            with self.assertRaises(OSError):
                S["publish"](path, {"verdict": "PASS"}, 120, clock=lambda: 1, write=fail)
            self.assertFalse((path/"supervisor-result.json").exists())

    def test_termination_uses_reserve_and_checks_both_exits(self):
        class Child:
            pid = 123
            def __init__(self):
                self.code = None
                self.events = []
            def poll(self):
                return self.code
            def terminate(self):
                self.events.append("term")
            def kill(self):
                self.events.append("kill")
                self.code = -9
        coordinator, collector = Child(), Child()
        def killpg(_pid, sig):
            coordinator.events.append(sig)
            if int(sig) == 9:
                coordinator.code = -9
        phases = []
        def poll(children, until):
            phases.append(until)
            return {k: v.poll() for k, v in children.items()}
        with patch("os.killpg", side_effect=killpg), patch.dict(S["stop_children"].__globals__, poll_all=poll):
            exits = S["stop_children"]({"coordinator": coordinator, "collector": collector}, 0)
        self.assertEqual(exits, {"coordinator": -9, "collector": -9})
        self.assertEqual(phases, [113_000_000_000, 116_000_000_000])
        self.assertEqual(list(map(int, coordinator.events)), [15, 9])
        self.assertEqual(collector.events, ["term", "kill"])

    def test_missing_cleanup_and_invalid_binding_are_hold(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work)
            raw = b'{"event":"verdict"}\n'
            (path/"evidence.jsonl").write_bytes(raw)
            report = dict(schema="stage-b-result-v2", verdict="PASS",
                          cases=[{"case": case} for case in S["CASES"]], evidence_sha256=L["sha"](raw))
            (path/"result.json").write_text(json.dumps(report))
            exits = {"coordinator": 0, "collector": 0}
            with self.assertRaisesRegex(RuntimeError, "cleanup"):
                S["evidence_checks"](path, exits, 42, L["sha"])
            (path/"evidence.jsonl").write_bytes(raw+b"\n")
            with self.assertRaisesRegex(RuntimeError, "corrupt"):
                S["evidence_checks"](path, exits, 42, L["sha"])
            with self.assertRaisesRegex(RuntimeError, "exit zero"):
                S["evidence_checks"](path, {**exits, "collector": None}, 42, L["sha"])

    def test_cleanup_refuses_unbound_or_populated_group(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work)
            delegation = path/"delegation"
            delegation.mkdir()
            parent = delegation/"stageb-exact-normal"
            parent.mkdir()
            expected = S["identity"](delegation)
            args = (delegation, expected, "exact", path)
            with self.assertRaisesRegex(RuntimeError, "unverified"):
                S["cleanup_delegation"](*args, recover=True)
            self.assertTrue(parent.is_dir())
            (path/"evidence.jsonl").write_text(json.dumps({
                "event": "cgroup_created", "case": "normal", "role": "parent",
                "identity": S["identity"](parent),
            })+"\n")
            (parent/"cgroup.events").write_text("populated 1\n")
            with self.assertRaisesRegex(RuntimeError, "populated"):
                S["cleanup_delegation"](*args, recover=True)
            self.assertTrue(parent.is_dir())


class TerminalMemoryTests(unittest.TestCase):
    @staticmethod
    def piece(peak, current=0, **extra):
        return {"memory.peak": str(peak), "memory.current": str(current), "memory.swap.current": "0",
                "cgroup.procs": "", "cgroup.threads": "", "cgroup.events": "populated 0\n",
                "memory.events": "oom 0\noom_kill 0\nmax 0\nhigh 0\n", "cpu.stat": "usage_usec 180000\n",
                **extra}

    def fixture(self):
        size = P["BLOCK"]
        live = {"parent": self.piece(size + 100, size), "child": self.piece(size, size)}
        released = {"parent": self.piece(size+100), "child": self.piece(size)}
        terminal = {"parent": self.piece(size+200), "child": self.piece(size+10)}
        return live, released, terminal, dict(terminal["parent"]), dict(terminal["parent"]), size

    def test_covered_retained_parent_peak(self):
        value = P["terminal_memory"](*self.fixture())
        self.assertEqual(value["parent_peak_bytes"] - value["child_terminal_peak_bytes"], 190)

    def test_reject_inconsistent_parent_child_peak(self):
        args = self.fixture()
        args[2]["child"]["memory.peak"] = str(P["BLOCK"]+300)
        with self.assertRaisesRegex(RuntimeError, "below child"):
            P["terminal_memory"](*args)

    def test_reject_missing_coverage_swap_membership_or_unstable_retention(self):
        for location, key, value in (
            (0, "memory.current", "0"), (2, "memory.swap.current", "4096"),
            (2, "cgroup.procs", "50"), (2, "cgroup.threads", "52"),
            (2, "cgroup.events", "populated 1"), (2, "memory.events", "oom 1\noom_kill 1\nmax 0\nhigh 0"),
            (3, "memory.peak", "99999999"), (4, "cpu.stat", "usage_usec 99999"),
        ):
            with self.subTest(key=key):
                args = self.fixture()
                cell = args[location]["child"] if location in (0, 2) else args[location]
                cell[key] = value
                with self.assertRaises(RuntimeError):
                    P["terminal_memory"](*args)

    def test_cgroup_tree_rejects_wrong_delegation_and_foreign_descendant(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            parent = root/"accounting"
            parent.mkdir()
            child = parent/"work"
            child.mkdir()
            journal = SimpleNamespace(put=lambda *a, **k: None)
            expected = {role: P["identity_of"](path) for role, path in
                        (("delegation", root), ("parent", parent), ("child", child))}
            with self.assertRaisesRegex(RuntimeError, "identity"):
                P["cgroup_tree"](journal, "test", "terminal", parent, child,
                                 {**expected, "delegation": {"inode": -1}})
            (parent/"foreign").mkdir()
            with self.assertRaisesRegex(RuntimeError, "coverage"):
                P["cgroup_tree"](journal, "test", "terminal", parent, child, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
