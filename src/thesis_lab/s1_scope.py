"""Approved S1 configuration, ID-only schedules and certified input boundary."""

from __future__ import annotations

import csv
from dataclasses import asdict, dataclass, fields, is_dataclass
from enum import Enum
from fractions import Fraction
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import stat

import numpy as np
import pandas as pd

from .data import COLS, OuterFold, _validate_rows, failure_cycles, outer_folds

SETTINGS_HASH = "c1b392d28520278965f39605d5de2a5a2202d4d327abc16e9b5f02954b799f62"
MODES = {"synthetic-audit": "generated", "empirical-pilot": "certified-reserve"}
PACKAGE_FILES = ("reserve.csv", "endpoints.json", "certificate.json")
ELIGIBILITY = "all-cycles-from-1-stride-1"


def canonical(value):
    """Stable UTF-8 bytes for signed manifests and exact scientific evidence."""
    def encode(item):
        if isinstance(item, Fraction):
            return {"numerator": item.numerator, "denominator": item.denominator}
        if isinstance(item, Enum):
            return item.value
        if isinstance(item, bytes):
            return item.hex()
        if is_dataclass(item):
            return asdict(item)
        if isinstance(item, (set, frozenset)):
            return sorted(item)
        raise TypeError(f"unsupported S1 evidence type {type(item).__name__}")
    return json.dumps(value, default=encode, sort_keys=True, ensure_ascii=False,
                      allow_nan=False, separators=(",", ":")).encode("utf-8")


def sha(raw):
    return sha256(raw).hexdigest()


def identity(value):
    return sha(canonical(value))


def parse(raw):
    value = json.loads(raw)
    if canonical(value) != raw:
        raise ValueError("noncanonical JSON")
    return value


def rational(value):
    if (type(value) is not dict or set(value) != {"numerator", "denominator"}
            or any(type(v) is not int for v in value.values()) or value["denominator"] <= 0):
        raise ValueError("expected canonical exact rational")
    fraction = Fraction(value["numerator"], value["denominator"])
    if fraction.numerator != value["numerator"] or fraction.denominator != value["denominator"]:
        raise ValueError("exact rational must be normalized")
    return fraction


def require_hash(value):
    if not isinstance(value, str) or re.fullmatch(r"[a-f0-9]{64}", value) is None:
        raise ValueError("expected SHA-256 identity")
    return value


def integer_ids(values):
    values = tuple(values)
    if len(set(values)) != len(values) or any(type(v) is not int or not 1 <= v < 2**32 for v in values):
        raise ValueError("persistent IDs must be unique positive uint32 integers")
    return values


def regular_file(root, name):
    """Read exactly one named regular input, with no symlink or traversal."""
    base = Path(root)
    if (not name or name in (".", "..") or Path(name).name != name
            or base.resolve() != base.absolute()):
        raise PermissionError("unsafe input path")
    path = base / name
    import os
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW), "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise PermissionError("expected a regular file")
        return stream.read()


@dataclass(frozen=True)
class PilotConfig:
    mode: str
    code: str
    runtime: str
    _settings: bytes

    def __post_init__(self):
        if self.mode not in MODES or sha(self._settings) != SETTINGS_HASH:
            raise PermissionError("explicit S1 mode and exact approved settings required")
        require_hash(self.code)
        require_hash(self.runtime)

    @property
    def settings(self):
        return json.loads(self._settings)

    @property
    def fingerprint(self):
        return identity({"schema": 1, "mode": self.mode, "settings": SETTINGS_HASH, "code": self.code,
                         "runtime": self.runtime, "interface": "s1-pilot-v1"})


@dataclass(frozen=True)
class DirectFit:
    instance: int
    training: tuple[int, ...]
    evaluation: tuple[int, ...]


@dataclass(frozen=True)
class ProtectedEvalPlan:
    fold: int
    candidate: int
    role: str
    engines: tuple[int, ...]
    assignment: tuple[int, ...]
    eligibility: str = ELIGIBILITY
    minimum_engines: int = 16
    class_breadth: str = "ceil(m/2)"


@dataclass(frozen=True)
class Candidate:
    size: int
    predictor: tuple[int, ...]
    inner: tuple[tuple[int, ...], tuple[int, ...]]
    shift: ProtectedEvalPlan
    fits: tuple[DirectFit, DirectFit]


@dataclass(frozen=True)
class CandidateSchedule:
    outer: OuterFold
    config: str
    reserve: tuple[int, ...]
    holdout: tuple[int, ...]
    pool: tuple[int, ...]
    candidates: tuple[Candidate, ...]

    @property
    def fingerprint(self):
        return identity({"schema": 1, "schedule": self})


def compile_schedule(config, outer):
    if type(config) is not PilotConfig or type(outer) is not OuterFold:
        raise TypeError("explicit pilot configuration and frozen outer fold required")
    settings = config.settings
    if np.__version__ != settings["numpy"]:
        raise RuntimeError("incorrect pinned NumPy version")
    groups = tuple(integer_ids(getattr(outer, role)) for role in ("residual", "tune", "test"))
    if (type(outer.fold_id) is not int or outer.fold_id not in settings["ordering"]["fold_ids"]
            or tuple(map(len, groups)) != (60, 20, 20)):
        raise ValueError("invalid frozen outer fold sizes or namespace")
    universe = tuple(sorted(sum(groups, ())))
    if tuple(outer_folds(universe))[outer.fold_id] != outer:
        raise ValueError("outer fold differs from frozen split")
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([42, outer.fold_id])))
    order = tuple(map(int, rng.permutation(np.array(sorted(outer.residual), dtype=np.uint32))))
    reserve, holdout, training = order[:40], order[:15], order[15:40]
    candidates = []
    for size in (40, 42, 44):
        half = size // 2
        predictor = order[:size]
        shift = tuple(sorted(order[size:]))
        protected = ProtectedEvalPlan(outer.fold_id, size, "shift", shift,
                                      tuple(index % 2 for index in range(len(shift))))
        fits = (DirectFit(0, training[:half], holdout), DirectFit(1, training[-half:], holdout))
        candidates.append(Candidate(size, predictor, (predictor[:half], predictor[half:]), protected, fits))
    return CandidateSchedule(outer, config.fingerprint, reserve, holdout, training, tuple(candidates))


def verify_schedule(config, schedule):
    if type(schedule) is not CandidateSchedule or compile_schedule(config, schedule.outer) != schedule:
        raise PermissionError("changed candidate schedule, reserve or order")
    return schedule


def load_schedule(config, raw):
    value = parse(raw)
    outer = OuterFold(**value["outer"])
    expected = compile_schedule(config, outer)
    if canonical(expected) != raw:
        raise PermissionError("schedule does not match the precommitted canonical order")
    return expected


def encode_rows(frame):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(COLS)
    for unit, cycle, *values in frame.itertuples(index=False, name=None):
        writer.writerow((unit, cycle, *map(lambda value: repr(float(value)), values)))
    return stream.getvalue().encode("ascii")


def validate_rows(rows_bytes, endpoints_bytes, engines):
    entries = parse(endpoints_bytes)
    if (type(entries) is not list or any(type(pair) is not list or len(pair) != 2 for pair in entries)
            or any(type(v) is not int or not 1 <= v < 2**32 for pair in entries for v in pair)):
        raise ValueError("invalid endpoint schema")
    ends = dict(entries)
    if tuple(ends) != tuple(sorted(engines)) or len(entries) != len(ends):
        raise PermissionError("endpoint scope does not match exact authorized engines")
    reader = csv.reader(io.StringIO(rows_bytes.decode("ascii"), newline=""), strict=True)
    if next(reader, []) != COLS:
        raise ValueError("incorrect certified CSV columns")
    items = []
    for row in reader:
        if len(row) != len(COLS):
            raise ValueError("incorrect certified CSV record length")
        items.append((int(row[0]), int(row[1]), *map(float, row[2:])))
    rows = _validate_rows(pd.DataFrame(items, columns=COLS))
    if encode_rows(rows) != rows_bytes or failure_cycles(rows).to_dict() != ends:
        raise ValueError("noncanonical rows or incomplete endpoint provenance")
    return rows, ends


def bind_reserve_scope(config, schedule, request):
    """Check the common scientific scope after the caller validates its authority."""
    if (request.mode != config.mode or request.config != config.fingerprint
            or request.schedule != schedule.fingerprint or request.runtime != config.runtime
            or request.code != config.code or request.fold != schedule.outer.fold_id):
        raise PermissionError("receipt does not bind this pilot")


@dataclass(frozen=True, init=False)
class CertifiedReservePackage:
    scope_hash: str
    header: bytes
    certificate: bytes
    rows_bytes: bytes
    endpoints_bytes: bytes

    @classmethod
    def open(cls, root, config, schedule, receipt, trust):
        from .s1_control import verify_receipt

        verify_schedule(config, schedule)
        request = verify_receipt(receipt, trust)
        bind_reserve_scope(config, schedule, request)
        certificate = regular_file(root, "certificate.json")
        header = trust.verify(parse(certificate), "custodian", config.mode, "reserve-certificate")
        if (set(header) != {"schema", "scope", "source", "rows", "endpoints"}
                or header["schema"] != 1 or header["scope"] != request.scope
                or header["source"] != MODES[config.mode]):
            raise PermissionError("wrong certificate purpose, scope or source")
        if identity([require_hash(header["rows"]), require_hash(header["endpoints"])]) != request.data:
            raise PermissionError("reserve payload differs from the authorization")
        if set(entry.name for entry in Path(root).iterdir()) != set(PACKAGE_FILES):
            raise PermissionError("unexpected certified package inventory")
        rows = regular_file(root, "reserve.csv")
        ends = regular_file(root, "endpoints.json")
        if (sha(rows), sha(ends)) != (header["rows"], header["endpoints"]):
            raise PermissionError("certificate payload was changed")
        validate_rows(rows, ends, schedule.reserve)
        value = object.__new__(cls)
        for key, item in zip(fields(cls), (request.scope, canonical(header), certificate, rows, ends)):
            object.__setattr__(value, key.name, item)
        return value

    def local_rows(self, request, schedule):
        if self.scope_hash != request.scope or identity([sha(self.rows_bytes), sha(self.endpoints_bytes)]) != request.data:
            raise PermissionError("unbound reserve package")
        return validate_rows(self.rows_bytes, self.endpoints_bytes, schedule.reserve)


def protected_mock_bind(plan, row_bytes, endpoints_bytes, config, *, schedule):
    """Generated future-stage interface demonstration with no empirical implementation."""
    if config.mode != "synthetic-audit" or type(plan) is not ProtectedEvalPlan:
        raise PermissionError("future protected binding is synthetic only")
    verify_schedule(config, schedule)
    original = next((candidate.shift for candidate in schedule.candidates if candidate.size == plan.candidate), None)
    if plan != original:
        raise PermissionError("protected plan differs from the original schedule")
    if (plan.role != "shift" or plan.eligibility != ELIGIBILITY
            or plan.minimum_engines != 16 or plan.class_breadth != "ceil(m/2)"
            or len(integer_ids(plan.engines)) != 60 - plan.candidate
            or plan.candidate not in (40, 42, 44)
            or plan.assignment != tuple(index % 2 for index in range(len(plan.engines)))):
        raise ValueError("invalid frozen protected evaluation plan")
    rows, _ = validate_rows(row_bytes, endpoints_bytes, plan.engines)
    keys = tuple(rows[["unit", "cycle"]].itertuples(index=False, name=None))
    return {"plan": identity(plan), "subset": identity([sha(row_bytes), sha(endpoints_bytes)]),
            "keys": keys}
