#!/usr/bin/env python3
"""Calculate the proposed host-wide ext4 reserve from a full-filesystem readback."""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "tools"))

from s2_resource_admission import POLICY_SHA256, calculate, policy


def project(total, available):
    if type(total) is not int or type(available) is not int or not 0 <= available <= total or total == 0:
        raise ValueError("invalid host-wide filesystem geometry")
    contract = policy()
    roles = {role: calculate(contract, role, bounds) for role, bounds in contract["roles"].items()}
    # Charge all retained slots as if every slot had its own worst active phase.
    phases = {role: result["disk"]["host_peak_allocated_bytes_upper"]["shared"]
              for role, result in roles.items()}
    cycle_charges = 5 * sum(phases.values())
    gib = 2**30
    charges = {
        "five_validation_and_five_final_slots": cycle_charges,
        "offline_master_and_two_independent_controller_base_copies": 3 * 4 * gib,
        "additional_offline_image_build_copy": 4 * gib,
        "offline_runtime_staging_and_archives": 2 * gib,
    }
    floor = (total + 4) // 5
    controller_floor = 3 * contract["allocation"]["guest_output_bytes"] + contract["disk"]["host_reserve_bytes_per_pool"]
    retained = max(floor, controller_floor)
    required = sum(charges.values()) + retained
    return {"schema": "fd001-v2-root-ext4-capacity-projection-v1",
            "policy_sha256": POLICY_SHA256, "root_total_bytes": total,
            "root_available_bytes_from_df": available, "host_wide_reserve_percent": 20,
            "minimum_root_available_bytes": floor, "controller_floor_with_reserve_bytes": controller_floor,
            "shared_filesystem_phase_peak_bytes_by_role": phases, "charged_future_allocations_bytes": charges,
            "root_available_after_charges_bytes": available - sum(charges.values()),
            "minimum_initial_available_bytes": required, "planning_margin_bytes": available - required,
            "fits_readback": available >= required,
            "scope": "conditional capacity projection; recheck root df before each phase"}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--total", type=int, required=True, help="host-wide df -B1 size")
    cli.add_argument("--available", type=int, required=True, help="host-wide df -B1 available")
    args = cli.parse_args()
    result = project(args.total, args.available)
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["fits_readback"] else 1)
