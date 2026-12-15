#!/usr/bin/env python3
"""Offline check and calculator for aggregate evidence envelopes. Reads JSON on stdin."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
PINS_SHA256 = "75d5e3efa0b86d683f0e371546b682b7bbbc221db2ce252cb5d5fc1d9fba1ea2"
SCHEMA_PINS = {
    "bounds": "ec8475600d5a3d2df551d1cf3add83276bb7cf7dbf19844bb01f6baefe793206",
    "watchdog": "be91b32b5e402ec5098f836e85e6fedc9512b267cd541eff74dd6f246507e7bb",
}
GIB = 2**30
OUTPUT = 32 * GIB
GUEST = 12 * GIB
RESERVE = (OUTPUT + 4) // 5
ROLES = {"shift": (64, 12, 8), "test": (32, 6, 5)}
DIAGNOSTIC = "diagnostic-evidence.json"
REPORT = "reporting-results.json"
WORKER = "worker-telemetry.json"


class Invalid(ValueError):
    """The input cannot be used for a conditional calculation or evidence review."""


def require(condition, path, reason):
    if not condition:
        raise Invalid(f"{path}: {reason}")


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


def parse(raw):
    def unique(pairs):
        record = {}
        for key, value in pairs:
            require(key not in record, key, "duplicate JSON key")
            record[key] = value
        return record

    def invalid_number(token):
        raise Invalid(f"invalid JSON number: {token}")

    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique, parse_constant=invalid_number)


def check_shape(schema, value, root, path="$"):
    """Check the closed subset used by the two bundled Draft 2020-12 schemas."""
    if "$ref" in schema:
        name = schema["$ref"].removeprefix("#/$defs/")
        check_shape(root["$defs"][name], value, root, path)
        return
    if "const" in schema:
        expected = schema["const"]
        require(type(value) is type(expected) and value == expected, path, "wrong pinned value")
    if "not" in schema:
        forbidden = schema["not"]["const"]
        require(type(value) is not type(forbidden) or value != forbidden, path, "forbidden value")
    if "enum" in schema:
        require(value in schema["enum"], path, "value outside permitted choices")
    value_type = schema.get("type")
    types = {"object": dict, "array": list, "integer": int, "string": str, "null": type(None)}
    if value_type is not None:
        allowed = value_type if isinstance(value_type, list) else [value_type]
        require(any(type(value) is types[key] for key in allowed), path, "wrong JSON type")
    if value_type == "object":
        expected = schema["properties"]
        missing = set(schema["required"]) - value.keys()
        extra = value.keys() - expected.keys()
        require(not missing and not extra, path, f"missing {sorted(missing)}, unexpected {sorted(extra)}")
        for key in expected:
            check_shape(expected[key], value[key], root, f"{path}.{key}")
    elif value_type == "array":
        require(schema.get("minItems", 0) <= len(value) <= schema.get("maxItems", len(value)),
                path, "wrong inventory length")
        for index, item in enumerate(value):
            check_shape(schema["items"], item, root, f"{path}[{index}]")
    elif value_type == "integer":
        require(schema.get("minimum", value) <= value <= schema.get("maximum", value),
                path, "integer outside permitted bounds")
    if "pattern" in schema:
        require(re.fullmatch(schema["pattern"], value) is not None, path, "invalid identifier or digest")


def pinned_inputs(kind, raw, verified_sha256):
    require(re.fullmatch(r"[a-f0-9]{64}", verified_sha256) is not None
            and digest(raw) == verified_sha256, "$", "exact independently verified input digest required")
    pins_raw = (HERE / "source-pins.json").read_bytes()
    require(digest(pins_raw) == PINS_SHA256, "source-pins", "source pin register changed")
    schema_raw = (HERE / f"{kind}.schema.json").read_bytes()
    require(digest(schema_raw) == SCHEMA_PINS[kind], kind, "schema changed")
    schema = parse(schema_raw)
    value = parse(raw)
    check_shape(schema, value, schema)
    return value, parse(pins_raw)


def rounded(size, unit):
    return ((size + unit - 1) // unit) * unit


def allocation(size_map, unit):
    return sum(rounded(size, unit) for size in size_map.values())


def fold_subject(binding, role, fold):
    payload = {key: value for key, value in fold.items() if key != "attestation"}
    return digest(canonical({"binding": binding, "role": role, "fold": payload}))


def artifact_sizes(role, fold, path):
    groups, monitors, arrays = ROLES[role]
    max_cycle = fold["trajectory"]["max_cycles_upper"]
    total = fold["trajectory"]["sum_cycles_upper"]
    require(max_cycle < 2**32 and max_cycle + 19 <= total <= 20 * max_cycle,
            path, "inconsistent 20-engine cycle upper bounds")
    slots = monitors * total
    support = fold["support"]
    rows, width = support["rows_per_array_upper"], support["row_pair_encoded_bytes_upper"]
    occurrences = support["array_occurrences_upper"]
    require((rows == 0 and width == 0) or (rows >= 5 and width >= 5),
            path, "support capacity must cover canonical nonempty support or be zero")
    require(rows > 0 or not any(occurrences.values()), path, "nonzero emissions without an array bound")
    require(occurrences[DIAGNOSTIC] <= arrays * slots and occurrences[REPORT] <= slots,
            path, "support claims exceed structural emission ceilings")
    # Compact array: brackets, the row pairs, and N-1 separator bytes.
    per_array = 1 + rows * (width + 1) if rows else 0
    sizes = dict(fold["artifact_residual_bytes_upper"])
    for name in (DIAGNOSTIC, REPORT):
        sizes[name] += occurrences[name] * per_array
    return {"trace_cycles_upper": groups * total, "monitor_slots_upper": slots,
            "array_encoded_bytes_upper": per_array, "artifact_bytes_upper": sizes}


def disk_envelope(fold, sizes, path):
    disk = fold["disk"]
    fs = disk["ext4"]
    block = fs["block_bytes"]
    require(OUTPUT % block == 0 and block >= 1024 and block & (block - 1) == 0
            and fs["reserved_blocks_upper"] <= fs["initial_free_blocks_lower"] <= fs["block_count"]
            and fs["block_count"] * block <= OUTPUT, path, "invalid ext4 geometry or free/reserved relationship")
    occupied = allocation(sizes, block) + fs["incremental_overhead_bytes_upper"]
    usable_lower = (fs["initial_free_blocks_lower"] - fs["reserved_blocks_upper"]) * block - occupied

    evidence_unit = disk["evidence_allocation_unit_bytes"]
    media_unit = disk["media_allocation_unit_bytes"]
    shared = disk["layout"] == "shared"
    if shared:
        require(evidence_unit == media_unit, path, "shared filesystem uses one allocation unit")
    require(all(unit & (unit - 1) == 0 for unit in (evidence_unit, media_unit)),
            path, "invalid host allocation unit")
    inputs = fold["input_bytes_upper"]
    staging = sum(allocation(group, evidence_unit) for group in inputs.values())
    extraction = allocation(sizes, evidence_unit)
    sealed = extraction + allocation(disk["seal_sidecar_bytes_upper"], evidence_unit)
    journal = disk["journal_scratch_allocated_bytes_upper"]
    images = rounded(OUTPUT, media_unit) + disk["overlay_allocated_bytes_upper"]
    media = images + disk["iso_allocated_bytes_upper"]
    # One current fold. Established base, inputs and prior folds are in planning baseline.
    phases = {
        "prepare": (images, 0), "attach": (media, staging), "run": (media, 0),
        "extract": (media, extraction), "journal": (media, journal), "rebuild": (media, 0),
        "seal": (media, sealed), "retain": (media, sealed),
        "failure": (media, max(staging, extraction, journal, sealed)),
    }
    extra = disk["other_incremental_bytes_upper"]
    phases = {name: {"media": media_bytes + extra["media"], "evidence": bytes_ + extra["evidence"]}
              for name, (media_bytes, bytes_) in phases.items()}
    for phase in ("planning_free_bytes", "pre_attach", "pre_launch"):
        room = disk[phase] if phase == "planning_free_bytes" else disk[phase]["disk"]
        require(not shared or room["media"] == room["evidence"], path,
                f"{phase} gives two free-space values for one filesystem")
    room = disk["planning_free_bytes"]
    if shared:
        peak = {"shared": max(sum(values.values()) for values in phases.values())}
        fits = peak["shared"] <= room["media"]
    else:
        peak = {pool: max(v[pool] for v in phases.values()) for pool in room}
        fits = all(peak[pool] <= available for pool, available in room.items())
    guards = all(disk[phase]["disk"]["media"] >= (3 if shared else 1) * OUTPUT
                 and disk[phase]["disk"]["evidence"] >= 2 * OUTPUT
                 and disk[phase]["memavailable_bytes"] >= GUEST for phase in ("pre_attach", "pre_launch"))
    return {"guest_output_allocated_bytes_upper": occupied, "guest_usable_free_lower_bytes": usable_lower,
            "guest_reserve_required_bytes": rounded(RESERVE, block), "fits_guest_reserve": usable_lower >= RESERVE,
            "host_phases_allocated_bytes_upper": phases, "host_peak_allocated_bytes_upper": peak,
            "fits_host_disk": fits, "fits_controller_headroom_checks": guards}


def memory_envelope(fold, sizes, path):
    inputs = fold["input_bytes_upper"]
    package = sum(inputs["package"].values())
    upstream = sum(inputs["upstream"].values())
    output = sum(sizes.values())
    science = output - sizes[WORKER]
    sidecars = fold["disk"]["seal_sidecar_bytes_upper"]
    readback = max(*sizes.values(), *sidecars.values())
    # readback holds one reread member; object graphs and encoding buffers are additional.
    raw = {"prepare": 0, "attach": package + upstream + max(inputs["stage"].values()),
           "run": upstream, "extract": upstream + output, "journal": upstream + output,
           "rebuild": 2 * upstream + package + output + science,
           "seal": upstream + output + science + sum(sidecars.values()) + readback}
    raw["retain"] = raw["seal"]
    raw["failure"] = max(raw.values())
    memory = fold["memory"]
    phases = memory["phases"]
    qemu = {phase: values["qemu_including_guest_bytes_upper"] for phase, values in phases.items()}
    require(qemu["run"] > 0 and qemu["failure"] >= qemu["run"]
            and all(value == 0 for phase, value in qemu.items() if phase not in {"run", "failure"}),
            path, "QEMU charge must cover run and possible failure, and vanish outside those phases")
    # Sum disjoint charges within a phase. The guest is already represented by QEMU on the host.
    host = {phase: raw[phase] + sum(values.values()) for phase, values in phases.items()}
    guest = (package + upstream + output + memory["guest_worker_other_bytes_upper"]
             + memory["guest_os_other_bytes_upper"])
    usable = memory["guest_memtotal_lower_bytes"]
    return {"guest_peak_bytes_upper": guest, "guest_limit_bytes": GUEST, "guest_memtotal_lower_bytes": usable,
            "fits_guest_memory": guest <= usable,
            "host_named_buffers_bytes_upper": raw, "host_phases_charge_bytes_upper": host,
            "host_peak_bytes_upper": max(host.values()),
            "fits_host_memory": max(host.values()) <= memory["host_available_budget_bytes"]}


def bounds(raw, verified_sha256):
    value, pins = pinned_inputs("bounds", raw, verified_sha256)
    binding, role = value["binding"], value["role"]
    require(binding["candidate_commit"] == pins["integrated_candidate"]
            and binding["source_inventory_sha256"] == pins["source_inventory_sha256"], "$.binding", "source mismatch")
    output = []
    accepted_receipts = set()
    for expected, models, fold in zip(pins["frozen_folds"], pins["historical_models"], value["folds"], strict=True):
        path = f"$.folds[{expected['fold']}]"
        require(fold["fold"] == expected["fold"] and fold["commitments"] == expected["commitments"],
                path, "wrong ordered fold or opaque commitments")
        attested = fold["attestation"]
        require(attested["subject_sha256"] == fold_subject(binding, role, fold),
                path, "fold attestation subject does not bind these inputs")
        require(attested["record_sha256"] not in accepted_receipts, path, "reused per-fold attestation receipt")
        accepted_receipts.add(attested["record_sha256"])
        upstream = fold["input_bytes_upper"]["upstream"]
        for name, model in models.items():
            require(upstream[name] >= model["size"], f"{path}.input_bytes_upper.upstream.{name}",
                    f"ceiling below mandatory historical model size of {model['size']} bytes")
        artifacts = artifact_sizes(role, fold, path)
        sizes = artifacts["artifact_bytes_upper"]
        output.append({"fold": fold["fold"], **artifacts, **disk_envelope(fold, sizes, path),
                       **memory_envelope(fold, sizes, path)})
    return {"status": "CONDITIONAL_ARITHMETIC_ONLY", "input_sha256": verified_sha256, "role": role,
            "source_inventory_sha256": pins["source_inventory_sha256"], "folds": output}


def check_chain(record, path):
    parent = None
    ids = set()
    attempts = set()
    dispatches = set()
    for entry in record["chain"]:
        job, attempt, dispatch = (entry[key] for key in ("job_id", "attempt_id", "dispatch_id"))
        require(entry["parent_job_id"] == parent and job not in ids and attempt not in attempts
                and dispatch not in dispatches, path, "ambiguous or disconnected dispatch ancestry")
        parent = job
        ids.add(job)
        attempts.add(attempt)
        dispatches.add(dispatch)
    require(parent == record["job_id"], path, "chain does not end at the stated job")


def check_members(receipt):
    path = "$.timeout_receipt"
    groups = receipt["cgroups_before"]
    empty = receipt["empty_or_removed_cgroups"]
    require(len(set(groups)) == len(groups) and sorted(groups) == sorted(empty),
            path, "each recorded cgroup needs one terminal emptiness result")
    before = {member["pid"]: member for member in receipt["members_observed"]}
    reaped = {member["pid"]: member for member in receipt["reaped_members"]}
    require(len(before) == len(receipt["members_observed"]) == len(receipt["reaped_members"])
            and before == reaped and set(m["cgroup_id"] for m in before.values()) <= set(groups),
            path, "each scoped PID/start identity must be uniquely reaped")
    deepest = 0
    roots = set()
    for pid in before:
        lineage = set()
        current = pid
        while current in before:
            require(current not in lineage, path, "cyclic process ancestry")
            lineage.add(current)
            parent = before[current]["parent_pid"]
            if parent not in before:
                roots.add(current)
            current = parent
        deepest = max(deepest, len(lineage))
    require(deepest >= 3 and len(roots) == 1, path, "generated receipt needs one parent/child/grandchild tree")


def watchdog(raw, verified_sha256):
    value, pins = pinned_inputs("watchdog", raw, verified_sha256)
    past, deployment, receipt = (value[key] for key in ("historical_dispatch", "deployment", "timeout_receipt"))
    path = "$.timeout_receipt"
    require(value["candidate_commit"] == pins["integrated_candidate"], "$.candidate_commit", "source mismatch")
    check_chain(past, "$.historical_dispatch")
    check_chain(receipt, path)
    require(past["job_id"] != receipt["job_id"] and past["lane_id"] == receipt["lane_id"] == deployment["lane_id"]
            and all(receipt[key] == deployment[key] for key in ("active_revision", "configuration_sha256"))
            and receipt["cancel_operation_id"] == value["cancel"]["operation_id"],
            path, "receipt does not bind the same lane, active configuration and cancellation operation")
    times = [receipt[key] for key in ("start_ns", "deadline_ns", "expiry_observed_ns", "cancellation_ns",
                                     "scope_empty_ns", "reaping_verified_ns", "durable_ns")]
    require(times[1] - times[0] == 2400 * 10**9 and times[:4] == sorted(times[:4])
            and all(times[3] <= time <= times[6] for time in times[4:6])
            and receipt["start_event_id"] != receipt["deadline_event_id"],
            path, "invalid execution-start deadline, cancellation or durable timestamp order")
    check_members(receipt)
    return {"status": "SCHEMA_AND_CONSISTENCY_ONLY", "input_sha256": verified_sha256,
            "receipt_id": receipt["receipt_id"], "lane_id": receipt["lane_id"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("bounds", "watchdog"))
    parser.add_argument("--verified-sha256", required=True, help="exact input digest from independent verification")
    args = parser.parse_args()
    try:
        verify = bounds if args.kind == "bounds" else watchdog
        print(json.dumps(verify(sys.stdin.buffer.read(), args.verified_sha256), indent=2, sort_keys=True))
    except (OSError, ValueError) as error:
        parser.exit(2, f"evidence rejected: {error}\n")


if __name__ == "__main__":
    main()
