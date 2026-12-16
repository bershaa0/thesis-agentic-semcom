"""One-fold FD001 V2 metadata gate. Never opens a scientific payload."""
from dataclasses import dataclass
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import runpy
import stat

POLICY_SHA256 = "b16bed93a01dbf5db0a6e55490f389dfc55764a3ff8df27dd8890f2306cfcc3a"
APPROVAL_ROOT = Path("/etc/fd001-v2-watchdog/resource-proofs")
HERE = Path(__file__).resolve().parent
REPO_EVIDENCE = HERE.parent / "operational/s2"
MAX_METADATA_BYTES = 65536
REJECTED_EXIT = 78


class Rejected(PermissionError):
    """The fold failed its resource preflight before authorization or consume."""


def closed_json(raw):
    def unique(pairs):
        record = dict(pairs)
        if len(record) != len(pairs):
            raise Rejected("duplicate metadata key")
        return record

    return json.loads(raw, object_pairs_hook=unique)


def read_small(path, *, trusted=False):
    if path.resolve() != path:
        raise Rejected("noncanonical metadata path")
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW), "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size > MAX_METADATA_BYTES:
            raise Rejected("unsafe metadata file")
        if trusted and (info.st_uid, info.st_gid, stat.S_IMODE(info.st_mode)) != (0, 1000, 0o440):
            raise Rejected("metadata is outside the root trust boundary")
        raw = stream.read(MAX_METADATA_BYTES + 1)
    if len(raw) > MAX_METADATA_BYTES:
        raise Rejected("metadata growth exceeded cap")
    return raw


def policy():
    staged = HERE / "resource-policy.json"
    path = staged if staged.exists() else REPO_EVIDENCE / "resource-admission/policy.json"
    raw = read_small(path)
    if sha256(raw).hexdigest() != POLICY_SHA256:
        raise Rejected("resource policy digest mismatch")
    return closed_json(raw)


def calculator(contract):
    staged = HERE / "resource_calculator.py"
    path = staged if staged.exists() else REPO_EVIDENCE / "preexecution-evidence/validate.py"
    if sha256(read_small(path)).hexdigest() != contract["calculator_sha256"]:
        raise Rejected("resource calculator digest mismatch")
    return runpy.run_path(str(path))


def calculate(contract, role, bounds, *, shared=True):
    """Use the accepted calculator's counts, rounding and coexistence arithmetic."""
    calc = calculator(contract)
    limit = contract["roles"][role]
    check_caps(bounds, limit, "workload")
    if (bounds["trajectory"]["max_cycles_upper"] < 1
            or any(size < 1 for size in bounds["artifact_residual_bytes_upper"].values())):
        raise Rejected("zero trajectory or residual ceiling")
    disk, memory = contract["disk"], contract["memory"]
    allocation = contract["allocation"]
    unit = disk["allocation_unit_bytes"]
    layout = "shared" if shared else "split"
    zero = {"media": 0, "evidence": 0}
    allocation_floor = allocation["guest_output_bytes"]
    fold = {
        **bounds,
        "input_bytes_upper": contract["input_bytes_upper"],
        "disk": {
            **disk, "layout": layout, "media_allocation_unit_bytes": unit,
            "evidence_allocation_unit_bytes": unit, "planning_free_bytes": zero,
            "pre_attach": {"disk": zero, "memavailable_bytes": 0},
            "pre_launch": {"disk": zero, "memavailable_bytes": 0},
            "ext4": {"block_bytes": unit, "block_count": allocation_floor // unit,
                     "initial_free_blocks_lower": disk["guest_initial_free_bytes_lower"] // unit,
                     "reserved_blocks_upper": disk["guest_reserved_bytes_upper"] // unit,
                     "incremental_overhead_bytes_upper": disk["guest_incremental_overhead_bytes_upper"]},
        },
        "memory": {
            **memory, "host_available_budget_bytes": 0,
            "phases": {phase: {
                "qemu_including_guest_bytes_upper": memory["qemu_including_guest_bytes_upper"]
                if phase in {"run", "failure"} else 0,
                "controller_other_bytes_upper": memory["controller_other_bytes_upper"],
                "other_host_bytes_upper": memory["other_host_bytes_upper"],
            } for phase in ("prepare", "attach", "run", "extract", "journal", "rebuild", "seal", "retain", "failure")},
        },
    }
    artifacts = calc["artifact_sizes"](role, fold, role)
    sizes = artifacts["artifact_bytes_upper"]
    disk_result = calc["disk_envelope"](fold, sizes, role)
    memory_result = calc["memory_envelope"](fold, sizes, role)
    if not disk_result["fits_guest_reserve"] or not memory_result["fits_guest_memory"]:
        raise Rejected("guest budget cannot preserve its declared reserve")
    if max(memory_result["host_named_buffers_bytes_upper"].values()) + memory["controller_other_bytes_upper"] > 5 * 2**30:
        raise Rejected("controller budget exceeds the fold unit memory limit")
    peak = disk_result["host_peak_allocated_bytes_upper"]
    reserve = disk["host_reserve_bytes_per_pool"]
    free_needed = ({"media": 3 * allocation_floor + peak["shared"] + reserve,
                    "evidence": 3 * allocation_floor + peak["shared"] + reserve} if shared else
                   {"media": allocation_floor + peak["media"] + reserve,
                    "evidence": 2 * allocation_floor + peak["evidence"] + reserve})
    return {"artifacts": artifacts, "disk": {k: v for k, v in disk_result.items()
                                            if k not in {"fits_host_disk", "fits_controller_headroom_checks"}},
            "memory": {k: v for k, v in memory_result.items() if k != "fits_host_memory"},
            "required_free_bytes": free_needed,
            "required_memavailable_bytes": memory_result["host_peak_bytes_upper"] + memory["host_reserve_bytes"]}


def check_caps(actual, caps, path):
    if type(actual) is not dict or set(actual) != set(caps):
        raise Rejected(f"{path}: wrong dimension inventory")
    for name, cap in caps.items():
        field = f"{path}.{name}"
        if type(cap) is dict:
            check_caps(actual[name], cap, field)
        elif type(actual[name]) is not int or not 0 <= actual[name] <= cap:
            raise Rejected(f"{field}: outside declared cap")


def check_inventory(folder, sizes):
    if folder.resolve() != folder or not folder.is_dir() or {p.name for p in folder.iterdir()} != sizes.keys():
        raise Rejected("input file inventory differs from proof")
    for name, expected in sizes.items():
        item = (folder / name).lstat()
        if not stat.S_ISREG(item.st_mode) or item.st_nlink != 1 or item.st_size != expected:
            raise Rejected("input file type or length differs from proof")


def bound_read(folder, name, cap):
    """Bound rereads as well as preflight metadata to handle concurrent file growth."""
    if folder.resolve() != folder or Path(name).name != name:
        raise Rejected("unsafe bounded input path")
    with os.fdopen(os.open(folder / name, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW), "rb") as source:
        info = os.fstat(source.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size > cap:
            raise Rejected("unsafe or over-limit file")
        raw = source.read(cap + 1)
    if len(raw) > cap:
        raise Rejected("file grew beyond its cap")
    return raw


def read_approval(scope):
    if not re.fullmatch(r"[a-f0-9]{64}", scope):
        raise Rejected("invalid fold scope")
    info = APPROVAL_ROOT.lstat()
    if (APPROVAL_ROOT.resolve() != APPROVAL_ROOT or not stat.S_ISDIR(info.st_mode)
            or (info.st_uid, info.st_gid, stat.S_IMODE(info.st_mode)) != (0, 1000, 0o750)):
        raise Rejected("resource proof directory is outside the root trust boundary")
    return closed_json(read_small(APPROVAL_ROOT / f"{scope}.json", trusted=True))


@dataclass(frozen=True)
class Admission:
    scope: str
    input_sizes: dict
    artifact_caps: dict


def verify(proof, binding, contract, *, shared, memavailable, free):
    if type(proof) is not dict or set(proof) != {"schema", "binding", "evidence_sha256", "bounds", "input_bytes"}:
        raise Rejected("proof field inventory mismatch")
    if (proof["schema"] != "fd001-v2-prospective-fold-proof-v1" or proof["binding"] != binding
            or type(proof["binding"]["fold"]) is not int
            or type(proof["evidence_sha256"]) is not str
            or not re.fullmatch(r"(?!0{64})[a-f0-9]{64}", proof["evidence_sha256"])):
        raise Rejected("proof identity differs from exact fold")
    check_caps(proof["input_bytes"], contract["input_bytes_upper"], "input_bytes")
    if any(size < 1 for group in proof["input_bytes"].values() for size in group.values()):
        raise Rejected("empty stage input")
    result = calculate(contract, binding["role"], proof["bounds"], shared=shared)
    if memavailable < result["required_memavailable_bytes"] or any(
        free[key] < needed for key, needed in result["required_free_bytes"].items()
    ):
        raise Rejected("insufficient measured host reserve")
    return Admission(binding["scope"], proof["input_bytes"], result["artifacts"]["artifact_bytes_upper"])
