"""S1-only records and a local one-use journal for the trusted-operator route."""

from __future__ import annotations

from dataclasses import asdict, dataclass, fields
import fcntl
import os
from pathlib import Path
import re
import sqlite3
import stat
from threading import RLock

from .s1_control import ReleaseRequest
from .s1_pilot import _check_science_header, _science
from .s1_scope import (
    MODES, bind_reserve_scope, canonical, identity, parse, regular_file,
    require_hash, sha, validate_rows, verify_schedule,
)

AUTHORITY = "trusted-researcher"
REVIEWER = "independent-reviewer"
RESULT = "s1-c-result-v1"
CHECKS = ("G1", "G2", "G3", "G4")
TARGET_CHECKS = (*CHECKS, "T1", "T2", "T3")
PACKAGE_FILES = {"header.json", "reserve.csv", "endpoints.json"}
ZERO = "0"*64


def exact_fields(value, names):
    if type(value) is not dict or set(value) != set(names.split()):
        raise ValueError(f"expected exactly these record fields: {names}")
    return value


def request_from_mapping(value):
    expected = {field.name for field in fields(ReleaseRequest)}
    if type(value) is not dict or set(value) != expected:
        raise ValueError("complete S1 reserve request required")
    return ReleaseRequest(**value)


def version(value, schema, authority=AUTHORITY):
    if (value["schema"], value["authority"]) != (schema, authority):
        raise PermissionError("wrong Architecture C schema or authority")


@dataclass(frozen=True)
class TrustedRegistry:
    study: str
    mode: str
    target: str
    protocol: str
    requests: tuple[ReleaseRequest, ...]
    schema: str = "s1-c-registry-v1"
    authority: str = AUTHORITY

    def __post_init__(self):
        if (self.schema != "s1-c-registry-v1" or self.authority != AUTHORITY
                or self.mode not in MODES or type(self.requests) is not tuple
                or any(type(request) is not ReleaseRequest for request in self.requests)
                or tuple(request.fold for request in self.requests) != tuple(range(5))
                or len({r.run for r in self.requests}) != 5
                or len({r.descriptor for r in self.requests}) != 5
                or len({r.schedule for r in self.requests}) != 5
                or len({(r.code, r.runtime, r.config) for r in self.requests}) != 1
                or any((r.study, r.mode, r.prerequisite) != (self.study, self.mode, self.protocol)
                       for r in self.requests)):
            raise PermissionError("registry must fix five distinct ordered local requests and one authority")
        require_hash(self.target)
        require_hash(self.protocol)

    @property
    def fingerprint(self):
        return identity(self)

    @classmethod
    def from_mapping(cls, value):
        value = exact_fields(value, "schema authority study mode target protocol requests")
        if type(value["requests"]) is not list:
            raise ValueError("ordered request list required")
        return cls(**{**value, "requests": tuple(map(request_from_mapping, value["requests"]))})


@dataclass(frozen=True)
class TrustedRelease:
    request: ReleaseRequest
    researcher_decision: str
    reviewer_decision: str
    registry: str
    schema: str = "s1-c-release-v1"
    authority: str = AUTHORITY

    def __post_init__(self):
        if (self.schema != "s1-c-release-v1" or self.authority != AUTHORITY
                or type(self.request) is not ReleaseRequest):
            raise PermissionError("explicit S1 trusted release required")
        for value in (self.researcher_decision, self.reviewer_decision, self.registry):
            require_hash(value)

    @property
    def fingerprint(self):
        return identity(self)

    @classmethod
    def from_mapping(cls, value):
        value = exact_fields(value, "schema authority request researcher_decision reviewer_decision registry")
        return cls(**{**value, "request": request_from_mapping(value["request"])})


@dataclass(frozen=True)
class Consumed:
    request: ReleaseRequest
    release: str
    scope: str
    consume: str
    schema: str = "s1-c-consumed-v1"
    authority: str = AUTHORITY

    def __post_init__(self):
        if (self.schema != "s1-c-consumed-v1" or self.authority != AUTHORITY
                or type(self.request) is not ReleaseRequest or self.scope != self.request.scope
                or self.consume != identity((self.schema, self.scope, require_hash(self.release)))):
            raise PermissionError("invalid consumed projection")

    @classmethod
    def for_release(cls, release):
        scope = release.request.scope
        return cls(release.request, release.fingerprint, scope,
                   identity(("s1-c-consumed-v1", scope, release.fingerprint)))

    @classmethod
    def from_mapping(cls, value):
        value = exact_fields(value, "schema authority request release scope consume")
        return cls(**{**value, "request": request_from_mapping(value["request"])})

    def verify_release(self, release):
        if type(release) is not TrustedRelease or self != self.for_release(release):
            raise PermissionError("projected consume differs from local release")

    @property
    def fingerprint(self):
        return identity(self)


def check_evidence(registry, evidence):
    """Resolve and check each approval against supplied canonical local records."""
    target, protocol, reviewer, researcher = (
        exact_fields(evidence, "target protocol reviewer researcher")[key]
        for key in ("target", "protocol", "reviewer", "researcher")
    )
    request = registry.requests[0]
    empirical = registry.mode == "empirical-pilot"
    kind = "empirical" if empirical else "generated"
    exact_fields(target, "schema kind code runtime platform")
    if (target["schema"], target["kind"], target["code"], target["runtime"]) != (
        "s1-c-target-v1", kind, request.code, request.runtime,
    ) or identity(target) != registry.target:
        raise PermissionError("approval target or runtime does not match the registry")
    require_hash(target["platform"])
    exact_fields(protocol, "schema authority study mode purpose protocol_record custody_record")
    version(protocol, "s1-c-protocol-v1")
    if ((protocol["study"], protocol["mode"], protocol["purpose"]) != (registry.study, registry.mode, kind)
            or identity(protocol) != registry.protocol):
        raise PermissionError("protocol does not bind this batch and authority")
    for record in ("protocol_record", "custody_record"):
        value = exact_fields(protocol[record], "schema study kind status reference")
        if ((value["schema"], value["study"], value["kind"], value["status"])
                != (f"s1-c-{record.replace('_', '-')}-v1", registry.study, kind, "APPROVED")
                or not isinstance(value["reference"], str) or not value["reference"].strip()):
            raise PermissionError("exact approved local protocol and custody evidence required")
    exact_fields(reviewer, "schema authority name registry target code runtime kind status checks evidence")
    version(reviewer, "s1-c-review-v1", REVIEWER)
    if ((reviewer["registry"], reviewer["target"], reviewer["code"], reviewer["runtime"], reviewer["kind"],
         reviewer["status"]) != (registry.fingerprint, registry.target, request.code, request.runtime, kind, "PASS")
            or reviewer["checks"] != list(TARGET_CHECKS if empirical else CHECKS)):
        raise PermissionError("exact independent review evidence for this authority is required")
    review_artifact = exact_fields(reviewer["evidence"], "schema kind target reference")
    if (review_artifact["schema"], review_artifact["kind"], review_artifact["target"]) != (
        "s1-c-review-evidence-v1", kind, registry.target,
    ) or not isinstance(review_artifact["reference"], str) or not review_artifact["reference"].strip():
        raise PermissionError("exact local review record required")
    exact_fields(researcher, "schema authority name registry target reviewer protocol kind status reference")
    version(researcher, "s1-c-decision-v1")
    if (researcher["registry"], researcher["target"], researcher["reviewer"], researcher["protocol"],
        researcher["kind"], researcher["status"]) != (
        registry.fingerprint, registry.target, identity(reviewer), registry.protocol, kind, "APPROVED",
    ):
        raise PermissionError("exact researcher batch decision required")
    for value in (reviewer["name"], researcher["name"], researcher["reference"]):
        if not isinstance(value, str) or not value.strip():
            raise PermissionError("named approval records and accountable references required")
    if reviewer["name"].strip().casefold() == researcher["name"].strip().casefold():
        raise PermissionError("researcher approval and independent review require different principals")
    return identity(researcher), identity(reviewer)


@dataclass(frozen=True, init=False)
class TrustedReserve:
    scope_hash: str
    header: bytes
    rows_bytes: bytes
    endpoints_bytes: bytes

    @classmethod
    def open(cls, root, config, schedule, consumed):
        if type(consumed) is not Consumed:
            raise PermissionError("explicit trusted consumed record required")
        request = consumed.request
        verify_schedule(config, schedule)
        bind_reserve_scope(config, schedule, request)
        raw = regular_file(root, "header.json")
        header = exact_fields(parse(raw), "schema authority scope source rows endpoints")
        version(header, "s1-c-reserve-v1")
        if ((header["scope"], header["source"]) != (request.scope, MODES[request.mode])
                or identity([require_hash(header["rows"]), require_hash(header["endpoints"])]) != request.data):
            raise PermissionError("wrong local payload or source authority")
        if {entry.name for entry in Path(root).iterdir()} != PACKAGE_FILES:
            raise PermissionError("unexpected trusted reserve package inventory")
        rows = regular_file(root, "reserve.csv")
        ends = regular_file(root, "endpoints.json")
        if (sha(rows), sha(ends)) != (header["rows"], header["endpoints"]):
            raise PermissionError("trusted reserve payload was changed")
        validate_rows(rows, ends, schedule.reserve)
        value = object.__new__(cls)
        for field, item in zip(fields(value), (request.scope, raw, rows, ends)):
            object.__setattr__(value, field.name, item)
        return value

    def local_rows(self, request, schedule):
        if self.scope_hash != request.scope or identity([sha(self.rows_bytes), sha(self.endpoints_bytes)]) != request.data:
            raise PermissionError("unbound trusted reserve")
        return validate_rows(self.rows_bytes, self.endpoints_bytes, schedule.reserve)


def _trusted_science(config, schedule, reserve, consumed, *, supplied=None):
    if type(consumed) is not Consumed or type(reserve) is not TrustedReserve:
        raise PermissionError("explicit Architecture C records required")
    verify_schedule(config, schedule)
    bind_reserve_scope(config, schedule, consumed.request)
    return _science(config, schedule, consumed.request, reserve, supplied=supplied)


def _result_envelope(consumed, science):
    return {"schema": RESULT, "authority": AUTHORITY, "scope": consumed.scope,
            "consumed": consumed.fingerprint, "scientific_hash": identity(science), "science": science}


def run_trusted_pilot(config, schedule, reserve, consumed):
    return canonical(_result_envelope(consumed, _trusted_science(config, schedule, reserve, consumed)))


@dataclass(frozen=True, init=False)
class ValidatedTrustedResult:
    scope: str
    consumed: str
    descriptor: str
    config: str
    schedule: str
    reserve: str
    result: str
    scientific: str
    selected: int | None

    @property
    def manifest(self):
        return {"schema": "s1-c-seal-v1", "authority": AUTHORITY, **asdict(self)}


def validate_trusted_result(raw, config, schedule, reserve, consumed):
    result = exact_fields(parse(raw), "schema authority scope consumed scientific_hash science")
    version(result, RESULT)
    if (type(consumed) is not Consumed or (result["scope"], result["consumed"]) !=
            (consumed.scope, consumed.fingerprint)):
        raise PermissionError("result differs from the consumed trusted scope")
    request = consumed.request
    science = result["science"]
    _check_science_header(science, config, schedule, request.data)
    try:
        rebuilt = _trusted_science(config, schedule, reserve, consumed, supplied=science)
    except (KeyError, TypeError, IndexError, OverflowError) as error:
        raise ValueError("malformed trusted pilot evidence") from error
    if canonical(_result_envelope(consumed, rebuilt)) != raw:
        raise ValueError("result differs from rebuilt local scientific evidence")
    valid = object.__new__(ValidatedTrustedResult)
    for field, item in zip(fields(valid), (request.scope, consumed.fingerprint, request.descriptor,
                          request.config, request.schedule, request.data, sha(raw),
                          result["scientific_hash"], science["selected"])):
        object.__setattr__(valid, field.name, item)
    return valid


def sync_directory(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def write_private(path, raw, *, mode=0o400):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, mode)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())


class TrustedLedger:
    """Exclusive host journal. A process exit cannot transfer a live capability."""

    def __init__(self, path):
        self.path = Path(path)
        self.claims = self.path.with_suffix(".claims")
        self.lock_path = self.path.with_suffix(".lock")
        self._mutex = RLock()
        self._lock = None
        self._live = None
        self._authorized = set()

    def __enter__(self):
        root = self.path.parent
        if (self.path.suffix != ".sqlite" or not self.path.is_absolute() or root.resolve() != root
                or root.stat().st_mode & 0o077):
            raise PermissionError("ledger must be in an exact private host directory")
        fd = os.open(self.lock_path, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
        try:
            if not stat.S_ISREG(os.fstat(fd).st_mode) or os.fstat(fd).st_mode & 0o077:
                raise PermissionError("ledger admission lock must be private")
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self._lock = fd
            if self.path.is_symlink() or self.claims.is_symlink() or self.path.exists() != self.claims.exists():
                raise PermissionError("unknown or partly restored ledger; quarantine the study")
            if self.path.exists():
                if self.path.stat().st_mode & 0o077 or self.claims.stat().st_mode & 0o077:
                    raise PermissionError("ledger and claim markers must be private")
                self._recover()
            return self
        except BaseException:
            self._lock = None
            os.close(fd)
            raise

    def __exit__(self, *_):
        try:
            if self._live is not None:
                self.quarantine(self._live.scope, "controller-interrupted")
        finally:
            os.close(self._lock)
            self._lock = None
            self._live = None
            self._authorized.clear()

    def _need_lock(self):
        if self._lock is None:
            raise PermissionError("exclusive host admission context required")

    def _connect(self):
        self._need_lock()
        if not self.path.is_file() or self.path.is_symlink():
            raise PermissionError("local ledger is absent or not a regular file")
        db = sqlite3.connect(f"{self.path.as_uri()}?mode=rw", uri=True, isolation_level=None)
        db.execute("PRAGMA journal_mode=DELETE")
        db.execute("PRAGMA synchronous=FULL")
        return db

    @staticmethod
    def _events(db):
        events, previous = [], ZERO
        for seq, digest, raw in db.execute("SELECT seq,digest,data FROM events ORDER BY seq"):
            event = parse(raw)
            if seq != len(events)+1 or digest != identity((seq, previous, event)):
                raise PermissionError("invalid logical journal; quarantine the study")
            events.append(event)
            previous = digest
        return events, previous

    def _read(self):
        with self._mutex:
            db = self._connect()
            try:
                events, _ = self._events(db)
                if not events or events[0]["event"] != "precommit":
                    raise PermissionError("no committed study registry")
                return events
            finally:
                db.close()

    def _append(self, event, check):
        with self._mutex:
            db = self._connect()
            try:
                db.execute("BEGIN IMMEDIATE")
                events, previous = self._events(db)
                check(events)
                seq = len(events)+1
                db.execute("INSERT INTO events VALUES(?,?,?)",
                           (seq, identity((seq, previous, event)), canonical(event)))
                db.commit()
            finally:
                db.close()

    def precommit(self, registry, evidence):
        self._need_lock()
        if type(registry) is not TrustedRegistry:
            raise TypeError("explicit trusted registry required")
        check_evidence(registry, evidence)
        if self.path.exists() or self.claims.exists():
            raise PermissionError("a registry cannot be replaced or restored")
        self.claims.mkdir(mode=0o700)
        write_private(self.claims / "registry", canonical(registry.fingerprint))
        fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW, 0o600)
        os.close(fd)
        sync_directory(self.claims)
        sync_directory(self.path.parent)
        db = self._connect()
        try:
            db.execute("CREATE TABLE events(seq INTEGER PRIMARY KEY,digest TEXT UNIQUE NOT NULL,data BLOB NOT NULL)")
        finally:
            db.close()
        self._append({"event": "precommit", "registry": asdict(registry), "evidence": evidence},
                     lambda events: None)

    @staticmethod
    def _registry(events):
        if not events or events[0]["event"] != "precommit":
            raise PermissionError("no committed registry")
        return TrustedRegistry.from_mapping(events[0]["registry"])

    @staticmethod
    def _local(events, scope):
        return [event for event in events if event.get("scope") == scope]

    @staticmethod
    def _open_batch(events):
        if any(event["event"] in {"quarantine", "close"} for event in events):
            raise PermissionError("terminal batch cannot admit further execution")

    def _recover(self):
        events = self._read()
        registry = self._registry(events)
        check_evidence(registry, events[0]["evidence"])
        if parse(regular_file(self.claims, "registry")) != registry.fingerprint:
            raise PermissionError("registry identity and host journal differ; quarantine the study")
        known = {request.scope for request in registry.requests}
        markers = {name.name for name in self.claims.iterdir()} - {"registry"}
        consumed = {e["scope"] for e in events if e["event"] == "consume"}
        terminal = {e["scope"] for e in events if e["event"] in {"sealed", "quarantine"}}
        if not markers <= known or (terminal & consumed) - markers:
            raise PermissionError("journal claim history differs; quarantine the study")
        for event in (e for e in events if e["event"] == "consume" and e["scope"] in markers):
            if parse(regular_file(self.claims, event["scope"])) != event["consumed"]:
                raise PermissionError("local consumed marker differs; quarantine the study")
        for scope in sorted((markers | consumed) - terminal):
            self.quarantine(scope, "restart-or-uncertain-consumption")

    def verify_precommit(self, registry, evidence):
        current = self._read()[0]
        if (type(registry) is not TrustedRegistry or self._registry([current]) != registry
                or canonical(current["evidence"]) != canonical(evidence)):
            raise PermissionError("supplied registry or approvals differ from the host ledger")

    def launch_recorded(self, scope, descriptor):
        return any(e["event"] == "launch" and e["descriptor"] == descriptor
                   for e in self._local(self._read(), scope))

    def release_for(self, fold):
        events = self._read()
        registry = self._registry(events)
        researcher, reviewer = check_evidence(registry, events[0]["evidence"])
        if type(fold) is not int or fold not in range(5):
            raise ValueError("invalid fold")
        return TrustedRelease(registry.requests[fold], researcher, reviewer, registry.fingerprint)

    def authorize(self, release):
        if type(release) is not TrustedRelease or release != self.release_for(release.request.fold):
            raise PermissionError("release does not match exact precommitted authority")
        request = release.request
        def check(events):
            self._open_batch(events)
            if (self._local(events, request.scope)
                    or [e["fold"] for e in events if e["event"] == "sealed"] != list(range(request.fold))):
                raise PermissionError("wrong fold order or duplicate authorization")
        self._append({"event": "authorize", "scope": request.scope, "release": release.fingerprint}, check)
        self._authorized.add(request.scope)

    def consume_once(self, release):
        with self._mutex:
            if type(release) is not TrustedRelease or release != self.release_for(release.request.fold):
                raise PermissionError("wrong trusted release")
            consumed = Consumed.for_release(release)
            def check(events):
                self._open_batch(events)
                if (consumed.scope not in self._authorized or self._live is not None
                        or self._local(events, consumed.scope) != [
                    {"event": "authorize", "scope": consumed.scope, "release": release.fingerprint}
                ] or [e["fold"] for e in events if e["event"] == "sealed"] != list(range(release.request.fold))):
                    raise PermissionError("scope is unavailable for one-use consume")
            check(self._read())
            # The local marker can only stop a run. SQLite is the sole source of
            # positive permission; the marker also catches a DB-only stale copy.
            claim = self.claims / consumed.scope
            try:
                write_private(claim, canonical(consumed.fingerprint))
                sync_directory(self.claims)
                self._append({"event": "consume", "scope": consumed.scope,
                              "consumed": consumed.fingerprint}, check)
            except BaseException:
                if claim.exists():
                    self.quarantine(consumed.scope, "uncertain-consume")
                raise
            self._authorized.discard(consumed.scope)
            self._live = consumed
            return consumed

    def require_live(self, consumed, *, phase):
        if type(consumed) is not Consumed or self._live != consumed:
            raise PermissionError("no exact live one-use capability")
        events = self._read()
        self._open_batch(events)
        local = self._local(events, consumed.scope)
        if not local or local[-1]["event"] != phase:
            raise PermissionError("trusted execution is outside the authorized phase")

    def _transition(self, consumed, expected, event):
        if type(consumed) is not Consumed or self._live != consumed:
            raise PermissionError("no exact live one-use capability")
        def check(events):
            self._open_batch(events)
            local = self._local(events, consumed.scope)
            if [entry["event"] for entry in local] != expected:
                raise PermissionError("invalid, duplicate or interrupted phase")
            return local
        self._append({"scope": consumed.scope, **event}, check)

    def seal_input(self, consumed, iso_hash):
        self._transition(consumed, ["authorize", "consume"], {"event": "input-sealed", "iso": require_hash(iso_hash)})

    def launch_once(self, consumed, descriptor, iso_hash):
        if (type(consumed) is not Consumed or self._live != consumed
                or identity(descriptor) != consumed.request.descriptor):
            raise PermissionError("launch does not match the exact live descriptor")
        local = self._local(self._read(), consumed.scope)
        if not local or local[-1].get("iso") != require_hash(iso_hash):
            raise PermissionError("launch input differs from sealed ISO")
        self._transition(consumed, ["authorize", "consume", "input-sealed"],
                         {"event": "launch", "descriptor": descriptor, "iso": iso_hash})

    def seal_result(self, consumed, validated, manifest):
        with self._mutex:
            if type(consumed) is not Consumed or self._live != consumed or type(validated) is not ValidatedTrustedResult:
                raise PermissionError("live run and rebuilt trusted result required")
            request = consumed.request
            if ((validated.scope, validated.consumed, validated.descriptor, validated.config,
                 validated.schedule, validated.reserve) != (request.scope, consumed.fingerprint,
                 request.descriptor, request.config, request.schedule, request.data)
                    or canonical(manifest) != canonical(validated.manifest)):
                raise PermissionError("seal is foreign or differs from validated local evidence")
            local = self._local(self._read(), consumed.scope)
            if not local or local[-1]["event"] != "launch":
                raise PermissionError("seal requires exactly one launch")
            destination = Path(local[-1]["descriptor"]["sealed"])
            if (destination.stat().st_mode & 0o077 or {p.name for p in destination.iterdir()} != {
                "result.json", "sealed.json",
            } or sha(regular_file(destination, "result.json")) != validated.result
                    or regular_file(destination, "sealed.json") != canonical(manifest)):
                raise PermissionError("durable result files do not match the validated manifest")
            for name in ("result.json", "sealed.json"):
                with os.fdopen(os.open(destination / name, os.O_RDONLY | os.O_NOFOLLOW), "rb") as stream:
                    info = os.fstat(stream.fileno())
                    if not stat.S_ISREG(info.st_mode) or info.st_mode & 0o277 or info.st_nlink != 1:
                        raise PermissionError("result files must be immutable and private")
                    os.fsync(stream.fileno())
            sync_directory(destination)
            sync_directory(destination.parent)
            self._transition(consumed, ["authorize", "consume", "input-sealed", "launch"],
                             {"event": "sealed", "fold": request.fold, "manifest": identity(manifest)})
            self._live = None

    def abort_before_consume(self, fold, registry_digest, scope):
        """Stop the exact next fold without authorizing or consuming it."""
        with self._mutex:
            events = self._read()
            registry = self._registry(events)
            self._open_batch(events)
            release = self.release_for(fold)
            if (registry.fingerprint != require_hash(registry_digest)
                    or release.request.scope != require_hash(scope)):
                raise PermissionError("abort does not identify the exact precommitted registry and scope")
            local = self._local(events, scope)
            authorization = {"event": "authorize", "scope": scope, "release": release.fingerprint}
            if (self._live is not None
                    or [e["fold"] for e in events if e["event"] == "sealed"] != list(range(fold))
                    or local not in ([], [authorization])
                    or (self.claims / scope).exists()):
                raise PermissionError("abort requires the next fold in a known pre-consume state")
            self.quarantine(scope, "preconsume-technical-stop")
            self._authorized.discard(scope)

    def has_preconsume_abort(self):
        events = self._read()
        sealed = {e["scope"] for e in events if e["event"] == "sealed"}
        return (any(e["event"] == "quarantine" and e["reason"] == "preconsume-technical-stop"
                    for e in events)
                and all(e["scope"] in sealed for e in events if e["event"] in {"consume", "launch"}))

    def quarantine(self, scope, reason):
        with self._mutex:
            if re.fullmatch(r"[a-z0-9-]{1,60}", reason) is None:
                raise ValueError("use a bounded technical quarantine reason")
            events = self._read()
            registry = self._registry(events)
            local = self._local(events, scope)
            if any(e["event"] == "close" for e in events):
                raise PermissionError("operator cannot change terminal batch history")
            if scope not in {r.scope for r in registry.requests}:
                raise PermissionError("unknown quarantine scope")
            if any(e["event"] == "sealed" for e in local):
                raise PermissionError("sealed result is terminal")
            if not any(e["event"] == "quarantine" for e in local):
                self._append({"event": "quarantine", "scope": scope, "reason": reason}, lambda _: None)
            if self._live is not None and self._live.scope == scope:
                self._live = None

    def close_batch(self):
        with self._mutex:
            events = self._read()
            if self._live is not None or any(e["event"] == "close" for e in events):
                raise PermissionError("batch remains open or was already closed")
            registry = self._registry(events)
            completed = {e["scope"]: e["manifest"] for e in events if e["event"] == "sealed"}
            stopped = {e["scope"] for e in events if e["event"] == "quarantine"}
            if not stopped and len(completed) != 5:
                raise PermissionError("no terminal batch disposition")
            summary = [{"fold": r.fold, "status": "SEALED" if r.scope in completed else
                        "STOP" if r.scope in stopped else "NOT_ATTEMPTED",
                        "manifest": completed.get(r.scope)} for r in registry.requests]
            self._append({"event": "close", "summary": summary}, lambda _: None)
            return tuple(summary)
