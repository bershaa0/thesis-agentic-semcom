"""Generated-only cancellation and admission regressions, with local OS receipts."""

import ctypes
import hashlib
import json
import os
from pathlib import Path
import signal
import sys
import tempfile
from time import monotonic_ns, sleep
import unittest

import fold_watchdog as watchdog

ROOT = Path(__file__).resolve().parent
RAW = (ROOT/"policy.json").read_bytes()
RECEIPTS = {}
CASES = {}


def proc(pid):
    try:
        # The suffix starts with field 3 (state).
        fields = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
        return dict(pid=pid, state=fields[0], parent_pid=int(fields[1]), pgid=int(fields[2]),
                    session=int(fields[3]), start_ticks=int(fields[19]),
                    cgroup=Path(f"/proc/{pid}/cgroup").read_text().strip())
    except (FileNotFoundError, ProcessLookupError):
        return None


def members(group):
    result = []
    for path in Path("/proc").iterdir():
        if path.name.isdecimal():
            row = proc(int(path.name))
            if row is not None and row["pgid"] == row["session"] == group:
                result.append(row)
    return sorted(result, key=lambda row: row["pid"])


class ProcessGroupFixture:
    """A closed test tree. The deployed adapter must use its real containment boundary."""

    def __init__(self, path, behavior, *, pre_gate_delay=0, spawn_delay=0):
        self.path = path
        self.behavior = behavior
        self.spawn_delay = spawn_delay
        self.on_poll = None
        self.cleanup_record = None
        self.events = self.path/"tree.jsonl"
        self.path.mkdir()
        read_gate, self.write_gate = os.pipe()
        read_ready, write_ready = os.pipe()
        self.prepare_ns = monotonic_ns()
        self.pid = os.fork()
        if self.pid == 0:
            try:
                os.close(self.write_gate)
                os.close(read_ready)
                os.setsid()
                signal.signal(signal.SIGTERM, signal.SIG_IGN)
                os.write(write_ready, b"1")
                os.close(write_ready)
                if os.read(read_gate, 1) != b"1":
                    os._exit(5)
                os.close(read_gate)
                self.tree()
            finally:
                os._exit(6)
        os.close(read_gate)
        os.close(write_ready)
        try:
            if os.read(read_ready, 1) != b"1":
                raise RuntimeError("fixture failed before gate")
        finally:
            os.close(read_ready)
        self.identity = proc(self.pid)
        if self.identity is None or self.identity["pgid"] != self.pid:
            raise RuntimeError("fixture has no private group")
        sleep(pre_gate_delay)

    def log(self, role):
        fd = os.open(self.events, os.O_APPEND | os.O_CREAT | os.O_WRONLY, 0o600)
        try:
            os.write(fd, watchdog.encode(dict(role=role, at_ns=monotonic_ns(), **proc(os.getpid()))))
        finally:
            os.close(fd)

    def tree(self):
        self.log("leader")
        sleep(self.spawn_delay)
        middle = os.fork()
        if middle == 0:
            self.log("child")
            leaf = os.fork()
            if leaf == 0:
                self.log("grandchild")
                sleep(0.02 if self.behavior == "normal" else 10)
                os._exit(0)
            os.waitpid(leaf, 0)
            os._exit(0)
        if self.behavior == "orphan":
            end = monotonic_ns()+watchdog.NS
            while len(self.records()) < 3 and monotonic_ns() < end:
                sleep(0.005)
        else:
            os.waitpid(middle, 0)
        os._exit(0)

    def records(self):
        try:
            return [json.loads(line) for line in self.events.read_bytes().splitlines(keepends=True)
                    if line.endswith(b"\n")]
        except FileNotFoundError:
            return []

    def release(self, *, deadline_ns):
        self.bound_deadline_ns = deadline_ns
        self.gate_write_ns = monotonic_ns()
        os.write(self.write_gate, b"1")
        os.close(self.write_gate)
        self.write_gate = None

    def poll_exit(self):
        if self.on_poll is not None:
            self.on_poll()
        # Hold the leader PID until signalling is complete, including on exit 0.
        row = os.waitid(os.P_PID, self.pid, os.WEXITED | os.WNOHANG | os.WNOWAIT)
        if row is None:
            return None
        return row.si_status if row.si_code == os.CLD_EXITED else -row.si_status

    def cleanup(self):
        if self.cleanup_record is not None:
            return self.cleanup_record
        if self.write_gate is not None:
            os.close(self.write_gate)
            self.write_gate = None
        before = members(self.pid)
        forced = any(row["state"] != "Z" for row in before)
        signal_ns = None
        if forced:
            signal_ns = monotonic_ns()
            try:
                os.killpg(self.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        reaped = {}
        deadline = monotonic_ns()+2*watchdog.NS
        while monotonic_ns() < deadline:
            try:
                pid, status = os.waitpid(-self.pid, os.WNOHANG)
            except ChildProcessError:
                break
            if pid:
                reaped[str(pid)] = os.waitstatus_to_exitcode(status)
            else:
                sleep(0.005)
        after = members(self.pid)
        identities = {row["pid"]: row for row in [*before, *self.records()]}
        survivors = [row for pid, original in identities.items()
                     if (row := proc(pid)) is not None and row["start_ticks"] == original["start_ticks"]]
        self.cleanup_record = dict(forced=forced, signal="SIGKILL" if forced else None, signal_ns=signal_ns,
                                   before=before, after=after, reaped=reaped, survivors=survivors,
                                   verified_empty=not after and not survivors and str(self.pid) in reaped)
        return self.cleanup_record


class WatchdogTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="fd001-watchdog-")
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)
        self.state = self.path/"state"
        self.state.mkdir(mode=0o700)
        self.digest = watchdog.policy_identity(RAW)
        self.scopes = []

    def fixture(self, behavior, **options):
        scope = ProcessGroupFixture(self.path/f"tree{len(self.scopes)}", behavior, **options)
        self.scopes.append(scope)
        self.addCleanup(scope.cleanup)
        return scope

    def record(self, name, receipt):
        folded = self.state/f"{receipt['fold']}.receipt.json"
        self.assertEqual(folded.read_bytes(), watchdog.encode(receipt))
        self.assertEqual(receipt["policy_sha256"], self.digest)
        scope = json.loads((self.state/f"{receipt['fold']}.scope.json").read_bytes())
        self.assertEqual((scope["scope"], scope["policy_sha256"]), (receipt["scope"], self.digest))
        RECEIPTS[name] = receipt

    def run_default(self, fold, prepare):
        return watchdog.run_once(self.state, fold, RAW, prepare, effective_parent_deadline=None)

    def test_normal_uses_exact_2400_second_policy(self):
        r = self.run_default("normal", lambda: self.fixture("normal"))
        self.record("normal", r)
        self.assertEqual((r["reason"], r["exit_code"]), ("completed", 0))
        self.assertEqual(r["deadline_ns"]-r["start_ns"], 2400*watchdog.NS)
        self.assertEqual({row["role"] for row in self.scopes[0].records()}, {"leader", "child", "grandchild"})
        self.assertTrue(r["cleanup"]["verified_empty"])
        self.assertFalse(r["cleanup"]["forced"])
        self.assertFalse((self.state/"inflight.json").exists())
        CASES["normal_tree"] = self.scopes[0].records()

    def test_timeout_tree_concurrency_no_retry_and_idempotence(self):
        blocked = []

        def must_not_spawn():
            self.fail("competing or retried fold reached scope creation")

        def prepare():
            scope = self.fixture("blocked", pre_gate_delay=0.1, spawn_delay=0.05)

            def compete():
                scope.on_poll = None
                pid = os.fork()
                if pid == 0:
                    try:
                        self.run_default("second", must_not_spawn)
                    except watchdog.Denied as exc:
                        os._exit(42 if str(exc) == "another fold is active" else 43)
                    finally:
                        os._exit(44)
                _, status = os.waitpid(pid, 0)
                self.assertEqual(os.waitstatus_to_exitcode(status), 42)
                blocked.append(dict(pid=pid, denied_ns=monotonic_ns()))

            scope.on_poll = compete
            return scope

        # Change only elapsed test duration at the same orchestration boundary.
        # The committed policy and production entry point still demand 2400 s.
        with watchdog.admission(self.state, "deadline") as pending:
            r = watchdog.supervise("deadline", self.digest, pending, prepare, 300_000_000)
        self.record("accelerated_timeout", r)
        scope = self.scopes[0]
        events = scope.records()
        self.assertEqual({event["role"] for event in events}, {"leader", "child", "grandchild"})
        self.assertEqual((r["reason"], r["exit_code"]), ("timeout", 124))
        self.assertGreaterEqual(r["start_ns"]-scope.prepare_ns, 100_000_000)
        self.assertLessEqual(r["start_ns"], scope.gate_write_ns)
        self.assertLessEqual(scope.gate_write_ns, events[0]["at_ns"])
        self.assertGreaterEqual(events[1]["at_ns"]-events[0]["at_ns"], 50_000_000)
        self.assertGreaterEqual(r["observed_ns"], r["deadline_ns"])
        self.assertEqual(scope.bound_deadline_ns, r["deadline_ns"])
        self.assertGreaterEqual(r["cleanup"]["signal_ns"], r["observed_ns"])
        self.assertEqual({str(event["pid"]): -9 for event in events}, r["cleanup"]["reaped"])
        self.assertTrue(r["cleanup"]["verified_empty"])
        self.assertFalse((self.state/"inflight.json").exists())
        self.assertEqual(len(blocked), 1)
        self.assertFalse((self.state/"second.attempt.json").exists())
        with self.assertRaisesRegex(watchdog.Denied, "already attempted"):
            self.run_default("deadline", must_not_spawn)
        self.assertEqual(scope.cleanup(), r["cleanup"])
        self.assertEqual(scope.cleanup(), r["cleanup"])
        self.assertFalse(members(scope.pid))
        self.assertEqual(len(list(self.state.glob("*.attempt.json"))), 1)
        CASES["timeout_tree"] = events
        CASES["guard_checks"] = dict(competing_admission=blocked[0], timeout_attempts=1,
                                     scope_prepare_ns=scope.prepare_ns, gate_write_ns=scope.gate_write_ns,
                                     retry_denied=True, repeated_cleanup_receipts_identical=True)

    def test_zero_exit_with_live_descendants_still_fails(self):
        r = self.run_default("orphaned", lambda: self.fixture("orphan"))
        self.record("leader_exits_first", r)
        self.assertEqual((r["workload_status"], r["reason"], r["exit_code"]), (0, "incomplete_or_forced_cleanup", 1))
        self.assertTrue(r["cleanup"]["verified_empty"])
        self.assertTrue(r["cleanup"]["forced"])
        CASES["orphaned_tree"] = self.scopes[0].records()

    def test_interrupt_stops_tree_and_keeps_nonzero_receipt(self):
        def prepare():
            scope = self.fixture("blocked")

            def interrupt():
                if len(scope.records()) == 3:
                    scope.on_poll = None
                    signal.raise_signal(signal.SIGINT)

            scope.on_poll = interrupt
            return scope

        r = self.run_default("interrupted", prepare)
        self.record("interrupt", r)
        self.assertEqual((r["reason"], r["exit_code"]), ("supervisor_interrupted", 130))
        self.assertTrue(r["cleanup"]["verified_empty"])
        self.assertFalse((self.state/"inflight.json").exists())
        CASES["interrupted_tree"] = self.scopes[0].records()

    def test_expiry_takes_precedence_at_exact_boundary(self):
        class Exited:
            def poll_exit(self):
                return 0
        self.assertEqual(watchdog.outcome(Exited(), 200, clock=lambda: 199), ("completed", 0, 199))
        self.assertEqual(watchdog.outcome(Exited(), 200, clock=lambda: 200), ("timeout", 0, 200))
        self.assertEqual(watchdog.outcome(Exited(), 200, clock=lambda: 201), ("timeout", 0, 201))

    def test_parent_deadline_and_policy_drift_are_refused_before_claim(self):
        def must_not_spawn():
            self.fail("unacceptable policy reached dispatch")

        with self.assertRaisesRegex(watchdog.Denied, "shared parent"):
            watchdog.run_once(self.state, "parent", RAW, must_not_spawn, effective_parent_deadline=3600)
        for key, value in (("concurrency", 2), ("retries", 1), ("per_fold_timeout_seconds", 3600),
                           ("shared_parent_timeout_seconds", 3600)):
            raw = watchdog.encode(dict(watchdog.POLICY, **{key: value}))
            with self.subTest(key=key), self.assertRaises(watchdog.Denied):
                watchdog.run_once(self.state, "changed", raw, must_not_spawn, effective_parent_deadline=None)
        self.assertFalse(list(self.state.iterdir()))

    def test_unverified_cleanup_prevents_next_fold(self):
        class UnknownScope:
            identity = {"kind": "injected cleanup uncertainty"}

            def release(self, *, deadline_ns):
                pass

            def poll_exit(self):
                return 0

            def cleanup(self):
                return {"verified_empty": False, "forced": False}

        r = self.run_default("uncertain", UnknownScope)
        self.assertEqual((r["reason"], r["exit_code"]), ("incomplete_or_forced_cleanup", 1))
        self.assertTrue((self.state/"inflight.json").is_file())
        with self.assertRaisesRegex(watchdog.Denied, "cleanup or receipt is unresolved"):
            self.run_default("after", lambda: self.fail("unresolved cleanup reached dispatch"))
        self.record("unverified_cleanup_injection", r)

    def test_unwitnessed_supervisor_exit_keeps_gate_closed(self):
        pid = os.fork()
        if pid == 0:
            try:
                with watchdog.admission(self.state, "abrupt"):
                    os._exit(19)
            finally:
                os._exit(99)
        _, status = os.waitpid(pid, 0)
        self.assertEqual(os.waitstatus_to_exitcode(status), 19)
        self.assertTrue((self.state/"inflight.json").is_file())
        self.assertFalse((self.state/"abrupt.receipt.json").exists())
        with self.assertRaisesRegex(watchdog.Denied, "cleanup or receipt is unresolved"):
            self.run_default("other", lambda: self.fail("crash gate reached dispatch"))
        CASES["abrupt_supervisor_exit"] = dict(exit_code=19, inflight_preserved=True, successor_denied=True)


if __name__ == "__main__":
    # Orphaned fixture descendants are reparented only to this test runner.
    if ctypes.CDLL(None, use_errno=True).prctl(36, 1, 0, 0, 0) != 0:
        raise OSError(ctypes.get_errno(), "PR_SET_CHILD_SUBREAPER")
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(WatchdogTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        sys.exit(1)
    report = dict(schema="fd001-v2-external-watchdog-cloud-regression-v1", tests_passed=result.testsRun,
                  python=sys.version.split()[0], policy_sha256=watchdog.policy_identity(RAW),
                  sources={name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
                           for name in ("fold_watchdog.py", "test_fold_watchdog.py")},
                  boot_id=Path("/proc/sys/kernel/random/boot_id").read_text().strip(),
                  test_runner_cgroup=Path("/proc/self/cgroup").read_text().strip(),
                  cgroup_mount_read_only=bool(os.statvfs("/sys/fs/cgroup").f_flag & os.ST_RDONLY),
                  local_scope_kind="generated Linux process group and subreaper",
                  receipts=RECEIPTS, evidence=CASES, deployed_execution=False)
    print(json.dumps(report, indent=2, sort_keys=True))
