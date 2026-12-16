#!/usr/bin/env python3
"""Measure exact-cap synthetic carriers through the existing local copy harness."""

import argparse
import errno
from hashlib import sha256
import json
import os
from pathlib import Path
import resource
import runpy
import signal
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic_ns, process_time_ns

from s2_resource_admission import POLICY_SHA256, calculate, policy

HERE = Path(__file__).resolve().parent
HARNESS = HERE.parent / "architecture_c/measure_fd001_v2_serialized_storage.py"
harness = runpy.run_path(str(HARNESS))
canonical = harness["canonical"]
names = harness["NAMES"]
worker_name = harness["trusted"].SIDECAR


def files_at_cap(role):
    contract = policy()
    bounds = contract["roles"][role]
    sizes = calculate(contract, role, bounds)["artifacts"]["artifact_bytes_upper"]
    support = bounds["support"]
    rows = support["rows_per_array_upper"]
    population = canonical([(10000 + row, 1000) for row in range(rows)])
    assert len(population) == 1 + rows * (support["row_pair_encoded_bytes_upper"] + 1)
    counts = support["array_occurrences_upper"]
    maximum = bounds["trajectory"]["max_cycles_upper"]
    trajectories = canonical([(20000 + engine, maximum) for engine in range(20)])
    assert 20 * maximum == bounds["trajectory"]["sum_cycles_upper"]
    _, seed, _ = harness["fixture"](1)
    result_name = "protected-result.json"
    members = {}
    for name in (*[item for item in names if item not in (result_name, worker_name)], result_name, worker_name):
        count = counts.get(name, 0)
        metadata = {}
        if name == "protected-plan.json":
            metadata = json.loads(seed[name])
        elif name == "reporting-results.json":
            report = json.loads(seed[name])
            metadata = {"schema": report["schema"], "cohort": report["cohort"]}
        elif name == result_name:
            metadata = json.loads(seed[name])
            metadata["artifacts"] = members
        metadata.update(padding="", population_copies=[], trajectories=json.loads(trajectories))
        template = canonical(metadata)
        residual = len(template) + max(0, count - 1)
        pad = b"x" * (bounds["artifact_residual_bytes_upper"][name] - residual)
        head, tail = template.replace(b'"padding":""', b'"padding":"' + pad + b'"', 1).split(
            b'"population_copies":[]', 1)
        data = (population + b",") * (count - 1) + population if count else b""
        raw = b"".join((head, b'"population_copies":[', data, b"]", tail))
        if len(raw) != sizes[name]:
            raise RuntimeError(f"{name} missed its declared cap")
        if name not in (result_name, worker_name):
            members[name] = {"size": len(raw), "sha256": sha256(raw).hexdigest()}
        yield name, raw


def fs(path):
    vfs = os.statvfs(path)
    return dict(block_bytes=vfs.f_frsize, available_bytes=vfs.f_bavail * vfs.f_frsize,
                free_bytes=vfs.f_bfree * vfs.f_frsize, capacity_bytes=vfs.f_blocks * vfs.f_frsize)


class Timeline(harness["Measurements"]):
    def __init__(self, base):
        super().__init__(base)
        self.children = ()
        self.cg_path = Path("/sys/fs/cgroup") / Path("/proc/self/cgroup").read_text().strip().split("::")[-1].lstrip("/")
        if not (self.cg_path / "memory.current").exists():
            self.cg_path = Path("/sys/fs/cgroup")

    def phase(self, name, root, folder=None):
        self.phases[name] = dict(self.sample(), scratch=harness["sizes"](root),
                                 copy=harness["sizes"](folder) if folder is not None else None,
                                 controller_rss_hwm_bytes=harness["rss"]())

    def sample(self):
        def read(name):
            path = self.cg_path / name
            return path.read_text().strip() if path.exists() else None

        def process(pid):
            try:
                status = Path(f"/proc/{pid}/status").read_text()
                stat_fields = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
                return {"pid": pid, "start_ticks": int(stat_fields[19]),
                        "cpu_ticks": int(stat_fields[11]) + int(stat_fields[12]),
                        "rss_bytes": harness["controller"].kib(status, "VmRSS"),
                        "cgroup": Path(f"/proc/{pid}/cgroup").read_text().strip()}
            except (OSError, ValueError, IndexError):
                return {"pid": pid, "exited_or_unavailable": True}

        pid = os.getpid()
        children = self.children
        return dict(monotonic_ns=monotonic_ns(), controller_cpu_ns=process_time_ns(),
                    filesystem=fs(self.base), memory_current=read("memory.current"),
                    memory_peak=read("memory.peak"), memory_events=read("memory.events"),
                    cpu_stat=read("cpu.stat"), pids=[process(pid), *(process(int(child)) for child in children)],
                    memavailable_bytes=harness["controller"].kib(Path("/proc/meminfo").read_text(), "MemAvailable"))


def child(role, dest):
    Path(dest).mkdir()
    (Path(dest) / "lost+found").mkdir()
    for name, raw in files_at_cap(role):
        harness["write_private"](Path(dest) / name, raw)
    harness["sync_directory"](Path(dest))
    print(json.dumps({"pid": os.getpid(), "cgroup": Path("/proc/self/cgroup").read_text().strip(),
                      "cpu_ns": process_time_ns(), "rss_hwm_bytes": harness["rss"](),
                      "artifacts": harness["disk_index"](Path(dest), names)}))


def exercise_failures(root, controls, output, recorder):
    controller = harness["controller"]
    adapter = harness["DirectoryDownload"](output, names)

    def rejected_download(kind, *args):
        if "download" in args:
            Path(args[-1]).write_bytes(b"partial")
            raise OSError(errno.ENOSPC, "generated disk failure")
        return adapter.call(kind, *args)

    from types import SimpleNamespace
    try:
        controller.read_outputs({"output": str(output)}, controls, SimpleNamespace(call=rejected_download), names, True)
    except OSError as exc:
        if exc.errno != errno.ENOSPC or any(controls.iterdir()):
            raise
    else:
        raise RuntimeError("extraction failure escaped detection")
    recorder.phase("partial_extraction_cleaned", root)
    memory = subprocess.run([sys.executable, "-B", "-c",
        "import resource; resource.setrlimit(resource.RLIMIT_AS,(64<<20,64<<20)); bytearray(128<<20)"],
        capture_output=True, timeout=5)
    if memory.returncode == 0 or b"MemoryError" not in memory.stderr:
        raise RuntimeError("generated address-space failure was not enforced")
    sleeper = subprocess.Popen([sys.executable, "-B", "-c", "import time; time.sleep(120)"], start_new_session=True)
    timed_out = False
    try:
        sleeper.wait(timeout=0.1)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(sleeper.pid, signal.SIGKILL)
        sleeper.wait(timeout=5)
    if not timed_out or sleeper.returncode != -signal.SIGKILL:
        raise RuntimeError("generated deadline failed to reap process group")
    recorder.phase("memory_and_deadline_failures_reaped", root)
    return {"disk": "ENOSPC_AFTER_PARTIAL_COPY", "memory_exit": memory.returncode,
            "timeout_exit": sleeper.returncode, "automatic_retries": 0, "automatic_expansions": 0}


def measure(role, base):
    start = monotonic_ns()
    contract = policy()
    caps = calculate(contract, role, contract["roles"][role])
    artifact_caps = caps["artifacts"]["artifact_bytes_upper"]
    recorder = Timeline(base)
    before = recorder.sample()
    recorder.thread.start()
    try:
        with TemporaryDirectory(prefix="fd001-v2-cap-", dir=base) as temp:
            root = Path(temp)
            controls, output = root / "controls", root / "output"
            controls.mkdir()
            payloads = [{name: b"x" * size for name, size in contract["input_bytes_upper"][group].items()}
                        for group in ("package", "upstream")]
            harness["input_staging"](root, controls, recorder, payloads=payloads,
                                     stage_caps=contract["input_bytes_upper"]["stage"])
            del payloads
            with subprocess.Popen([sys.executable, "-B", __file__, role, "--child", output],
                                  stdout=subprocess.PIPE) as serializer:
                recorder.children = (serializer.pid,)
                try:
                    stdout, _ = serializer.communicate(timeout=180)
                except subprocess.TimeoutExpired:
                    serializer.kill()
                    serializer.communicate()
                    raise
                finally:
                    recorder.children = ()
                if serializer.returncode:
                    raise subprocess.CalledProcessError(serializer.returncode, serializer.args, stdout)
                worker = json.loads(stdout)
            recorder.phase("serialized_output", root, output)
            failures = exercise_failures(root, controls, output, recorder)
            harness["output_copies"](root, output, controls, recorder, worker["artifacts"],
                make_files=lambda: {name: raw for name, raw in files_at_cap(role) if name != worker_name},
                caps=artifact_caps, sidecar_caps=contract["disk"]["seal_sidecar_bytes_upper"])
            harness["negative_extraction"](root)
            recorder.phase("recovered_copy_and_seal_staging", root, output)
    finally:
        recorder.stop.set()
        recorder.thread.join()
    if root.exists():
        raise RuntimeError("generated scratch remained")
    after = recorder.sample()
    return dict(schema="fd001-v2-generated-cap-receipt-v1", role=role, policy_sha256=POLICY_SHA256,
                elapsed_ns=monotonic_ns() - start, profile_scope="local generated exact-byte carriers",
                tool_sha256={path.name: sha256(path.read_bytes()).hexdigest() for path in (Path(__file__), HARNESS)},
                worker=worker, phases=recorder.phases, samples=recorder.samples, failure_paths=failures,
                before=before, after=after, caps=caps, cleanup_verified=True, cgroup_path=str(recorder.cg_path),
                cpu_max=(recorder.cg_path / "cpu.max").read_text().strip(),
                memory_max=(recorder.cg_path / "memory.max").read_text().strip(),
                kernel=os.uname().release, python=sys.version.split()[0], affinity=sorted(os.sched_getaffinity(0)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("role", choices=("shift", "test"))
    parser.add_argument("--scratch", type=Path, default=Path.cwd())
    parser.add_argument("--child", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.child:
        child(args.role, args.child)
    else:
        print(json.dumps(measure(args.role, args.scratch.resolve()), sort_keys=True))
