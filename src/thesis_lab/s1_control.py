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


class Ledger:
    """Host-private append-only event chain. An anchor mismatch is an irreversible stop."""

    def __init__(self, path, anchor, trust, custodian):
        if custodian.principal != "custodian" or anchor.mode != custodian.mode:
            raise PermissionError("ledger and independent anchor must share the exact custody mode")
        self.path, self.anchor, self.trust, self.signer = Path(path), anchor, trust, custodian
        if custodian.mode == "empirical-pilot" and type(anchor) is not ExternalAnchor:
            raise PermissionError("empirical custody requires independent external anchor exchange")
        self._live_consumed, self._live_launches = set(), set()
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

    def consume_once(self, request, approvals):
        verify_approvals(request, approvals, self.trust)
        def check(events):
            local = [e for e in events if e.get("scope") == request.scope]
            terminal = [e for e in events if e["event"] == "terminal"]
            if (local != [{"event": "authorize", "scope": request.scope, "approvals": identity(approvals)}]
                    or [e["fold"] for e in terminal] != list(range(request.fold))
                    or any(e["status"] == "STOP" for e in terminal)):
                raise PermissionError("consume denied for replay, stop, or wrong fold order")
        ack = self._act({"event": "consume", "scope": request.scope}, check, consume_scope=request.scope)
        payload = {"scope": request.scope, "anchor": identity(ack), "approvals": identity(approvals)}
        self._live_consumed.add(request.scope)
        return {"request": asdict(request), "approvals": approvals, "anchor": ack,
                "consumed": self.signer.sign("S1-consumed", payload)}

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

    def start_harvest(self, request):
        if request.scope not in self._live_launches:
            raise PermissionError("harvest requires a live launch; restart requires quarantine")
        def check(events):
            if [e["event"] for e in events if e.get("scope") == request.scope] != [
                "authorize", "consume", "prepare-input", "input-sealed", "launch",
            ]:
                raise PermissionError("one-use harvest denied")
        self._act({"event": "harvest", "scope": request.scope}, check)
        self._live_launches.discard(request.scope)

    def record_terminal(self, request, status, result=None):
        if status not in {"SEALED", "STOP"} or (status == "SEALED") != (result is not None):
            raise ValueError("invalid terminal result")
        if result is not None:
            require_hash(result)
        def check(events):
            if not events or events[0]["requests"][request.fold] != asdict(request):
                raise PermissionError("unknown terminal scope")
            local = [e["event"] for e in events if e.get("scope") == request.scope]
            if ("terminal" in local or (status == "SEALED" and local != ["authorize", "consume", "prepare-input",
                                                           "input-sealed", "launch", "harvest"])
                    or any(e["event"] == "terminal" and e["status"] == "STOP" for e in events)):
                raise PermissionError("terminal transition requires fresh authorized result, or irreversible stop")
        self._act({"event": "terminal", "scope": request.scope, "fold": request.fold,
                   "status": status, "result": result}, check)

    def seal_study(self):
        with self._transaction() as db:
            events, _ = self._events(db)
        terminal = [e for e in events if e["event"] == "terminal"]
        if any(e["status"] == "STOP" for e in terminal):
            return {"status": "STOP", "results": []}
        if [e["fold"] for e in terminal] != list(range(5)):
            raise PermissionError("study report requires all five terminal local results")
        return {"status": "REPORT_ONLY", "results": [e["result"] for e in terminal]}


    def consume_mock_test(self, chain, approvals):
        if self.signer.mode != "synthetic-audit":
            raise PermissionError("future-stage execution disabled")
        gate = mock_later_clearance(self.signer.mode, chain, approvals, self.trust)
        def check(events):
            terminal = [e for e in events if e["event"] == "terminal"]
            if ([e["fold"] for e in terminal] != list(range(5))
                    or any(e["status"] != "SEALED" for e in terminal)
                    or any(e["event"] == "mock-test" for e in events)):
                raise PermissionError("future mock test grant requires complete seal and no prior consume")
        self._act({"event": "mock-test", "gate": gate}, check)
        return gate


def mock_later_clearance(mode, chain, approvals, trust):
    """Demonstrate signed future-stage prerequisites using generated evidence only."""
    from .s1_scope import rational

    if mode != "synthetic-audit":
        raise PermissionError("no empirical S2/S3 execution paths")
    if set(chain) != {"manifest", "fit", "artifact", "prereg", "shift", "test"}:
        raise PermissionError("missing mock stage prerequisite")
    for key in ("manifest", "fit", "artifact", "prereg", "test"):
        require_hash(chain[key])
    shifts = chain["shift"]
    if tuple(item["fold"] for item in shifts) != tuple(range(5)) or any(
        rational(item["mean"]) >= 0 or item["coverage"] is not True or item["report"] is not True
        or item["b1"] not in {"complete", "valid-reference-only"} for item in shifts
    ):
        raise PermissionError("mock five-fold validation did not pass")
    purposes = (("researcher", "manifest-confirmation"), ("researcher", "fit-approval"),
                ("eng", "shift-clearance"), ("researcher", "shift-release"),
                ("researcher", "test-clearance"))
    if len(approvals) != len(purposes):
        raise PermissionError("separate mock approvals are mandatory")
    for signature, (principal, purpose) in zip(approvals, purposes):
        if trust.verify(signature, principal, mode, purpose) != identity(chain):
            raise PermissionError("mutated mock chain")
    return identity(chain)
