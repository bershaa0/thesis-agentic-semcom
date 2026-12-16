#!/usr/bin/env python3
"""Build the prospective policy from the declared one-fold resource budgets."""

import json
from hashlib import sha256
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
CALCULATOR = HERE.parent / "preexecution-evidence" / "validate.py"
sizing = runpy.run_path(str(CALCULATOR))
MIB = 2**20
GIB = 2**30
DIAG, REPORT = sizing["DIAGNOSTIC"], sizing["REPORT"]


def scaled(names, amounts, unit):
    return {name: amount * unit for name, amount in zip(names.split(), amounts, strict=True)}


def build():
    guest = 12 * GIB
    output = 32 * GIB
    replay_budget = 64 * MIB
    trace_byte_share = 512
    validation_trace_multiplier = sizing["ROLES"]["shift"][0]
    max_cycles = (replay_budget // (trace_byte_share * validation_trace_multiplier * 20)) // 10 * 10
    cycles = 20 * max_cycles
    pair_width = 12
    array_budget = 192 * MIB
    _, monitors, arrays = sizing["ROLES"]["shift"]
    rows = (array_budget // ((arrays + 1) * monitors * cycles) - 1) // (pair_width + 1)
    roles = {}
    for role, (_, monitors, arrays) in sizing["ROLES"].items():
        roles[role] = {
            "trajectory": {"max_cycles_upper": max_cycles, "sum_cycles_upper": cycles},
            "support": {
                "rows_per_array_upper": rows, "row_pair_encoded_bytes_upper": pair_width,
                "array_occurrences_upper": {DIAG: arrays * monitors * cycles, REPORT: monitors * cycles},
            },
            "artifact_residual_bytes_upper": scaled(
                "protected-plan.json probability-streams.json replay-evidence.json "
                "diagnostic-evidence.json reporting-results.json protected-result.json worker-telemetry.json",
                (1, 4, 64, 32, 16, 1, 1), MIB),
        }
    inputs = {
        "package": scaled("header.json rows.csv endpoints.json", (1, 16, 1), MIB),
        "upstream": scaled(
            "full-model.json inner0-model.json inner1-model.json pred-request.json pred-plan.json "
            "sealed.json frozen-fold.json policy-config.json selected-thresholds.json reference-plans.json "
            "estimator-families.json reporting-registry.json branch-evidence.json",
            (1, 1, 1, 1, 1, 1, 16, 1, 1, 1, 32, 8, 32), MIB),
        "stage": scaled("release.json consumed.json plan.json", (1, 1, 1), MIB),
    }
    return {
        "schema": "fd001-v2-prospective-resource-policy-v1",
        "scope": "conditional-generated-engineering-candidate",
        "calculator_sha256": sha256(CALCULATOR.read_bytes()).hexdigest(),
        "source_pins_sha256": sizing["PINS_SHA256"],
        "allocation": {"vcpus": 4, "guests": 1, "guest_memory_bytes": guest,
                       "guest_output_bytes": output, "inner_seconds": 1800, "outer_seconds": 2400,
                       "cpu_seconds_upper": 4 * 1800},
        "roles": roles,
        "input_bytes_upper": inputs,
        "disk": {
            "allocation_unit_bytes": 4096,
            "guest_initial_free_bytes_lower": 31 * GIB, "guest_reserved_bytes_upper": GIB,
            "guest_incremental_overhead_bytes_upper": 512 * MIB,
            "guest_usable_reserve_bytes_lower": sizing["rounded"](sizing["RESERVE"], 4096),
            "overlay_allocated_bytes_upper": 4 * GIB, "iso_allocated_bytes_upper": 256 * MIB,
            "journal_scratch_allocated_bytes_upper": 256 * MIB,
            "seal_sidecar_bytes_upper": scaled("protected-resource.json sealed.json completion.json", (32, 1, 1), MIB),
            "other_incremental_bytes_upper": {"media": GIB, "evidence": GIB},
            "host_reserve_bytes_per_pool": 8 * GIB,
        },
        "memory": {
            "guest_memtotal_lower_bytes": 11 * GIB,
            "guest_os_other_bytes_upper": 2 * GIB, "guest_worker_other_bytes_upper": 7 * GIB,
            "controller_other_bytes_upper": 4 * GIB,
            "qemu_including_guest_bytes_upper": 14 * GIB,
            "other_host_bytes_upper": 2 * GIB, "host_reserve_bytes": 4 * GIB,
        },
    }


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, sort_keys=True))
