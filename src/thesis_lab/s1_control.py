"""Offline OpenSSL approvals and durable, single-use host release control."""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import asdict, dataclass
import os
from pathlib import Path
import re
import sqlite3
import subprocess
from tempfile import TemporaryDirectory

from .s1_scope import MODES, canonical, identity, parse, require_hash, sha

ZERO = "0"*64
PRINCIPALS = ("researcher", "eng", "custodian", "anchor")


def _openssl(pinned, arguments):
    program, digest = pinned
    executable = Path(program)
    if not executable.is_absolute() or sha(executable.read_bytes()) != require_hash(digest):
        raise PermissionError("missing or changed pinned OpenSSL executable")
    return subprocess.run([program, *arguments], capture_output=True, check=True,
                          env={"PATH": "/usr/sbin:/usr/bin", "LC_ALL": "C"}).stdout


def public_fingerprint(openssl, path):
    return sha(_openssl(openssl, ["pkey", "-pubin", "-in", str(path), "-outform", "DER"]))


def _signature_input(principal, mode, purpose, payload):
    if principal not in PRINCIPALS or mode not in MODES:
        raise PermissionError("unknown approval context")
    return canonical({"schema": 1, "principal": principal, "mode": mode,
                      "purpose": purpose, "payload": payload})


@dataclass(frozen=True)
class Signer:
    openssl: tuple[str, str]
    principal: str
    mode: str
    private_key: Path
    fingerprint: str

    def sign(self, purpose, payload):
        raw = _signature_input(self.principal, self.mode, purpose, payload)
        with TemporaryDirectory() as work:
            message = Path(work) / "message"
            message.write_bytes(raw)
            signature = _openssl(self.openssl, ["pkeyutl", "-sign", "-rawin",
                                                 "-inkey", str(self.private_key), "-in", str(message)])
        if len(signature) != 64:
            raise PermissionError("Ed25519 detached signature required")
        return {"principal": self.principal, "mode": self.mode, "purpose": purpose,
                "fingerprint": self.fingerprint, "payload": payload, "signature": signature.hex()}


@dataclass(frozen=True)
class Trust:
    openssl: tuple[str, str]
    keys: tuple[tuple[str, str, str, Path], ...]

    def __post_init__(self):
        scopes = {(mode, principal) for mode, principal, _, _ in self.keys}
        if len(scopes) != len(self.keys) or len({key for _, _, key, _ in self.keys}) != len(self.keys):
            raise PermissionError("trust keys must be distinct across principals and modes")

    def verify(self, envelope, principal, mode, purpose):
        if (type(envelope) is not dict or set(envelope) !=
                {"principal", "mode", "purpose", "fingerprint", "payload", "signature"}
                or (envelope["principal"], envelope["mode"], envelope["purpose"]) != (principal, mode, purpose)):
            raise PermissionError("wrong detached signature scope")
        keys = [(fingerprint, path) for m, role, fingerprint, path in self.keys
                if (m, role) == (mode, principal)]
        if len(keys) != 1 or keys[0][0] != envelope["fingerprint"]:
            raise PermissionError("signer is missing or unauthorized for this role and mode")
        fingerprint, key = keys[0]
        signature = envelope["signature"]
        if (public_fingerprint(self.openssl, key) != require_hash(fingerprint) or not isinstance(signature, str)
                or re.fullmatch(r"[a-f0-9]{128}", signature) is None):
            raise PermissionError("changed key or invalid Ed25519 signature")
        raw = _signature_input(principal, mode, purpose, envelope["payload"])
        with TemporaryDirectory() as work:
            message, detached = (Path(work) / item for item in ("message", "signature"))
            message.write_bytes(raw)
            detached.write_bytes(bytes.fromhex(signature))
            try:
                _openssl(self.openssl, ["pkeyutl", "-verify", "-rawin", "-pubin", "-inkey",
                                        str(key), "-in", str(message), "-sigfile", str(detached)])
            except subprocess.CalledProcessError as error:
                raise PermissionError("invalid Ed25519 signature") from error
        return envelope["payload"]


@dataclass(frozen=True)
class ReleaseRequest:
    study: str
    fold: int
    run: str
    mode: str
    data: str
    config: str
    schedule: str
    code: str
    runtime: str
    descriptor: str
    prerequisite: str
    stage: str = "S1"
    role: str = "reserve"
    purpose: str = "direct-pilot"

    def __post_init__(self):
        if (self.mode not in MODES or type(self.fold) is not int or self.fold not in range(5)
                or (self.stage, self.role, self.purpose) != ("S1", "reserve", "direct-pilot")
                or any(not isinstance(value, str) or re.fullmatch(r"[A-Za-z0-9_-]{1,64}", value) is None
                       for value in (self.study, self.run))):
            raise PermissionError("only a named, fold-local S1 reserve may be released")
        for value in (self.data, self.config, self.schedule, self.code, self.runtime,
                      self.descriptor, self.prerequisite):
            require_hash(value)

    @property
    def scope(self):
        return identity(asdict(self))


def verify_approvals(request, approvals, trust):
    if (type(request) is not ReleaseRequest or type(approvals) not in (tuple, list)
            or len(approvals) != (3 if request.mode == "empirical-pilot" else 2)):
        raise PermissionError("researcher and ENG must separately authorize the exact release")
    for principal, approval in zip(PRINCIPALS[:2], approvals):
        if trust.verify(approval, principal, request.mode, "S1-release") != asdict(request):
            raise PermissionError("approval differs from the release request")
    if request.mode == "empirical-pilot":
        audit = trust.verify(approvals[2], "eng", request.mode, "S1-operational-audit")
        if (set(audit) != {"study", "code", "runtime", "checks", "host", "custodian", "evidence"}
                or identity(audit) != request.prerequisite
                or (audit["study"], audit["code"], audit["runtime"]) !=
                (request.study, request.code, request.runtime)
                or audit["checks"] != {f"O{i:02}": "PASS" for i in range(1, 17)}):
            raise PermissionError("actual independent O01–O16 approval is required")
        for field in ("host", "custodian", "evidence"):
            require_hash(audit[field])



def verify_receipt(receipt, trust):
    if type(receipt) is not dict or set(receipt) != {"request", "approvals", "anchor", "consumed"}:
        raise PermissionError("missing consumed receipt")
    request = ReleaseRequest(**receipt["request"])
    verify_approvals(request, receipt["approvals"], trust)
    if trust.verify(receipt["anchor"], "anchor", request.mode, "S1-before-attach") != {"scope": request.scope}:
        raise PermissionError("independent local consume acknowledgment required")
    if trust.verify(receipt["consumed"], "custodian", request.mode, "S1-consumed") != {
        "scope": request.scope, "anchor": identity(receipt["anchor"]), "approvals": identity(receipt["approvals"]),
    }:
        raise PermissionError("invalid consumed receipt")
    return request


@dataclass
class OfflineAnchor:
    """Independent authenticated checkpoint storage. Use on separately held offline media."""

    path: Path
    signer: Signer
    trust: Trust

    @property
    def mode(self):
        return self.signer.mode

    def current(self):
        raw = self.path.read_bytes()
        checkpoint = parse(raw)
        return self.trust.verify(checkpoint, "anchor", self.signer.mode, "ledger-head")

    def initialize(self):
        self._write({"sequence": 0, "head": ZERO, "previous": ZERO}, exclusive=True)

    def advance(self, previous, sequence, head, *, consume_scope=None):
        state = self.current()
        if state["head"] != previous or state["sequence"] + 1 != sequence:
            raise PermissionError("independent anchor detects stale or rolled-back ledger")
        self._write({"sequence": sequence, "head": require_hash(head), "previous": previous})
        if consume_scope is not None:
            return self.signer.sign("S1-before-attach", {"scope": require_hash(consume_scope)})
        return None

    def _write(self, state, *, exclusive=False):
        raw = canonical(self.signer.sign("ledger-head", state))
        # The independent custodian serializes access to this removable vault.
        path = self.path if exclusive else self.path.with_suffix(".pending")
        with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o400), "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        if not exclusive:
            os.replace(path, self.path)
        fd = os.open(self.path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


@dataclass(frozen=True)
class ExternalAnchor:
    """Host adapter for independent hand-carried signed checkpoint exchange."""

    mode: str
    trust: Trust
    read_checkpoint: object
    exchange: object

    def current(self):
        return self.trust.verify(self.read_checkpoint(), "anchor", self.mode, "ledger-head")

    def advance(self, previous, sequence, head, *, consume_scope=None):
        expected = {"sequence": sequence, "head": head, "previous": previous}
        acknowledgment = self.exchange(expected, consume_scope)
        if self.current() != expected:
            raise PermissionError("missing independent checkpoint acknowledgement")
        if consume_scope is not None and self.trust.verify(
            acknowledgment, "anchor", self.mode, "S1-before-attach"
        ) != {"scope": consume_scope}:
            raise PermissionError("unauthenticated independent consume acknowledgement")
        return acknowledgment


def _sync_result_pair(directory, result_digest, manifest_bytes):
    """Match and synchronize immutable result files and their directory before the ledger."""
    from hashlib import file_digest
    import stat

    root = Path(directory)
    if root.resolve() != root.absolute():
        raise PermissionError("sealed directory may not use a symlink")
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        if os.fstat(fd).st_mode & 0o077:
            raise PermissionError("sealed directory must be private")
        for name, check in (
            ("result.json", lambda stream: file_digest(stream, "sha256").hexdigest() == result_digest),
            ("sealed.json", lambda stream: stream.read() == manifest_bytes),
        ):
            with os.fdopen(os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd), "rb") as stream:
                info = os.fstat(stream.fileno())
                if (not stat.S_ISREG(info.st_mode) or info.st_mode & 0o277 or info.st_nlink != 1
                        or not check(stream)):
                    raise PermissionError(f"unsealed or substituted output {name}")
                os.fsync(stream.fileno())
        os.fsync(fd)
        # Persist creation of the sealed directory itself.
        parent = os.open(root.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(parent)
        finally:
            os.close(parent)
    finally:
        os.close(fd)


class Ledger:
    """Host-private append-only event chain. An anchor mismatch is an irreversible stop."""

    def __init__(self, path, anchor, trust, custodian):
        if custodian.principal != "custodian" or anchor.mode != custodian.mode:
            raise PermissionError("ledger and independent anchor must share the exact custody mode")
        self.path, self.anchor, self.trust, self.signer = Path(path), anchor, trust, custodian
        if custodian.mode == "empirical-pilot" and type(anchor) is not ExternalAnchor:
            raise PermissionError("empirical custody requires independent external anchor exchange")
        self._live_authorized, self._live_consumed, self._live_launches = set(), set(), set()
        self.quarantine_path = self.path.with_suffix(".quarantine")
        self.path.touch(mode=0o600, exist_ok=True)
        if self.path.is_symlink() or self.path.stat().st_mode & 0o077:
            raise PermissionError("host ledger must be private")
        with self._transaction() as db:
            db.execute("CREATE TABLE IF NOT EXISTS events(seq INTEGER PRIMARY KEY, digest TEXT, data BLOB)")

    @contextmanager
    def _transaction(self):
        db = sqlite3.connect(self.path, isolation_level=None)
        try:
            db.execute("PRAGMA journal_mode=DELETE")
            db.execute("PRAGMA synchronous=FULL")
            db.execute("BEGIN IMMEDIATE")
            yield db
            if db.in_transaction:
                db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()

    def _events(self, db):
        events, head = [], ZERO
        for seq, stored, raw in db.execute("SELECT seq,digest,data FROM events ORDER BY seq"):
            event = parse(raw)
            if seq != len(events)+1 or stored != identity([seq, head, event]):
                raise PermissionError("host ledger chain is corrupt")
            events.append(event)
            head = stored
        anchor = self.anchor.current()
        if (anchor["sequence"], anchor["head"]) != (len(events), head):
            raise PermissionError("host ledger differs from independent anchor; stop and quarantine")
        return events, head

    def _act(self, event, check, *, consume_scope=None):
        # The external anchor moves only after SQLite commits. The SQLite write lock
        # and a process-wide filesystem lock keep anchor exchange serial across processes.
        import fcntl
        with os.fdopen(os.open(self.path.with_suffix(".lock"), os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW,
                               0o600), "r+b") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if self.quarantine_path.exists():
                raise PermissionError("ledger is quarantined")
            with self._transaction() as db:
                events, previous = self._events(db)
                check(events)
                seq = len(events)+1
                head = identity([seq, previous, event])
                db.execute("INSERT INTO events VALUES(?,?,?)", (seq, head, canonical(event)))
            return self.anchor.advance(previous, seq, head, consume_scope=consume_scope)

    def reconcile(self, witnessed_launches=()):
        with self._transaction() as db:
            events, _ = self._events(db)
        launches = {e["scope"] for e in events if e["event"] == "launch"}
        if not set(witnessed_launches) <= launches:
            raise PermissionError("unreconciled domain launch history")
        return tuple(sorted({e["scope"] for e in events if e["event"] == "consume"}
                            - {e["scope"] for e in events if e["event"] == "terminal"}))

    def precommit(self, requests, approval):
        if (len(requests) != 5 or tuple(r.fold for r in requests) != tuple(range(5))
                or len({r.study for r in requests}) != 1 or len({r.run for r in requests}) != 5
                or any(r.mode != self.signer.mode for r in requests)):
            raise PermissionError("precommit all five distinct local run identities in fold order")
        payload = [asdict(r) for r in requests]
        if self.trust.verify(approval, "researcher", self.signer.mode, "study-order") != payload:
            raise PermissionError("unapproved study order")
        def check(events):
            if events:
                raise PermissionError("study schedule already committed")
        self._act({"event": "precommit", "requests": payload, "approval": identity(approval)}, check)

    def authorize(self, request, approvals):
        verify_approvals(request, approvals, self.trust)
        if request.mode != self.signer.mode:
            raise PermissionError("ledger mode mismatch")
        def check(events):
            if (not events or events[0]["event"] != "precommit"
                    or events[0]["requests"][request.fold] != asdict(request)
                    or any(e.get("scope") == request.scope for e in events[1:])):
                raise PermissionError("uncommitted, altered or already authorized run")
        self._act({"event": "authorize", "scope": request.scope, "approvals": identity(approvals)}, check)
        self._live_authorized.add(request.scope)

    def consume_once(self, request, approvals):
        verify_approvals(request, approvals, self.trust)
        def check(events):
            local = [e for e in events if e.get("scope") == request.scope]
            terminal = [e for e in events if e["event"] == "terminal"]
            if (request.scope not in self._live_authorized
                    or local != [{"event": "authorize", "scope": request.scope, "approvals": identity(approvals)}]
                    or [e["fold"] for e in terminal] != list(range(request.fold))
                    or any(e["status"] == "STOP" for e in terminal)):
                raise PermissionError("consume denied for replay, stop, or wrong fold order")
        try:
            ack = self._act({"event": "consume", "scope": request.scope}, check, consume_scope=request.scope)
        except BaseException as error:
            self._recover_failed_consume(request, error)
            raise
        self._live_authorized.discard(request.scope)
        try:
            payload = {"scope": request.scope, "anchor": identity(ack), "approvals": identity(approvals)}
            receipt = {"request": asdict(request), "approvals": approvals, "anchor": ack,
                       "consumed": self.signer.sign("S1-consumed", payload)}
        except BaseException as error:
            self.abort(request, error)
            raise
        self._live_consumed.add(request.scope)
        return receipt

    def _local_events(self, request):
        with self._transaction() as db:
            events, _ = self._events(db)
        if not events or events[0]["requests"][request.fold] != asdict(request):
            raise PermissionError("unknown precommitted run")
        return [event for event in events if event.get("scope") == request.scope]

    def _recover_failed_consume(self, request, error):
        try:
            local = self._local_events(request)
        except BaseException as problem:
            # Unknown receipts cannot close or change a valid ledger. An
            # uncertain anchor/transaction for a known live authorization can.
            if request.scope in self._live_authorized:
                self.abort(request, error)
            return
        if [event["event"] for event in local] == ["authorize"] and request.scope not in self._live_authorized:
            self.abort(request, error)

    def abort(self, request, error=None):
        self._live_authorized.discard(request.scope)
        self._live_consumed.discard(request.scope)
        self._live_launches.discard(request.scope)
        try:
            local = self._local_events(request)
            if not any(event["event"] == "terminal" for event in local):
                self.record_terminal(request, "STOP")
        except BaseException as problem:
            if error is not None:
                error.add_note(f"Ledger closure uncertain; quarantine required: {problem}")
            try:
                fd = os.open(self.quarantine_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o400)
            except FileExistsError:
                return
            with os.fdopen(fd, "wb") as stream:
                stream.write(canonical({"scope": request.scope, "status": "QUARANTINE"}))
                stream.flush()
                os.fsync(stream.fileno())
            fd = os.open(self.quarantine_path.parent, os.O_DIRECTORY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)

    @contextmanager
    def consumed_stage(self, receipt):
        request = verify_receipt(receipt, self.trust)
        try:
            self._local_events(request)
            yield request
        except BaseException as error:
            self.abort(request, error)
            raise

    def stop_for_cleanup(self, request, descriptor):
        local = self._local_events(request)
        if (request.descriptor != identity(descriptor)
                or not any(event["event"] == "launch" and event["descriptor"] == request.descriptor
                           for event in local)
                or any(event["event"] == "terminal" and event["status"] != "STOP" for event in local)):
            raise PermissionError("cleanup requires the exact anchored failed launch")
        self.abort(request)
        if not any(event["event"] == "terminal" and event["status"] == "STOP"
                   for event in self._local_events(request)):
            raise PermissionError("cleanup requires an anchored terminal STOP")

    def _live_input(self, receipt, descriptor):
        request = verify_receipt(receipt, self.trust)
        if (request.mode != self.signer.mode or request.descriptor != identity(descriptor)
                or request.scope not in self._live_consumed):
            raise PermissionError("incorrect descriptor or expired launch authorization")
        return request

    def start_input(self, receipt, descriptor):
        request = self._live_input(receipt, descriptor)
        def check(events):
            if [e["event"] for e in events if e.get("scope") == request.scope] != ["authorize", "consume"]:
                raise PermissionError("one-use input staging denied")
        self._act({"event": "prepare-input", "scope": request.scope}, check)

    def seal_input(self, receipt, descriptor, iso_hash):
        request = self._live_input(receipt, descriptor)
        seal = self.signer.sign("S1-input-iso", {"scope": request.scope, "iso": require_hash(iso_hash)})
        def check(events):
            if [e["event"] for e in events if e.get("scope") == request.scope] != [
                "authorize", "consume", "prepare-input",
            ]:
                raise PermissionError("one-use input seal denied")
        self._act({"event": "input-sealed", "scope": request.scope, "seal": identity(seal)}, check)
        return seal

    def launch_once(self, receipt, descriptor, seal):
        request = self._live_input(receipt, descriptor)
        payload = self.trust.verify(seal, "custodian", request.mode, "S1-input-iso")
        if set(payload) != {"scope", "iso"} or payload["scope"] != request.scope:
            raise PermissionError("wrong input ISO seal")
        require_hash(payload["iso"])
        def check(events):
            local = [e for e in events if e.get("scope") == request.scope]
            if ([e["event"] for e in local] != ["authorize", "consume", "prepare-input", "input-sealed"]
                    or local[-1]["seal"] != identity(seal)):
                raise PermissionError("one-use launch denied")
        self._act({"event": "launch", "scope": request.scope, "descriptor": request.descriptor,
                   "iso": payload["iso"]}, check)
        self._live_consumed.discard(request.scope)
        self._live_launches.add(request.scope)
        return payload["iso"]

    def start_harvest(self, receipt):
        request = verify_receipt(receipt, self.trust)
        if request.scope not in self._live_launches:
            raise PermissionError("harvest requires a live launch; restart requires quarantine")
        def check(events):
            if [e["event"] for e in events if e.get("scope") == request.scope] != [
                "authorize", "consume", "prepare-input", "input-sealed", "launch",
            ]:
                raise PermissionError("one-use harvest denied")
        self._act({"event": "harvest", "scope": request.scope, "receipt": identity(receipt)}, check)
        self._live_launches.discard(request.scope)

    def record_terminal(self, request, status, result=None, *, validated=None, directory=None):
        from .s1_pilot import ValidatedPilotResult

        if status == "SEALED":
            if type(validated) is not ValidatedPilotResult or directory is None:
                raise PermissionError("sealed terminal requires verified scientific result and files")
            payload = {**validated.seal_payload, "descriptor": request.descriptor}
            if ((validated.scope, validated.config, validated.schedule, validated.reserve) !=
                    (request.scope, request.config, request.schedule, request.data)
                    or self.trust.verify(result, "custodian", request.mode, "S1-sealed-output") != payload):
                raise PermissionError("sealed result manifest does not bind this run and validated evidence")
            _sync_result_pair(directory, validated.result, canonical(result))
            result = identity(result)
        elif status != "STOP" or any(item is not None for item in (result, validated, directory)):
            raise ValueError("invalid terminal result")
        def check(events):
            if not events or events[0]["requests"][request.fold] != asdict(request):
                raise PermissionError("unknown terminal scope")
            local = [e for e in events if e.get("scope") == request.scope]
            transitions = [e["event"] for e in local]
            if ("terminal" in transitions or (status == "SEALED" and (
                    transitions != ["authorize", "consume", "prepare-input", "input-sealed", "launch", "harvest"]
                    or local[-1]["receipt"] != validated.receipt))
                    or any(e["event"] == "terminal" and e["status"] == "STOP" for e in events)):
                raise PermissionError("terminal transition requires fresh authorized result, or irreversible stop")
        self._act({"event": "terminal", "scope": request.scope, "fold": request.fold,
                   "status": status, "result": result,
                   "selected": validated.selected if status == "SEALED" else None}, check)

    def seal_study(self):
        with self._transaction() as db:
            events, _ = self._events(db)
        terminal = [e for e in events if e["event"] == "terminal"]
        if any(e["status"] == "STOP" for e in terminal):
            return {"status": "STOP", "results": []}
        if [e["fold"] for e in terminal] != list(range(5)):
            raise PermissionError("study report requires all five terminal local results")
        return {"status": "REPORT_ONLY", "results": [e["result"] for e in terminal]}


# These stages exist only in the generated demonstration. They expose no
# executable fit, disk admission, held-out read or empirical release path.
MOCK_STAGES = (
    ("manifest", "researcher"),
    ("fit", "researcher"),
    ("artifact", "custodian"),
    ("validation", "eng"),
    ("prereg", "researcher"),
    ("shift-release", "researcher"),
)


class MockLaterStages:
    """Immutable generated-only approvals, shift completion and five-fold test gate."""

    def __init__(self, ledger):
        if ledger.signer.mode != "synthetic-audit":
            raise PermissionError("future-stage demonstrations require synthetic custody")
        self.ledger = ledger

    @staticmethod
    def _fold(events, scope):
        return [event for event in events if event.get("mock_scope") == scope]

    def _snapshot(self):
        with self.ledger._transaction() as db:
            events, _ = self.ledger._events(db)
        return events

    def _append(self, event, check):
        def guarded(events):
            if any(e["event"] == "terminal" and e["status"] == "STOP" for e in events):
                raise PermissionError("aggregate terminal STOP")
            check(events)
        self.ledger._act(event, guarded)

    def bind_plan(self, request, config, schedule, plan):
        from .s1_scope import verify_schedule

        verify_schedule(config, schedule)
        if (request.mode != "synthetic-audit" or request.config != config.fingerprint
                or request.schedule != schedule.fingerprint or request.fold != schedule.outer.fold_id
                or plan not in tuple(candidate.shift for candidate in schedule.candidates)):
            raise PermissionError("mock binding requires the exact original precommitted plan")
        candidate = next(item for item in schedule.candidates if item.shift == plan)
        manifest = identity({"scope": request.scope, "schedule": schedule.fingerprint, "candidate": candidate})
        payload = {"event": "mock-plan", "mock_scope": request.scope, "fold": request.fold,
                   "plan": identity(plan), "candidate": plan.candidate, "manifest": manifest}
        def check(events):
            term = next((e for e in events if e["event"] == "terminal" and e.get("scope") == request.scope), None)
            if (not events or events[0]["requests"][request.fold] != asdict(request)
                    or term is None or term["status"] != "SEALED" or term["selected"] != plan.candidate
                    or self._fold(events, request.scope)):
                raise PermissionError("mock plan requires a sealed selected S1 candidate and unique binding")
        self._append(payload, check)
        return manifest

    def approval_payload(self, request, stage, value):
        local = self._fold(self._snapshot(), request.scope)
        if not local:
            raise PermissionError("mock plan is not bound")
        return {"scope": request.scope, "previous": identity(local[-1]), "stage": stage,
                "value": require_hash(value)}

    def authorize(self, request, stage, value, envelope):
        roles = dict(MOCK_STAGES)
        if stage not in roles:
            raise PermissionError("unknown mock approval")
        approval = self.approval_payload(request, stage, value)
        if self.ledger.trust.verify(envelope, roles[stage], request.mode, f"mock-{stage}") != approval:
            raise PermissionError("stale or substituted mock approval")
        event = {"event": f"mock-{stage}", "mock_scope": request.scope, "approval": approval,
                 "envelope": identity(envelope)}
        def check(events):
            local = self._fold(events, request.scope)
            index = len(local) - 1
            if (not 0 <= index < len(MOCK_STAGES) or MOCK_STAGES[index][0] != stage
                    or identity(local[-1]) != approval["previous"]
                    or (stage == "manifest" and value != local[0]["manifest"])
                    or (stage == "prereg" and any(e["approval"]["value"] != value
                                                  for e in events if e["event"] == "mock-prereg"))):
                raise PermissionError("missing, substituted or out-of-order mock authorization")
        self._append(event, check)
        return identity(event)

    def consume_shift(self, request):
        events = self._fold(self._snapshot(), request.scope)
        if [e["event"] for e in events] != ["mock-plan", *(f"mock-{name}" for name, _ in MOCK_STAGES)]:
            raise PermissionError("shift requires every independent approval, once")
        event = {"event": "mock-shift-consume", "mock_scope": request.scope,
                 "release": identity(events[-1]), "plan": events[0]["plan"],
                 "artifact": events[3]["approval"]["value"], "data": events[-1]["approval"]["value"]}
        def check(current):
            if self._fold(current, request.scope) != events:
                raise PermissionError("shift already consumed or approvals changed")
        self._append(event, check)
        return identity(event)

    def shift_evidence(self, request, ticket, config, schedule, plan, rows, ends, *, mean, coverage, report, b1):
        from .s1_scope import protected_mock_bind, rational

        local = self._fold(self._snapshot(), request.scope)
        if (not local or local[-1]["event"] != "mock-shift-consume" or identity(local[-1]) != ticket
                or identity(plan) != local[-1]["plan"] or request.schedule != schedule.fingerprint
                or request.config != config.fingerprint):
            raise PermissionError("mock shift evidence must use the consumed original plan")
        bound = protected_mock_bind(plan, rows, ends, config, schedule=schedule)
        if (bound["subset"] != local[-1]["data"] or type(coverage) is not bool or type(report) is not bool
                or b1 not in {"complete", "valid-reference-only", "invalid"}):
            raise PermissionError("substituted shift input or invalid generated evidence")
        return {"schema": 1, "scope": request.scope, "fold": request.fold, "ticket": ticket,
                "artifact": local[-1]["artifact"], "protected": identity(bound),
                "mean": mean, "coverage": coverage, "report": report, "b1": b1,
                "pass": rational(mean) < 0 and coverage and report and b1 != "invalid"}

    def complete_shift(self, request, ticket, config, schedule, plan, rows, ends, envelope, **observed):
        evidence = self.shift_evidence(request, ticket, config, schedule, plan, rows, ends, **observed)
        if self.ledger.trust.verify(envelope, "custodian", request.mode, "mock-shift-result") != evidence:
            raise PermissionError("missing or substituted authenticated shift evidence")
        event = {"event": "mock-shift-result", "mock_scope": request.scope, "evidence": evidence,
                 "envelope": identity(envelope)}
        def check(events):
            if identity(self._fold(events, request.scope)[-1]) != ticket:
                raise PermissionError("stale or duplicate shift completion")
        self._append(event, check)
        return identity(event)

    def seal(self):
        def required(events):
            if any(event["event"] == "mock-fivefold" for event in events):
                raise PermissionError("five-fold mock seal already committed")
            result = sorted((e for e in events if e["event"] == "mock-shift-result"),
                            key=lambda e: e["evidence"]["fold"])
            if ([e["evidence"]["fold"] for e in result] != list(range(5))
                    or not all(e["evidence"]["pass"] for e in result)):
                raise PermissionError("mock seal requires five complete passing fold results")
            return [identity(e) for e in result]
        results = required(self._snapshot())
        event = {"event": "mock-fivefold", "results": results}
        def check(events):
            if required(events) != results:
                raise PermissionError("mock fold evidence changed before seal")
        self._append(event, check)
        return identity(event)

    def consume_test(self, seal, eng, researcher):
        mode = "synthetic-audit"
        for principal, envelope in (("eng", eng), ("researcher", researcher)):
            if self.ledger.trust.verify(envelope, principal, mode, "mock-test-clearance") != {"seal": seal}:
                raise PermissionError("final clearances must bind the exact immutable five-fold seal")
        def check(events):
            seals = [e for e in events if e["event"] == "mock-fivefold"]
            if (len(seals) != 1 or identity(seals[0]) != seal
                    or any(e["event"] == "mock-test-consume" for e in events)):
                raise PermissionError("mock test clearance is stale or already consumed")
        self._append({"event": "mock-test-consume", "seal": seal, "eng": identity(eng),
                      "researcher": identity(researcher)}, check)
        return seal
