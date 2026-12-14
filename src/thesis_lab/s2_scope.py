"""Approved S2 settings and exact stage-local projections."""

from dataclasses import dataclass
import json
import re

from .s1_scope import canonical, identity, integer_ids, parse, require_hash, sha
from .s1_trusted import exact_fields

SETTINGS_HASH = "6eaeb494f66808705a24e281acf64c132d95d58a86f79dff259c326211d29447"
S1_SETTINGS_HASH = "c1b392d28520278965f39605d5de2a5a2202d4d327abc16e9b5f02954b799f62"
CONFIRMATION_HASH = "35c9a2f133739c85b871b09e0da6e7b40f2d51e62ab28ebe8d4f0af182676159"
HISTORICAL_STUDY = "empirical-s1-20261206-89e1567fa446"
HISTORICAL_REGISTRY = "798e6aa0ab6d4d785e24add1b350546cb6252333df6b48ca19659ad8bbd49ede"
HISTORICAL_LEDGER = "171f30a806712a23f4b82f2732991e829ec8cd660bb151d9bdd32fc398508606"
HISTORICAL_TERMINAL = "a15f8f413184d3ef569fe0650e519eb2e894a608ce69caff5abab41fa26c3554"
REVIEWS = ("da01a7450db8eabc0d36ae0f0aab34ca1dbe5f2d", "018d39645ea18e460b875b9d51e0f995b2db84ab")
STAGES = {"S2-PRED": ("pred", "final-fit-oof-build"), "S2-TUNE": ("tune", "tune-freeze")}
PROTECTED_STAGES = {"S2-SHIFT": ("shift", "frozen-validation"),
                    "S2-TEST": ("test", "frozen-final-evaluation")}
ALL_STAGES = {**STAGES, **PROTECTED_STAGES}
GENERATED_PROTECTED = "synthetic-protected-audit"
EMPIRICAL_PROTECTED = "empirical-protected"
AUTHORITY = "trusted-researcher"
MODE_SOURCE = {"synthetic-audit": {"pred": "generated", "tune": "generated"},
               "empirical-development": {"pred": "certified-reserve", "tune": "certified-tune"}}


@dataclass(frozen=True)
class Settings:
    raw: bytes
    inherited: bytes

    def __post_init__(self):
        if sha(self.raw) != SETTINGS_HASH or sha(self.inherited) != S1_SETTINGS_HASH:
            raise PermissionError("configuration differs from the exact approved S2 and S1 settings")

    @property
    def fingerprint(self):
        return identity((SETTINGS_HASH, S1_SETTINGS_HASH))

    @property
    def s2(self):
        return json.loads(self.raw)

    @property
    def s1(self):
        return json.loads(self.inherited)


@dataclass(frozen=True)
class Request:
    study: str
    fold: int
    run: str
    mode: str
    stage: str
    role: str
    purpose: str
    a1b_confirmation: str
    a1b_manifest: str
    parent_scope: str
    prerequisite: str
    data: str
    plan: str
    config: str
    code: str
    runtime: str
    descriptor: str
    upstream_manifest: str | None
    schema: str = "s2-c-request-v1"
    authority: str = AUTHORITY

    def __post_init__(self):
        if (self.schema != "s2-c-request-v1" or self.authority != AUTHORITY
                or self.mode not in MODE_SOURCE or STAGES.get(self.stage) != (self.role, self.purpose)
                or type(self.fold) is not int or self.fold not in range(5)
                or any(not isinstance(value, str) or re.fullmatch(r"[A-Za-z0-9_-]{1,64}", value) is None
                       for value in (self.study, self.run))):
            raise PermissionError("wrong S2 request authority, stage, role or scope")
        for value in (self.a1b_confirmation, self.a1b_manifest, self.parent_scope, self.prerequisite,
                      self.data, self.plan, self.config, self.code, self.runtime, self.descriptor):
            require_hash(value)
        if self.stage == "S2-TUNE":
            require_hash(self.upstream_manifest)
        elif self.upstream_manifest is not None:
            raise PermissionError("PRED cannot open downstream or upstream payloads")
        if (self.mode == "empirical-development") != (self.a1b_confirmation == CONFIRMATION_HASH):
            raise PermissionError("generated evidence cannot grant empirical authority")

    @classmethod
    def from_mapping(cls, value):
        return cls(**exact_fields(value, " ".join(cls.__dataclass_fields__)))

    @property
    def scope(self):
        return identity(self)


@dataclass(frozen=True)
class ProtectedRequest(Request):
    schema: str = "s2-c-protected-request-v1"
    freeze: str = ""
    prereg: str = ""
    historical_source: str = ""
    historical_runtime: str = ""

    def __post_init__(self):
        if self.mode == EMPIRICAL_PROTECTED:
            raise PermissionError("empirical protected release requires a separately approved custody binding")
        if (
            self.schema != "s2-c-protected-request-v1" or self.authority != AUTHORITY
            or self.mode != GENERATED_PROTECTED or self.a1b_confirmation == CONFIRMATION_HASH
            or PROTECTED_STAGES.get(self.stage) != (self.role, self.purpose)
            or type(self.fold) is not int or self.fold not in range(5)
            or any(not isinstance(value, str) or re.fullmatch(r"[A-Za-z0-9_-]{1,64}", value) is None
                   for value in (self.study, self.run))
        ):
            raise PermissionError("wrong protected request authority, stage, role or mode")
        for field in ("a1b_confirmation", "a1b_manifest", "parent_scope", "prerequisite", "data",
                      "plan", "config", "code", "runtime", "descriptor", "upstream_manifest",
                      "freeze", "prereg", "historical_source", "historical_runtime"):
            require_hash(getattr(self, field))


EMPIRICAL_STUDY = "empirical-s2-20261207-68d7372"


@dataclass(frozen=True)
class EmpiricalRequest(ProtectedRequest):
    schema: str = "s2-c-protected-request-v2"
    custody: str = ""
    authorized_roster_sha256: str = ""
    source_manifest: str = ""

    def __post_init__(self):
        from .s2_protected import HISTORICAL_FOLDS, HISTORICAL_FREEZE, HISTORICAL_RUNTIME, HISTORICAL_SOURCE

        if (self.schema != "s2-c-protected-request-v2" or self.authority != AUTHORITY
                or self.study != EMPIRICAL_STUDY or self.mode != EMPIRICAL_PROTECTED
                or self.a1b_confirmation != CONFIRMATION_HASH
                or PROTECTED_STAGES.get(self.stage) != (self.role, self.purpose)
                or type(self.fold) is not int or self.fold not in range(5)
                or not isinstance(self.run, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", self.run)
                or self.a1b_manifest != HISTORICAL_FOLDS[self.fold][0]
                or (self.freeze, self.historical_source, self.historical_runtime)
                != (HISTORICAL_FREEZE, HISTORICAL_SOURCE, HISTORICAL_RUNTIME)
                or self.config != identity((SETTINGS_HASH, S1_SETTINGS_HASH))):
            raise PermissionError("foreign empirical request")
        for value in (self.parent_scope, self.prerequisite, self.data, self.plan, self.code, self.runtime,
                      self.descriptor, self.upstream_manifest, self.prereg, self.custody,
                      self.authorized_roster_sha256, self.source_manifest):
            require_hash(value)


def roster_digest(plan):
    return identity(("s2-c-protected-ordered-roster-v1", plan.fold, plan.role,
                     plan.a1b_manifest, plan.protected_plan, tuple(plan.role_engines)))


def request_cohort(plan, request):
    return protected_cohort(plan, request.mode, PROTECTED_COHORT_SIZE,
                            authorized_roster_sha256=getattr(request, "authorized_roster_sha256", None))


def certificate(plan, rows, endpoints, source, manifest, extraction_code, approval):
    stage = "S2-" + plan.role.upper()
    return dict(schema="s2-c-empirical-custody-v1", study=EMPIRICAL_STUDY, stage=stage, role=plan.role,
                fold=plan.fold, source_sha256=require_hash(source), source_manifest=require_hash(manifest),
                extraction_code=require_hash(extraction_code), approval=require_hash(approval),
                confirmation=CONFIRMATION_HASH, a1b_manifest=plan.a1b_manifest, protected_plan=plan.protected_plan,
                roster_sha256=roster_digest(plan), rows_sha256=sha(rows), endpoints_sha256=sha(endpoints),
                row_count=rows.count(b"\n")-1, engine_count=len(plan.role_engines),
                data=identity([sha(rows), sha(endpoints)]))


def empirical_header(request, cert):
    return canonical(dict(schema="s2-c-protected-payload-v2", scope=request.scope, role=request.role,
                          source="certified-"+request.role, manifest=request.a1b_manifest, plan=request.plan,
                          data=request.data, rows=cert["rows_sha256"], endpoints=cert["endpoints_sha256"],
                          custody=cert, roster_sha256=request.authorized_roster_sha256))


def request_from_mapping(value):
    if isinstance(value, dict) and value.get("schema") == "s2-c-protected-request-v2":
        return EmpiricalRequest.from_mapping(value)
    if isinstance(value, dict) and value.get("schema") == "s2-c-protected-request-v1":
        return ProtectedRequest.from_mapping(value)
    return Request.from_mapping(value)


PROTECTED_COHORT_SIZE = 20


def protected_cohort(plan, mode, registry_size, *, authorized_roster_sha256=None):
    """Check a role cohort against an independently supplied ordered commitment.

    Empirical authorization comes from a separately authenticated historical roster.
    """
    ids = integer_ids(plan.role_engines)
    if (type(registry_size) is not int or registry_size != PROTECTED_COHORT_SIZE
            or type(plan.fold) is not int or plan.fold not in range(5)
            or plan.role not in {"shift", "test"}
            or not 1 <= len(ids) <= registry_size or tuple(sorted(ids)) != ids):
        raise PermissionError("wrong protected role, registry size or ordered roster")
    commitment = identity(("s2-c-protected-ordered-roster-v1", plan.fold, plan.role,
                           require_hash(plan.a1b_manifest), require_hash(plan.protected_plan), ids))
    complete = len(ids) == registry_size
    if mode == EMPIRICAL_PROTECTED:
        if (not complete or authorized_roster_sha256 is None
                or commitment != require_hash(authorized_roster_sha256)):
            raise PermissionError("empirical role requires all 20 exact authorized engines")
        label = "empirical-full"
    elif mode == GENERATED_PROTECTED and authorized_roster_sha256 is None:
        label = "generated-full" if complete else "generated-smoke"
    else:
        raise PermissionError("wrong protected roster verification mode")
    return {"kind": label, "engines": len(ids), "registry_engines": registry_size,
            "registry_cohort_complete": complete, "ordered_roster_sha256": commitment}


def protected_completion(cohort):
    if cohort["registry_cohort_complete"]:
        return "PASS", "COMPLETE"
    return "SMOKE-PASS", "SMOKE-COMPLETE"


@dataclass(frozen=True)
class ProtectedPlan:
    fold: int
    role: str
    role_engines: tuple[int, ...]
    protected_plan: str
    a1b_manifest: str
    assignment: tuple[int, ...]
    inventory: int
    schema: str = "s2-c-protected-local-plan-v1"

    @classmethod
    def from_bytes(cls, raw):
        value = exact_fields(parse(raw), " ".join(cls.__dataclass_fields__))
        return cls(**{**value, "role_engines": tuple(value["role_engines"]),
                      "assignment": tuple(value["assignment"])})

    def verify(self, request, settings):
        if (
            type(request) not in (ProtectedRequest, EmpiricalRequest) or self.schema != "s2-c-protected-local-plan-v1"
            or self.fold != request.fold or self.role != request.role
            or self.a1b_manifest != request.a1b_manifest or request.plan != identity(self)
            or request.config != settings.fingerprint
        ):
            raise PermissionError("wrong protected local plan or roster")
        if type(request) is EmpiricalRequest:
            from .s2_protected import HISTORICAL_FOLDS
            if self.protected_plan != HISTORICAL_FOLDS[self.fold][4]:
                raise PermissionError("historical protected plan mismatch")
        cohort = request_cohort(self, request)
        size = cohort["engines"]
        assigned = tuple(i % 2 for i in range(size)) if self.role == "shift" else ()
        if (self.assignment != assigned or any(type(i) is not int for i in self.assignment)
                or type(self.inventory) is not int
                or self.inventory != size * (64 if self.role == "shift" else 32)):
            raise ValueError("wrong protected routing or declared replay inventory")


def protected_payload(request, settings, plan, header, rows, endpoints):
    from .s1_scope import validate_rows

    plan.verify(request, settings)
    data = identity([sha(rows), sha(endpoints)])
    expected = {"schema": "s2-c-protected-payload-v1", "scope": request.scope, "role": request.role,
                "source": "generated-protected", "manifest": request.a1b_manifest,
                "plan": request.plan, "data": data, "rows": sha(rows), "endpoints": sha(endpoints)}
    if type(request) is EmpiricalRequest:
        from .data import FD001_TRAIN_SHA256
        cert = parse(header)["custody"]
        expected_cert = certificate(plan, rows, endpoints, FD001_TRAIN_SHA256, request.source_manifest,
                                    cert["extraction_code"], cert["approval"])
        if (identity(cert) != request.custody or canonical(cert) != canonical(expected_cert)
                or header != empirical_header(request, cert) or data != request.data):
            raise PermissionError("unbound empirical custody or package")
        return validate_rows(rows, endpoints, plan.role_engines)
    if parse(header) != expected or data != request.data:
        raise PermissionError("protected package is unbound or substituted")
    return validate_rows(rows, endpoints, plan.role_engines)


@dataclass(frozen=True)
class FoldPlan:
    fold: int
    role_engines: tuple[int, ...]
    predictor: tuple[int, ...]
    inner: tuple[tuple[int, ...], tuple[int, ...]]
    protected_plan: str
    schema: str = "s2-c-local-plan-v1"

    def __post_init__(self):
        if (self.schema != "s2-c-local-plan-v1" or type(self.fold) is not int or self.fold not in range(5)
                or type(self.predictor) is not tuple or len(integer_ids(self.predictor)) != 40
                or self.inner != (self.predictor[:20], self.predictor[20:])
                or type(self.role_engines) is not tuple or len(integer_ids(self.role_engines)) not in (20, 40)):
            raise ValueError("invalid local plan or ordered historical allocation")
        require_hash(self.protected_plan)

    @classmethod
    def from_bytes(cls, raw):
        value = exact_fields(parse(raw), " ".join(cls.__dataclass_fields__))
        return cls(**{**value, "role_engines": tuple(value["role_engines"]),
                      "predictor": tuple(value["predictor"]),
                      "inner": tuple(map(tuple, value["inner"]))})

    def verify(self, request, settings):
        correct_role = (self.role_engines == self.predictor if request.role == "pred" else
                        len(self.role_engines) == 20 and not set(self.role_engines) & set(self.predictor))
        if (request.fold != self.fold or request.plan != identity(self)
                or request.config != settings.fingerprint or not correct_role):
            raise PermissionError("local plan differs from the authorized fold or role")


def parse_document(raw, expected):
    """Authenticate original documentary bytes before decoding closed JSON."""
    if sha(raw) != require_hash(expected):
        raise PermissionError("document differs from its pinned raw hash")

    def unique(pairs):
        value = dict(pairs)
        if len(value) != len(pairs):
            raise ValueError("duplicate documentary field")
        return value

    def reject_constant(value):
        raise ValueError(f"nonfinite documentary value: {value}")

    return json.loads(raw, object_pairs_hook=unique, parse_constant=reject_constant)


def artifact_index(files):
    return {name: {"sha256": sha(raw), "size": len(raw)} for name, raw in sorted(files.items())}


def verify_inventory(files, names, expected):
    if set(files) != set(names) or artifact_index(files) != expected:
        raise PermissionError("artifact inventory, hashes or sizes differ from the sealed index")
    return {name: parse(raw) for name, raw in files.items()}


def load_local_payload(request, settings, plan, header, rows, endpoints):
    from .s1_scope import validate_rows

    plan.verify(request, settings)
    record = exact_fields(parse(header), "schema authority scope role source data parent rows endpoints")
    data = identity([sha(rows), sha(endpoints)])
    expected = {"schema": "s2-c-payload-v1", "authority": AUTHORITY, "scope": request.scope,
                "role": request.role, "source": MODE_SOURCE[request.mode][request.role],
                "data": request.data, "parent": request.parent_scope,
                "rows": sha(rows), "endpoints": sha(endpoints)}
    if record != expected or data != request.data:
        raise PermissionError("local role package is unbound or has been substituted")
    return validate_rows(rows, endpoints, plan.role_engines)


def private_bytes(path):
    """Read one immutable, owner-only file beneath a private immediate parent."""
    import os
    from pathlib import Path
    import stat

    path = Path(path)
    if not path.is_absolute() or path.parent.resolve() != path.parent:
        raise PermissionError("historical record path must be canonical")
    directory = path.parent.stat()
    if directory.st_uid != os.getuid() or directory.st_mode & 0o077:
        raise PermissionError("historical custody directory must be owner-only")
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW), "rb") as stream:
        info = os.fstat(stream.fileno())
        if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_uid != os.getuid()
                or info.st_mode & 0o077):
            raise PermissionError("historical custody file is not a private regular file")
        return stream.read()


@dataclass(frozen=True)
class HistoricalPins:
    confirmation: str
    study: str
    registry: str
    ledger: str
    terminal: str
    eng: str
    res: str
    # manifest raw hash, schedule fingerprint, result raw hash, seal raw hash
    folds: tuple[tuple[str, str, str, str], ...]

    membership: tuple[str, ...] = ()


PRODUCTION = HistoricalPins(
    CONFIRMATION_HASH, HISTORICAL_STUDY, HISTORICAL_REGISTRY, HISTORICAL_LEDGER,
    HISTORICAL_TERMINAL, *REVIEWS, (
        ("3503d56d2572c08b003e527731a594d6758bdf58f0f1fd5a942c15f23848bf81",
         "1c3305dac7b6b15efb066905c78460ae657386b92c6091c887822a4a9f9ea028",
         "a2e5bb2289a1ed1f3c0a233177d259791c2961c79e4a11f43e8e1e0372a493f4",
         "ccebaa873842ab706f4afd3d685465ede1431222f9bc364ab1f04dbe1b7e679c"),
        ("84bf4f2ac676a40741c6fcd6b5a5493d8dd2d7fe327347c19326b305cb86b1b5",
         "86948c36350b477542c90587f068117c05ee7352596fec346bbfe797dc86f5f4",
         "d627314d023221b1214e35615fa2efe60befe58722b42f35c229b895ac38805a",
         "ec41bc0b9faa883d082ef8bc6671f28098b16dcb282df8b1373276d9d10c760e"),
        ("3db29587a549e37c723e1be4e98971b0ae3e5c04353fafe635faea8e5614aea7",
         "7f0aab819b0b44624d9ea648f6942d98b7151b795b952852e66d6d09da5919fd",
         "5601e985b69537185d6d27a86ca9e1523a03c9163a4960e15b66d9fac2907bb3",
         "e7e41c2edcebbd7cfaa3bfd1d1305028573c69085883f74255f42bc65c99e5d5"),
        ("3c390075cce78f1ac02c842dae08b039ca0ec97ce048b7498601429ae729ce4d",
         "8d326ac4c55a595046c28f598f383753d149d29e3d48d8cdf4bcc4dd3098eaa4",
         "93c1c7086df9c95bd6ff128ef8179881d52356c7f478e5a29c77e6afbb6f7b8b",
         "d843886dc0f5e7f6b1dffd26f2a40f05771ff2ce2e19894dde0830e153d842c1"),
        ("7e1587c13680b9073e8051ed2ad05bd443bfb2a0d38fbec0062a18f79f449f6f",
         "81296963b2953ddb20e118fad5ef77a9561d6397fc981b1c1bf5167efd71a247",
         "e37d42a28cba8bb377dccc52adca088bb0543ca0cf408758d8331d4c799603c6",
         "0008f3b97ce9f8b83aaffedf01826880211579766f937796da4b5db0b5105a40"),
    ), (
        "83d34525fd3ab1660b4057c1465b5605d632a4dfeb6311e6e11e6d1f32eb7780",
        "b1584289b1a5b134876587e110d8ac71c49f5c226d581c6511c8b4d0cf7f30ba",
        "1a06157de832388fa04d8c9c98c89026c3eb1cffa711daed5aa47fb776154286",
        "33b800f7ae9b883821f18727c1389b7dd3756cd1460f56b64a3cfad20dcf9379",
        "a909ba7bcc5bcbf5a7676c8cfe88c984a7435571a9238b8d1cd7a45d75760881",
    ),
)


def historical_confirmation(raw, pins):
    record = exact_fields(parse_document(raw, pins.confirmation),
                          "authority eng manifests no_fit_authority no_protected_access_authority "
                          "no_reallocation registry res schema status study terminal_ledger")
    expected = {"schema": "a1b-researcher-confirmation-v1", "status": "IRREVERSIBLY_CONFIRMED",
                "eng": pins.eng, "res": pins.res, "study": pins.study,
                "registry": pins.registry, "terminal_ledger": pins.ledger}
    if (any(record[k] != value for k, value in expected.items())
            or not isinstance(record["authority"], str) or not record["authority"].strip()
            or any(record[key] is not True for key in ("no_fit_authority", "no_protected_access_authority",
                                                       "no_reallocation"))
            or record["manifests"] != [
        {"fold": k, "manifest": manifest, "schedule": schedule, "result": result, "seal": seal,
         "counts": {"pred": 40, "shift": 20, "tune": 20, "test": 20}}
        for k, (manifest, schedule, result, seal) in enumerate(pins.folds)
    ]):
        raise PermissionError("unapproved historical confirmation, roles or review evidence")
    return record


def historical_fold(raw, pins, fold, schedule, request, result_raw, seal_raw, membership_raw):
    manifest_hash, schedule_hash, result_hash, seal_hash = pins.folds[fold]
    manifest = exact_fields(parse_document(raw, manifest_hash),
                            "config fold holdout inner membership pilot_excluded pilot_pool predictor reserve "
                            "reserve_data schedule schema scope seal selection_result shift shift_plan study test tune")
    result = parse_document(result_raw, result_hash)
    seal = parse_document(seal_raw, seal_hash)
    candidate = schedule.candidates[0]
    universe = set(schedule.outer.residual + schedule.outer.tune + schedule.outer.test)
    expected = {
        "config": request.config, "fold": fold, "holdout": list(schedule.holdout),
        "inner": [list(group) for group in candidate.inner], "pilot_excluded": sorted(universe-set(schedule.reserve)),
        "pilot_pool": list(schedule.pool), "predictor": list(candidate.predictor), "reserve": list(schedule.reserve),
        "reserve_data": request.data, "schedule": schedule_hash, "schema": "a1b-selected-manifest-v1",
        "scope": request.scope, "seal": seal_hash, "selection_result": result_hash,
        "shift": list(candidate.shift.engines), "shift_plan": identity(candidate.shift), "study": pins.study,
        "test": list(schedule.outer.test), "tune": list(schedule.outer.tune),
    }
    # The canonical original schedule already fixes the complete disjoint role partition.
    if (schedule.fingerprint != schedule_hash or request.schedule != schedule_hash
            or request.study != pins.study or request.fold != fold or candidate.size != 40
            or candidate.predictor != schedule.reserve
            or any(manifest[k] != v for k, v in expected.items())
            or result["scope"] != request.scope or result["science"]["selected"] != 40
            or result["science"]["s_plan"] != "PASS"
            or [(item["p"], item["status"]) for item in result["science"]["attempts"]]
            != [(40, "PASS"), (42, "NOT_RUN_FIRST_ADMISSIBLE"), (44, "NOT_RUN_FIRST_ADMISSIBLE")]
            or seal["scope"] != request.scope or seal["selected"] != 40 or seal["result"] != result_hash):
        raise PermissionError("historical A1b roles, S1 selection or seal differ from the accepted schedule")
    membership_pin = require_hash(manifest["membership"])
    if pins.membership and membership_pin != pins.membership[fold]:
        raise PermissionError("selected manifest does not bind the accepted Decision A membership")
    membership = parse_document(membership_raw, membership_pin)
    if type(membership) is not dict or canonical(membership) != membership_raw:
        raise PermissionError("historical membership must be canonical")
    if (type(membership.get("fold")) is not int or membership["fold"] != fold
            or type(membership.get("reserve")) is not list
            or integer_ids(membership["reserve"]) != schedule.reserve):
        raise PermissionError("historical membership differs from the accepted ordered reserve")
    # The original Decision A digest binds all historical fields. Validate the
    # documented role and schedule projections when carried by the record.
    for field, value in {
        "sealed_complement": list(candidate.shift.engines), "tune": list(schedule.outer.tune),
        "test": list(schedule.outer.test), "holdout": list(schedule.holdout),
        "schedule": schedule_hash,
    }.items():
        if field in membership and membership[field] != value:
            raise PermissionError(f"historical membership disagrees with the accepted {field}")
    return manifest
