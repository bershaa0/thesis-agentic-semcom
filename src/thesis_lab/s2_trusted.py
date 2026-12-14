"""Stage-specific trusted-operator S2 journal and sealed local artifacts."""

from contextvars import ContextVar
from dataclasses import dataclass
import os
import re
from pathlib import Path
import sqlite3
from time import monotonic_ns
from uuid import UUID

from .s1_scope import canonical, identity, parse, regular_file, require_hash, sha
from .s1_trusted import TrustedLedger, exact_fields, sync_directory, write_private
from .s2_predictor import PRED_FILES
from .s2_scope import (ALL_STAGES, AUTHORITY, GENERATED_PROTECTED, PROTECTED_STAGES,
                       EMPIRICAL_PROTECTED, EMPIRICAL_STUDY, EmpiricalRequest, ProtectedPlan, ProtectedRequest, Request, STAGES, artifact_index,
                       request_cohort, protected_completion, request_from_mapping, verify_inventory)
from .s2_protected import PROTECTED_FILES, shift_disposition
from .s2_workflow import TUNE_FILES

V1_DECISIONS = Path("/etc/thesis-s2-protected")
V1_EMPIRICAL_CONTROL = Path("/home/iot/thesis-s2-c-protected")
EMPIRICAL_CONTROL = Path("/home/iot/thesis-s2-c-protected-v2")
CONTROL = Path("/home/iot/thesis-s2-c-control")
ROOTS = {stage: Path(f"/home/iot/thesis-s2-c-{role}") for stage, (role, _) in ALL_STAGES.items()}
INVENTORIES = {"S2-PRED": PRED_FILES, "S2-TUNE": TUNE_FILES,
               **dict.fromkeys(PROTECTED_STAGES, PROTECTED_FILES)}


SIDECAR = "worker-telemetry.json"
RESOURCE = "protected-resource.json"
SERVICE = "/system.slice/s2-trusted.service"
V2 = "s2-c-protected-seal-v2"
SECOND = 10**9
SCOPE_SECONDS = ContextVar("scope_seconds", default=1800)


def remaining(start):
    ns = start + min(SCOPE_SECONDS.get(), 1800) * SECOND - monotonic_ns()
    if ns <= 0:
        raise TimeoutError("protected whole-scope deadline expired")
    return ns / SECOND


def binding(consumed, files):
    r = consumed.request
    return dict(stage=r.stage, mode=r.mode, fold=r.fold, scope=r.scope, request=identity(r),
                release=consumed.release, consumed=consumed.fingerprint, descriptor=r.descriptor,
                code=r.code, runtime=r.runtime, outputs=artifact_index(files))


def positive(*values):
    if any(type(n) is not int or n <= 0 for n in values):
        raise ValueError("positive integer measurement required")


NO_QUOTA_FILE = {"unavailable": "cpu.max absent (ENOENT)"}
SMOKE = "s2-c-code-only-telemetry-v1"


def smoke_marker(challenge):
    # Exercise process CPU, memory and a real output write without any stage input.
    block = canonical(challenge) * 4096
    for _ in range(64):
        block = sha(block).encode() * 32768
    return {"probe.bin": block}


def worker_record(consumed, files, before, after):
    return measured_record(binding(consumed, files), before, after)


def measured_record(context, before, after):
    fixed = ("pid start_ticks uid gid cgroup boot invocation children_cpu_ns vcpus affinity "
             "mem_total_bytes cpu_max memory_max")
    for row in (before, after):
        exact_fields(row, fixed+" usage_usec current_bytes peak_bytes events rss_hwm_bytes cpu_ns monotonic_ns")
        positive(*(row[k] for k in ("pid", "start_ticks", "vcpus", "affinity", "mem_total_bytes",
                                    "usage_usec", "current_bytes", "peak_bytes", "rss_hwm_bytes",
                                    "cpu_ns", "monotonic_ns")))
        events = row["events"]
        if (row["cgroup"] != SERVICE or (row["uid"], row["gid"]) != (2111, 2111)
                or row["children_cpu_ns"] != 0 or row["peak_bytes"] < row["current_bytes"]
                or str(UUID(row["boot"])) != row["boot"] or UUID(row["invocation"]).hex != row["invocation"]
                or not {"low", "high", "max", "oom", "oom_kill"} <= events.keys()
                or any(type(n) is not int or n < 0 or n and key.startswith("oom") for key, n in events.items())):
            raise ValueError("invalid worker identity, memory or OOM evidence")
        if row["cpu_max"] != NO_QUOTA_FILE:
            if not isinstance(row["cpu_max"], str) or not re.fullmatch(r"(max|[0-9]+) [0-9]+", row["cpu_max"]):
                raise ValueError("invalid cpu.max")
            quota, period = row["cpu_max"].split()
            positive(int(period))
            if quota != "max":
                positive(int(quota))
        if row["memory_max"] != "max":
            if not isinstance(row["memory_max"], str) or not re.fullmatch("[0-9]+", row["memory_max"]):
                raise ValueError("invalid memory.max")
            positive(int(row["memory_max"]))
            if int(row["memory_max"]) < row["peak_bytes"]:
                raise ValueError("worker exceeded service limit")
    if (any(before[k] != after[k] for k in fixed.split())
            or before["events"].keys() != after["events"].keys()
            or any(after["events"][k] < v for k, v in before["events"].items())
            or any(after[k] < before[k] for k in ("peak_bytes", "rss_hwm_bytes"))):
        raise ValueError("unstable worker or regressed counters")
    elapsed, cpu, usage = (after[k]-before[k] for k in ("monotonic_ns", "cpu_ns", "usage_usec"))
    positive(elapsed, cpu, usage)
    if elapsed > 1800*SECOND or cpu > elapsed*after["vcpus"] + SECOND:
        raise ValueError("impossible worker interval")
    interval = "probe through probe sync" if context.get("kind") == SMOKE else "protected entry through science sync"
    return {**context, "schema": "s2-c-worker-telemetry-v2",
            "method": interval + ", process_time, Linux RUSAGE_SELF KiB x 1024, cgroup v2",
            "before": before, "after": after, "elapsed_ns": elapsed, "process_cpu_ns": cpu,
            "service_cpu_usec": usage}


def check_worker(raw, consumed, files, descriptor):
    return check_measurements(raw, binding(consumed, files), descriptor)


def v2_allocation(record):
    if canonical([record[k] for k in ("vcpus", "memory", "output_bytes")]) != canonical([4, 12288, 32*2**30]):
        raise PermissionError("wrong exact V2 allocation")


def check_measurements(raw, context, descriptor):
    if context.get("mode") == EMPIRICAL_PROTECTED:
        v2_allocation(descriptor)
    record = parse(raw)
    row = record["after"]
    if (raw != canonical(measured_record(context, record["before"], row))
            or row["vcpus"] != descriptor["vcpus"] or row["affinity"] != row["vcpus"]
            or row["mem_total_bytes"] > descriptor["memory"]*2**20
            or row["peak_bytes"] > descriptor["memory"]*2**20):
        raise PermissionError("foreign worker telemetry or wrong guest envelope")
    return row


def _canonical_path(raw):
    path = Path(raw)
    if not path.is_absolute() or path == path.parent or ".." in path.parts or str(path) != os.fspath(raw):
        raise PermissionError("S2 requires an absolute canonical namespace")
    return path


def _overlap(left, right):
    return left.is_relative_to(right) or right.is_relative_to(left)


def _mount_targets():
    for line in Path("/proc/self/mountinfo").read_bytes().splitlines():
        target = os.fsdecode(line.split()[4])
        yield Path(re.sub(r"\\([0-7]{3})", lambda m: chr(int(m[1], 8)), target))


def _isolate_v2():
    suffixes = ("", "-shift", "-test", "-shift-media", "-test-media")
    old = [V1_EMPIRICAL_CONTROL.with_name(V1_EMPIRICAL_CONTROL.name+s) for s in suffixes]
    current = [EMPIRICAL_CONTROL.with_name(EMPIRICAL_CONTROL.name+s) for s in suffixes]
    if (any(_overlap(a, b) for a in (*current, DECISIONS) for b in (*old, V1_DECISIONS))
            or any(_overlap(a, DECISIONS) for a in current)
            or DECISIONS.resolve() != DECISIONS
            or any(m.is_relative_to(p) for m in _mount_targets() for p in (*current, DECISIONS))):
        raise PermissionError("overlapping or aliased V2 authority paths")


def namespace(control, stage, mode, root=None):
    """Check all paired namespaces before a lock or media can be created."""
    if mode == EMPIRICAL_PROTECTED:
        if stage not in PROTECTED_STAGES or _canonical_path(control) != EMPIRICAL_CONTROL:
            raise PermissionError("wrong empirical namespace")
        _isolate_v2()
        paths = [EMPIRICAL_CONTROL.with_name(EMPIRICAL_CONTROL.name+"-"+role)
                 for role, _ in PROTECTED_STAGES.values()]
        expected = EMPIRICAL_CONTROL.with_name(EMPIRICAL_CONTROL.name+"-"+PROTECTED_STAGES[stage][0])
        if ((root is not None and _canonical_path(root) != expected)
                or any(p.resolve() != p for p in (EMPIRICAL_CONTROL, *paths,
                                                   *(d.with_name(d.name+"-media") for d in paths)))):
            raise PermissionError("aliased empirical control or media")
        return EMPIRICAL_CONTROL, expected
    stages = PROTECTED_STAGES if mode == GENERATED_PROTECTED else STAGES
    if stage not in stages or mode not in {"synthetic-audit", "empirical-development", GENERATED_PROTECTED}:
        raise PermissionError("wrong S2 stage or namespace mode")
    control = _canonical_path(control)
    empirical = mode == "empirical-development"
    roots = ROOTS if empirical else {
        key: control.with_name(control.name + "-" + role) for key, (role, _) in ALL_STAGES.items()
    }
    expected = roots[stage]
    if empirical and control != CONTROL or root is not None and _canonical_path(root) != expected:
        raise PermissionError("control, stage and role root do not match")
    spaces = (control, *roots.values(), *(p.with_name(p.name + "-media") for p in roots.values()))
    if not empirical:
        reserved = (V1_DECISIONS, DECISIONS, V1_EMPIRICAL_CONTROL, EMPIRICAL_CONTROL,
                    *(p.with_name(p.name+suffix) for p in (V1_EMPIRICAL_CONTROL, EMPIRICAL_CONTROL)
                      for suffix in ("-shift", "-test", "-shift-media", "-test-media")), CONTROL, *ROOTS.values(), *(p.with_name(p.name + "-media") for p in ROOTS.values()),
                    CONTROL.with_name(CONTROL.name+"-media"),
                    *(Path("/home/iot")/name for name in ("thesis-s1-c", "thesis-s1-c-media",
                                                         "thesis-s1-c-empirical", "thesis-s1-c-empirical-media")))
        if (any(p.is_relative_to(r) or r.is_relative_to(p) for p in spaces for r in reserved)
                or any(part.endswith(("-pred", "-tune", "-shift", "-test", "-media")) for part in control.parts)):
            raise PermissionError("generated custody overlaps a reserved or stage namespace")
    if any(path.resolve() != path for path in spaces):
        raise PermissionError("S2 control, stage and media paths must not be aliases")
    return control, expected


def _distinct_names(first, second):
    return (all(type(name) is str and name.strip() for name in (first, second))
            and first.strip().casefold() != second.strip().casefold())


@dataclass(frozen=True)
class Registry:
    study: str
    stage: str
    mode: str
    target: str
    protocol: str
    confirmation: str
    requests: tuple[Request, ...]
    schema: str = "s2-c-registry-v1"
    authority: str = AUTHORITY

    def __post_init__(self):
        protected = self.stage in PROTECTED_STAGES
        schema = "s2-c-protected-registry-v1" if protected else "s2-c-registry-v1"
        request_type = ProtectedRequest if protected else Request
        if self.mode == EMPIRICAL_PROTECTED:
            if not protected:
                raise PermissionError("wrong empirical stage")
            request_type = EmpiricalRequest
        if (self.schema != schema or self.authority != AUTHORITY or self.stage not in ALL_STAGES
                or len(self.requests) != 5 or any(type(r) is not request_type for r in self.requests)
                or [r.fold for r in self.requests] != list(range(5))
                or len({r.run for r in self.requests}) != 5
                or len({r.parent_scope for r in self.requests}) != 5
                or any((r.study, r.stage, r.mode, r.a1b_confirmation)
                       != (self.study, self.stage, self.mode, self.confirmation) for r in self.requests)):
            raise PermissionError("invalid all-five stage registry or duplicate scope")
        require_hash(self.target)
        require_hash(self.protocol)

    @property
    def fingerprint(self):
        return identity(self)

    @classmethod
    def from_mapping(cls, value):
        value = exact_fields(value, " ".join(cls.__dataclass_fields__))
        return cls(**{**value, "requests": tuple(map(request_from_mapping, value["requests"]))})


def approvals(registry, evidence, control):
    exact_fields(evidence, "target protocol reviewer researcher")
    target, protocol, reviewer, researcher = (evidence[k] for k in ("target", "protocol", "reviewer", "researcher"))
    exact_fields(target, "schema stage mode code runtime config platform control root")
    exact_fields(protocol, "schema study stage mode reference")
    exact_fields(reviewer, "schema role name status registry target protocol reference")
    exact_fields(researcher, "schema role name status registry target protocol reviewer reference")
    req = registry.requests[0]
    if type(target["root"]) is not str:
        raise PermissionError("stage target must declare its exact root")
    control, _ = namespace(control, req.stage, req.mode, target["root"])
    if (identity(target) != registry.target or identity(protocol) != registry.protocol
            or target["control"] != str(control)
            or (target["schema"], target["stage"], target["mode"], target["code"], target["runtime"], target["config"])
            != ("s2-c-target-v1", req.stage, req.mode, req.code, req.runtime, req.config)
            or any((r.code, r.runtime, r.config) != (req.code, req.runtime, req.config) for r in registry.requests)
            or (protocol["schema"], protocol["study"], protocol["stage"], protocol["mode"])
            != ("s2-c-protocol-v1", req.study, req.stage, req.mode)
            or type(protocol["reference"]) is not str or not protocol["reference"].strip()):
        raise PermissionError("stage target, protocol or runtime is not the exact approved projection")
    require_hash(target["platform"])
    for record, role, status, schema in (
        (reviewer, "independent-eng", "PASS", "s2-c-review-v1"),
        (researcher, "researcher", "APPROVED", "s2-c-decision-v1"),
    ):
        if ((record["schema"], record["role"], record["status"], record["registry"], record["target"],
             record["protocol"]) != (schema, role, status, registry.fingerprint, registry.target, registry.protocol)
                or any(type(record[k]) is not str or not record[k].strip() for k in ("name", "reference"))):
            raise PermissionError("exact named stage-specific review and researcher approval required")
    if not _distinct_names(reviewer["name"], researcher["name"]) or researcher["reviewer"] != identity(reviewer):
        raise PermissionError("researcher decision must follow a distinct exact review")
    return identity(reviewer), identity(researcher)


# Generated SHIFT accepted by ENG d640185 and RES ada923d. The baseline
# normalizes only this module to its 1053f85 digest to avoid self-reference.
ACCEPTED_SHIFT = ("d63c1c5e817ff6933b79df639ee685003b030cd010903fbbd12e5a9fbf2c8274",
                  "32c31686994a71b9b69c4d4e11633fbed769dcd37c0c4bbf907ce4b122aeb439")
TELEMETRY_EXPORT = "f82c65838cd432df04aac2d620c89abb974a3d07744d5a107056da11e510a671"
TELEMETRY_MODULE = "3b3e339b7ee02e6aa1512332be6f17c2420456e549bd239b4c6054d2d8660ca3"


def _test_transition(target, accepted, original):
    raw = regular_file(target, "runtime.json")
    runtime = parse(raw)
    if (runtime["schema"] != "s2-c-runtime-v1" or runtime["settings"] != original["settings"]
            or identity(dict(runtime, code=original["code"])) != original["runtime"]):
        raise PermissionError("TEST changed SHIFT settings or non-code runtime fields")
    if ((accepted["registry"], accepted["chain"]) != ACCEPTED_SHIFT
            or (accepted["eng"]["name"], accepted["res"]["name"]) != ("ENG", "RES")):
        raise PermissionError("unauthorized generated SHIFT predecessor")
    manifest = regular_file(target, "source.sha256")
    # Reverse exactly one digest substitution to avoid embedding a hash of
    # this file in itself. The controller also verifies every exported byte.
    suffix = b"  src/thesis_lab/s2_trusted.py\n"
    current = sha(Path(__file__).read_bytes()).encode() + suffix
    baseline = manifest.replace(current, TELEMETRY_MODULE.encode() + suffix)
    if (manifest.count(current) != 1 or sha(baseline) != TELEMETRY_EXPORT
            or sha(manifest) != runtime["code"]):
        raise PermissionError("unauthorized TEST source transition")
    successor = dict(original, code=runtime["code"], runtime=sha(raw))
    transition = identity(("s2-c-generated-shift-test-v1", identity(accepted),
                           identity(original), identity(successor)))
    return transition, identity(successor), original["freeze"]


RECOVERY_SUFFIX = "-recovery02"
RECOVERY01_EXPORT = "89355aa3ce24c4a13524ba7b13c223b5d221b70aaed9d8b8e53aca6d5327ed47"


def recovery_parent(control):
    if not control.name.endswith(RECOVERY_SUFFIX):
        raise PermissionError("only one fresh Recovery02 sibling is admitted")
    parent = control.with_name(control.name.removesuffix(RECOVERY_SUFFIX))
    if parent.name.endswith(RECOVERY_SUFFIX):
        raise PermissionError("no cascading recovery")
    namespace(parent, "S2-TEST", GENERATED_PROTECTED)
    return parent


def stopped_test(parent, original, accepted):
    events, chain = closed_events(parent/"test.sqlite")
    first = events[0]
    registry = Registry.from_mapping(first["registry"])
    if ([e["event"] for e in events] != ["precommit", "authorize", "consume", "input-sealed",
                                         "launch", "quarantine", "close"]
            or first.get("protected_seal") != V2
            or (registry.stage, registry.mode) != ("S2-TEST", GENERATED_PROTECTED)):
        raise PermissionError("Recovery01 must be closed after one failed physical launch")
    reviewer, researcher = approvals(registry, first["evidence"], parent)
    req = registry.requests[0]
    release = Release(req, registry.fingerprint, reviewer, researcher)
    consumed = Consumed.for_release(release)
    claims = parent/"test.claims"
    _, root = namespace(parent, registry.stage, registry.mode)
    runtime = parse(regular_file(root, "runtime.json"))
    old = dict(original, code=RECOVERY01_EXPORT, runtime=identity(runtime))
    prior = identity(("s2-c-generated-shift-test-v1", identity(accepted), identity(original), identity(old)))
    summary = [dict(fold=i, status="NOT_ATTEMPTED" if i else "STOP", manifest=None) for i in range(5)]
    launch = events[4]
    folder = root/"fold0"
    intent = parse(regular_file(folder, "media-acl-intent.json"))
    if (runtime["code"] != RECOVERY01_EXPORT or sha(regular_file(root, "source.sha256")) != RECOVERY01_EXPORT
            or identity(dict(runtime, code=original["code"])) != original["runtime"]
            or any((r.code, r.runtime, r.freeze, r.prereg, r.prerequisite, r.config) !=
                   (old["code"], old["runtime"], old["freeze"], identity(old), prior, old["settings"])
                   for r in registry.requests)
            or any(e["scope"] != req.scope for e in events[1:-1])
            or first["evidence"]["protocol"]["reference"] != identity(old)
            or events[1]["release"] != release.fingerprint or events[2]["consumed"] != consumed.fingerprint
            or {p.name for p in claims.iterdir()} != {"registry", req.scope}
            or parse(regular_file(claims, "registry")) != registry.fingerprint
            or parse(regular_file(claims, req.scope)) != consumed.fingerprint
            or identity(launch["descriptor"]) != req.descriptor or launch["iso"] != require_hash(events[3]["iso"])
            or intent["payload"]["immutable"]["input"] != launch["iso"]
            or intent["payload"]["scope"] != req.scope or intent["payload"]["descriptor"] != req.descriptor
            or intent["sha256"] != identity(intent["payload"])
            or parse(regular_file(folder, "media-acl-restored.json")) != {"intent": identity(intent)}
            or os.path.lexists(folder/"sealed") or events[5]["reason"] != "failed-stage-execution"
            or events[-1]["summary"] != summary):
        raise PermissionError("invalid consumed Recovery01 quarantine or custody")
    return identity(("job_b23b05ed7983", registry.fingerprint, chain, consumed.fingerprint, identity(intent)))


def verify_smoke(control, target):
    root = control.with_name(control.name+"-smoke")
    folder = root/"fold0"
    receipt = parse(regular_file(folder, "smoke-resource.json"))
    launch = parse(regular_file(folder, "smoke-launch.json"))
    d = launch["descriptor"]
    scope = identity(d)
    worker = regular_file(folder, SIDECAR)
    metrics = receipt["metrics"]
    runtime = regular_file(target, "runtime.json")
    platform = parse(regular_file(root, "platform.json"))
    candidate = parse(regular_file(target, "platform.json"))
    challenge = dict(kind=SMOKE, scope=scope, code=parse(runtime)["code"], runtime=sha(runtime))
    intent = parse(regular_file(folder, "media-acl-intent.json"))
    positive(receipt["start_ns"], receipt["elapsed_ns"])
    start = receipt["start_ns"]
    qemu = metrics["qemu"]
    if (receipt["schema"] != SMOKE or launch != receipt["launch"] or launch["scope"] != scope
            or d["stage"] != SMOKE or d["platform"] != identity(platform)
            or d["code"] != challenge["code"] or d["runtime"] != challenge["runtime"]
            or (d["vcpus"], d["memory"], d["output_bytes"]) != (4, 8192, 4*2**30)
            or d["base"] != str(root.with_name(root.name+"-media")/"base.qcow2")
            or not (start <= qemu["observer_start_ns"] <= qemu["domain_absent_ns"] <= start + receipt["elapsed_ns"])
            or regular_file(root, "runtime.json") != runtime
            or sha(regular_file(root, "source.sha256")) != d["code"]
            or qemu["process"]["emulator_sha256"] != platform["versions"]["qemu_emulator_sha256"]
            or receipt["worker"] != sha(worker) or not 0 < receipt["elapsed_ns"] < 1800*SECOND
            or metrics["qemu"]["effective_xml_sha256"] != sha(regular_file(folder, "effective-domain.xml"))
            or metrics["qemu"]["process"] != parse(regular_file(folder, "media-process.json"))
            or metrics["restored"] != parse(regular_file(folder, "media-acl-restored.json"))
            or metrics["restored"] != {"intent": identity(intent)} or intent["sha256"] != identity(intent["payload"])
            or intent["payload"]["descriptor"] != scope or intent["payload"]["scope"] != scope
            or intent["payload"]["immutable"] != {"base": d["base_hash"], "input": require_hash(launch["iso"])}
            or platform["versions"].pop("media_policy_sha256") != sha(regular_file(root, "media-policy.json"))
            or candidate["versions"].pop("media_policy_sha256") != sha(regular_file(target, "media-policy.json"))
            or platform != candidate):
        raise PermissionError("missing or foreign physical smoke evidence")
    check_measurements(worker, dict(challenge, outputs=artifact_index(smoke_marker(challenge))), d)
    check_physical(metrics, scope, d)
    if target != root:
        witness = parse(regular_file(folder, "smoke-complete.json"))
        if (witness["receipt"] != identity(receipt)
                or not receipt["elapsed_ns"] <= witness["end_ns"]-receipt["start_ns"] < 1800*SECOND):
            raise PermissionError("missing or late smoke witness")
    return identity(receipt), d


def protected_prerequisite(control, stage):
    """TEST sees an accepted terminal SHIFT projection, never a foreign worker payload."""
    if stage == "S2-SHIFT":
        return None
    if stage != "S2-TEST":
        raise PermissionError("unknown protected stage")
    successor = control
    recovery = control.name.endswith(RECOVERY_SUFFIX)
    if recovery:
        control = recovery_parent(successor)
    journal = control/"shift.sqlite"
    if not journal.is_file():
        raise PermissionError("TEST requires a closed generated SHIFT ledger")
    events, chain = closed_events(journal)
    registry = Registry.from_mapping(events[0]["registry"])
    if registry.stage != "S2-SHIFT" or registry.mode != GENERATED_PROTECTED:
        raise PermissionError("wrong generated SHIFT predecessor")
    accepted = parse(regular_file(control/"test", "shift-acceptance.json"))
    exact_fields(accepted, "schema registry prereg freeze chain results eng res")
    if (accepted["schema"] != "s2-c-generated-shift-acceptance-v1"
            or accepted["registry"] != registry.fingerprint or accepted["chain"] != chain
            or accepted["prereg"] != registry.requests[0].prereg or accepted["freeze"] != registry.requests[0].freeze
            or len(events) != 27):
        raise PermissionError("missing exact all-five generated SHIFT terminal acceptance")
    for role in ("eng", "res"):
        review = exact_fields(accepted[role], "name status chain results")
        if (review["status"] != "PASS" or review["chain"] != chain
                or review["results"] != accepted["results"]):
            raise PermissionError("SHIFT acceptance does not bind both exact reviews")
    if not _distinct_names(accepted["eng"]["name"], accepted["res"]["name"]):
        raise PermissionError("SHIFT technical and scientific reviewers must be distinct")
    results = []
    _, root = namespace(control, "S2-SHIFT", GENERATED_PROTECTED)
    for request, finish in zip(registry.requests, events[-1]["summary"], strict=True):
        if (finish["status"], finish["fold"]) != ("SEALED", request.fold):
            raise PermissionError("SHIFT did not succeed in all five scopes")
        folder = root/f"fold{request.fold}"/"sealed"
        seal = parse(regular_file(folder, "sealed.json"))
        raw = regular_file(folder, "protected-result.json")
        expected = V2 if events[0].get("protected_seal") == V2 else "s2-c-seal-v1"
        if (seal["schema"] != expected or identity(seal) != finish["manifest"] or seal["scope"] != request.scope
                or artifact_index({"protected-result.json": raw})["protected-result.json"]
                != seal["artifacts"]["protected-result.json"]):
            raise PermissionError("SHIFT accepted science differs from its closed seal")
        result = parse(raw)
        if (result["fold"], result["scope"], result["stage"]) != (request.fold, request.scope, "S2-SHIFT"):
            raise PermissionError("wrong sealed SHIFT result")
        results.append(result)
    if accepted["results"] != [identity(result) for result in results] or shift_disposition(results) != "PASS":
        raise PermissionError("SHIFT did not pass all-five strict A1c and structural criteria")
    # The acceptance always binds the original lock. Only the implementation
    # identities may change when deriving the separately approved TEST lock.
    first = registry.requests[0]
    lock = dict(schema="s2-c-generated-prereg-v1", state="LOCKED", freeze=first.freeze,
                settings=first.config, code=first.code, runtime=first.runtime)
    if identity(lock) != accepted["prereg"]:
        raise PermissionError("unrecognized historical SHIFT lock")
    _, target = namespace(successor, stage, GENERATED_PROTECTED)
    if recovery:
        transition, prereg, freeze = _test_transition(target, accepted, lock)
        stopped = stopped_test(control, lock, accepted)
        smoke, _ = verify_smoke(successor, target)
        return identity(("s2-c-recovery02-v1", transition, stopped, smoke)), prereg, freeze
    if os.path.lexists(target/"runtime.json"):
        return _test_transition(target, accepted, lock)
    return identity(accepted), identity(lock), accepted["freeze"]


def generated_prerequisite(control, stage, lock):
    predecessor = protected_prerequisite(control, stage)
    if predecessor is None:
        return identity(lock)
    if predecessor[1:] != (identity(lock), lock["freeze"]):
        raise PermissionError("TEST lock differs from the authorized SHIFT transition")
    return predecessor[0]


def protected_authority(control, registry, evidence):
    """Verify all five generated declarations and the locked mock PREREG before access."""
    if registry.mode == EMPIRICAL_PROTECTED:
        return empirical_authority(control, registry, evidence)
    if registry.mode != GENERATED_PROTECTED:
        raise PermissionError("unknown protected mode")
    req = registry.requests[0]
    folder = control/req.role
    record = parse(regular_file(folder, "protected-authority.json"))
    exact_fields(record, "schema prereg freeze")
    lock, freeze = record["prereg"], record["freeze"]
    exact_fields(lock, "schema state freeze code runtime settings")
    exact_fields(freeze, "schema source runtime folds")
    if (
        record["schema"] != "s2-c-generated-protected-authority-v1"
        or lock != {"schema": "s2-c-generated-prereg-v1", "state": "LOCKED",
                    "freeze": identity(freeze), "code": req.code, "runtime": req.runtime, "settings": req.config}
        or freeze["schema"] != "s2-c-generated-freeze-v1" or len(freeze["folds"]) != 5
        or evidence["protocol"]["reference"] != identity(lock)
    ):
        raise PermissionError("wrong or unlocked generated PREREG or frozen authority")
    prerequisite = generated_prerequisite(control, req.stage, lock)
    for request, fold in zip(registry.requests, freeze["folds"], strict=True):
        exact_fields(fold, "fold manifest seal upstream")
        if (
            (request.code, request.runtime, request.config) != (lock["code"], lock["runtime"], lock["settings"])
            or (request.prereg, request.freeze, request.prerequisite, request.historical_source,
             request.historical_runtime, request.a1b_confirmation)
            != (identity(lock), identity(freeze), prerequisite, freeze["source"], freeze["runtime"],
                req.a1b_confirmation)
            or (request.fold, request.a1b_manifest, request.parent_scope, request.upstream_manifest)
            != (fold["fold"], fold["manifest"], fold["seal"], fold["upstream"])
        ):
            raise PermissionError("protected request differs from the exact frozen or prior scope")
    return record


@dataclass(frozen=True)
class Release:
    request: Request
    registry: str
    reviewer: str
    researcher: str
    schema: str = "s2-c-release-v1"
    authority: str = AUTHORITY

    def __post_init__(self):
        if self.schema != "s2-c-release-v1" or self.authority != AUTHORITY or type(self.request) not in {Request, ProtectedRequest, EmpiricalRequest}:
            raise PermissionError("invalid stage release")
        for value in (self.registry, self.reviewer, self.researcher):
            require_hash(value)

    @classmethod
    def from_mapping(cls, value):
        value = exact_fields(value, " ".join(cls.__dataclass_fields__))
        return cls(**{**value, "request": request_from_mapping(value["request"])})

    @property
    def fingerprint(self):
        return identity(self)


@dataclass(frozen=True)
class Consumed:
    request: Request
    release: str
    scope: str
    consume: str
    schema: str = "s2-c-consumed-v1"
    authority: str = AUTHORITY

    def __post_init__(self):
        if (self.schema != "s2-c-consumed-v1" or self.authority != AUTHORITY or type(self.request) not in {Request, ProtectedRequest, EmpiricalRequest}
                or self.scope != self.request.scope or self.consume != identity((self.schema, self.scope, self.release))):
            raise PermissionError("invalid exact consumed projection")
        require_hash(self.release)

    @classmethod
    def from_mapping(cls, value):
        value = exact_fields(value, " ".join(cls.__dataclass_fields__))
        return cls(**{**value, "request": request_from_mapping(value["request"])})

    @classmethod
    def for_release(cls, release):
        scope = release.request.scope
        return cls(release.request, release.fingerprint, scope, identity(("s2-c-consumed-v1", scope, release.fingerprint)))

    @property
    def fingerprint(self):
        return identity(self)


def seal_record(consumed, files):
    if set(files) != set(INVENTORIES[consumed.request.stage]):
        raise PermissionError("unexpected worker output files")
    if consumed.request.stage in PROTECTED_STAGES:
        request = consumed.request
        result = parse(files["protected-result.json"])
        plan = parse(files["protected-plan.json"])
        local_plan = ProtectedPlan.from_bytes(canonical(plan["plan"]))
        cohort = request_cohort(local_plan, request)
        if (
            (result["schema"], result["stage"], result["role"], result["fold"], result["scope"],
             result["code"], result["runtime"]) !=
            ("s2-c-protected-result-v1", request.stage, request.role, request.fold, request.scope,
             request.code, request.runtime)
            or (result["structural"], result["reporting"], result["fit_count"]) != (*protected_completion(cohort), 0)
            or any(record.get("cohort") != cohort for record in
                   (result, plan, parse(files["reporting-results.json"])))
            or (local_plan.role, local_plan.fold, local_plan.a1b_manifest) !=
            (request.role, request.fold, request.a1b_manifest)
            or result["artifacts"] != artifact_index({k: v for k, v in files.items() if k != "protected-result.json"})
            or (plan["scope"], plan["prereg"], plan["freeze"], identity(plan["plan"])) !=
            (request.scope, request.prereg, request.freeze, request.plan)
            or result["inventory"] != plan["plan"]["inventory"]
        ):
            raise PermissionError("protected worker result does not bind complete successful artifacts")
    return {"schema": "s2-c-seal-v1", "authority": AUTHORITY, "stage": consumed.request.stage,
            "fold": consumed.request.fold, "scope": consumed.scope, "consumed": consumed.fingerprint,
            "descriptor": consumed.request.descriptor, "artifacts": artifact_index(files)}


def verify_upstream(request, pred, consumed, seal, files):
    exact_fields(seal, "schema authority stage fold scope consumed descriptor artifacts")
    if (request.stage != "S2-TUNE" or pred.stage != "S2-PRED" or consumed.request != pred
            or (request.fold, request.mode, request.a1b_confirmation, request.a1b_manifest,
                request.config, request.code, request.runtime)
            != (pred.fold, pred.mode, pred.a1b_confirmation, pred.a1b_manifest, pred.config, pred.code, pred.runtime)
            or request.parent_scope != pred.scope or request.upstream_manifest != identity(seal)
            or seal_record(consumed, files) != seal):
        raise PermissionError("not the exact own-fold sealed upstream PRED result")
    verify_inventory(files, PRED_FILES, seal["artifacts"])


def coverage(target, samples, started, admitted, gone, detached):
    positive(target["pid"], target["start"], started, admitted, gone, detached)
    for key in ("uuid", "boot"):
        if str(UUID(target[key])) != target[key]:
            raise ValueError("invalid observer identity")
    if not samples or not started <= admitted <= samples[0]["at_ns"] <= samples[-1]["at_ns"] <= gone <= detached:
        raise ValueError("missing or inverted QEMU coverage")
    gaps = []
    previous = None
    for sample in samples:
        positive(sample["rss_bytes"], sample["at_ns"])
        ticks = sample["cpu_ticks"]
        if (any(sample[k] != v for k, v in target.items()) or type(ticks) is not int or ticks < 0
                or sample["observed_hwm_bytes"] != "unavailable"
                and sample["observed_hwm_bytes"] < sample["rss_bytes"]):
            raise ValueError("foreign or invalid QEMU sample")
        if previous:
            gap = sample["at_ns"] - previous["at_ns"]
            if not 0 < gap <= 2*SECOND or ticks < previous["cpu_ticks"]:
                raise ValueError("live sample gap or CPU regression")
            gaps.append(gap)
        previous = sample
    first, last = samples[0]["at_ns"], samples[-1]["at_ns"]
    if first-admitted > SECOND or gone-last > 2*SECOND:
        raise ValueError("QEMU admission or exit observation gap")
    frequency = os.sysconf("SC_CLK_TCK")
    positive(frequency)
    return dict(target=target, samples=samples, target_interval_ns=SECOND, intervals_ns=gaps,
                ticks_per_second=frequency, observed_max_rss_bytes=max(s["rss_bytes"] for s in samples),
                observer_start_ns=started, admission_seen_ns=admitted, process_end_bound_ns=gone,
                domain_absent_ns=detached, startup_blind_ns=first-started, teardown_blind_ns=detached-last,
                covered_ns=last-first, cgroup_memory="unavailable, optional host charge not collected")


def check_physical(metrics, scope, descriptor):
    exact_fields(metrics, "execution headroom launch_headroom qemu disk restored worker_systemd qemu_systemd")
    if (metrics["execution"] != "physical" or metrics["qemu"]["target"]["scope"] != scope
            or metrics["qemu"]["target"]["uuid"] != descriptor["uuid"]
            or not metrics["qemu"]["samples"] or metrics["disk"]["state"] != "clean"
            or metrics["disk"]["logical_bytes"] != descriptor["output_bytes"]):
        raise ValueError("missing physical evidence")
    qemu = metrics["qemu"]
    computed = coverage(qemu["target"], qemu["samples"], qemu["observer_start_ns"],
                        qemu["admission_seen_ns"], qemu["process_end_bound_ns"], qemu["domain_absent_ns"])
    if any(qemu[k] != v for k, v in computed.items()):
        raise ValueError("inconsistent observation coverage")
    require_hash(qemu["effective_xml_sha256"])
    process = qemu["process"]
    require_hash(process["emulator_sha256"])
    if any(process[k] != qemu["target"][k] for k in ("scope", "pid", "start")):
        raise PermissionError("foreign paused process")
    for key in ("headroom", "launch_headroom"):
        room = metrics[key]
        if (room["available_memory_bytes"] < descriptor["memory"]*2**20
                or room["media_free_bytes"] < descriptor["output_bytes"]
                or room["evidence_free_bytes"] < 2*descriptor["output_bytes"]):
            raise ValueError("insufficient headroom")
    disk = metrics["disk"]
    positive(disk["allocated_bytes"], disk["free_bytes"])
    if not disk["free_bytes"] < disk["capacity_bytes"] <= disk["logical_bytes"]:
        raise ValueError("invalid filesystem capacity")
    require_hash(metrics["restored"]["intent"])
    for name in ("worker_systemd", "qemu_systemd"):
        entry = metrics[name]
        if "unavailable" in entry:
            if "cpu_ns" in entry or not isinstance(entry["unavailable"], str) or not entry["unavailable"].strip():
                raise ValueError("ambiguous systemd availability")
        elif type(entry["cpu_ns"]) is not int or not 0 <= entry["cpu_ns"] < 2**64-1:
            raise ValueError("invalid systemd CPU")


def require_v2_output_reserve(disk):
    """Compare worker-usable free space with the nominal raw allocation."""
    logical, capacity, free, reserved, usable = (disk.get(key) for key in (
        "logical_bytes", "capacity_bytes", "free_bytes", "reserved_bytes", "usable_free_bytes"))
    if (any(type(n) is not int for n in (logical, capacity, free, reserved, usable))
            or not 0 <= reserved <= free < capacity <= logical
            or usable != free - reserved or 5 * usable < logical):
        raise ValueError("missing or insufficient V2 output-disk reserve")


def telemetry_index(consumed, registry, descriptor, files, start, metrics, worker):
    r = consumed.request
    logical = r.mode == GENERATED_PROTECTED and r.fold != 0
    operational = {}
    if logical:
        exact_fields(metrics, "execution pid boot process_cpu_ns elapsed_ns rss_hwm_bytes method")
        positive(metrics["pid"], metrics["process_cpu_ns"], metrics["elapsed_ns"], metrics["rss_hwm_bytes"])
        if worker is not None or metrics["execution"] != "generated-logical":
            raise ValueError("unexpected physical measurements")
    else:
        check_physical(metrics, r.scope, descriptor)
        if r.mode == EMPIRICAL_PROTECTED:
            require_v2_output_reserve(metrics["disk"])
        check_worker(worker, consumed, files, descriptor)
        operational[SIDECAR] = worker
    scientific = sum(map(len, files.values()))
    if scientific + len(worker or b"") > descriptor["output_bytes"]:
        raise ValueError("protected output exceeds capacity")
    operational[RESOURCE] = canonical({
        **binding(consumed, files), **metrics, "registry": registry,
        "schema": "s2-c-protected-host-resource-v2", "host_start_ns": start,
        "host_elapsed_ns": monotonic_ns()-start, "scientific_output_bytes": scientific,
        "output_capacity": descriptor["output_bytes"], "worker": artifact_index(operational),
    })
    return operational


def terminal_events(events, *, verify=False):
    """Only a witnessed, timely v2 commit projects to a successful sealed event."""
    if not events or "protected_seal" not in events[0]:
        if any(event["event"] == "protected-commit" for event in events):
            raise PermissionError("unversioned protected commit")
        return events
    if events[0]["protected_seal"] != V2:
        raise PermissionError("unsupported protected seal")
    result = []
    launches = {}
    for event in events:
        if event["event"] == "launch":
            launches[event["scope"]] = event["descriptor"]
        if event["event"] == "sealed":
            raise PermissionError("protected seal downgrade")
        if event["event"] == "protected-commit":
            folder = Path(launches[event["scope"]]["sealed"])
            try:
                witness = parse(regular_file(folder, "completion.json"))
            except FileNotFoundError:
                if events[-1]["event"] == "close" and not any(
                        e["event"] == "quarantine" and e["scope"] == event["scope"] for e in events):
                    raise PermissionError("missing protected invocation witness")
            else:
                if (witness["commit"] != identity(event)
                        or not event["started_ns"] <= witness["committed_ns"] < event["started_ns"]+1800*SECOND):
                    raise PermissionError("invalid or late protected invocation")
                if verify:
                    seal = parse(regular_file(folder, "sealed.json"))
                    if (identity(seal) != event["manifest"] or seal["schema"] != V2
                            or seal["scope"] != event["scope"]):
                        raise PermissionError("changed protected seal")
                    names = set(seal["artifacts"]) | {"completion.json", "sealed.json"}
                    if {p.name for p in folder.iterdir()} != names:
                        raise PermissionError("changed sealed inventory")
                    for base, index in ((folder, seal["artifacts"]), (folder.parent, seal["operational"])):
                        for name, entry in index.items():
                            if artifact_index({name: regular_file(base, name)})[name] != entry:
                                raise PermissionError("changed protected evidence")
                event = dict(event, event="sealed")
        result.append(event)
    return result


class StageLedger(TrustedLedger):
    """Reuse the accepted SQLite hash chain, locking and terminal disposition."""

    def __init__(self, control, stage, *, mode="synthetic-audit"):
        self.control, _ = namespace(control, stage, mode)
        self.stage = stage
        self.mode = mode
        super().__init__(self.control/(ALL_STAGES[stage][0]+".sqlite"))
        self.lock_path = self.control/"s2.lock"

    @staticmethod
    def _registry(events):
        if not events or events[0]["event"] != "precommit":
            raise PermissionError("no precommitted S2 registry")
        return Registry.from_mapping(events[0]["registry"])

    def _read(self):
        return terminal_events(super()._read())

    def close_batch(self):
        terminal_events(super()._read(), verify=True)
        return super().close_batch()

    def _recover(self):
        events = self._read()
        registry = self._registry(events)
        approvals(registry, events[0]["evidence"], self.control)
        if (registry.stage, registry.mode) != (self.stage, self.mode) or parse(regular_file(self.claims, "registry")) != registry.fingerprint:
            raise PermissionError("mismatched stage claim journal")
        local = {request.scope for request in registry.requests}
        marked = {path.name for path in self.claims.iterdir()} - {"registry"}
        consumed = {e["scope"]: e["consumed"] for e in events if e["event"] == "consume"}
        terminal = {e["scope"] for e in events if e["event"] in {"sealed", "quarantine"}}
        if not (marked | consumed.keys()) <= local or (terminal & consumed.keys()) - marked:
            raise PermissionError("invalid S2 persistent claim inventory")
        for scope in marked & consumed.keys():
            if parse(regular_file(self.claims, scope)) != consumed[scope]:
                raise PermissionError("consume journal differs from its durable claim")
        for scope in sorted((marked | consumed.keys()) - terminal):
            self.quarantine(scope, "restart-or-uncertain-consumption")

    def precommit(self, registry, evidence, *, verify_parent):
        self._need_lock()
        if type(registry) is not Registry or (registry.stage, registry.mode) != (self.stage, self.mode):
            raise PermissionError("wrong stage registry")
        approvals(registry, evidence, self.control)
        if registry.stage == "S2-TEST" and registry.mode == GENERATED_PROTECTED:
            recovery_parent(self.control)
        if registry.stage in PROTECTED_STAGES:
            protected_authority(self.control, registry, evidence)
        verify_parent(registry)
        if self.stage == "S2-TUNE":
            accepted_pred_closure(self.control, parse(regular_file(self.control, "pred-acceptance.json")), registry)
        other = self.control/("tune.sqlite" if self.stage == "S2-PRED" else "pred.sqlite")
        if self.stage == "S2-PRED" and (other.exists() or other.with_suffix(".claims").exists()):
            raise PermissionError("cannot replace the PRED parent of any TUNE registry")
        if self.path.exists() or self.claims.exists():
            raise PermissionError("S2 stage registry is already bound")
        self.claims.mkdir(mode=0o700)
        write_private(self.claims/"registry", canonical(registry.fingerprint))
        fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW, 0o600)
        os.close(fd)
        sync_directory(self.claims)
        sync_directory(self.control)
        db = self._connect()
        try:
            db.execute("CREATE TABLE events(seq INTEGER PRIMARY KEY,digest TEXT UNIQUE NOT NULL,data BLOB NOT NULL)")
        finally:
            db.close()
        version = {"protected_seal": V2} if registry.stage in PROTECTED_STAGES else {}
        self._append({"event": "precommit", **version, "registry": parse(canonical(registry)), "evidence": evidence},
                     lambda events: None)

    def verify_precommit(self, registry, evidence):
        current = self._read()[0]
        if self._registry([current]) != registry or current["evidence"] != evidence:
            raise PermissionError("supplied stage authority differs from precommit")

    def release_for(self, fold):
        events = self._read()
        registry = self._registry(events)
        if type(fold) is not int or fold not in range(5) or registry.stage != self.stage:
            raise PermissionError("wrong fold or stage")
        reviewer, researcher = approvals(registry, events[0]["evidence"], self.control)
        if registry.stage == "S2-TEST" and registry.mode == GENERATED_PROTECTED:
            recovery_parent(self.control)
        if registry.stage in PROTECTED_STAGES:
            protected_authority(self.control, registry, events[0]["evidence"])
        return Release(registry.requests[fold], registry.fingerprint, reviewer, researcher)

    def authorize(self, release):
        if type(release) is not Release or release != self.release_for(release.request.fold):
            raise PermissionError("wrong exact stage release")
        scope = release.request.scope
        def check(events):
            events = terminal_events(events)
            self._open_batch(events)
            if self.stage in PROTECTED_STAGES and events[0].get("protected_seal") != V2:
                raise PermissionError("historical protected journals are read-only")
            if self._local(events, scope) or [e["fold"] for e in events if e["event"] == "sealed"] != list(range(release.request.fold)):
                raise PermissionError("duplicate authority or out-of-order fold")
        self._append({"event": "authorize", "scope": scope, "release": release.fingerprint}, check)
        self._authorized.add(scope)

    def consume_once(self, release):
        if type(release) is not Release or release != self.release_for(release.request.fold):
            raise PermissionError("wrong exact stage release")
        consumed = Consumed.for_release(release)
        scope = consumed.scope
        with self._mutex:
            def check(events):
                self._open_batch(events)
                if (scope not in self._authorized or self._live is not None
                        or self._local(events, scope) != [{"event": "authorize", "scope": scope,
                                                          "release": release.fingerprint}]):
                    raise PermissionError("scope not available for one-use consume")
            check(self._read())
            claim = self.claims/scope
            try:
                write_private(claim, canonical(consumed.fingerprint))
                sync_directory(self.claims)
                self._append({"event": "consume", "scope": scope, "consumed": consumed.fingerprint}, check)
            except BaseException:
                if claim.exists():
                    self.quarantine(scope, "uncertain-consume")
                raise
            self._authorized.remove(scope)
            self._live = consumed
            return consumed

    def require_live(self, consumed, *, phase):
        if type(consumed) is not Consumed or self._live != consumed:
            raise PermissionError("no live exact S2 capability")
        events = self._read()
        self._open_batch(events)
        if self._local(events, consumed.scope)[-1]["event"] != phase:
            raise PermissionError("wrong stage execution phase")

    def _advance(self, consumed, phase, event):
        self.require_live(consumed, phase=phase)
        def check(events):
            self._open_batch(events)
            if self._local(events, consumed.scope)[-1]["event"] != phase:
                raise PermissionError("stage changed before durable event")
        self._append({"scope": consumed.scope, **event}, check)

    def seal_input(self, consumed, iso_hash):
        self._advance(consumed, "consume", {"event": "input-sealed", "iso": require_hash(iso_hash)})

    def launch_once(self, consumed, descriptor, iso_hash):
        self.require_live(consumed, phase="input-sealed")
        local = self._local(self._read(), consumed.scope)
        if identity(descriptor) != consumed.request.descriptor or local[-1]["iso"] != require_hash(iso_hash):
            raise PermissionError("launch descriptor or ISO differs from exact stage scope")
        self._advance(consumed, "input-sealed", {"event": "launch", "descriptor": descriptor, "iso": iso_hash})

    def seal_rebuilt(self, consumed, files, rebuild, *, start=None, metrics=None, worker=None):
        self.require_live(consumed, phase="launch")
        protected = consumed.request.stage in PROTECTED_STAGES
        if protected and start is not None:
            remaining(start)
        checked = rebuild(files)
        if checked != files:
            raise ValueError("multi-file worker output differs from authoritative reconstruction")
        manifest = seal_record(consumed, files)
        descriptor = self._local(self._read(), consumed.scope)[-1]["descriptor"]
        destination = Path(descriptor["sealed"])
        if destination.exists() or destination.is_symlink():
            raise PermissionError("no replacement of a consumed output")
        if protected:
            if start is None or metrics is None or self._read()[0].get("protected_seal") != V2:
                raise PermissionError("new protected execution requires v2 evidence")
            remaining(start)
            registry = self._registry(self._read()).fingerprint
            operational = telemetry_index(consumed, registry, descriptor, files, start, metrics, worker)
            for name, raw in operational.items():
                write_private(destination.parent/name, raw)
            sync_directory(destination.parent)
            manifest.update(schema=V2, operational=artifact_index(operational), registry=registry)
        staging = destination.with_name(".s2-seal-staging")
        staging.mkdir(mode=0o700)
        for name, raw in sorted(files.items()):
            write_private(staging/name, raw)
        write_private(staging/"sealed.json", canonical(manifest))
        sync_directory(staging)
        event = {"event": "sealed", "fold": consumed.request.fold, "manifest": identity(manifest)}
        if protected:
            for folder, contents in ((staging, files), (destination.parent, operational)):
                if any(regular_file(folder, name) != raw for name, raw in contents.items()):
                    raise PermissionError("changed evidence during sealing")
            if regular_file(staging, "sealed.json") != canonical(manifest):
                raise PermissionError("changed staged seal")
            event.update(event="protected-commit", started_ns=start, scope=consumed.scope)
            def check(events):
                self._open_batch(events)
                if self._local(events, consumed.scope)[-1]["event"] != "launch":
                    raise PermissionError("unexpected phase before commit")
                remaining(start)
            self._append(event, check)
            remaining(start)
            write_private(staging/"completion.json", canonical({
                "commit": identity(event), "committed_ns": monotonic_ns(),
            }))
            sync_directory(staging)
            remaining(start)
        staging.rename(destination)
        try:
            sync_directory(destination.parent)
            if protected:
                remaining(start)
            else:
                self._advance(consumed, "launch", event)
        except BaseException:
            if protected:
                destination.rename(staging)
                sync_directory(destination.parent)
            raise
        self._live = None
        return manifest


def closed_events(journal):
    """Read an immutable, already sealed SQLite journal without admitting it."""
    path = Path(journal)
    if not path.is_absolute() or path.resolve() != path or any(
        Path(str(path)+suffix).exists() for suffix in ("-wal", "-journal", "-shm")
    ):
        raise PermissionError("historical ledger has uncertain SQLite sidecars or path")
    db = sqlite3.connect(f"{path.as_uri()}?mode=ro&immutable=1", uri=True)
    try:
        events, digest = TrustedLedger._events(db)
    finally:
        db.close()
    if not events or events[0]["event"] != "precommit" or events[-1]["event"] != "close":
        raise PermissionError("upstream journal must close before release")
    return terminal_events(events, verify=True), digest


def historical_admission(root, confirmation_root, terminal_path, s1_settings):
    """Validate the one exact historical production batch without S1 admission or source reads."""
    from .s1_scope import PilotConfig, load_schedule
    from .s1_trusted import Consumed as S1Consumed
    from .s1_trusted import TrustedRegistry, TrustedRelease, check_evidence
    from .s2_scope import PRODUCTION, historical_confirmation, historical_fold, private_bytes

    root, confirmation_root = Path(root), Path(confirmation_root)
    pins = PRODUCTION
    historical_confirmation(private_bytes(confirmation_root/"confirmation.json"), pins)
    ledger = root/"host.sqlite"
    if sha(private_bytes(ledger)) != pins.ledger or sha(private_bytes(terminal_path)) != pins.terminal:
        raise PermissionError("historical ledger or accepted terminal evidence differs from its pin")
    events, _ = closed_events(ledger)
    registry = TrustedRegistry.from_mapping(events[0]["registry"])
    evidence = events[0]["evidence"]
    researcher, reviewer = check_evidence(registry, evidence)
    if registry.fingerprint != pins.registry or registry.study != pins.study or registry.mode != "empirical-pilot":
        raise PermissionError("wrong original S1 historical registry")
    claims = root/"host.claims"
    if ({p.name for p in claims.iterdir()} != {"registry", *(r.scope for r in registry.requests)}
            or parse(private_bytes(claims/"registry")) != registry.fingerprint):
        raise PermissionError("historical S1 registry claim does not match")
    accepted, summary = [], []
    for request in registry.requests:
        fold = request.fold
        folder = root/f"fold{fold}"
        release = TrustedRelease(request, researcher, reviewer, registry.fingerprint)
        consumed = S1Consumed.for_release(release)
        local = TrustedLedger._local(events, request.scope)
        result = private_bytes(folder/"sealed/result.json")
        raw_seal = private_bytes(folder/"sealed/sealed.json")
        seal = parse(raw_seal)
        if ([event["event"] for event in local] != ["authorize", "consume", "input-sealed", "launch", "sealed"]
                or local[0]["release"] != release.fingerprint or local[1]["consumed"] != consumed.fingerprint
                or parse(private_bytes(claims/request.scope)) != consumed.fingerprint
                or local[2]["iso"] != local[3]["iso"] or identity(local[3]["descriptor"]) != request.descriptor
                or local[4]["fold"] != fold or local[4]["manifest"] != identity(seal)
                or seal["consumed"] != consumed.fingerprint or seal["reserve"] != request.data
                or seal["config"] != request.config or seal["descriptor"] != request.descriptor
                or seal["schedule"] != request.schedule):
            raise PermissionError("historical event, claim, result or seal divergence")
        cfg = PilotConfig(request.mode, request.code, request.runtime, s1_settings)
        schedule = load_schedule(cfg, private_bytes(folder/"schedule.json"))
        manifest = historical_fold(private_bytes(confirmation_root/f"fold{fold}-manifest.json"),
                                   pins, fold, schedule, request, result, raw_seal,
                                   private_bytes(root/"custody"/f"fold{fold}-membership.json"))
        accepted.append((request, manifest))
        summary.append({"fold": fold, "status": "SEALED", "manifest": identity(seal)})
    if len(events) != 27 or events[-1]["summary"] != summary:
        raise PermissionError("historical batch is missing its exact all-five terminal closure")
    return tuple(accepted)


def accepted_pred_closure(control, record, tune_registry):
    """Accept only a separate exact all-five independent decision over the real PRED close."""
    exact_fields(record, "schema reviewer res status confirmation registry journal seals")
    if tune_registry.stage != "S2-TUNE":
        raise PermissionError("only TUNE can admit an upstream PRED closure")
    control, _ = namespace(control, tune_registry.stage, tune_registry.mode)
    events, journal = closed_events(control/"pred.sqlite")
    first = exact_fields(events[0], "event registry evidence")
    registry = Registry.from_mapping(first["registry"])
    reviewer, researcher = approvals(registry, first["evidence"], control)
    if (len(events) != 27 or registry.stage != "S2-PRED" or registry.mode != tune_registry.mode
            or registry.confirmation != tune_registry.confirmation
            or (record["schema"], record["status"], record["confirmation"], record["registry"], record["journal"])
            != ("s2-c-pred-acceptance-v1", "PASS", registry.confirmation, registry.fingerprint, journal)
            or record["seals"] != [req.upstream_manifest for req in tune_registry.requests]
            or not _distinct_names(record["reviewer"], record["res"])):
        raise PermissionError("TUNE lacks exact separately accepted all-five PRED closure")
    claims = control/"pred.claims"
    if ({p.name for p in claims.iterdir()} != {"registry", *(r.scope for r in registry.requests)}
            or parse(regular_file(claims, "registry")) != registry.fingerprint):
        raise PermissionError("upstream registry claim inventory differs")
    events_by_fold, summary = {}, []
    acceptance = identity(record)
    for pred, tune in zip(registry.requests, tune_registry.requests):
        release = Release(pred, registry.fingerprint, reviewer, researcher)
        consumed = Consumed.for_release(release)
        start = 1 + 5 * pred.fold
        local = events[start:start+5]
        if [entry.get("event") for entry in local] != ["authorize", "consume", "input-sealed", "launch", "sealed"]:
            raise PermissionError("wrong order in the prior PRED fold journal")
        input_seal = exact_fields(local[2], "event scope iso")
        launch = exact_fields(local[3], "event scope descriptor iso")
        iso = require_hash(input_seal["iso"])
        seal = tune.upstream_manifest
        expected = [
            {"event": "authorize", "scope": pred.scope, "release": release.fingerprint},
            {"event": "consume", "scope": pred.scope, "consumed": consumed.fingerprint},
            {"event": "input-sealed", "scope": pred.scope, "iso": iso},
            {"event": "launch", "scope": pred.scope, "descriptor": launch["descriptor"], "iso": iso},
            {"event": "sealed", "scope": pred.scope, "fold": pred.fold, "manifest": seal},
        ]
        if (canonical(local) != canonical(expected) or type(launch["descriptor"]) is not dict
                or identity(launch["descriptor"]) != pred.descriptor
                or parse(regular_file(claims, pred.scope)) != consumed.fingerprint
                or (tune.fold, tune.parent_scope, tune.prerequisite, tune.a1b_manifest,
                    tune.config, tune.code, tune.runtime)
                != (pred.fold, pred.scope, acceptance, pred.a1b_manifest, pred.config, pred.code, pred.runtime)):
            raise PermissionError("upstream release, consume, descriptor, ISO, seal or ordered scope differs")
        events_by_fold[pred.fold] = local
        summary.append({"fold": pred.fold, "status": "SEALED", "manifest": seal})
    if canonical(events[-1]) != canonical({"event": "close", "summary": summary}):
        raise PermissionError("wrong exact PRED terminal summary")
    return registry, events_by_fold


# Human decisions live outside the writable stage roots. Root attests the
# provenance of the records. The operator cannot promote a candidate file.
DECISIONS = Path("/etc/thesis-s2-protected-v2")
TUNE_REGISTRY = "2526fbf721dd0f5037c51ad098b898935de319d4f819d7c61031c97a47e2dfe7"
TUNE_CHAIN = "b6f910fd4784765f4da22d9de7ec9278a20b86c134f2c035233f99120b4e63ca"
DECISION_B = "fe67f8df6368f5b9759758096c8e078732fbaba9def68a322a0efaebf1ceaa5a"


def attested(name):
    import stat
    _isolate_v2()
    path = DECISIONS/name
    if path.resolve() != path or path.parent != DECISIONS or os.getuid() == 0:
        raise PermissionError("independent decision store required")
    for item in (DECISIONS, path):
        st = item.lstat()
        if (st.st_uid != 0 or st.st_mode & 0o022
                or item == path and (not stat.S_ISREG(st.st_mode) or st.st_nlink != 1 or st.st_mode & 0o207)):
            raise PermissionError("untrusted decision provenance")
    raw = regular_file(DECISIONS, name)
    return raw if name == "PREREG.md" else parse(raw)


def named(*values):
    if any(type(s) is not str or not s.strip() or s.strip().upper() in {"PENDING", "TBD", "HOLD"}
           for s in values):
        raise PermissionError("missing accountable decision")


def _review_references(reviews, people, subject, seen):
    """Check role-specific commitments. Factual verification stays independent."""
    if type(reviews) is not dict or set(reviews) != {"eng", "res"}:
        raise PermissionError("missing ENG/RES acceptance references")
    for role, review in reviews.items():
        digest = review.get("reference") if type(review) is dict else None
        if (type(digest) is not str or not re.fullmatch("[0-9a-f]{64}", digest)
                or digest in seen or review != dict(name=people[role], status="PASS",
                                                    subject=identity((role, subject)), reference=digest)):
            raise PermissionError("invalid or reused "+role+" acceptance reference")
        seen.add(digest)


def replacement_authority(approval, resource_policy):
    """V2-only root-attested admission; never read or mutate V1 stage roots.

    Evidence references are root-attested commitments, not independent proof
    of the assertions. Independent review must establish their factual basis.
    """
    record = exact_fields(attested("replacement.json"),
        "schema status attempt previous_lock previous_registry previous_status "
        "supplement_candidate supplement_commit supplement_blob "
        "document researcher eng res no_v3 no_adaptation "
        "v1_disposition exposure resource_acceptance")
    if (record["schema"] != "s2-c-replacement-authority-v2"
            or record["status"] != "APPROVED" or type(record["attempt"]) is not int
            or record["attempt"] != 2 or record["previous_status"] != "FAILED"
            or record["previous_lock"] != "45f15ebb1b488ed42c9ef5b45a872bbd44508ae109de73e28797a1f155d65833"
            or record["previous_registry"] != "0a7468619201b5f716a5513ed3e546901fe869b6b10ef95951d92bfdaba1cc23"
            or record["supplement_candidate"] != "7d7f5427f9aa8bedc0ce2adbedb8b426be1694fa"
            or record["supplement_commit"] != "a0ec954e41c73cb8e7deab2608fe41eb74881284"
            or record["supplement_blob"] != "ad99f34b6bb0c145cfa9e1453b571ee91339c08d"
            or record["document"] != approval["document"]
            or any(record[k] != approval[k] for k in (
                "researcher", "eng", "res", "supplement_commit", "supplement_blob"))
            or record["no_v3"] is not True or record["no_adaptation"] is not True
            or not all(_distinct_names(record[a], record[b]) for a, b in
                       (("researcher", "eng"), ("researcher", "res"), ("eng", "res")))):
        raise PermissionError("missing exact prospective V2 authority")
    seen = set()
    predecessor = (record["previous_lock"], record["previous_registry"], record["previous_status"],
                   record["supplement_candidate"], record["supplement_commit"],
                   record["supplement_blob"])
    for field, filename in (
        ("v1_disposition", "v1-disposition.json"),
        ("exposure", "exposure-attestations.json"),
        ("resource_acceptance", "resource-acceptance.json"),
    ):
        evidence = attested(filename)
        if (require_hash(record[field]) != identity(evidence)
                or type(evidence) is not dict or evidence.get("purpose") != field
                or type(evidence.get("attempt")) is not int or evidence["attempt"] != record["attempt"]
                or evidence.get("document") != record["document"]
                or evidence.get("status") != "ACCEPTED"
                or evidence.get("eng") != record["eng"]
                or evidence.get("res") != record["res"]
                or evidence.get("researcher") != record["researcher"]):
            raise PermissionError("missing accepted V2 prerequisite: "+field)
        if field == "resource_acceptance" and evidence.get("resource_policy") != resource_policy:
            raise PermissionError("stale resource acceptance")
        body = {k: v for k, v in evidence.items() if k != "reviews"}
        _review_references(evidence.get("reviews"), record, (predecessor, body), seen)
    return identity(record)


def official_lock(root):
    from .s2_scope import PRODUCTION, SETTINGS_HASH, S1_SETTINGS_HASH
    from .s2_protected import HISTORICAL_FOLDS, HISTORICAL_SOURCE, HISTORICAL_RUNTIME, HISTORICAL_FREEZE

    lock = attested("prereg.json")
    approval = exact_fields(attested("lock-decision.json"),
                            "schema researcher status draft document date eng res supplement_commit supplement_blob")
    named(approval["researcher"], approval["date"], approval["eng"], approval["res"])
    if sha(attested("PREREG.md")) != require_hash(approval["document"]):
        raise PermissionError("wrong official scientific document")
    policy = attested("policy.json")
    resources = exact_fields(attested("resources.json"),
                             "vcpus memory output_bytes guests seconds sizing eng researcher base platforms")
    named(resources["sizing"], resources["eng"], resources["researcher"])
    require_hash(resources["base"])
    for digest in exact_fields(resources["platforms"], "shift test").values():
        require_hash(digest)
    if (canonical([resources[k] for k in ("vcpus", "memory", "output_bytes", "guests")])
            != canonical([4, 12288, 32*2**30, 1])
            or type(resources["seconds"]) is not int or not 1 <= resources["seconds"] <= 1800
            or resources["researcher"] != approval["researcher"]
            or not _distinct_names(resources["eng"], approval["researcher"])):
        raise PermissionError("unapproved capacity or incompatible controller ceiling")
    replacement = replacement_authority(approval, identity(resources))
    runtime = regular_file(root, "runtime.json")
    source = sha(regular_file(root, "source.sha256"))
    draft = dict(schema="s2-c-empirical-prereg-v2", state="LOCKED", study=EMPIRICAL_STUDY,
                 replacement_authority=replacement,
                 implementation=lock["implementation"], source=source, runtime=sha(runtime),
                 settings=identity((SETTINGS_HASH, S1_SETTINGS_HASH)), freeze=HISTORICAL_FREEZE,
                 historical_source=HISTORICAL_SOURCE, historical_runtime=HISTORICAL_RUNTIME,
                 confirmation=PRODUCTION.confirmation, historical_registry=PRODUCTION.registry,
                 historical_ledger=PRODUCTION.ledger, historical_terminal=PRODUCTION.terminal,
                 scientific_contract="31abaa6c96dcea8d4f303932c0c2e941a14d9413",
                 technical_contract="532aa2809c28ffec6ed746b8f97668eef20e3e47",
                 custody_policy=identity(policy), role_plan_commitments=[f[4] for f in HISTORICAL_FOLDS],
                 reporting_registry=TUNE_REGISTRY, resource_policy=identity(resources))
    if (lock != dict(draft, researcher_approval=identity(approval))
            or not re.fullmatch("[0-9a-f]{40}", lock["implementation"])
            or approval["schema"] != "s2-c-lock-decision-v2" or approval["status"] != "APPROVED"
            or approval["draft"] != identity(draft) or not _distinct_names(approval["eng"], approval["res"])
            or parse(runtime)["code"] != source or parse(runtime)["settings"] != draft["settings"]):
        raise PermissionError("missing exact approved empirical lock")
    return lock, policy, resources, approval["researcher"]


def historical_closure():
    """Only accepted metadata and derived artifacts. Never open development packages."""
    from .s2_scope import private_bytes
    from .s2_protected import HISTORICAL_FOLDS, HISTORICAL_RUNTIME, HISTORICAL_SOURCE

    for role, pin in (("pred", "b3118b1d2c0554558a7a58d05aefb022b6fc32a28405a3469e012eb4c5c139d6"),
                      ("tune", "891b500c8ca6c4733970d0d42a26eb6a8b839dc62ba93578c7f3d2392dd73daf")):
        if sha(private_bytes(CONTROL/(role+".sqlite"))) != pin:
            raise PermissionError("wrong historical journal")
    raw = private_bytes(CONTROL/"pred-acceptance.json")
    if sha(raw) != "6a28ab2cda44d65bc0ae8d393d92e424bf293c390110f774f91cedf8be188eb8":
        raise PermissionError("wrong historical acceptance")
    events, chain = closed_events(CONTROL/"tune.sqlite")
    tune = Registry.from_mapping(events[0]["registry"])
    if (tune.fingerprint != TUNE_REGISTRY or chain != TUNE_CHAIN or len(events) != 27
            or tune.mode != "empirical-development" or tune.study != EMPIRICAL_STUDY):
        raise PermissionError("foreign historical closure")
    pred, _ = accepted_pred_closure(CONTROL, parse(raw), tune)
    eng, res = approvals(tune, events[0]["evidence"], CONTROL)
    claims = CONTROL/"tune.claims"
    if ({p.name for p in claims.iterdir()} != {"registry", *(r.scope for r in tune.requests)}
            or parse(private_bytes(claims/"registry")) != tune.fingerprint):
        raise PermissionError("wrong historical TUNE claims")
    summary = []
    for r, pins in zip(tune.requests, HISTORICAL_FOLDS, strict=True):
        release = Release(r, tune.fingerprint, eng, res)
        consumed = Consumed.for_release(release)
        local = TrustedLedger._local(events, r.scope)
        if ([e["event"] for e in local] != ["authorize", "consume", "input-sealed", "launch", "sealed"]
                or local[0]["release"] != release.fingerprint or local[1]["consumed"] != consumed.fingerprint
                or local[2]["iso"] != require_hash(local[3]["iso"]) or identity(local[3]["descriptor"]) != r.descriptor
                or parse(private_bytes(claims/r.scope)) != consumed.fingerprint
                or (r.a1b_manifest, r.code, r.runtime) != (pins[0], HISTORICAL_SOURCE, HISTORICAL_RUNTIME)
                or local[4]["manifest"] != pins[1]):
            raise PermissionError("wrong historical TUNE lineage")
        summary.append(dict(fold=r.fold, status="SEALED", manifest=pins[1]))
    if events[-1]["summary"] != summary:
        raise PermissionError("historical TUNE incomplete")
    index = dict(pred=pred.fingerprint, pred_chain=parse(raw)["journal"], pred_seals=parse(raw)["seals"],
                 tune=tune.fingerprint, tune_chain=chain, tune_seals=[p[1] for p in HISTORICAL_FOLDS])
    return identity(index), pred, tune


def accepted_empirical_shift(control, lock):
    if not (control/"shift.sqlite").is_file():
        raise PermissionError("missing empirical SHIFT closure")
    events, chain = closed_events(control/"shift.sqlite")
    registry = Registry.from_mapping(events[0]["registry"])
    claims = control/"shift.claims"
    if (registry.mode != EMPIRICAL_PROTECTED or registry.stage != "S2-SHIFT"
            or {p.name for p in claims.iterdir()} != {"registry", *(r.scope for r in registry.requests)}
            or parse(regular_file(claims, "registry")) != registry.fingerprint
            or events[0].get("protected_seal") != V2 or len(events) != 27):
        raise PermissionError("no complete empirical SHIFT")
    eng, res = approvals(registry, events[0]["evidence"], control)
    execution_decision(control, registry, events[0]["evidence"])
    seconds = attested("resources.json")["seconds"]
    _, root = namespace(control, registry.stage, registry.mode)
    results, summary = [], []
    for r in registry.requests:
        release = Release(r, registry.fingerprint, eng, res)
        consumed = Consumed.for_release(release)
        folder = root/f"fold{r.fold}"/"sealed"
        local = events[1+5*r.fold:6+5*r.fold]
        if (r.prereg != identity(lock) or r.freeze != lock["freeze"]
                or (r.code, r.runtime, r.config) != (lock["source"], lock["runtime"], lock["settings"])
                or [e["event"] for e in local] != ["authorize", "consume", "input-sealed", "launch", "sealed"]
                or any(e["scope"] != r.scope for e in local)
                or local[0]["release"] != release.fingerprint or local[1]["consumed"] != consumed.fingerprint
                or parse(regular_file(control/"shift.claims", r.scope)) != consumed.fingerprint
                or identity(local[3]["descriptor"]) != r.descriptor or local[3]["descriptor"]["sealed"] != str(folder)
                or local[2]["iso"] != require_hash(local[3]["iso"])):
            raise PermissionError("invalid SHIFT admission")
        seal = parse(regular_file(folder, "sealed.json"))
        result = parse(regular_file(folder, "protected-result.json"))
        witness = parse(regular_file(folder, "completion.json"))
        if (witness["committed_ns"]-local[4]["started_ns"] >= seconds*SECOND
                or seal["registry"] != registry.fingerprint or seal["consumed"] != consumed.fingerprint
                or set(seal["artifacts"]) != set(PROTECTED_FILES) or set(seal["operational"]) != {RESOURCE, SIDECAR}
                or parse(regular_file(folder.parent, RESOURCE))["execution"] != "physical"
                or identity(seal) != local[4]["manifest"] or result["a1c"]["coverage_complete"] is not True
                or (result["stage"], result["fold"], result["scope"], result["inventory"], result["fit_count"])
                != ("S2-SHIFT", r.fold, r.scope, 1280, 0)
                or result["cohort"] != dict(kind="empirical-full", engines=20, registry_engines=20,
                                             registry_cohort_complete=True,
                                             ordered_roster_sha256=r.authorized_roster_sha256)):
            raise PermissionError("invalid SHIFT result")
        results.append(result)
        summary.append(dict(fold=r.fold, status="SEALED", manifest=identity(seal)))
    record = attested("shift-acceptance.json")
    hashes = [identity(r) for r in results]
    body = dict(schema="s2-c-empirical-shift-acceptance-v2", registry=registry.fingerprint,
                prereg=identity(lock), freeze=lock["freeze"], chain=chain, results=hashes)
    decision = attested("lock-decision.json")
    if (events[-1]["summary"] != summary or shift_disposition(results) != "PASS"
            or identity(decision) != lock["researcher_approval"]
            or type(record) is not dict or record != dict(body, reviews=record.get("reviews"))):
        raise PermissionError("no exact independent all-five SHIFT PASS")
    _review_references(record["reviews"], decision, body, set())
    return identity(record)


def custody_permission(control, stage):
    from .data import FD001_TRAIN_SHA256
    _, root = namespace(control, stage, EMPIRICAL_PROTECTED)
    role = PROTECTED_STAGES[stage][0]
    lock, policy, resources, researcher = official_lock(root)
    exact_fields(policy, "schema source extraction_code custodian researcher res retention boundary "
                         "no_analysis overlap conflict_acknowledged")
    named(policy["custodian"], policy["retention"], policy["boundary"], policy["res"])
    source = exact_fields(policy["source"], "path sha256 decision_b parser")
    _canonical_path(source["path"])
    if (policy["schema"] != "s2-c-custody-policy-v1" or policy["researcher"] != researcher
            or not _distinct_names(researcher, policy["res"]) or policy["no_analysis"] is not True
            or policy["conflict_acknowledged"] is not True
            or policy["overlap"] != "RATIFIED" or source["sha256"] != FD001_TRAIN_SHA256
            or source["decision_b"] != DECISION_B
            or source["parser"] != sha(Path(__file__).with_name("data.py").read_bytes())
            or resources["platforms"][role] != sha(regular_file(root, "platform.json"))):
        raise PermissionError("unapproved custody boundary or platform")
    require_hash(policy["extraction_code"])
    approval = attested(role+"-custody.json")
    previous = historical_closure()[0] if role == "shift" else accepted_empirical_shift(control, lock)
    named(approval["reference"], approval["eng"])
    if (not _distinct_names(approval["eng"], researcher)
            or not _distinct_names(policy["custodian"], policy["res"])
            or not _distinct_names(policy["custodian"], approval["eng"])
            or not _distinct_names(policy["res"], approval["eng"])
            or approval != dict(schema="s2-c-custody-release-v1", status="APPROVED", stage=stage,
                                study=EMPIRICAL_STUDY, prereg=identity(lock), policy=identity(policy),
                                custodian=policy["custodian"], researcher=researcher, res=policy["res"],
                                eng=approval["eng"], reference=approval["reference"], previous=previous,
                                destination=str(root), run=approval["run"])
            or not re.fullmatch("[A-Za-z0-9_-]{1,48}", approval["run"])):
        raise PermissionError("no exact custody release")
    prerequisite = identity(("s2-c-empirical-"+role+"-v1", identity(lock), lock["freeze"], previous, identity(approval)))
    return lock, policy, resources, approval, prerequisite


def custody_receipt(control, stage):
    from .s2_scope import private_bytes
    lock, policy, resources, approval, prerequisite = custody_permission(control, stage)
    role = PROTECTED_STAGES[stage][0]
    claim = parse(private_bytes(control/(role+".custody")))
    receipt = exact_fields(parse(private_bytes(control/(role+".complete"))), "claim entries completed_ns")
    positive(claim["started_ns"], receipt["completed_ns"])
    if (claim != dict(stage=stage, approval=identity(approval), prerequisite=prerequisite, started_ns=claim["started_ns"])
            or receipt["claim"] != identity(claim) or len(receipt["entries"]) != 5
            or receipt["completed_ns"] < claim["started_ns"] or os.path.lexists(control/(role+".failed"))):
        raise PermissionError("uncompleted or changed custody")
    return lock, policy, resources, approval, prerequisite, receipt


def execution_decision(control, registry, evidence):
    role = registry.requests[0].role
    decision = attested(role+"-execution.json")
    if (decision != dict(schema="s2-c-execution-decision-v1", stage=registry.stage, status="APPROVED",
                         registry=registry.fingerprint, approvals=identity(evidence),
                         receipt=sha(regular_file(control, role+".complete")))
            or evidence["researcher"]["name"] != attested("lock-decision.json")["researcher"]):
        raise PermissionError("missing separate registry execution authorization")


def empirical_authority(control, registry, evidence):
    from .s2_scope import private_bytes, protected_payload, Settings
    _, root = namespace(control, registry.stage, registry.mode)
    lock, policy, resources, approval, prerequisite, receipt = custody_receipt(control, registry.stage)
    role = registry.requests[0].role
    authority = parse(private_bytes(control/role/"protected-authority.json"))
    entries = receipt["entries"]
    if (authority != dict(schema="s2-c-empirical-protected-authority-v1", prereg=identity(lock),
                          freeze=lock["freeze"], custody_approval=identity(approval),
                          certificates=[e["certificate"] for e in entries], prerequisite=prerequisite)
            or evidence["protocol"]["reference"] != identity(lock)
            or not _distinct_names(evidence["reviewer"]["name"], policy["custodian"])
            or evidence["target"]["platform"] != resources["platforms"][role]
            or len({r.scope for r in registry.requests}) != 5):
        raise PermissionError("wrong empirical stage authority")
    execution_decision(control, registry, evidence)
    configs = Path(__file__).resolve().parents[2]/"configs"
    settings = Settings(*(regular_file(configs, f"{s}_prospective_settings.json") for s in ("s2", "s1")))
    for r, entry in zip(registry.requests, entries, strict=True):
        folder = root/f"fold{r.fold}"
        plan = ProtectedPlan.from_bytes(private_bytes(folder/"plan.json"))
        descriptor = parse(private_bytes(folder/"descriptor.json"))
        if (r.run != approval["run"]+"-"+str(r.fold)
                or (r.code, r.runtime, r.config) != (lock["source"], lock["runtime"], lock["settings"])
                or (r.prereg, r.prerequisite, r.source_manifest) != (identity(lock), prerequisite, identity(policy["source"]))
                or (r.custody, r.authorized_roster_sha256, r.upstream_manifest, r.parent_scope, r.plan)
                != (entry["certificate"], entry["roster"], entry["upstream"], entry["parent"], entry["plan"])
                or identity(descriptor) != r.descriptor or descriptor["base_hash"] != resources["base"]
                or any(descriptor[k] != resources[k] for k in ("memory", "vcpus", "output_bytes"))):
            raise PermissionError("substituted custody or execution scope")
        header, rows, ends = (private_bytes(folder/"package"/n) for n in ("header.json", "rows.csv", "endpoints.json"))
        cert = parse(header)["custody"]
        if (sha(private_bytes(folder/"certificate.json")) != r.custody
                or sha(private_bytes(folder/"prepare.json")) != entry["spec"]
                or cert["approval"] != identity(approval) or cert["extraction_code"] != policy["extraction_code"]
                or entry["payload"] != artifact_index({"rows.csv": rows, "endpoints.json": ends})):
            raise PermissionError("changed certified extraction")
        protected_payload(r, settings, plan, header, rows, ends)
    return authority
