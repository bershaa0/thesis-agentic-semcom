"""Noninteractive S2 guest stage dispatcher with exact scoped inventories."""
import os
from pathlib import Path
import runpy
import resource
from time import monotonic_ns, process_time_ns
from thesis_lab.s1_scope import canonical
from thesis_lab.s1_scope import parse, regular_file, sha
from thesis_lab.s1_trusted import exact_fields, sync_directory, write_private
from thesis_lab.s2_predictor import PRED_FILES, fit_predictors, verify_oof
from thesis_lab.s2_protected import UPSTREAM_FILES
from thesis_lab.s2_protected_workflow import protected_outputs
from thesis_lab.s2_scope import (PROTECTED_STAGES, FoldPlan, ProtectedPlan, S1_SETTINGS_HASH,
                                 Settings, load_local_payload, protected_payload)
from thesis_lab.s2_trusted import Consumed, Release, SIDECAR, SERVICE, worker_record, verify_upstream
from thesis_lab.s2_workflow import build_tune_outputs

INPUT = Path("/run/s1/input")
OUTPUT = Path("/run/s1/output")
INSTALL = Path("/opt/s1")
PACKAGE_FILES = ("header.json", "rows.csv", "endpoints.json")
UPSTREAM_META = ("pred-consumed.json", "pred-plan.json", "sealed.json")


def local_runtime(raw, source):
    local = exact_fields(parse(raw), "schema code settings python dependencies wheels uid gid os mounts")
    settings = Settings(regular_file(source/"configs", "s2_prospective_settings.json"),
                        regular_file(source/"configs", "s1_prospective_settings.json"))
    if (local["schema"], local["settings"], local["uid"], local["gid"]) != (
        "s2-c-runtime-v1", settings.fingerprint, 2111, 2111,
    ):
        raise PermissionError("wrong S2 worker runtime")
    from thesis_lab.s1_scope import canonical
    shared = runpy.run_path(str(Path(__file__).with_name("run_s1_trusted.py")))
    shared["guest_runtime"](canonical({**local, "schema": "s1-c-runtime-v1", "settings": S1_SETTINGS_HASH}))
    return local, settings


def verify_code_runtime(local, source, manifest):
    expected = {
        "pyproject.toml", "configs/s1_prospective_settings.json", "configs/s2_prospective_settings.json",
        "handoffs/CDX_phase_2_correction_constraints.txt", "tools/run_s1_pilot.py", "tools/run_s1_trusted.py",
        "tools/s1_controller.py", "tools/s1_trusted_controller.py", "tools/run_s2_trusted.py",
        "tools/s2_trusted_controller.py",
        *(f"operational/s1/architecture_c/{name}" for name in
          ("README.md", "build_guest_base.sh", "domain.xml", "s1-trusted.service")),
        *(f"operational/s2/architecture_c/{name}" for name in
          ("README.md", "build_guest_base.sh", "s2-trusted.service")),
        *(str(path.relative_to(source)) for path in (source/"src/thesis_lab").glob("*.py")),
    }
    names = [entry.split("  ", 1)[1] for entry in manifest.decode().splitlines()]
    if len(expected) != 45 or len(names) != 45 or set(names) != expected:
        raise PermissionError("incomplete S2 source manifest, including historical 43-member omissions")
    shared = runpy.run_path(str(Path(__file__).with_name("run_s1_trusted.py")))
    shared["verify_runtime"](local, source, manifest)


def inventory(root, files):
    if not root.is_dir() or root.resolve() != root or {p.name for p in root.iterdir()} != set(files):
        raise PermissionError("unexpected stage-local file inventory")


def read_upstream(root, request):
    inventory(root, (*PRED_FILES, *UPSTREAM_META))
    pred = Consumed.from_mapping(parse(regular_file(root, "pred-consumed.json")))
    plan = FoldPlan.from_bytes(regular_file(root, "pred-plan.json"))
    seal = parse(regular_file(root, "sealed.json"))
    files = {path: regular_file(root, path) for path in PRED_FILES}
    verify_upstream(request, pred.request, pred, seal, files)
    return pred.request, plan, files


def counters(path):
    pairs = [line.split() for line in path.read_text().splitlines()]
    result = {key: int(value) for key, value in pairs}
    if len(result) != len(pairs):
        raise ValueError("duplicate kernel counter")
    return result


def worker_snapshot():
    proc = Path("/proc/self")
    group = Path("/sys/fs/cgroup") / SERVICE.lstrip("/")
    pid = os.getpid()
    if ((proc/"cgroup").read_text().strip() != "0::"+SERVICE
            or (group/"cgroup.procs").read_text().split() != [str(pid)]
            or any(path.read_text().strip() for path in (proc/"task").glob("*/children"))):
        raise PermissionError("worker requires a dedicated service without children")
    children = resource.getrusage(resource.RUSAGE_CHILDREN)
    if children.ru_utime or children.ru_stime or children.ru_maxrss:
        raise PermissionError("unexpected completed child process")
    return {
        "pid": pid, "start_ticks": int((proc/"stat").read_text().rsplit(")", 1)[1].split()[19]),
        "uid": os.getuid(), "gid": os.getgid(), "cgroup": SERVICE,
        "boot": Path("/proc/sys/kernel/random/boot_id").read_text().strip(),
        "invocation": os.environ["INVOCATION_ID"], "children_cpu_ns": 0,
        "vcpus": os.cpu_count(), "affinity": len(os.sched_getaffinity(0)),
        "mem_total_bytes": os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE"),
        "cpu_max": (group/"cpu.max").read_text().strip(),
        "memory_max": (group/"memory.max").read_text().strip(),
        "usage_usec": counters(group/"cpu.stat")["usage_usec"],
        "current_bytes": int((group/"memory.current").read_text()),
        "peak_bytes": int((group/"memory.peak").read_text()),
        "events": counters(group/"memory.events"),
        "rss_hwm_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024,
        "cpu_ns": process_time_ns(), "monotonic_ns": monotonic_ns(),
    }


def work(input_root, output, settings, code, runtime):
    release = Release.from_mapping(parse(regular_file(input_root, "release.json")))
    consumed = Consumed.from_mapping(parse(regular_file(input_root, "consumed.json")))
    request = release.request
    if consumed != Consumed.for_release(release) or (request.code, request.runtime) != (code, runtime):
        raise PermissionError("worker lacks exact stage consume or pinned runtime")
    if request.stage in PROTECTED_STAGES:
        baseline = worker_snapshot()
        inventory(input_root, ("release.json", "consumed.json", "plan.json", "package", "upstream"))
        plan = ProtectedPlan.from_bytes(regular_file(input_root, "plan.json"))
        plan.verify(request, settings)
        inventory(input_root/"upstream", UPSTREAM_FILES)
        upstream = {name: regular_file(input_root/"upstream", name) for name in UPSTREAM_FILES}
        loader = protected_payload
    elif request.stage in {"S2-PRED", "S2-TUNE"}:
        tune = request.stage == "S2-TUNE"
        inventory(input_root, ("release.json", "consumed.json", "plan.json", "package",
                               *(("upstream",) if tune else ())))
        plan = FoldPlan.from_bytes(regular_file(input_root, "plan.json"))
        plan.verify(request, settings)
        upstream = read_upstream(input_root/"upstream", request) if tune else ()
        if tune:
            verify_oof(upstream[2], upstream[0], settings, upstream[1])
        loader = load_local_payload
    else:
        raise PermissionError("unknown S2 worker stage")
    inventory(input_root/"package", PACKAGE_FILES)
    inputs = tuple(regular_file(input_root/"package", name) for name in PACKAGE_FILES)
    rows, ends = loader(request, settings, plan, *inputs)
    if {entry.name for entry in output.iterdir()} - {"lost+found"}:
        raise PermissionError("output must be fresh")
    if request.stage in PROTECTED_STAGES:
        files = protected_outputs(request, settings, plan, rows, ends, upstream)
    elif request.stage == "S2-TUNE":
        files = build_tune_outputs(request, settings, plan, rows, ends, *upstream)
    else:
        files = fit_predictors(request, settings, plan, rows, ends)
    for name, raw in files.items():
        write_private(output/name, raw)
    sync_directory(output)
    if request.stage in PROTECTED_STAGES:
        record = worker_record(consumed, files, baseline, worker_snapshot())
        write_private(output/SIDECAR, canonical(record))
        sync_directory(output)


def main():
    if (os.getuid(), os.getgid()) != (2111, 2111):
        raise PermissionError("S2 requires the exact unprivileged worker")
    runpy.run_path(str(Path(__file__).with_name("run_s1_pilot.py")))["verify_mounts"]()
    root = OUTPUT.stat()
    if (root.st_uid, root.st_gid, root.st_mode & 0o777) != (2111, 2111, 0o755):
        raise PermissionError("mounted output does not retain the approved worker ownership")
    raw = regular_file(INSTALL, "runtime.json")
    local, settings = local_runtime(raw, INSTALL/"source")
    verify_code_runtime(local, INSTALL/"source", regular_file(INSTALL, "source.sha256"))
    work(INPUT, OUTPUT, settings, local["code"], sha(raw))


if __name__ == "__main__":
    main()
