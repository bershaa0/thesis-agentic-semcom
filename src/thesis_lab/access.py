"""S0 configuration and fold-local capabilities for generated fixtures."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, fields, is_dataclass
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from hashlib import sha256
import json
from numbers import Integral, Real
from pathlib import Path
import sqlite3

import pandas as pd

from .data import COLS, RoleManifest, RunToFailureData

NORMATIVE_PIN = "09f81a6b2ad320ec99b3a8c07246a579554eb4c7"
CODE_PIN = "6a7261ba168e8114d3c5ce92a3225ccca96fac95"


def exact(value) -> Fraction:
    """Parse decimal settings exactly, or preserve a float's represented value."""
    try:
        if isinstance(value, str):
            return Fraction(Decimal(value))
        if isinstance(value, bool):
            raise ValueError("booleans are not scores or settings")
        if isinstance(value, Integral):
            return Fraction(int(value))
        if isinstance(value, Fraction):
            return value
        if isinstance(value, Real):
            return Fraction(*value.as_integer_ratio())
    except (ValueError, OverflowError, ZeroDivisionError, InvalidOperation, AttributeError) as error:
        raise ValueError("expected finite rational input") from error
    raise ValueError("expected finite rational input")


def mean(values) -> Fraction:
    values = tuple(values)
    if not values:
        raise ValueError("zero denominator")
    return sum(map(exact, values), Fraction()) / len(values)


def digest(value) -> str:
    def encode(item):
        if isinstance(item, Fraction):
            return {"numerator": item.numerator, "denominator": item.denominator}
        raise TypeError(f"unsupported fingerprint value {type(item).__name__}")
    raw = json.dumps(value, default=encode, sort_keys=True, allow_nan=False, separators=(",", ":"))
    return sha256(raw.encode()).hexdigest()


def evidence_digest(value) -> str:
    """Canonical identity for typed execution evidence with non-string keys."""
    def canonical(item):
        if is_dataclass(item):
            return (type(item).__name__, [(field.name, canonical(getattr(item, field.name)))
                                         for field in fields(item)])
        if isinstance(item, Mapping):
            entries = [(canonical(key), canonical(val)) for key, val in item.items()]
            return ("mapping", sorted(entries, key=lambda pair: digest(pair[0])))
        if isinstance(item, (set, frozenset)):
            return ("set", sorted(map(canonical, item), key=digest))
        if isinstance(item, (tuple, list)):
            return tuple(map(canonical, item))
        if isinstance(item, bytes):
            return ("bytes", item.hex())
        return item
    return digest(canonical(value))


def losses(values):
    from .scoring import Outcome

    if set(values) != set(Outcome):
        raise ValueError("loss requires every outcome")
    result = {key: exact(values[key]) for key in Outcome}
    if result[Outcome.TIMELY] != 0 or any(result[key] <= 0 for key in Outcome if key is not Outcome.TIMELY):
        raise ValueError("timely loss must be zero and other losses strictly positive")
    return result


@dataclass(frozen=True)
class SyntheticConfig:
    fixture: str
    settings_hash: str

    def __post_init__(self):
        if not isinstance(self.fixture, str) or not self.fixture.isidentifier() or (
            self.settings_hash != digest({
                "mode": "synthetic", "source_kind": "generated", "fixture": self.fixture,
                "normative": NORMATIVE_PIN, "base": CODE_PIN, "empirical": None,
                "optional_intervals": False,
            })
        ):
            raise ValueError("invalid generated fixture configuration hash")

    @classmethod
    def from_mapping(cls, config):
        keys = {"mode", "source_kind", "fixture", "normative", "base", "empirical", "optional_intervals"}
        if (
            set(config) != keys or config["mode"] != "synthetic" or config["source_kind"] != "generated"
            or config["normative"] != NORMATIVE_PIN or config["base"] != CODE_PIN
            or config["empirical"] is not None or config["optional_intervals"] is not False
            or not isinstance(config["fixture"], str) or not config["fixture"].isidentifier()
        ):
            raise ValueError("S0 requires explicit generated fixtures and inactive empirical/interval settings")
        return cls(config["fixture"], digest(config))


@dataclass(frozen=True)
class LocalManifest:
    roles: RoleManifest
    reserve: tuple[int, ...]
    excluded: tuple[int, ...]
    config: SyntheticConfig

    def __post_init__(self):
        if (
            not isinstance(self.config, SyntheticConfig) or type(self.reserve) is not tuple
            or type(self.excluded) is not tuple or len(set(self.reserve)) != len(self.reserve)
            or not set(self.reserve) <= set(self.roles.pred)
            or set(self.excluded) & (set(self.roles.pred) | set(self.roles.shift))
        ):
            raise ValueError("invalid authorised fold-local reserve or exclusions")

    @property
    def fingerprint(self):
        return digest((self.roles.fingerprint, sorted(self.reserve), sorted(self.excluded),
                       self.config.settings_hash))

    def ids(self, role):
        roles = {"pred": self.roles.pred, "shift": self.roles.shift,
                 "tune": self.roles.outer.tune, "test": self.roles.outer.test,
                 "reserve": self.reserve}
        if role not in roles:
            raise PermissionError("unknown fold-local role")
        return roles[role]

    def subset_binding(self, role):
        if role == "reserve":
            # Every candidate in the same search uses one common reserve source.
            return digest((vars(self.roles.outer), self.reserve, self.excluded, self.config.settings_hash))
        return self.fingerprint


@dataclass(frozen=True)
class CertifiedSubset:
    """Only immutable, generated in-memory rows enter this S0 interface."""
    manifest_hash: str
    fold: int
    role: str
    records: tuple[tuple, ...]
    endpoints: tuple[tuple[int, int], ...]
    fingerprint: str

    @classmethod
    def generated(cls, manifest, role, records, endpoints):
        if not isinstance(manifest, LocalManifest):
            raise PermissionError("local manifest required")
        records = tuple(tuple(row) for row in records)
        endpoints = tuple(sorted(endpoints.items()))
        if {unit for unit, _ in endpoints} != set(manifest.ids(role)):
            raise PermissionError("subset must contain exactly the local role")
        records = tuple(sorted(records, key=lambda row: row[:2]))
        RunToFailureData.from_synthetic(pd.DataFrame(records, columns=COLS),
                                       failure_endpoints=dict(endpoints))
        binding = manifest.subset_binding(role)
        return cls(binding, manifest.roles.outer.fold_id, role, records, endpoints,
                   digest((binding, role, records, endpoints)))

    def verify_header(self, manifest: LocalManifest, role: str):
        if (
            self.manifest_hash != manifest.subset_binding(role) or self.fold != manifest.roles.outer.fold_id
            or self.role != role
        ):
            raise PermissionError(f"expected a certified local {role} subset")

    def verify(self, manifest: LocalManifest, role: str):
        self.verify_header(manifest, role)
        engines = set(manifest.ids(role))
        if (
            {unit for unit, _ in self.endpoints} != engines
            or (role == "reserve" and {row[0] for row in self.records} != engines)
            or self.fingerprint != digest((self.manifest_hash, self.role, self.records, self.endpoints))
        ):
            raise PermissionError("invalid local subset, role or provenance binding")

    def training(self, manifest: LocalManifest, engine_ids) -> RunToFailureData:
        role = "reserve" if self.role == "reserve" else "pred"
        self.verify(manifest, role)
        ids = set(engine_ids)
        if not ids or not ids <= set(manifest.ids(role)):
            raise PermissionError("fitting requires authorised predictor-side engines")
        endpoints = {unit: cycle for unit, cycle in self.endpoints if unit in ids}
        rows = [record for record in self.records if record[0] in ids]
        return RunToFailureData.from_synthetic(pd.DataFrame(rows, columns=COLS),
                                               failure_endpoints=endpoints)


@dataclass(frozen=True)
class Release:
    study: str
    fold: int
    role: str
    purpose: str
    data_hash: str
    config_hash: str
    artifact_hash: str
    manifest_hash: str
    approval_hash: str
    prerequisites_hash: str = ""

    @property
    def fingerprint(self):
        return digest(tuple(vars(self).values()))


@dataclass(frozen=True)
class StageEvidence:
    manifest_hash: str
    artifact_hash: str
    essential: str
    structural: str
    reporting: str
    valid_b1: bool

    @property
    def passes(self):
        return self.essential == self.structural == self.reporting == "PASS" and self.valid_b1 is True


@dataclass(frozen=True, init=False)
class ManifestConfirmation:
    study: str
    fold: int
    selection_hash: str
    manifest_hash: str
    eng_review: str
    researcher_approval: str

    @property
    def fingerprint(self):
        return evidence_digest(self)


@dataclass(frozen=True, init=False)
class ReleasedSubset:
    """A synthetic custodian-to-worker handoff after committing a protected read."""
    _data: CertifiedSubset
    release: Release
    _active: bool

    @classmethod
    def _issue(cls, data, release):
        view = object.__new__(cls)
        for field, value in (("_data", data), ("release", release), ("_active", True)):
            object.__setattr__(view, field, value)
        return view

    def _check_active(self):
        if not self._active:
            raise PermissionError("protected read window has closed")

    @property
    def records(self):
        self._check_active()
        return self._data.records

    @property
    def endpoints(self):
        self._check_active()
        return self._data.endpoints

    @property
    def fingerprint(self):
        self._check_active()
        return self._data.fingerprint

    def verified(self, manifest: LocalManifest, role: str):
        if (
            not self._active or self.release.role != role or self.release.data_hash != self._data.fingerprint
            or self.release.manifest_hash != manifest.fingerprint
            or self.release.config_hash != manifest.config.settings_hash
        ):
            raise PermissionError("released subset does not match the authorised role and data")
        self._data.verify(manifest, role)
        return self

    def _close(self):
        object.__setattr__(self, "_active", False)


class SyntheticLedger:
    """Persistent fixture simulation. A committed read attempt is never rolled back."""

    def __init__(self, path: Path):
        from contextlib import closing

        if not isinstance(path, Path) or path.suffix != ".sqlite":
            raise ValueError("fixture ledger needs a dedicated SQLite path")
        self.path = path
        with closing(self._connect()) as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS events (
                    study TEXT NOT NULL, fold INTEGER NOT NULL, kind TEXT NOT NULL,
                    identity TEXT NOT NULL, PRIMARY KEY(study, fold, kind)
                );
                CREATE TABLE IF NOT EXISTS study_seal (
                    study TEXT PRIMARY KEY, status TEXT NOT NULL
                );
            """)

    def _connect(self):
        return sqlite3.connect(self.path, isolation_level=None)

    def _append(self, study, fold, kind, identity, checks, *, audit=None):
        from contextlib import closing

        with closing(self._connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            events = dict(db.execute(
                "SELECT kind, identity FROM events WHERE study=? AND fold=?", (study, fold)
            ))
            seal = db.execute("SELECT status FROM study_seal WHERE study=?", (study,)).fetchone()
            test_stage = kind in {"test_authorized", "test", "test_read_complete"}
            if (
                kind in events or "terminal_stop" in events
                or (seal is not None and (seal[0] != "PASS" or not (test_stage or kind == "terminal_stop")))
                or (test_stage and (seal is None or db.execute(
                    "SELECT 1 FROM events WHERE study=? AND kind='terminal_stop'", (study,)
                ).fetchone()))
                or not checks(events)
            ):
                raise PermissionError("release stage unavailable, unapproved, or already used")
            db.execute("INSERT INTO events VALUES (?, ?, ?, ?)", (study, fold, kind, identity))
            if audit is not None:
                db.execute("INSERT INTO events VALUES (?, ?, ?, ?)", (study, fold, kind + "_approval", audit))

    def select_candidates(self, study, candidates):
        from .s0_training import CandidatePlan, CandidateSelection

        candidates = tuple(candidates)
        if not study or not candidates or any(
            type(plan) is not CandidatePlan or type(reserve) is not CertifiedSubset
            for plan, reserve in candidates
        ):
            raise PermissionError("precommit an ordered synthetic candidate search")
        first = candidates[0][0]
        outer = first.schedule.manifest.roles.outer
        if len({plan.identifier for plan, _ in candidates}) != len(candidates) or any(
            plan.schedule.manifest.roles.outer != outer or plan.reserve != first.reserve
            or plan.schedule.manifest.config != first.schedule.manifest.config
            or not set(first.reserve.inspected) <= set(plan.schedule.manifest.roles.pred)
            for plan, _ in candidates
        ):
            raise PermissionError("candidate order must preserve fold, reserve and protected roles")
        # Reject the entire search before fitting or inspecting any candidate rows.
        for plan, reserve in candidates:
            plan.reserve.verify(plan.schedule.manifest)
            reserve.verify_header(plan.schedule.manifest, "reserve")
        if len({reserve.fingerprint for _, reserve in candidates}) != 1:
            raise PermissionError("candidate search requires one precommitted inspected reserve source")
        search = digest(tuple((plan.fingerprint, reserve.fingerprint) for plan, reserve in candidates))
        self._append(study, outer.fold_id, "candidate_search", search, lambda _: True)
        selection = CandidateSelection._assess(study, outer.fold_id, search, candidates)
        self._append(study, outer.fold_id, "candidate_selected", selection.fingerprint,
                     lambda events: events.get("candidate_search") == search)
        return selection

    def confirm_manifest(self, selection, manifest, *, eng_review, researcher_approval):
        from .s0_training import CandidateSelection

        if type(selection) is not CandidateSelection:
            raise PermissionError("confirmed manifest requires actual candidate selection evidence")
        selected = selection.require_success()
        if (
            manifest.fingerprint != selected.plan.schedule.manifest.fingerprint
            or not eng_review or not researcher_approval or eng_review == researcher_approval
        ):
            raise PermissionError("confirm exactly the selected manifest with separate ENG and researcher approval")
        confirmation = object.__new__(ManifestConfirmation)
        values = (selection.study, selection.fold, selection.fingerprint, manifest.fingerprint,
                  eng_review, researcher_approval)
        for field, value in zip(ManifestConfirmation.__dataclass_fields__, values):
            object.__setattr__(confirmation, field, value)
        self._append(selection.study, selection.fold, "manifest_confirmed", confirmation.fingerprint,
                     lambda events: events.get("candidate_selected") == selection.fingerprint)
        return confirmation

    def _begin_final_fit(self, selection, confirmation, fit_approval):
        if (
            type(confirmation) is not ManifestConfirmation
            or confirmation.selection_hash != selection.fingerprint
            or confirmation.study != selection.study or confirmation.fold != selection.fold
            or not fit_approval or fit_approval in {confirmation.researcher_approval, confirmation.eng_review}
        ):
            raise PermissionError("immutable manifest confirmation and separate final-fit approval required")
        receipt = digest((confirmation.fingerprint, fit_approval))
        self._append(selection.study, selection.fold, "fit_authorized", receipt,
                     lambda events: events.get("manifest_confirmed") == confirmation.fingerprint
                     and events.get("candidate_selected") == selection.fingerprint)
        return receipt

    def _record_frozen(self, fold):
        manifest = fold.plan.manifest
        frozen = digest((manifest.fingerprint, manifest.config.settings_hash, fold.fingerprint,
                         fold.prerequisites_hash))
        self._append(fold.confirmation.study, fold.confirmation.fold, "frozen", frozen,
                     lambda events: events.get("fit_authorized") == fold.fit_authorization
                     and events.get("manifest_confirmed") == fold.confirmation.fingerprint,
                     audit=fold.prerequisites_hash)

    def freeze(self, selection, confirmation, development, *, fit_approval):
        from .s0_workflow import freeze_fold

        return freeze_fold(self, selection, confirmation, development, fit_approval=fit_approval)

    def _release_binding(self, release, manifest, eng_clearance, prereg_lock, test_clearance):
        expected_purpose = {"shift": "validation", "test": "final_test"}
        if (
            not isinstance(release, Release)
            or release.role not in expected_purpose or release.purpose != expected_purpose[release.role]
            or release.manifest_hash != manifest.fingerprint or release.fold != manifest.roles.outer.fold_id
            or release.config_hash != manifest.config.settings_hash or not release.data_hash
            or not release.prerequisites_hash
            or not all((release.study, release.artifact_hash, release.approval_hash, eng_clearance, prereg_lock))
            or (release.role == "shift" and test_clearance is not None)
            or (release.role == "test" and (not test_clearance or test_clearance == eng_clearance))
        ):
            raise PermissionError("invalid or unapproved protected release")
        frozen = digest((release.manifest_hash, release.config_hash, release.artifact_hash,
                         release.prerequisites_hash))
        approval = digest((release.fingerprint, eng_clearance, prereg_lock, test_clearance))
        return frozen, approval

    def authorize(self, release, manifest, *, eng_clearance, prereg_lock, test_clearance=None):
        """Record a dedicated synthetic approval before a worker can consume it."""
        frozen, approval = self._release_binding(release, manifest, eng_clearance, prereg_lock, test_clearance)
        self._append(
            release.study, release.fold, release.role + "_authorized", approval,
            lambda events: events.get("frozen") == frozen
            and events.get("frozen_approval") == release.prerequisites_hash and (
                release.role == "shift" or (events.get("shift_pass") == frozen
                                            and events.get("shift_approval") != release.approval_hash)
            ),
            audit=release.approval_hash,
        )

    def consume(self, release, manifest, subset, read, *, eng_clearance, prereg_lock,
                test_clearance=None):
        frozen, approval = self._release_binding(release, manifest, eng_clearance, prereg_lock, test_clearance)
        if (
            not isinstance(subset, CertifiedSubset) or release.role != subset.role
            or release.data_hash != subset.fingerprint or release.fold != subset.fold
        ):
            raise PermissionError("subset header does not match approved release")
        self._append(
            release.study, release.fold, release.role, release.fingerprint,
            lambda events: events.get("frozen") == frozen
            and events.get("frozen_approval") == release.prerequisites_hash
            and events.get(release.role + "_authorized") == approval,
            audit=release.approval_hash,
        )
        view = ReleasedSubset._issue(subset, release)
        try:
            subset.verify(manifest, release.role)
            result = read(view)
        except BaseException:
            self._append(release.study, release.fold, "terminal_stop", release.fingerprint, lambda _: True)
            raise
        finally:
            view._close()
        self._append(release.study, release.fold, release.role + "_read_complete",
                     release.fingerprint, lambda events: events.get(release.role) == release.fingerprint)
        return result

    def run_shift(self, release, fold, subset, *, eng_clearance, prereg_lock):
        from .s0_workflow import FrozenFold, execute_shift

        if type(fold) is not FrozenFold or release.role != "shift" or (
            release.artifact_hash != fold.fingerprint
            or release.prerequisites_hash != fold.prerequisites_hash
        ):
            raise PermissionError("shift requires the complete frozen local workflow")
        result = self.consume(release, fold.plan.manifest, subset, lambda view: execute_shift(fold, view),
                              eng_clearance=eng_clearance, prereg_lock=prereg_lock)
        self._append(release.study, release.fold, "shift_result", result.fingerprint,
                     lambda events: events.get("shift_read_complete") == release.fingerprint)
        return result

    def finish_shift(self, release: Release, manifest: LocalManifest, evidence):
        from .s0_workflow import ShiftResult

        if type(evidence) is not ShiftResult or release.role != "shift" or (
            evidence.release_hash != release.fingerprint or evidence.manifest_hash != manifest.fingerprint
            or evidence.prerequisites_hash != release.prerequisites_hash
        ) or (
            evidence.manifest_hash, evidence.artifact_hash
        ) != (release.manifest_hash, release.artifact_hash):
            raise PermissionError("gate evidence does not bind to the accessed shift run")
        frozen = digest((release.manifest_hash, release.config_hash, release.artifact_hash,
                         release.prerequisites_hash))
        self._append(
            release.study, release.fold, "shift_pass" if evidence.passes else "terminal_stop", frozen,
            lambda events: events.get("shift") == release.fingerprint
            and events.get("shift_read_complete") == release.fingerprint
            and events.get("shift_result") == evidence.fingerprint
            and events.get("frozen_approval") == release.prerequisites_hash
            and "shift_pass" not in events,
        )

    def seal_study(self, study, expected_folds):
        """Custodian-only control: accept an immutable five-fold terminal aggregate."""
        from contextlib import closing

        folds = set(expected_folds)
        if len(folds) != 5:
            raise ValueError("the terminal study seal requires five distinct predeclared folds")
        with closing(self._connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            local = db.execute("SELECT fold, kind FROM events WHERE study=?", (study,)).fetchall()
            winners = {fold for fold, kind in local if kind == "shift_pass"}
            registered = {fold for fold, kind in local if kind == "frozen"}
            status = "PASS" if winners == registered == folds and not any(
                kind == "terminal_stop" for _, kind in local
            ) else "STOP"
            if db.execute("SELECT 1 FROM study_seal WHERE study=?", (study,)).fetchone():
                raise PermissionError("terminal study aggregate is immutable")
            db.execute("INSERT INTO study_seal VALUES (?, ?)", (study, status))
        return status


def terminal_summary(results):
    """Reporting-only terminal aggregate; no local worker consumes this result."""
    results = tuple(results)
    return "PASS" if results and all(result.passes for result in results) else "STOP"
