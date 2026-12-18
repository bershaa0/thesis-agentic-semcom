"""Private S2 host admission, input staging and detached output harvest."""
import argparse
from dataclasses import dataclass
import json
import re
import resource
import shutil
import stat
import subprocess
from threading import Event, Thread
from time import process_time_ns
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic_ns
from uuid import UUID, uuid4

from run_s2_trusted import PACKAGE_FILES, UPSTREAM_META, inventory, local_runtime, read_upstream, verify_code_runtime
import s1_trusted_controller as media
from thesis_lab.s1_scope import canonical, identity, parse, regular_file, require_hash, sha
from thesis_lab.s1_trusted import exact_fields, sync_directory, write_private
from thesis_lab.s2_predictor import PRED_FILES, rebuild_predictor_evidence, verify_oof
from thesis_lab.s2_protected import UPSTREAM_FILES, admit_fold
from thesis_lab.s2_protected_workflow import protected_outputs
from thesis_lab.s2_scope import (ALL_STAGES, EMPIRICAL_PROTECTED, GENERATED_PROTECTED, PROTECTED_STAGES, FoldPlan, PRODUCTION,
                                 ProtectedPlan, artifact_index, load_local_payload, protected_payload)
from thesis_lab.s2_trusted import (
    EMPIRICAL_CONTROL, SCOPE_SECONDS, custody_receipt, SMOKE, check_measurements, check_physical, smoke_marker, recovery_parent, verify_smoke,
    SECOND, SIDECAR, coverage, check_worker, positive, remaining, CONTROL, ROOTS, INVENTORIES, Registry, StageLedger, accepted_pred_closure, approvals, historical_admission,
    namespace, protected_authority, protected_prerequisite,
    require_v2_output_reserve,
)
from thesis_lab.s2_workflow import verify_tune_outputs

SCHEMA = "s2-c-descriptor-v1"
STAGE_DESCRIPTOR = media.DESCRIPTOR.replace(" schedule ", " plan stage ")


def config(root):
    source = Path(__file__).resolve().parents[1]
    raw = regular_file(root, "runtime.json")
    runtime, settings = local_runtime(raw, source)
    verify_code_runtime(runtime, source, regular_file(root, "source.sha256"))
    return sha(raw), runtime, settings


def _prepare_spec(control, root, fold, stage, mode):
    _, expected = namespace(control, stage, mode, root)
    spec = exact_fields(parse(regular_file(expected/f"fold{fold}", "prepare.json")), media.SPEC)
    if (spec["schema"] != SCHEMA or type(spec["fold"]) is not int or spec["fold"] != fold
            or spec["mode"] != mode):
        raise PermissionError("wrong stage preparation scope")
    return spec


def prepare_descriptor(root, fold, stage, tools, runtime_hash, runtime, settings, *, control, mode):
    spec = _prepare_spec(control, root, fold, stage, mode)
    folder, paths = media.media_paths(root, fold)
    # Use the same typed resource and identity ceilings as the qualified S1 recipe.
    media.check_spec({**spec, "schema": "s1-c-descriptor-v2",
                      "mode": "synthetic-audit" if spec["mode"] in {"synthetic-audit", GENERATED_PROTECTED} else "empirical-pilot"},
                     output_cap=32*1024**3 if stage in PROTECTED_STAGES else 4*1024**3,
                     memory_cap=12288 if stage in PROTECTED_STAGES else 8192)
    plan_type = ProtectedPlan if stage in PROTECTED_STAGES else FoldPlan
    plan = plan_type.from_bytes(regular_file(folder, "plan.json"))
    role = ALL_STAGES[stage][0]
    if (plan.fold != fold or (plan.role != role if stage in PROTECTED_STAGES else
                              len(plan.role_engines) != (40 if role == "pred" else 20))):
        raise PermissionError("prepared descriptor differs from the predeclared role")
    media.media_inventory(root, tools)
    media.prepare_media(root, paths, spec["output_bytes"], runtime, tools)
    result = {**spec, **paths, "base_hash": media.file_hash(paths["base"]),
              "overlay_hash": media.file_hash(paths["overlay"]), "output_hash": media.file_hash(paths["output"]),
              "name": f's1c-{spec["study"]}-{spec["run"]}', "code": runtime["code"], "runtime": runtime_hash,
              "config": settings.fingerprint, "plan": identity(plan), "stage": stage,
              "template": media.file_hash(media.TEMPLATE), "uid": runtime["uid"], "gid": runtime["gid"],
              "media_policy": media.policy_record(root)[1]}
    media.media_inventory(root, tools)
    write_private(folder/"descriptor.json", canonical(result))
    sync_directory(folder)


def check_descriptor(root, record, request, runtime, *, has_iso=False):
    exact_fields(record, STAGE_DESCRIPTOR)
    folder, paths = media.media_paths(root, request.fold)
    if (record["schema"] != SCHEMA or identity(record) != request.descriptor
            or any(record[key] != getattr(request, key) for key in
                   ("study", "fold", "run", "mode", "data", "plan", "stage", "config", "code", "runtime"))
            or record["name"] != f"s1c-{request.study}-{request.run}"
            or record["template"] != media.file_hash(media.TEMPLATE)
            or (record["uid"], record["gid"]) != (runtime["uid"], runtime["gid"])
            or any(record[k] != paths[k] for k in paths)
            or str(UUID(record["uuid"])) != record["uuid"]
            or any(type(record[key]) is not int or not 1 <= record[key] <= cap
                   for key, cap in (("vcpus", 4), ("memory", 12288 if request.stage in PROTECTED_STAGES else 8192), ("output_bytes", 32*1024**3 if request.stage in PROTECTED_STAGES else 4*1024**3)))):
        raise PermissionError("invalid or foreign exact stage media descriptor")
    media._policy_binding(root, record, schema=SCHEMA)
    sibling = Path(record["base"]).parent
    for role in ("base", "overlay", "output"):
        path = record[role]
        media.safe_media_path(sibling, path)
        if media.file_hash(path) != require_hash(record[f"{role}_hash"]):
            raise PermissionError("prepared stage media changed")
    if (Path(record["output"]).stat().st_size != record["output_bytes"]
            or (media.safe_media_path(sibling, record["input"], missing=not has_iso) is not None) != has_iso
            or os.path.lexists(record["sealed"])):
        raise PermissionError("wrong output size or stale input or output")
    return folder


def _plan(root, request, settings):
    plan_type = ProtectedPlan if request.stage in PROTECTED_STAGES else FoldPlan
    plan = plan_type.from_bytes(regular_file(root/f"fold{request.fold}", "plan.json"))
    plan.verify(request, settings)
    return plan


def _roots(control, registry, evidence):
    approvals(registry, evidence, control)
    return Path(evidence["target"]["root"])


def verify_parent(control, root, registry, settings, evidence=None, *, precommit=False):
    if registry.stage in PROTECTED_STAGES:
        protected_authority(control, registry, evidence)
        for request in registry.requests:
            plan = _plan(root, request, settings)
            if precommit:
                projection = root/f"fold{request.fold}"/"upstream"
                inventory(projection, UPSTREAM_FILES)
                files = {name: regular_file(projection, name) for name in UPSTREAM_FILES}
                admit_fold(files, request, settings, plan)
        return None
    if registry.mode == "empirical-development":
        history = historical_admission(Path("/home/iot/thesis-s1-c-empirical"),
                                       Path("/home/iot/thesis-s1-c-empirical/custody/a1b-confirmed"),
                                       control/"accepted-s1-terminal.json", settings.inherited)
        for request, (original, manifest) in zip(registry.requests, history):
            plan = _plan(root, request, settings)
            protected = identity((manifest["shift_plan"], manifest["test"]))
            if (request.a1b_manifest != PRODUCTION.folds[request.fold][0] or
                    plan.predictor != tuple(manifest["predictor"]) or plan.protected_plan != protected
                    or (request.role == "pred" and (request.parent_scope, request.prerequisite, request.data)
                        != (original.scope, PRODUCTION.terminal, original.data))
                    or (request.role == "tune" and plan.role_engines != tuple(manifest["tune"]))):
                raise PermissionError("stage-local plan or R40 data differs from historical authority")
    else:
        generated = parse(regular_file(control, "generated-confirmation.json"))
        exact_fields(generated, "schema folds")
        if (generated["schema"] != "s2-c-generated-confirmation-v1" or identity(generated) != registry.confirmation
                or len(generated["folds"]) != 5):
            raise PermissionError("wrong synthetic-only parent evidence")
        for request, entry in zip(registry.requests, generated["folds"]):
            exact_fields(entry, "fold manifest pred_plan tune_plan parent pred_data")
            if ((entry["fold"], entry["manifest"], entry[request.role+"_plan"])
                != (request.fold, request.a1b_manifest, request.plan)
                    or request.role == "pred" and (request.parent_scope, request.data, request.prerequisite)
                    != (entry["parent"], entry["pred_data"], registry.confirmation)):
                raise PermissionError("generated parent or local role plan differs")
    if registry.stage == "S2-TUNE":
        accepted = parse(regular_file(control, "pred-acceptance.json"))
        return accepted_pred_closure(control, accepted, registry)
    return None


def attach(ledger, release, consumed, descriptor, folder, settings, plan, tools, prior, *, admission=None):
    ledger.require_live(consumed, phase="consume")
    request = release.request
    if request.mode == EMPIRICAL_PROTECTED and (ledger.mode != request.mode or ledger.stage != request.stage):
        raise PermissionError("foreign physical consume")
    if request != consumed.request:
        raise PermissionError("foreign stage release")
    protected = request.stage in PROTECTED_STAGES
    def read(area, name):
        return admitted_read(folder, area, name, admission)

    upstream = ()
    if protected:
        inventory(folder/"upstream", UPSTREAM_FILES)
        upstream = {name: read("upstream", name) for name in UPSTREAM_FILES}
        if identity(artifact_index(upstream)) != request.upstream_manifest:
            raise PermissionError("protected upstream projection changed")
    inventory(folder/"package", PACKAGE_FILES)
    inputs = tuple(read("package", name) for name in PACKAGE_FILES)
    loader = protected_payload if protected else load_local_payload
    rows, ends = loader(request, settings, plan, *inputs)
    if request.role == "tune":
        upstream, upstream_consume = bind_upstream(folder, request, prior, settings)
    elif not protected and os.path.lexists(folder/"upstream"):
        raise PermissionError("PRED cannot open TUNE or other upstream bytes")
    image = Path(descriptor["input"])
    if media.safe_media_path(image.parent.parent, image, missing=True) is not None:
        raise PermissionError("stage ISO cannot predate consume")
    with TemporaryDirectory(dir=folder) as temp:
        staging = Path(temp)
        for name, value in (("release.json", release), ("consumed.json", consumed), ("plan.json", plan)):
            write_private(staging/name, canonical(value))
        local = staging/"package"
        local.mkdir(mode=0o700)
        for name, raw in zip(PACKAGE_FILES, inputs):
            write_private(local/name, raw)
        if protected:
            local = staging/"upstream"
            local.mkdir(mode=0o700)
            for name, raw in upstream.items():
                write_private(local/name, raw)
        elif upstream:
            local = staging/"upstream"
            local.mkdir(mode=0o700)
            for name in (*PRED_FILES, *UPSTREAM_META):
                raw = regular_file(folder/"upstream", name)
                if name in PRED_FILES and raw != upstream[2][name]:
                    raise PermissionError("upstream changed during assembly")
                write_private(local/name, raw)
            read_upstream(local, request)
            if parse(regular_file(local, "pred-consumed.json")) != upstream_consume:
                raise PermissionError("upstream consume changed during assembly")
        tools.call("xorriso", "-as", "mkisofs", "-R", "-V", "S1_RESERVE", "-uid", "0", "-gid", "0",
                   "-file-mode", "0444", "-dir-mode", "0555", "-o", image, staging)
    image.chmod(0o400)
    media.media_check(tools, image.parent.parent, image, "input")
    digest = media.file_hash(image)
    ledger.seal_input(consumed, digest)
    return digest, rows, ends, upstream


def boot_id():
    return str(UUID(Path("/proc/sys/kernel/random/boot_id").read_text().strip()))


def kib(text, key):
    line, = (line for line in text.splitlines() if line.startswith(key+":"))
    _, value, unit = line.split()
    if unit != "kB":
        raise ValueError("unexpected proc units")
    positive(int(value))
    return int(value)*1024


def sample_process(target):
    proc = Path("/proc")/str(target["pid"])
    stat = (proc/"stat").read_text().rsplit(")", 1)[1].split()
    if int(stat[19]) != target["start"] or boot_id() != target["boot"]:
        raise PermissionError("QEMU PID reused or boot changed")
    if stat[0] == "Z":
        raise ProcessLookupError("QEMU exited")
    status = (proc/"status").read_text()
    if media._proc_start(target["pid"]) != target["start"]:
        raise PermissionError("QEMU PID changed during sample")
    return {**target, "at_ns": monotonic_ns(), "rss_bytes": kib(status, "VmRSS"),
            "cpu_ticks": int(stat[11])+int(stat[12]),
            "observed_hwm_bytes": kib(status, "VmHWM") if "VmHWM:" in status else "unavailable"}


def scope_identity(pid):
    try:
        path = (Path("/proc")/str(pid)/"cgroup").read_text().strip().removeprefix("0::")
        unit, = [part for part in Path(path).parts if part.endswith(".scope")]
        invocation = os.readlink(Path("/run/systemd/units")/("invocation:"+unit))
        return unit, UUID(invocation).hex
    except (OSError, ValueError):
        return None


class Observer:
    def __init__(self, folder, descriptor, scope):
        self.folder, self.descriptor, self.scope = folder, descriptor, scope
        self.stop = Event()
        self.ready = Event()
        self.thread = Thread(target=self.observe, daemon=True)
        self.samples = []
        self.error = self.gone = self.unit = None

    def observe(self):
        try:
            self.started = monotonic_ns()
            boot = boot_id()
            self.ready.set()
            while not self.stop.is_set():
                try:
                    record = media._optional_record(self.folder, media.PID)
                except json.JSONDecodeError:  # launcher may still be writing
                    record = None
                if record is not None:
                    break
                self.stop.wait(.02)
            else:
                return
            self.admitted = monotonic_ns()
            exact_fields(record, "scope pid start")
            if record["scope"] != self.scope:
                raise PermissionError("wrong launch scope")
            self.target = dict(record, boot=boot, uuid=self.descriptor["uuid"])
            while not self.stop.is_set():
                try:
                    sample = sample_process(self.target)
                except (FileNotFoundError, ProcessLookupError):
                    self.gone = monotonic_ns()
                    return
                self.samples.append(sample)
                if len(self.samples) == 1:
                    self.unit = scope_identity(record["pid"])
                self.stop.wait(max(0, 1-(monotonic_ns()-sample["at_ns"])/SECOND))
        except BaseException as error:
            self.error = error
        finally:
            self.ready.set()

    def check(self):
        if self.error:
            raise self.error

    def finish(self, detached, tools):
        self.check()
        if not self.samples:
            raise ValueError("no valid QEMU samples")
        pid = media.record(self.folder, media.PID)
        process = media.record(self.folder, media.PROCESS)
        xml = regular_file(self.folder, "effective-domain.xml")
        media.effective_domain(xml, self.descriptor)
        if (pid != {k: self.target[k] for k in ("scope", "pid", "start")}
                or any(process[k] != v for k, v in pid.items())
                or process["emulator_sha256"] != tools.emulator_sha256 or boot_id() != self.target["boot"]):
            raise PermissionError("changed paused process or host identity")
        return {**coverage(self.target, self.samples, self.started, self.admitted,
                           min(self.gone or detached, detached), detached),
                "effective_xml_sha256": sha(xml), "process": process}


@dataclass(frozen=True)
class BudgetTools(media.MediaTools):
    start: int
    observer: Observer

    def call(self, kind, *args):
        self.observer.check()
        program = getattr(self, kind)
        if not Path(program).is_absolute():
            raise PermissionError("absolute pinned binary required")
        return subprocess.run((program, *map(str, args)), check=True, capture_output=True,
                              env={"PATH": "/usr/sbin:/usr/bin", "LC_ALL": "C"},
                              timeout=remaining(self.start)).stdout


def observed_launch(ledger, consumed, descriptor, folder, digest, tools):
    observer = tools.observer
    observer.thread.start()
    try:
        if not observer.ready.wait(remaining(tools.start)):
            raise TimeoutError("observer startup")
        observer.check()
        media.launch(ledger, consumed, descriptor, folder, digest, tools, schema=SCHEMA)
        media.verify_shutdown(descriptor, tools, seconds=remaining(tools.start))
        detached = monotonic_ns()
    finally:
        observer.stop.set()
        observer.thread.join(timeout=2)
        if observer.thread.is_alive():
            raise TimeoutError("observer failed to terminate")
    return observer.finish(detached, tools)


def journal_cpu(start, boot, unit, files=()):
    if unit is None:
        return {"unavailable": "no authenticated scope invocation"}
    name, invocation = unit
    source = dict(source="systemd journal", boot=boot, unit=name, invocation=invocation)
    try:
        # Only manager records for this boot and invocation can corroborate CPU.
        raw = subprocess.run(("/usr/bin/journalctl", "--no-pager", "-o", "json",
                              *(f"--file={p}" for p in files), "_PID=1", "_UID=0",
                              "_BOOT_ID="+UUID(boot).hex, "UNIT="+name, "INVOCATION_ID="+invocation),
                             capture_output=True, check=True, timeout=min(5, remaining(start))).stdout
        records = [json.loads(line) for line in raw.splitlines()]
        values = [int(r["CPU_USAGE_NSEC"]) for r in records if "CPU_USAGE_NSEC" in r
                  and r["_BOOT_ID"] == UUID(boot).hex and r["_PID"] == "1" and r["_UID"] == "0"
                  and r["UNIT"] == name and r["INVOCATION_ID"] == invocation]
        if len(values) == 1 and 0 <= values[0] < 2**64-1:
            return dict(source, cpu_ns=values[0])
    except (OSError, subprocess.SubprocessError, KeyError, TypeError, ValueError) as error:
        return dict(source, unavailable=type(error).__name__)
    return dict(source, unavailable="no unique matching CPU_USAGE_NSEC")


def guest_cpu(tools, descriptor, worker, work):
    image = ("--ro", "--format=qcow2", "-a", descriptor["overlay"], "-i")
    unit = ("s2-trusted.service", worker["invocation"])
    try:
        names = tools.call("guestfish", *image, "glob-expand", "/var/log/journal/*/system*.journal")
        paths = []
        for name in names.decode().splitlines():
            if not re.fullmatch(r"/var/log/journal/[0-9a-f]{32}/system[@a-f0-9-]*\.journal", name):
                raise ValueError("unexpected journal path")
            path = work/f"{len(paths)}.journal"
            tools.call("guestfish", *image, "download", name, path)
            paths.append(path)
        if paths:
            return journal_cpu(tools.start, worker["boot"], unit, paths)
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        return {"unavailable": type(error).__name__}
    return {"unavailable": "no readable persistent guest system journal"}


def headroom(descriptor):
    memory = kib(Path("/proc/meminfo").read_text(), "MemAvailable")
    media_path = Path(descriptor["output"])
    evidence_path = Path(descriptor["sealed"]).parent
    disk, evidence = (shutil.disk_usage(path).free for path in (media_path, evidence_path))
    capacity = descriptor["output_bytes"]
    shared = media_path.stat().st_dev == evidence_path.stat().st_dev
    if (memory < descriptor["memory"]*2**20 or disk < capacity*(3 if shared else 1)
            or evidence < 2*capacity):
        raise PermissionError("insufficient host memory or free disk for output, harvest and sealing")
    return dict(available_memory_bytes=memory, media_free_bytes=disk, evidence_free_bytes=evidence)


def detached_disk(descriptor, tools, *, require_v2_reserve=False, initial_budget=None):
    path = Path(descriptor["output"])
    info = path.stat()
    raw = tools.call("guestfish", "--ro", "--format=raw", "-a", path, "run", ":", "tune2fs-l", "/dev/sda")
    entries = [line.split(": ", 1) for line in raw.decode().splitlines() if ": " in line]
    fields = dict(entries)
    size = int(fields["Block size"])
    capacity, free = (int(fields[k])*size for k in ("Block count", "Free blocks"))
    if (fields["Filesystem state"] != "clean" or fields["Filesystem volume name"] != "S1_OUTPUT"
            or "needs_recovery" in fields["Filesystem features"].split()
            or info.st_size != descriptor["output_bytes"] or not 0 < free < capacity <= info.st_size
            or info.st_blocks <= 0):
        raise ValueError("unclean or invalid detached filesystem")
    disk = dict(logical_bytes=info.st_size, allocated_bytes=info.st_blocks*512,
                capacity_bytes=capacity, free_bytes=free, state="clean")
    if require_v2_reserve or initial_budget is not None:
        if size <= 0 or len(entries) != len(fields) or "Reserved block count" not in fields:
            raise ValueError("missing or ambiguous V2 output-disk counters")
        reserved = int(fields["Reserved block count"])*size
        disk.update(reserved_bytes=reserved, usable_free_bytes=free-reserved)
        require_v2_output_reserve(disk)
        if initial_budget is not None and (
            size != initial_budget["allocation_unit_bytes"]
            or free < initial_budget["guest_initial_free_bytes_lower"]
            or reserved > initial_budget["guest_reserved_bytes_upper"]
        ):
            raise ValueError("detached output violates the initial ext4 resource budget")
    return disk


def harvest(ledger, consumed, descriptor, folder, tools, rebuild, physical=None, *, artifact_caps=None):
    ledger.require_live(consumed, phase="launch")
    media.verify_shutdown(descriptor, tools)
    media.restore_media(folder, consumed.scope, descriptor, ledger, tools, schema=SCHEMA)
    paths = INVENTORIES[consumed.request.stage]
    if consumed.request.stage in PROTECTED_STAGES:
        paths = (*paths, SIDECAR)
        physical["disk"] = (detached_disk(descriptor, tools, require_v2_reserve=True)
                            if consumed.request.mode == EMPIRICAL_PROTECTED else detached_disk(descriptor, tools))
        physical["restored"] = media.record(folder, media.RESTORED)
        if media._active_thesis(tools):
            raise PermissionError("active guest after cleanup")
    files = read_outputs(descriptor, folder, tools, paths, physical is not None,
                         **({"caps": artifact_caps} if artifact_caps is not None else {}))
    if physical is None:
        return ledger.seal_rebuilt(consumed, files, rebuild)
    worker = files.pop(SIDECAR)
    row = check_worker(worker, consumed, files, descriptor)
    systemd_metrics(physical, tools, descriptor, row, folder)
    return ledger.seal_rebuilt(consumed, files, rebuild, start=tools.start, worker=worker,
                               metrics=physical)


def read_outputs(descriptor, folder, tools, paths, physical, *, caps=None):
    image = ("--ro", "--format=raw", "-a", descriptor["output"], "-m", "/dev/sda")
    members = tools.call("guestfish", *image, "ls", "/").decode().splitlines()
    if sorted(members) != sorted((*paths, "lost+found")) or tools.call(
        "guestfish", *image, "ls", "/lost+found"
    ).strip():
        raise PermissionError("missing or extra stage output")
    with TemporaryDirectory(dir=folder) as temp:
        work = Path(temp)
        for name in paths:
            guest = "/"+name
            if (tools.call("guestfish", *image, "is-symlink", guest).strip() != b"false"
                    or tools.call("guestfish", *image, "is-file", guest).strip() != b"true"):
                raise PermissionError("unsafe stage result member")
            if physical:
                stat = tools.call("guestfish", *image, "stat", guest)
                if b"nlink: 1" not in stat.splitlines():
                    raise PermissionError("linked stage member")
            if caps is not None:
                filesize = tools.call("guestfish", *image, "filesize", guest).strip()
                if not filesize.isdigit() or len(filesize) > 20 or int(filesize) > caps[name]:
                    raise PermissionError("detached artifact exceeds admitted size")
            tools.call("guestfish", *image, "download", guest, work/name)
        if caps is not None:
            from s2_resource_admission import bound_read
            return {name: bound_read(work, name, caps[name]) for name in paths}
        return {name: regular_file(work, name) for name in paths}


def systemd_metrics(physical, tools, descriptor, row, folder):
    with TemporaryDirectory(dir=folder) as temp:
        physical["worker_systemd"] = guest_cpu(tools, descriptor, row, Path(temp))
    physical["qemu_systemd"] = journal_cpu(tools.start, physical["qemu"]["target"]["boot"],
                                            tools.observer.unit)


def bind_upstream(folder, request, prior, settings):
    bundle = read_upstream(folder/"upstream", request)
    upstream_consume = parse(regular_file(folder/"upstream", "pred-consumed.json"))
    registry, by_fold = prior
    if (bundle[0] != registry.requests[request.fold]
            or identity(upstream_consume) != by_fold[request.fold][1]["consumed"]):
        raise PermissionError("worker projection does not come from the actual accepted upstream consume")
    verify_oof(bundle[2], bundle[0], settings, bundle[1])
    return bundle, upstream_consume


def admitted_read(folder, area, name, admission):
    if admission is None:
        return regular_file(folder / area, name)
    from s2_resource_admission import Rejected, bound_read

    expected = admission.input_sizes[area][name]
    raw = bound_read(folder / area, name, expected)
    if len(raw) != expected:
        raise Rejected("input bytes changed after resource admission")
    return raw


def execute_fold(ledger, root, release, descriptor, tools, runtime, settings, prior, *, admission=None):
    ledger._open_batch(ledger._read())
    request = release.request
    protected = request.stage in PROTECTED_STAGES
    if request.mode == EMPIRICAL_PROTECTED:
        if admission is None or admission.scope != request.scope:
            raise PermissionError("missing exact prospective resource admission")
        namespace(ledger.control, request.stage, request.mode, root)
    if protected and request.mode == GENERATED_PROTECTED and request.fold:
        raise PermissionError("generated physical qualification is fold zero only")
    folder = check_descriptor(root, descriptor, request, runtime)
    plan = _plan(root, request, settings)
    media.media_inventory(root, tools)
    initial = media.media_binding(descriptor, has_iso=False)
    if media._active_thesis(tools):
        raise PermissionError("existing thesis guest blocks stage launch")
    if request.role == "tune":
        bind_upstream(folder, request, prior, settings)
    original = tools
    physical = None
    started = monotonic_ns()
    if protected:
        physical = {"execution": "physical", "headroom": headroom(descriptor)}
        tools = BudgetTools(**vars(original), start=started, observer=Observer(folder, descriptor, request.scope))
    ledger.authorize(release)
    consumed = ledger.consume_once(release)
    try:
        if protected:
            remaining(started)
        digest, rows, ends, upstream = attach(ledger, release, consumed, descriptor, folder,
                                              settings, plan, tools, prior,
                                              **({"admission": admission} if admission else {}))
        check_descriptor(root, descriptor, request, runtime, has_iso=True)
        if initial != media.media_binding(descriptor, has_iso=False):
            raise PermissionError("stage media changed after consume")
        if protected:
            physical["launch_headroom"] = headroom(descriptor)
            physical["qemu"] = observed_launch(ledger, consumed, descriptor, folder, digest, tools)
        else:
            media.launch(ledger, consumed, descriptor, folder, digest, tools, schema=SCHEMA)
            media.verify_shutdown(descriptor, tools, seconds=7200)
        if protected:
            def rebuild(files):
                # Reread only under the live consumed scope. A changed input cannot be sealed.
                stored = {name: admitted_read(folder, "upstream", name, admission) for name in UPSTREAM_FILES}
                if stored != upstream:
                    raise PermissionError("protected inputs changed after attach")
                inputs = tuple(admitted_read(folder, "package", name, admission) for name in PACKAGE_FILES)
                local_rows, local_ends = protected_payload(request, settings, plan, *inputs)
                if local_ends != ends or not local_rows.equals(rows):
                    raise PermissionError("protected package changed after attach")
                rebuilt = protected_outputs(request, settings, plan, local_rows, local_ends, stored)
                remaining(started)
                return rebuilt
        elif request.role == "pred":
            def rebuild(files):
                return rebuild_predictor_evidence(request, settings, plan, rows, ends, files)
        else:
            def rebuild(files):
                return verify_tune_outputs(files, request, settings, plan, rows, ends, *upstream)
        return harvest(ledger, consumed, descriptor, folder, tools, rebuild, physical,
                       **({"artifact_caps": admission.artifact_caps} if admission else {}))
    except BaseException:
        ledger.quarantine(consumed.scope, "failed-stage-execution")
        if media._optional_record(folder, media.INTENT) is not None and media._optional_record(folder, media.RESTORED) is None:
            media.restore_media(folder, consumed.scope, descriptor, ledger, original, stop=True, schema=SCHEMA)
        raise



def execute_generated_logical(ledger, root, release, descriptor, tools, runtime, settings):
    """Complete a nonrepresentative generated fold without provisioning another guest."""
    request = release.request
    if (request.mode != GENERATED_PROTECTED or request.stage not in PROTECTED_STAGES
            or request.fold == 0):
        raise PermissionError("logical qualification is restricted to generated folds 1–4")
    folder = check_descriptor(root, descriptor, request, runtime)
    if media._active_thesis(tools):
        raise PermissionError("active thesis guest blocks generated logical qualification")
    plan = _plan(root, request, settings)
    started, cpu = monotonic_ns(), process_time_ns()
    ledger.authorize(release)
    consumed = ledger.consume_once(release)
    try:
        ledger.require_live(consumed, phase="consume")
        inventory(folder/"package", PACKAGE_FILES)
        inventory(folder/"upstream", UPSTREAM_FILES)
        inputs = tuple(regular_file(folder/"package", name) for name in PACKAGE_FILES)
        upstream = {name: regular_file(folder/"upstream", name) for name in UPSTREAM_FILES}
        rows, ends = protected_payload(request, settings, plan, *inputs)
        projection = identity(("s2-c-generated-logical-input-v1", request.data, artifact_index(upstream)))
        ledger.seal_input(consumed, projection)
        ledger.launch_once(consumed, descriptor, projection)
        files = protected_outputs(request, settings, plan, rows, ends, upstream)
        elapsed = monotonic_ns() - started
        scientific = sum(len(raw) for raw in files.values())
        if elapsed > 1800 * 10**9 or scientific > descriptor["output_bytes"]:
            raise ValueError("generated logical output exceeds the proposed qualification envelope")
        if (inputs != tuple(regular_file(folder/"package", name) for name in PACKAGE_FILES)
                or upstream != {name: regular_file(folder/"upstream", name) for name in UPSTREAM_FILES}):
            raise PermissionError("generated logical inputs changed after consumption")
        metrics = dict(execution="generated-logical", pid=os.getpid(), boot=boot_id(),
                       process_cpu_ns=process_time_ns()-cpu, elapsed_ns=monotonic_ns()-started,
                       rss_hwm_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024,
                       method="process_time through input recheck, process lifetime Linux RUSAGE_SELF KiB x 1024")
        return ledger.seal_rebuilt(consumed, files, lambda _: files, start=started, metrics=metrics)
    except BaseException:
        ledger.quarantine(consumed.scope, "failed-generated-logical-execution")
        raise


class SmokeLaunch:
    """One durable code-only launch. No stage release, consume or seal API."""

    def __init__(self, folder, descriptor, digest):
        self.folder = folder
        self.scope = identity(descriptor)
        self.intent = dict(scope=self.scope, descriptor=descriptor, iso=digest)

    def require_live(self, token, *, phase):
        if token is not self or phase != "input-sealed" or os.path.lexists(self.folder/"smoke-launch.json"):
            raise PermissionError("invalid or reused smoke launch")

    def launch_once(self, token, descriptor, iso_hash):
        self.require_live(token, phase="input-sealed")
        if self.intent != dict(scope=self.scope, descriptor=descriptor, iso=iso_hash):
            raise PermissionError("changed smoke media")
        media._durable_record(self.folder, "smoke-launch.json", self.intent)

    def launch_recorded(self, scope, descriptor):
        return (scope == self.scope == identity(descriptor)
                and media.record(self.folder, "smoke-launch.json") == self.intent)


def run_smoke(control, cleanup):
    root = control.with_name(control.name+"-smoke")
    folder, paths = media.media_paths(root, 0)
    original, platform = media.pinned_tools(root)
    if cleanup:
        launch = media.record(folder, "smoke-launch.json")
        desc = launch["descriptor"]
        token = SmokeLaunch(folder, desc, launch["iso"])
        if desc["stage"] != SMOKE or media.pending_media(root) != [0]:
            raise PermissionError("no exact outstanding smoke grant")
        media.restore_media(folder, token.scope, desc, token, original, stop=True, schema=SCHEMA)
        return
    runtime_hash, runtime, settings = config(root)
    media.media_inventory(root, original)
    if (media._active_thesis(original) or any(folder.iterdir()) or media.pending_media(root)
            or any(any((Path(paths["base"]).parent/f"fold{k}").iterdir()) for k in range(5))):
        raise PermissionError("fresh isolated smoke media required")
    media.prepare_media(root, paths, 4*2**30, runtime, original)
    desc = dict(paths, schema=SCHEMA, stage=SMOKE, fold=0, uuid=str(uuid4()), name="s1c-telemetry-smoke",
                code=runtime["code"], runtime=runtime_hash, config=settings.fingerprint, platform=platform,
                vcpus=4, memory=8192, output_bytes=4*2**30, template=media.file_hash(media.TEMPLATE),
                media_policy=media.policy_record(root)[1], base_hash=media.file_hash(paths["base"]),
                overlay_hash=media.file_hash(paths["overlay"]), output_hash=media.file_hash(paths["output"]))
    challenge = dict(kind=SMOKE, scope=identity(desc), code=desc["code"], runtime=runtime_hash)
    start = monotonic_ns()
    metrics = dict(execution="physical", headroom=headroom(desc))
    tools = BudgetTools(**vars(original), start=start, observer=Observer(folder, desc, challenge["scope"]))
    image = Path(paths["input"])
    with TemporaryDirectory(dir=folder) as temp:
        write_private(Path(temp)/"smoke.json", canonical(challenge))
        tools.call("xorriso", "-as", "mkisofs", "-R", "-V", "S1_RESERVE", "-uid", "0", "-gid", "0",
                   "-file-mode", "0444", "-dir-mode", "0555", "-o", image, temp)
    image.chmod(0o400)
    digest = media.file_hash(image)
    token = SmokeLaunch(folder, desc, digest)
    metrics["launch_headroom"] = headroom(desc)
    try:
        metrics["qemu"] = observed_launch(token, token, desc, folder, digest, tools)
        media.verify_shutdown(desc, tools)
        media.restore_media(folder, token.scope, desc, token, tools, schema=SCHEMA)
    except BaseException:
        if 0 in media.pending_media(root):
            media.restore_media(folder, token.scope, desc, token, original, stop=True, schema=SCHEMA)
        raise
    if media.pending_media(root) or media._active_thesis(tools):
        raise PermissionError("incomplete smoke cleanup")
    metrics["restored"] = media.record(folder, media.RESTORED)
    metrics["disk"] = detached_disk(desc, tools)
    files = read_outputs(desc, folder, tools, ("probe.bin", SIDECAR), True)
    worker = files.pop(SIDECAR)
    if files != smoke_marker(challenge):
        raise PermissionError("wrong code-only probe")
    row = check_measurements(worker, dict(challenge, outputs=artifact_index(files)), desc)
    systemd_metrics(metrics, tools, desc, row, folder)
    check_physical(metrics, token.scope, desc)
    write_private(folder/SIDECAR, worker)
    receipt = dict(schema=SMOKE, launch=token.intent, metrics=metrics, worker=sha(worker),
                   start_ns=start, elapsed_ns=monotonic_ns()-start)
    media._durable_record(folder, "smoke-resource.json", receipt)
    verify_smoke(control, root)
    remaining(start)
    media._durable_record(folder, "smoke-complete.json", dict(receipt=identity(receipt), end_ns=monotonic_ns()))
    remaining(start)
    print(identity(receipt))


def require_empirical_watchdog_lane():
    """Require the controller child to run under the independently bounded host unit."""
    import fcntl
    unit_rows = [line for line in Path("/proc/self/cgroup").read_text().splitlines()
                 if line.startswith("0::/system.slice/")]
    if len(unit_rows) != 1:
        raise PermissionError("empirical execute requires one dedicated host systemd unit")
    unit = unit_rows[0].removeprefix("0::/system.slice/")
    match = re.fullmatch(r"fd001-v2-fold@([0-9a-f]{32})\.service", unit)
    request_id = os.environ.get("FD001_WATCHDOG_REQUEST_ID")
    if match is None or request_id != match.group(1):
        raise PermissionError("empirical execute requires the exact watchdog request unit")
    parent = os.getppid()
    parent_cgroups = Path("/proc", str(parent), "cgroup").read_text().splitlines()
    if unit_rows[0] not in parent_cgroups:
        raise PermissionError("controller is not a child of the systemd main dispatcher")
    keys = ("Id", "MainPID", "InvocationID", "RuntimeMaxUSec", "KillMode",
            "Restart", "SendSIGKILL", "User", "ActiveState")
    result = subprocess.run(
        ["/usr/bin/systemctl", "--system", "show", unit,
         *[f"--property={key}" for key in keys]],
        check=True, capture_output=True, text=True, timeout=5,
        env={"PATH": "/usr/bin:/bin", "LC_ALL": "C"})
    pairs = [line.split("=", 1) for line in result.stdout.splitlines()]
    if any(len(pair) != 2 for pair in pairs) or len(pairs) != len(keys):
        raise PermissionError("invalid watchdog unit properties")
    props = dict(pairs)
    invocation = os.environ.get("INVOCATION_ID")
    expected = {"Id": unit, "MainPID": str(parent),
                "InvocationID": invocation, "RuntimeMaxUSec": "40min",
                "KillMode": "control-group", "Restart": "no",
                "SendSIGKILL": "yes", "User": "iot", "ActiveState": "active"}
    if (not re.fullmatch(r"[0-9a-f]{32}", invocation or "")
            or props != expected or os.geteuid() == 0):
        raise PermissionError("watchdog unit identity or policy mismatch")
    fd_raw = os.environ.get("FD001_LANE_LOCK_FD", "")
    lock_path = os.environ.get("FD001_LANE_LOCK_PATH")
    if not fd_raw.isdigit() or lock_path != "/run/lock/fd001-v2-protected-lane.lock":
        raise PermissionError("global protected-lane lock binding missing")
    fd = int(fd_raw)
    if not os.get_inheritable(fd):
        raise PermissionError("global lane lock descriptor was not inherited")
    opened = os.fstat(fd)
    path_info = os.stat(lock_path, follow_symlinks=False)
    if (not stat.S_ISREG(opened.st_mode) or opened.st_nlink != 1
            or (opened.st_uid, opened.st_gid, stat.S_IMODE(opened.st_mode)) != (0, 1000, 0o660)
            or (opened.st_dev, opened.st_ino) != (path_info.st_dev, path_info.st_ino)):
        raise PermissionError("global lane lock descriptor differs from the fixed lock")
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        raise PermissionError("global protected-lane lock is not held by this invocation") from None



def prospective_admission(release, root, descriptor):
    from s2_resource_admission import (
        POLICY_SHA256, Rejected, check_inventory, policy, read_approval, verify,
    )
    from thesis_lab.s2_trusted import Consumed

    request = release.request
    try:
        contract = policy()
        limits = contract["allocation"]
        expected = (limits["vcpus"], limits["guest_memory_bytes"] // 2**20, limits["guest_output_bytes"])
        if (descriptor["vcpus"], descriptor["memory"], descriptor["output_bytes"]) != expected:
            raise Rejected("descriptor differs from the exact resource tuple")
        proof = read_approval(request.scope)
        binding = dict(role=request.role, fold=request.fold, scope=request.scope, release=release.fingerprint,
                       code=request.code, runtime=request.runtime, descriptor=request.descriptor,
                       base=descriptor["base_hash"], policy_sha256=POLICY_SHA256)
        if identity(descriptor) != request.descriptor:
            raise Rejected("descriptor does not bind to the release")
        folder, _ = media.media_paths(root, request.fold)
        media_path = Path(descriptor["output"])
        evidence_path = Path(descriptor["sealed"]).parent
        unit = contract["disk"]["allocation_unit_bytes"]
        if any(os.statvfs(path).f_frsize != unit for path in (media_path, evidence_path)):
            raise Rejected("host allocation unit differs from the policy")
        admission = verify(
            proof, binding, contract, shared=media_path.stat().st_dev == evidence_path.stat().st_dev,
            memavailable=kib(Path("/proc/meminfo").read_text(), "MemAvailable"),
            free={key: os.statvfs(path).f_bavail * unit
                  for key, path in (("media", media_path), ("evidence", evidence_path))})
        for area in ("package", "upstream"):
            check_inventory(folder / area, admission.input_sizes[area])
        stage = {"release.json": len(canonical(release)),
                 "consumed.json": len(canonical(Consumed.for_release(release)))}
        plan_info = (folder / "plan.json").lstat()
        if not stat.S_ISREG(plan_info.st_mode) or plan_info.st_nlink != 1:
            raise Rejected("unsafe stage plan")
        stage["plan.json"] = plan_info.st_size
        if stage != admission.input_sizes["stage"]:
            raise Rejected("stage metadata lengths differ from proof")
        return admission
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise Rejected("resource preflight unavailable or invalid") from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", required=True)
    parser.add_argument("--stage", choices=tuple(ROOTS), required=True)
    actions = parser.add_subparsers(dest="action", required=True)
    for name in ("precommit", "close", "telemetry-smoke", "smoke-cleanup"):
        actions.add_parser(name)
    prepare = actions.add_parser("prepare")
    prepare.add_argument("fold", type=int, choices=range(5))
    prepare.add_argument("--root", required=True)
    for name in ("execute", "execute-generated-logical", "abort"):
        sub = actions.add_parser(name)
        sub.add_argument("fold", type=int, choices=range(5))
        if name == "abort":
            sub.add_argument("registry_sha256", type=require_hash)
            sub.add_argument("scope_sha256", type=require_hash)
    args = parser.parse_args()
    protected = args.stage in PROTECTED_STAGES
    empirical = args.control == str(EMPIRICAL_CONTROL)
    if empirical and args.action == "execute":
        require_empirical_watchdog_lane()
        # The sizing-only V1 receipt is not authenticated complete-input custody.
        # Keep empirical execution closed before consume or any protected read.
        raise PermissionError("no independently accepted post-consume proof issuer is bound")
    if empirical and (not protected or args.action in {"execute-generated-logical", "telemetry-smoke", "smoke-cleanup"}):
        raise PermissionError("empirical protected stages are physical only")
    if args.action == "execute-generated-logical" and not protected:
        raise PermissionError("generated logical operation applies only to protected qualification")
    if protected and args.control == str(CONTROL):
        raise PermissionError("development control cannot authorize protected access")
    mode = (EMPIRICAL_PROTECTED if empirical else GENERATED_PROTECTED if protected else
            "empirical-development" if args.control == str(CONTROL) else "synthetic-audit")
    control, root = namespace(control=args.control, stage=args.stage, mode=mode,
                              root=args.root if args.action == "prepare" else None)
    if not empirical and args.stage == "S2-TEST" and args.action not in {"abort", "close"}:
        recovery_parent(control)
    if args.action in {"telemetry-smoke", "smoke-cleanup"}:
        if args.stage != "S2-TEST":
            raise PermissionError("code-only TEST telemetry only")
        os.umask(0o077)
        with StageLedger(control, args.stage, mode=mode) as ledger:
            if ledger.path.exists() or ledger.claims.exists():
                raise PermissionError("smoke requires a fresh control before precommit")
            return run_smoke(control, args.action == "smoke-cleanup")
    if args.action == "prepare":
        if not empirical and args.stage == "S2-TEST":
            protected_prerequisite(control, args.stage)
        if not empirical:
            _prepare_spec(control, root, args.fold, args.stage, mode)
    else:
        records = control/ALL_STAGES[args.stage][0]
        registry = Registry.from_mapping(parse(regular_file(records, "registry.json")))
        evidence = parse(regular_file(records, "approvals.json"))
        if (registry.stage, registry.mode) != (args.stage, mode):
            raise PermissionError("wrong exact stage registry or namespace mode")
        _roots(control, registry, evidence)
    os.umask(0o077)
    with StageLedger(control, args.stage, mode=mode) as ledger:
        if args.action == "prepare":
            if ledger.path.exists() or ledger.claims.exists() or media.pending_media(root):
                raise PermissionError("stage media preparation must precede an exact precommit")
            if empirical:
                _, _, resources, _, _, receipt = custody_receipt(control, args.stage)
                entry = receipt["entries"][args.fold]
                spec = _prepare_spec(control, root, args.fold, args.stage, mode)
                folder, paths = media.media_paths(root, args.fold)
                if (identity(spec) != entry["spec"] or sha(regular_file(folder, "plan.json")) != entry["plan"]
                        or sha(regular_file(folder, "certificate.json")) != entry["certificate"]
                        or media.file_hash(paths["base"]) != resources["base"]):
                    raise PermissionError("prepared target differs from authorized custody")
            tools, _ = media.pinned_tools(root)
            runtime_hash, runtime, settings = config(root)
            prepare_descriptor(root, args.fold, args.stage, tools, runtime_hash, runtime, settings,
                               control=control, mode=mode)
            return
        if args.action != "precommit":
            ledger.verify_precommit(registry, evidence)
        pending = media.pending_media(root)
        if pending and args.action != "close":
            raise PermissionError("outstanding media grant blocks admission")
        if args.action == "abort":
            ledger.abort_before_consume(args.fold, args.registry_sha256, args.scope_sha256)
            return
        if args.action == "close" and not pending and ledger.has_preconsume_abort():
            print(canonical(ledger.close_batch()).decode())
            return
        admission = None
        if empirical and args.action == "execute":
            from s2_resource_admission import REJECTED_EXIT, Rejected, bound_read
            release = ledger.release_for(args.fold)
            try:
                descriptor = parse(bound_read(root / f"fold{args.fold}", "descriptor.json", 65536))
                admission = prospective_admission(release, root, descriptor)
            except (Rejected, OSError, ValueError):
                raise SystemExit(REJECTED_EXIT) from None
        tools, platform = media.pinned_tools(root)
        if evidence["target"]["platform"] != platform:
            raise PermissionError("wrong approved stage platform")
        if args.action == "close":
            for fold in pending:
                request = registry.requests[fold]
                folder = root/f"fold{fold}"
                descriptor = parse(regular_file(folder, "descriptor.json"))
                if identity(descriptor) != request.descriptor:
                    raise PermissionError("cleanup target differs from the precommitted descriptor")
                media.restore_media(folder, request.scope, descriptor, ledger, tools, stop=True, schema=SCHEMA)
            if media.pending_media(root) or media._active_thesis(tools):
                raise PermissionError("unreconciled stage media or active thesis guest")
            media.media_inventory(root, tools)
            print(canonical(ledger.close_batch()).decode())
            return
        runtime_hash, runtime, settings = config(root)
        if (registry.requests[0].code, registry.requests[0].runtime) != (runtime["code"], runtime_hash):
            raise PermissionError("stage runtime differs from its exact precommit")
        if admission is not None:
            from s2_resource_admission import policy
            check_descriptor(root, descriptor, release.request, runtime)
            if media._active_thesis(tools):
                raise PermissionError("existing thesis guest blocks detached resource preflight")
            try:
                detached_disk(descriptor, tools, initial_budget=policy()["disk"])
            except (ValueError, KeyError, OSError):
                raise SystemExit(REJECTED_EXIT) from None
        if not empirical and args.stage == "S2-TEST":
            _, smoke = verify_smoke(control, root)
            desc = media.record(root/"fold0", "descriptor.json")
            if (any(desc[key] != smoke[key] for key in ("base_hash", "vcpus", "memory", "output_bytes",
                                                         "code", "runtime", "template", "config"))
                    or desc["uuid"] == smoke["uuid"]):
                raise PermissionError("physical TEST differs from the qualified smoke guest")
        if args.action == "precommit":
            descriptors = [parse(regular_file(root/f"fold{r.fold}", "descriptor.json")) for r in registry.requests]
            if len({d["uuid"] for d in descriptors}) != 5:
                raise PermissionError("duplicate stage guest UUID")
            for descriptor, request in zip(descriptors, registry.requests):
                _plan(root, request, settings)
                check_descriptor(root, descriptor, request, runtime)
            media.media_inventory(root, tools)
            ledger.precommit(registry, evidence, verify_parent=lambda r: verify_parent(control, root, r, settings, evidence, precommit=True))
        else:
            prior = verify_parent(control, root, registry, settings, evidence)
            if admission is None:
                release = ledger.release_for(args.fold)
                descriptor = parse(regular_file(root/f"fold{args.fold}", "descriptor.json"))
            if args.action == "execute-generated-logical":
                execute_generated_logical(ledger, root, release, descriptor, tools, runtime, settings)
            else:
                seconds = custody_receipt(control, args.stage)[2]["seconds"] if empirical else 1800
                token = SCOPE_SECONDS.set(seconds)
                try:
                    execute_fold(ledger, root, release, descriptor, tools, runtime, settings, prior,
                                 admission=admission)
                finally:
                    SCOPE_SECONDS.reset(token)
            print("Local S2 result sealed. Review remains embargoed until terminal stage closure.")


if __name__ == "__main__":
    import sys
    try:
        main()
    except Exception:
        if any(str(EMPIRICAL_CONTROL) in arg for arg in sys.argv):
            raise SystemExit("Empirical stage stopped. Preserve evidence and reconcile privately.") from None
        raise
