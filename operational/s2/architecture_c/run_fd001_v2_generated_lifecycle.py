#!/usr/bin/env python3
"""Standalone generated-only FD001 V2 Architecture C physical lifecycle harness.

This deliberately does not call the protected CLI, StageLedger, precommit,
registry, approval, SHIFT, TEST, or any scientific-data admission path. It
uses the pinned S2 worker/service and the pinned controller/media primitives
to run the code-only telemetry challenge at the owner-approved 4-vCPU,
12-GiB, 32-GiB envelope. A development-derived S2-PRED fixture is generated
and rebuilt separately before the physical smoke.
"""

from __future__ import annotations

import argparse
import errno
from hashlib import sha256
import json
import os
from pathlib import Path
import resource
import shutil
import signal
import subprocess
import sys
import threading
import time
from uuid import uuid4


sys.path.insert(0, str(Path(__file__).resolve().parent))
from fd001_attempt02 import DEPLOY, ROOT, UNIT, durable_new

ROOT_DEVICE = "/dev/sda1"
ROOT_UUID = "49f4dbbd-3903-43fd-a853-f3182dc12f52"
WORKER = "/etc/systemd/system/s2-trusted.service"
WANTS = "/etc/systemd/system/multi-user.target.wants"
WORKER_LINK = WANTS + "/s2-trusted.service"
WORKER_SHA = "1f115ccf08f91f63993a6a073fe5836e9bfbf0e4c32ad28ded216f7cd0356d57"


def sparse_output_hash(path):
    """Hash the complete logical image without reading sparse holes into cache."""
    digest = sha256()
    zeros = bytes(1024 * 1024)
    with path.open("rb", buffering=0) as stream:
        fd = stream.fileno()
        initial = os.fstat(fd)
        offset = 0
        while offset < initial.st_size:
            try:
                data = os.lseek(fd, offset, os.SEEK_DATA)
            except OSError as error:
                if error.errno != errno.ENXIO:
                    raise
                data = initial.st_size
            if not offset <= data <= initial.st_size:
                raise OSError("invalid initial output data extent")
            while offset < data:
                count = min(data - offset, len(zeros))
                digest.update(memoryview(zeros)[:count])
                offset += count
            if offset == initial.st_size:
                break
            hole = os.lseek(fd, data, os.SEEK_HOLE)
            if not data < hole <= initial.st_size:
                raise OSError("invalid initial output hole extent")
            os.lseek(fd, data, os.SEEK_SET)
            while offset < hole:
                block = stream.read(min(hole - offset, len(zeros)))
                if not block:
                    raise OSError("initial output changed during hashing")
                digest.update(block)
                offset += len(block)
            # Drop file data we just read, without changing global cache policy.
            os.posix_fadvise(fd, data, hole - data, os.POSIX_FADV_DONTNEED)
        final = os.fstat(fd)
        if ((final.st_size, final.st_mtime_ns, final.st_ctime_ns) !=
                (initial.st_size, initial.st_mtime_ns, initial.st_ctime_ns)):
            raise OSError("initial output changed during hashing")
    return digest.hexdigest()



def wire_overlay(tools, overlay):
    disk = ("--format=qcow2", "-a", overlay)
    mapped = tools.call("guestfish", "--ro", *disk, "run", ":", "list-filesystems", ":",
                        "vfs-label", ROOT_DEVICE, ":", "vfs-uuid", ROOT_DEVICE, ":",
                        "vfs-label", "/dev/sda16").decode().splitlines()
    filesystems = [line for line in mapped[:-3] if line.endswith(": ext4")]
    if (filesystems != ["/dev/sda1: ext4", "/dev/sda16: ext4"]
            or mapped[-3:] != ["cloudimg-rootfs", ROOT_UUID, "BOOT"]):
        raise PermissionError("unexpected or ambiguous overlay root filesystem mapping")
    mount = (*disk, "-m", ROOT_DEVICE)
    identity = tools.call("guestfish", "--ro", *mount, "is-file", WORKER, ":",
                          "is-symlink", WORKER, ":", "is-dir", WANTS, ":",
                          "is-symlink", WANTS, ":", "exists", WORKER_LINK, ":",
                          "is-symlink", WORKER_LINK, ":", "checksum", "sha256", WORKER)
    if identity.decode().splitlines() != ["true", "false", "true", "false",
                                         "false", "false", WORKER_SHA]:
        raise PermissionError("unexpected overlay worker unit, directory or existing link")
    tools.call("guestfish", "--rw", *mount, "ln-s", WORKER, WORKER_LINK, ":", "sync")
    readback = tools.call("guestfish", "--ro", *mount, "readlink", WORKER_LINK)
    if readback.decode().strip() != WORKER:
        raise PermissionError("overlay worker link readback differed")


def command_failure(error):
    def tail(value):
        if isinstance(value, bytes):
            value = value.decode("utf-8", errors="replace")
        return (value or "")[-16384:]

    record = {"exception": type(error).__name__, "message": str(error)[-4096:]}
    if isinstance(error, (subprocess.CalledProcessError, subprocess.TimeoutExpired)):
        record.update(argv=error.cmd, exit_code=getattr(error, "returncode", None),
                      timeout_seconds=getattr(error, "timeout", None),
                      stdout=tail(error.stdout), stderr=tail(error.stderr))
    return record


FIXTURE_SCRIPT = r'''
import json, resource, sys, time
from pathlib import Path
import pandas as pd
from thesis_lab.data import COLS
from thesis_lab.s1_scope import canonical, encode_rows, identity, sha
from thesis_lab.s2_scope import FoldPlan, Request, Settings, load_local_payload
from thesis_lab.s2_predictor import PRED_FILES, fit_predictors, rebuild_predictor_evidence, verify_oof

code = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(code / "src"))
settings = Settings((code/"configs/s2_prospective_settings.json").read_bytes(),
                    (code/"configs/s1_prospective_settings.json").read_bytes())
predictor = tuple(range(1040, 1000, -1))
engines = predictor
length = 34
frame = pd.DataFrame(
    [(engine, cycle, *[float(cycle + (engine % 7) * sensor/10)
                       for sensor in range(len(COLS)-2)])
     for engine in sorted(engines) for cycle in range(1, length+1)],
    columns=COLS,
)
plan = FoldPlan(0, engines, predictor, (predictor[:20], predictor[20:]), "2"*64)
rows = encode_rows(frame)
ends = canonical([(engine, length) for engine in sorted(engines)])
request = Request(
    "fixture", 0, "pred0", "synthetic-audit", "S2-PRED", "pred",
    "final-fit-oof-build", "3"*64, "4"*64, "1"*64, "5"*64,
    identity([sha(rows), sha(ends)]), identity(plan), settings.fingerprint,
    "6"*64, "7"*64, "8"*64, None,
)
header = canonical({
    "schema": "s2-c-payload-v1", "authority": "trusted-researcher",
    "scope": request.scope, "role": "pred", "source": "generated",
    "data": request.data, "parent": request.parent_scope,
    "rows": sha(rows), "endpoints": sha(ends),
})
loaded, endpoints = load_local_payload(request, settings, plan, header, rows, ends)
started = time.monotonic_ns()
files = fit_predictors(request, settings, plan, loaded, endpoints)
fit_ns = time.monotonic_ns() - started
verify_started = time.monotonic_ns()
rebuilt = rebuild_predictor_evidence(request, settings, plan, loaded, endpoints, files)
verify_oof(files, request, settings, plan)
verify_ns = time.monotonic_ns() - verify_started
record = {
    "source": "tests/test_s2_scope.py::generated_frame contract (reproduced exactly)",
    "stage": "S2-PRED", "mode": "synthetic-audit",
    "engines": len(plan.role_engines), "cycles_per_engine": length,
    "rows_bytes": len(rows), "endpoints_bytes": len(ends),
    "rows_sha256": sha(rows), "endpoints_sha256": sha(ends),
    "fixture_identity": request.data, "plan_identity": request.plan,
    "config_identity": request.config,
    "output_files": {
        name: {"bytes": len(raw), "sha256": sha(raw)}
        for name, raw in sorted(files.items())
    },
    "output_total_bytes": sum(map(len, files.values())),
    "fit_elapsed_s": round(fit_ns/1e9, 6),
    "rebuild_verify_elapsed_s": round(verify_ns/1e9, 6),
    "fit_equals_rebuild": rebuilt == files,
    "process_ru_maxrss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024,
}
if set(files) != set(PRED_FILES) or not record["fit_equals_rebuild"]:
    raise SystemExit("generated PRED reconstruction mismatch")
print(json.dumps(record, sort_keys=True, separators=(",", ":")))
'''


def read_status(pid: int) -> dict:
    result = {}
    for line in Path(f"/proc/{pid}/status").read_text().splitlines():
        if line.startswith(("VmRSS:", "VmHWM:", "VmPeak:")):
            key, value = line.split(":", 1)
            result[key] = int(value.strip().split()[0]) * 1024
    return result


def mem_available() -> int:
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) * 1024
    return 0


def cgroup_memory(pid: int) -> dict:
    try:
        lines = Path(f"/proc/{pid}/cgroup").read_text().splitlines()
        relative = next(item.split(":", 2)[2] for item in lines if item.startswith("0::"))
        root = Path("/sys/fs/cgroup") / relative.lstrip("/")
        values = {}
        for key, filename in (
            ("current_bytes", "memory.current"),
            ("peak_bytes", "memory.peak"),
            ("max_bytes", "memory.max"),
        ):
            raw = (root/filename).read_text().strip()
            values[key] = int(raw) if raw.isdigit() else raw
        values["path"] = str(root)
        for label, filename, selected in (
            ("accounting", "memory.stat", ("anon", "file", "kernel", "shmem")),
            ("events", "memory.events", ("low", "high", "max", "oom", "oom_kill", "oom_group_kill")),
        ):
            try:
                counters = dict(line.split() for line in (root / filename).read_text().splitlines())
                values[label] = {key: int(counters[key]) for key in selected if key in counters}
            except (OSError, ValueError) as error:
                values[label] = {"unavailable": type(error).__name__}
        return values
    except Exception as error:
        return {"unavailable": type(error).__name__}


class HostSampler:
    """One host-monotonic time series for controller, QEMU, RAM and disk."""

    def __init__(self, media_module, folder: Path, root: Path, output: Path):
        self.media = media_module
        self.folder = folder
        self.root = root
        self.output = output
        self.stop_event = threading.Event()
        self.samples: list[dict] = []
        self.thread = threading.Thread(target=self._sample, daemon=True)

    def start(self) -> None:
        self.thread.start()

    def _sample(self) -> None:
        while not self.stop_event.is_set():
            at_ns = time.monotonic_ns()
            try:
                own = read_status(os.getpid())
                row = {
                    "at_ns": at_ns,
                    "memavailable_bytes": mem_available(),
                    "controller_rss_bytes": own.get("VmRSS"),
                    "controller_hwm_bytes": own.get("VmHWM"),
                    "controller_cgroup": cgroup_memory(os.getpid()),
                    "root_available_bytes": shutil.disk_usage(self.root).free,
                    "output_allocated_bytes": (
                        self.output.stat().st_blocks * 512 if self.output.exists() else 0
                    ),
                    "qemu_pid": None,
                    "qemu_rss_bytes": None,
                    "qemu_hwm_bytes": None,
                    "qemu_cgroup": None,
                }
                record = self.media._optional_record(self.folder, self.media.PID)
                if record is not None:
                    pid = record["pid"]
                    if self.media._proc_start(pid) == record["start"]:
                        status = read_status(pid)
                        row.update({
                            "qemu_pid": pid,
                            "qemu_rss_bytes": status.get("VmRSS"),
                            "qemu_hwm_bytes": status.get("VmHWM"),
                            "qemu_cgroup": cgroup_memory(pid),
                        })
                self.samples.append(row)
            except (FileNotFoundError, ProcessLookupError, PermissionError, ValueError):
                pass
            self.stop_event.wait(0.05)

    def finish(self) -> dict:
        self.stop_event.set()
        self.thread.join(timeout=3)
        if self.thread.is_alive():
            raise TimeoutError("host sampler did not stop")
        rss = [x["controller_rss_bytes"] for x in self.samples
               if x["controller_rss_bytes"] is not None]
        qemu = [x["qemu_rss_bytes"] for x in self.samples
                if x["qemu_rss_bytes"] is not None]
        mem = [x["memavailable_bytes"] for x in self.samples]
        free = [x["root_available_bytes"] for x in self.samples]
        output = [x["output_allocated_bytes"] for x in self.samples]
        return {
            "clock": "host CLOCK_MONOTONIC ns",
            "sample_interval_s": 0.05,
            "sample_count": len(self.samples),
            "first_at_ns": self.samples[0]["at_ns"] if self.samples else None,
            "last_at_ns": self.samples[-1]["at_ns"] if self.samples else None,
            "min_memavailable_bytes": min(mem) if mem else None,
            "min_root_available_bytes": min(free) if free else None,
            "max_controller_rss_bytes": max(rss) if rss else None,
            "max_controller_hwm_bytes": max(
                (x["controller_hwm_bytes"] for x in self.samples
                 if x["controller_hwm_bytes"] is not None), default=None
            ),
            "max_qemu_rss_bytes": max(qemu) if qemu else None,
            "max_output_allocated_bytes": max(output) if output else None,
            "samples": self.samples,
        }


def refuse_authority_artifacts(root: Path) -> None:
    forbidden = {"registry.json", "approvals.json", "precommit.json"}
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if path.name in forbidden or path.suffix in {".sqlite", ".claims"}:
            raise PermissionError(f"refuse authority/ledger artifact in generated-only root: {path}")


def run_fixture(code_root: Path, python: str) -> dict:
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join((str(code_root/"src"), str(code_root/"tools")))
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["MKL_NUM_THREADS"] = "1"
    completed = subprocess.run(
        [python, "-c", FIXTURE_SCRIPT, str(code_root)],
        check=True, capture_output=True, text=True, timeout=600, env=env,
    )
    return json.loads(completed.stdout.strip())


def report_guestfish_stderr(error, executable):
    if (isinstance(error, subprocess.CalledProcessError) and
            error.cmd and error.cmd[0] == executable):
        stderr = error.stderr or b""
        if isinstance(stderr, bytes):
            stderr = stderr.decode("utf-8", errors="replace")
        print(f"guestfish exit {error.returncode} stderr:\n{stderr[-16384:]}", file=sys.stderr, flush=True)



def check_host_reserve(root, media_root, *, pending_bytes=0):
    host = os.statvfs("/")
    if any(path.stat().st_dev != Path("/").stat().st_dev for path in (root, media_root)):
        raise PermissionError("smoke workspace must use the approved shared root filesystem")
    total = host.f_blocks * host.f_frsize
    available = host.f_bavail * host.f_frsize
    if available - pending_bytes < (total + 4) // 5:
        raise PermissionError("host-wide 20 percent reserve would be breached")
    return {"total_bytes": total, "available_bytes": available,
            "pending_bytes": pending_bytes}



def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True,
                        help="fresh private code-only telemetry root ending in -smoke")
    parser.add_argument("--code-root", type=Path, required=True,
                        help="exact 45-member source export matching runtime.json")
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--outer-timeout-seconds", type=int, default=2400)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--preflight-only", action="store_true")
    mode.add_argument("--cleanup-only", action="store_true")
    mode.add_argument("--run-once", action="store_true")
    args = parser.parse_args()

    manifest_binding = os.environ.get("FD001_ATTEMPT02_MANIFEST")
    if args.run_once and (not manifest_binding or len(manifest_binding) != 64
                          or any(c not in "0123456789abcdef" for c in manifest_binding)):
        raise PermissionError("missing exact watchdog manifest identity")
    root = args.root
    code_root = args.code_root
    if (os.getuid(), os.getgid()) != (1000, 1000):
        raise PermissionError("run as the approved iot operator UID/GID 1000:1000")
    if (not root.is_absolute() or root.resolve() != root or root != ROOT
            or code_root != DEPLOY / "source" or code_root.resolve() != code_root
            or args.outer_timeout_seconds != 2400):
        raise PermissionError("noncanonical root/source or owner-approved 2400-second outer timeout required")

    def terminate_handler(signum, frame):
        raise KeyboardInterrupt(f"received signal {signum}; reconcile exact generated launch")
    signal.signal(signal.SIGTERM, terminate_handler)
    signal.signal(signal.SIGINT, terminate_handler)

    sys.path.insert(0, str(code_root/"tools"))
    sys.path.insert(0, str(code_root/"src"))
    import s2_trusted_controller as controller
    media = controller.media
    from thesis_lab.s1_scope import canonical, identity, parse, sha
    from thesis_lab.s2_trusted import SMOKE, SIDECAR, SECOND

    media_root = root.with_name(root.name + "-media")
    folder, paths = media.media_paths(root, 0)
    pinned, platform_hash = media.pinned_tools(root)
    deadline = time.monotonic() + (10 if args.cleanup_only else 1800)

    class BoundedMediaTools(media.MediaTools):
        def call(self, kind, *items):
            seconds = min(90, deadline - time.monotonic())
            if seconds <= 0:
                raise TimeoutError("media command deadline exhausted")
            return subprocess.run((getattr(self, kind), *map(str, items)), check=True,
                                  env={"PATH": "/usr/sbin:/usr/bin", "LC_ALL": "C"},
                                  capture_output=True, timeout=seconds).stdout

    original = BoundedMediaTools(**vars(pinned))

    if args.cleanup_only:
        pending = media.pending_media(root)
        if 0 in pending:
            launch = media.record(folder, "smoke-launch.json")
            descriptor = launch["descriptor"]
            token = controller.SmokeLaunch(folder, descriptor, launch["iso"])
            media.restore_media(folder, token.scope, descriptor, token, original,
                                stop=True, schema=controller.SCHEMA)
        if media.pending_media(root) or media._active_thesis(original):
            raise PermissionError("generated-only media cleanup remains pending")
        print(json.dumps({"cleanup": "PASS", "pending": media.pending_media(root)},
                         sort_keys=True))
        return 0

    if args.outer_timeout_seconds <= 0:
        raise ValueError("invalid outer timeout")
    refuse_authority_artifacts(root)
    if (media.pending_media(root) or media._active_thesis(original)
            or any(folder.iterdir())
            or any(any((media_root/f"fold{k}").iterdir()) for k in range(5))):
        raise PermissionError("fresh isolated smoke media required; no reuse")

    runtime_hash, runtime, settings = controller.config(root)
    media.media_inventory(root, original)
    base_info = json.loads(original.call("qemu_img", "info", "--output=json", paths["base"]))
    if (base_info.get("format") != "qcow2" or base_info.get("backing-filename")
            or base_info.get("dirty-flag")):
        raise PermissionError("base must be a clean standalone qcow2 code-only image")

    base_hash = media.file_hash(paths["base"])
    if (base_hash != "dc1f6002cb6c0d97d52a99231cf9628f2def1429db1c5b3ae208cc34eae65d3c"
            or runtime_hash != "dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b"
            or runtime["code"] != "2e786fbd409fdd759e2d03cfda55c645d9f4f61d35d4926d7aa880c5bd6e3deb"
            or Path(args.python).resolve() != Path(sys.executable).resolve()
            or media.file_hash(Path(sys.executable)) !=
            "c243a3ad6dc86fcde244245aca621adee9766759c7524ca89f1b3a44ff4fdc24"):
        raise PermissionError("runtime, interpreter, source or base differs from offline acceptance")
    # Charge the entire output, maximum overlay, and 2 GiB lifecycle overhead.
    preflight = check_host_reserve(root, media_root, pending_bytes=38 * 2**30)
    if args.preflight_only:
        print(json.dumps(dict(preflight, base=base_hash, runtime=runtime_hash,
                              source=runtime["code"], platform=platform_hash), sort_keys=True))
        return 0

    start_ns = time.monotonic_ns()
    outer_deadline_ns = start_ns + args.outer_timeout_seconds * SECOND

    def check_deadline() -> None:
        if time.monotonic_ns() >= outer_deadline_ns:
            raise TimeoutError("2400-second standalone outer deadline expired")

    sampler = HostSampler(media, folder, root, Path(paths["output"]))
    sampler.start()
    token = None
    descriptor = None
    tools = original
    metrics = {"execution": "physical"}
    phases = []

    def phase(name: str) -> None:
        check_deadline()
        item = {"phase": name, "at_ns": time.monotonic_ns()}
        durable_new(folder / f"phase-{len(phases):02d}.json", item)
        phases.append(item)

    try:
        phase("generated-controller-fixture")
        fixture = run_fixture(code_root, args.python)
        if (fixture["stage"], fixture["mode"], fixture["engines"], fixture["cycles_per_engine"],
                fixture["fit_equals_rebuild"]) != ("S2-PRED", "synthetic-audit", 40, 34, True):
            raise PermissionError("development-derived fixture differs from the accepted test contract")
        media._durable_record(folder, "development-pred-fixture.json", fixture)

        phase("prepare-media")
        media.prepare_media(root, paths, 32 * 2**30, runtime, original)
        phase("32-GiB-output-created-and-ext4-formatted")
        phase("verify-root-and-wire-disposable-overlay")
        wire_overlay(original, Path(paths["overlay"]))
        if media.file_hash(paths["base"]) != base_hash:
            raise PermissionError("immutable base changed during overlay-only wiring")
        phase("disposable-overlay-worker-wiring-verified")
        descriptor = dict(
            paths, schema=controller.SCHEMA, stage=SMOKE, fold=0,
            uuid=str(uuid4()), name="s1c-fd001-v2-generated-attempt02",
            code=runtime["code"], runtime=runtime_hash, config=settings.fingerprint,
            platform=platform_hash, vcpus=4, memory=12288, output_bytes=32 * 2**30,
            template=media.file_hash(media.TEMPLATE),
            media_policy=media.policy_record(root)[1],
            base_hash=media.file_hash(paths["base"]),
            overlay_hash=media.file_hash(paths["overlay"]),
            output_hash=sparse_output_hash(Path(paths["output"])),
        )
        phase("build-generated-challenge")
        challenge = dict(kind=SMOKE, scope=identity(descriptor),
                         code=descriptor["code"], runtime=runtime_hash)
        metrics["headroom"] = controller.headroom(descriptor)
        tools = controller.BudgetTools(
            **vars(pinned), start=start_ns,
            observer=controller.Observer(folder, descriptor, challenge["scope"]),
        )
        image = Path(paths["input"])
        with __import__("tempfile").TemporaryDirectory(dir=folder) as temporary:
            controller.write_private(Path(temporary)/"smoke.json", canonical(challenge))
            tools.call("xorriso", "-as", "mkisofs", "-R", "-V", "S1_RESERVE",
                       "-uid", "0", "-gid", "0", "-file-mode", "0444",
                       "-dir-mode", "0555", "-o", image, temporary)
        image.chmod(0o400)
        iso_hash = media.file_hash(image)
        token = controller.SmokeLaunch(folder, descriptor, iso_hash)
        phase("generated-smoke-iso-created")
        metrics["launch_headroom"] = controller.headroom(descriptor)
        check_host_reserve(root, media_root, pending_bytes=36 * 2**30)
        phase("observed-launch")
        metrics["qemu"] = controller.observed_launch(
            token, token, descriptor, folder, iso_hash, tools
        )
        phase("qemu-worker-launch-and-shutdown-complete")
        media.restore_media(folder, token.scope, descriptor, token, original,
                            schema=controller.SCHEMA)
        phase("qemu-detached-and-media-acls-restored")
        if media.pending_media(root) or media._active_thesis(original):
            raise PermissionError("guest or media cleanup remains pending")
        metrics["restored"] = media.record(folder, media.RESTORED)
        metrics["disk"] = controller.detached_disk(descriptor, original, require_v2_reserve=True)
        final_host_space = check_host_reserve(root, media_root)
        phase("32-GiB-detached-ext4-cleanliness-verified")
        phase("read-only-harvest")
        outputs = controller.read_outputs(
            descriptor, folder, original, ("probe.bin", SIDECAR), True
        )
        worker = outputs.pop(SIDECAR)
        expected = controller.smoke_marker(challenge)
        if outputs != expected:
            raise PermissionError("worker output differs from pinned generated smoke marker")
        context = dict(challenge, outputs=controller.artifact_index(outputs))
        worker_after = controller.check_measurements(worker, context, descriptor)
        controller.systemd_metrics(metrics, tools, descriptor, worker_after, folder)
        controller.check_physical(metrics, token.scope, descriptor)
        media.write_private(folder/SIDECAR, worker)
        phase("read-only-exact-harvest-and-controller-validation-complete")
        host = sampler.finish()
        if (host["sample_count"] < 2 or host["max_qemu_rss_bytes"] is None
                or host["max_controller_rss_bytes"] is None
                or host["min_memavailable_bytes"] is None):
            raise ValueError("incomplete co-timed controller/QEMU/host memory samples")
        elapsed_ns = time.monotonic_ns() - start_ns
        if elapsed_ns >= args.outer_timeout_seconds * SECOND:
            raise TimeoutError("outer 2400-second deadline exceeded")
        if elapsed_ns >= 1800 * SECOND:
            raise TimeoutError("pinned controller internal 1800-second invocation ceiling exceeded")
        refuse_authority_artifacts(root)

        launch = media.record(folder, "smoke-launch.json")
        intent = media.record(folder, media.INTENT)
        restored = media.record(folder, media.RESTORED)
        if (launch != token.intent or launch["scope"] != token.scope
                or intent["sha256"] != identity(intent["payload"])
                or intent["payload"]["descriptor"] != token.scope
                or intent["payload"]["scope"] != token.scope
                or intent["payload"]["immutable"] != {
                    "base": descriptor["base_hash"], "input": iso_hash
                }
                or restored != {"intent": identity(intent)}):
            raise PermissionError("launch, immutable media or ACL restoration evidence mismatch")

        disk = metrics["disk"]
        result = {
            "schema": "fd001-v2-generated-full-lifecycle-v1",
            "status": "PASS",
            "candidate": "attempt02",
            "unit": UNIT,
            "reviewed_manifest_sha256": manifest_binding,
            "descriptor_scope": token.scope,
            "host": os.uname().nodename,
            "kernel": os.uname().release,
            "architecture": os.uname().machine,
            "uid": os.getuid(), "gid": os.getgid(),
            "source_code_sha256": runtime["code"],
            "source_manifest_sha256": sha(media.regular_file(root, "source.sha256")),
            "runtime_sha256": sha(media.regular_file(root, "runtime.json")),
            "platform_sha256": platform_hash,
            "base_sha256": descriptor["base_hash"],
            "base_virtual_bytes": base_info.get("virtual-size"),
            "fixture": fixture,
            "physical_worker_path": "tools/run_s2_trusted.py::smoke via s2-trusted.service",
            "controller_primitives": [
                "s1_trusted_controller.prepare_media",
                "s1_trusted_controller.launch",
                "s2_trusted_controller.observed_launch",
                "s1_trusted_controller.restore_media",
                "s2_trusted_controller.detached_disk",
                "s2_trusted_controller.read_outputs",
                "s2_trusted_controller.systemd_metrics",
                "s2_trusted_controller.check_physical",
            ],
            "resource_envelope": {
                "vcpus": descriptor["vcpus"],
                "memory_bytes": descriptor["memory"] * 2**20,
                "output_logical_bytes": descriptor["output_bytes"],
                "outer_timeout_seconds": args.outer_timeout_seconds,
                "pinned_controller_internal_timeout_seconds": 1800,
            },
            "elapsed_ns": elapsed_ns,
            "elapsed_seconds": round(elapsed_ns/SECOND, 6),
            "phases": phases,
            "worker": {
                "before": parse(worker)["before"],
                "after": parse(worker)["after"],
                "validated_after": worker_after,
                "sidecar_sha256": sha(worker),
                "output_index": controller.artifact_index(outputs),
            },
            "qemu": metrics["qemu"],
            "disk": disk,
            "headroom": metrics["headroom"],
            "launch_headroom": metrics["launch_headroom"],
            "worker_systemd": metrics["worker_systemd"],
            "qemu_systemd": metrics["qemu_systemd"],
            "host_sampler": host,
            "host_reserve": {"preflight": preflight, "terminal": final_host_space},
            "cleanup": {
                "active_thesis_guest": media._active_thesis(original),
                "pending_media": media.pending_media(root),
                "acl_restored": restored,
            },
            "boundaries": {
                "generated_only": True,
                "generated_synthetic_fixture_only": True,
                "empirical_or_protected_scientific_payload": False,
                "protected_data": False,
                "registry_created": False,
                "precommit_created": False,
                "shift_or_test_executed": False,
                "q32_rerun": False,
                "external_watchdog_proven": False,
            },
        }
        media._durable_record(folder, "host-telemetry.json", host)
        media._durable_record(folder, "generated-lifecycle-result.json", result)
        print(json.dumps({
            "status": "PASS",
            "result_sha256": sha(canonical(result)),
            "elapsed_seconds": result["elapsed_seconds"],
            "fixture_identity": fixture["fixture_identity"],
            "worker_peak_bytes": worker_after["peak_bytes"],
            "worker_rss_hwm_bytes": worker_after["rss_hwm_bytes"],
            "qemu_max_rss_bytes": metrics["qemu"]["observed_max_rss_bytes"],
            "controller_max_rss_bytes": host["max_controller_hwm_bytes"],
            "host_min_memavailable_bytes": host["min_memavailable_bytes"],
            "output_disk": disk,
            "host_sampler_samples": host["sample_count"],
        }, sort_keys=True))
        return 0
    except BaseException as error:
        report_guestfish_stderr(error, original.guestfish)
        # ExecStopPost independently reconciles exact pending grants under a hard timeout.
        try:
            telemetry = sampler.finish()
        except TimeoutError as sampler_error:
            telemetry = command_failure(sampler_error)
        media_state = {}
        for name in ("base", "overlay", "input", "output"):
            path = Path(paths[name])
            if path.is_file():
                info = path.stat()
                # Output is a sparse 32 GiB image. Never extend failure cleanup by hashing it.
                media_state[name] = {"logical_bytes": info.st_size,
                                     "allocated_bytes": info.st_blocks * 512,
                                     "sha256": (descriptor.get(f"{name}_hash") if descriptor else
                                                base_hash if name == "base" else None)}
        record = dict(command_failure(error), phase=phases[-1] if phases else None,
                      elapsed_ns=time.monotonic_ns() - start_ns, descriptor=descriptor,
                      media_preparation_identities=media_state, telemetry=telemetry)
        durable_new(folder / "runner-failure.json", record)
        raise
    finally:
        if sampler.thread.is_alive():
            sampler.stop_event.set()
            sampler.thread.join(timeout=3)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (Exception, KeyboardInterrupt) as error:
        folder = ROOT / "fold0"
        if "--run-once" in sys.argv and folder.is_dir() and not (folder / "runner-failure.json").exists():
            durable_new(folder / "runner-failure.json", dict(command_failure(error), phase="runner-entry"))
        raise
