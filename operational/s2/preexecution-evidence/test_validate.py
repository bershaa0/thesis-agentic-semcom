"""New generated-only data-envelope checks. No runner or scientific code is called."""

from copy import deepcopy
from pathlib import Path
import subprocess
import sys
import unittest

import validate as v

PINS = v.parse((Path(__file__).with_name("source-pins.json")).read_bytes())
CANDIDATE = PINS["integrated_candidate"]
SCHEMA = v.parse((Path(__file__).with_name("bounds.schema.json")).read_bytes())
SYN = "a" * 64
PHASES = ("prepare", "attach", "run", "extract", "journal", "rebuild", "seal", "retain", "failure")


def fake_bounds(role="shift"):
    binding = dict(candidate_commit=CANDIDATE, source_inventory_sha256=PINS["source_inventory_sha256"],
                   runtime_sha256=SYN, platform_sha256=SYN, base_sha256=SYN)
    shapes = SCHEMA["$defs"]["fold"]["properties"]
    group_shapes = shapes["input_bytes_upper"]["properties"]
    inputs = {group: dict.fromkeys(shape["properties"], 5001) for group, shape in group_shapes.items()}
    files = dict.fromkeys(shapes["artifact_residual_bytes_upper"]["properties"], 100)
    room = dict(disk=dict(media=120 * v.GIB, evidence=120 * v.GIB), memavailable_bytes=20 * v.GIB)
    value = {"schema": "fd001-v2-non-outcome-bounds-v1", "role": role, "binding": binding, "folds": []}
    for expected, models in zip(PINS["frozen_folds"], PINS["historical_models"], strict=True):
        fold = {
            **deepcopy(expected),
            "package_inventory_sha256": SYN, "upstream_inventory_sha256": SYN,
            "trajectory": {"max_cycles_upper": 19, "sum_cycles_upper": 45},
            "support": {"rows_per_array_upper": 7, "row_pair_encoded_bytes_upper": 9,
                        "array_occurrences_upper": {v.DIAGNOSTIC: 2, v.REPORT: 1}},
            "artifact_residual_bytes_upper": files.copy(),
            "input_bytes_upper": deepcopy(inputs),
            "disk": {
                "layout": "shared", "planning_free_bytes": room["disk"].copy(),
                "pre_attach": deepcopy(room), "pre_launch": deepcopy(room),
                "media_allocation_unit_bytes": 4096, "evidence_allocation_unit_bytes": 4096,
                "ext4": {"block_bytes": 4096, "block_count": v.OUTPUT // 4096 - 1024,
                         "initial_free_blocks_lower": v.OUTPUT // 4096 - 2048,
                         "reserved_blocks_upper": 64, "incremental_overhead_bytes_upper": 3 * 4096},
                "overlay_allocated_bytes_upper": 8192, "iso_allocated_bytes_upper": 16384,
                "journal_scratch_allocated_bytes_upper": 24576,
                "seal_sidecar_bytes_upper": {
                    "protected-resource.json": 120, "sealed.json": 130, "completion.json": 140},
                "other_incremental_bytes_upper": {"media": 4096, "evidence": 4096},
            },
            "memory": {
                "host_available_budget_bytes": 64 * v.GIB,
                "guest_memtotal_lower_bytes": 11 * v.GIB,
                "guest_worker_other_bytes_upper": 8000, "guest_os_other_bytes_upper": 9000,
                "phases": {name: {"controller_other_bytes_upper": 2000, "other_host_bytes_upper": 300,
                                  "qemu_including_guest_bytes_upper": 13 * v.GIB if name in {"run", "failure"} else 0}
                           for name in PHASES},
            },
        }
        fold["input_bytes_upper"]["upstream"].update({name: model["size"] for name, model in models.items()})
        fold["attestation"] = dict(issuer="synthetic-only",
                                   record_sha256=v.digest(str(fold["fold"]).encode()),
                                   subject_sha256=v.fold_subject(binding, role, fold))
        value["folds"].append(fold)
    return value


def resubject(value, index=0):
    fold = value["folds"][index]
    fold["attestation"]["subject_sha256"] = v.fold_subject(value["binding"], value["role"], fold)


def fake_watchdog():
    historical = "job_20567451a5ed"
    target = "generated-figment"
    def chain(parent, job):
        return [dict(job_id=parent, attempt_id=parent+"-a", dispatch_id=parent+"-d", parent_job_id=None),
                dict(job_id=job, attempt_id=job+"-a", dispatch_id=job+"-d", parent_job_id=parent)]
    members = [dict(pid=10, parent_pid=0, start_ticks=41, cgroup_id="group-x"),
               dict(pid=11, parent_pid=10, start_ticks=45, cgroup_id="group-x"),
               dict(pid=12, parent_pid=11, start_ticks=49, cgroup_id="group-x-child")]
    lane = "synthetic-only"
    active = {"lane_id":lane,"active_revision":"invented-revision","configuration_sha256":SYN}
    start = 10
    deadline = start + 2400 * 10**9
    return {
        "schema": "fd001-v2-scheduler-evidence-v1", "candidate_commit": CANDIDATE,
        "authority": {"service_id": "invented-service", "accountable_administrator_id": "invented-identity",
                      "verified_contact_record_sha256": SYN, "owner_attestation_sha256": SYN},
        "historical_dispatch": {"job_id": historical, "lane_id": lane, "chain": chain("historic-parent",historical),
                                "reported_timeout_seconds": 3600, "ceiling_enforcer_id": "invented-enforcer",
                                "timer_start_event": "invented-event", "audit_sha256": SYN},
        "deployment": {**active, "effective_audit_sha256": SYN,
                       "effective": {"per_fold_timeout_seconds": 2400, "concurrency_global": 1,
                                     "retries_all_layers": 0, "shared_parent_timeout_seconds": None,
                                     "preempting_parent_deadlines": False, "timer_start": "scope_dispatch"}},
        "cancel": {"operation_id": "invented-scope-cancel", "permission_scope": "invented-permission",
                   "scope_kind": "complete_execution_scope", "independent_of_local_supervisor": True,
                   "interface_record_sha256": SYN},
        "timeout_receipt": {
            **active, "kind": "generated_same_lane_deadline", "receipt_id": "invented-receipt",
            "receipt_sha256": SYN, "job_id": target, "chain": chain("generated-parent",target),
            "start_event_id": "fake-start", "deadline_event_id": "fake-deadline", "clock_id": "clock-x",
            "start_ns": start, "deadline_ns": deadline, "expiry_observed_ns": deadline+1,
            "cancellation_ns": deadline+2, "scope_empty_ns": deadline+5, "reaping_verified_ns": deadline+4,
            "durable_ns": deadline+7, "state": "timeout", "exit_code": 124, "attempts": 1,
            "concurrent_folds_peak": 1, "no_retry_or_overlap_audit_sha256": SYN, "boot_id": "invented-boot",
            "scope_id": "invented-scope", "cancel_operation_id": "invented-scope-cancel",
            "complete_scope_snapshot_sha256": SYN, "cgroups_before": ["group-x","group-x-child"],
            "empty_or_removed_cgroups": ["group-x","group-x-child"], "members_observed": members,
            "reaped_members": deepcopy(members), "surviving_members": [], "unreaped_members": [],
        },
    }


def run(validator, record):
    raw = v.canonical(record)
    return validator(raw, v.digest(raw))


class BoundsTests(unittest.TestCase):
    def test_artifacts_sum_and_role_counts(self):
        for role, monitor in (("shift", 12), ("test", 6)):
            result = run(v.bounds, fake_bounds(role))
            with self.subTest(role=role):
                self.assertEqual(result["status"], "CONDITIONAL_ARITHMETIC_ONLY")
                self.assertEqual(len(result["folds"]),5)
                for fold in result["folds"]:
                    self.assertEqual(fold["monitor_slots_upper"], 45 * monitor)
                    self.assertEqual(fold["array_encoded_bytes_upper"], 71)
                    self.assertEqual(fold["artifact_bytes_upper"][v.DIAGNOSTIC], 242)
                    self.assertEqual(fold["artifact_bytes_upper"][v.REPORT], 171)
                    self.assertEqual(sum(fold["artifact_bytes_upper"].values()), 913)

    def test_usable_reserve_rounding_exact_and_one_block_short(self):
        value = fake_bounds()
        fs = value["folds"][0]["disk"]["ext4"]
        fs["initial_free_blocks_lower"] = (v.RESERVE + 4095) // 4096 + fs["reserved_blocks_upper"] + 7 + 3
        resubject(value)
        exact = run(v.bounds, value)["folds"][0]
        self.assertEqual(exact["guest_usable_free_lower_bytes"], 6871949312)
        self.assertTrue(exact["fits_guest_reserve"])
        fs["initial_free_blocks_lower"] -= 1
        resubject(value)
        self.assertFalse(run(v.bounds, value)["folds"][0]["fits_guest_reserve"])

    def test_temporary_phases_and_retained_copy(self):
        value = fake_bounds()
        r = run(v.bounds, value)["folds"][0]
        phases = r["host_phases_allocated_bytes_upper"]
        self.assertEqual(phases["attach"]["evidence"], 16 * 8192 + 3 * 24576 + 4096)
        self.assertEqual(phases["extract"]["evidence"], 7 * 4096 + 4096)
        self.assertEqual(phases["journal"]["evidence"], 24576 + 4096)
        self.assertEqual(phases["rebuild"]["evidence"], 4096)
        self.assertEqual(phases["seal"]["evidence"], 10 * 4096 + 4096)
        self.assertEqual(phases["retain"], phases["seal"])
        self.assertEqual(r["host_peak_allocated_bytes_upper"]["shared"],
                         sum(phases["attach"].values()))
        self.assertTrue(r["fits_host_disk"])

    def test_memory_separate_guest_and_host_and_two_output_copies(self):
        value = fake_bounds()
        r = run(v.bounds, value)["folds"][0]
        raw = r["host_named_buffers_bytes_upper"]
        upstream = 10 * 5001 + 22124 + 22189 + 22181
        self.assertEqual(raw["run"], upstream)
        self.assertEqual(raw["rebuild"], 2 * upstream + 3 * 5001 + 913 + 813)
        self.assertEqual(raw["seal"], upstream + 913 + 813 + 390 + 242)
        self.assertEqual(r["host_phases_charge_bytes_upper"]["run"], raw["run"] + 2300 + 13 * v.GIB)
        self.assertEqual(r["guest_peak_bytes_upper"], upstream + 3 * 5001 + 913 + 17000)
        self.assertTrue(r["fits_guest_memory"])
        value["folds"][0]["memory"]["guest_memtotal_lower_bytes"] = r["guest_peak_bytes_upper"] - 1
        resubject(value)
        self.assertFalse(run(v.bounds, value)["folds"][0]["fits_guest_memory"])

    def test_split_pool_and_admission_floor_independent(self):
        value = fake_bounds()
        d = value["folds"][0]["disk"]
        d["layout"] = "split"
        d["pre_launch"]["disk"]["media"] = 32 * v.GIB - 1
        d["planning_free_bytes"]["evidence"] = 65536
        resubject(value)
        r = run(v.bounds, value)["folds"][0]
        self.assertFalse(r["fits_controller_headroom_checks"])
        self.assertFalse(r["fits_host_disk"])
        self.assertEqual(r["host_peak_allocated_bytes_upper"]["evidence"], 16 * 8192 + 3 * 24576 + 4096)

    def test_authentication_and_fold_subject_are_separate(self):
        value = fake_bounds()
        with self.assertRaisesRegex(v.Invalid, "verified input digest"):
            v.bounds(v.canonical(value), SYN)
        value["folds"][0]["trajectory"]["sum_cycles_upper"] += 1
        with self.assertRaisesRegex(v.Invalid, "attestation subject"):
            run(v.bounds, value)
        resubject(value)
        self.assertEqual(run(v.bounds, value)["status"], "CONDITIONAL_ARITHMETIC_ONLY")

    def test_all_five_pins_and_candidate_binding(self):
        for broken in ("commitment", "candidate", "source", "duplicate", "missing", "unknown", "receipt"):
            with self.subTest(broken=broken):
                value = fake_bounds()
                if broken == "commitment":
                    value["folds"][3]["commitments"]["protected_plan"] = SYN
                    resubject(value, 3)
                elif broken in {"candidate", "source"}:
                    value["binding"]["candidate_commit" if broken == "candidate" else "source_inventory_sha256"] = SYN
                elif broken == "duplicate":
                    value["folds"][0] = deepcopy(value["folds"][1])
                elif broken == "missing":
                    value["folds"].pop()
                elif broken == "unknown":
                    value["folds"][0]["engine_ids"] = []
                else:
                    value["folds"][1]["attestation"]["record_sha256"] = value["folds"][0]["attestation"]["record_sha256"]
                with self.assertRaises(v.Invalid):
                    run(v.bounds, value)

    def test_mandatory_model_size_floors_in_each_fold(self):
        names = ("full-model.json", "inner0-model.json", "inner1-model.json")
        source_sizes = (
            (22124, 22189, 22181), (22096, 22091, 21995), (22220, 22025, 22242),
            (21959, 22156, 21776), (22128, 21886, 22250),
        )
        for fold_index, sizes in enumerate(source_sizes):
            for name, size in zip(names, sizes, strict=True):
                with self.subTest(fold=fold_index, model=name):
                    value = fake_bounds()
                    upstream = value["folds"][fold_index]["input_bytes_upper"]["upstream"]
                    self.assertEqual(upstream[name], size)
                    run(v.bounds, value)
                    upstream[name] = size + 1
                    resubject(value, fold_index)
                    run(v.bounds, value)
                    upstream[name] = size - 1
                    resubject(value, fold_index)
                    with self.assertRaisesRegex(v.Invalid, f"below mandatory historical model size of {size} bytes"):
                        run(v.bounds, value)

    def test_reject_inconsistent_geometry_and_structural_bounds(self):
        for broken in ("cycle", "occurrences", "rows", "one_fs", "reserved", "qemu", "bool", "digest"):
            with self.subTest(broken=broken):
                value = fake_bounds(role="test")
                fold = value["folds"][0]
                if broken == "cycle":
                    fold["trajectory"]["max_cycles_upper"] = 2**32
                elif broken == "occurrences":
                    fold["support"]["array_occurrences_upper"][v.DIAGNOSTIC] = 45 * 6 * 5 + 1
                elif broken == "rows":
                    fold["support"]["rows_per_array_upper"] = 0
                elif broken == "one_fs":
                    fold["disk"]["pre_attach"]["disk"]["media"] = 1
                elif broken == "reserved":
                    fold["disk"]["ext4"]["reserved_blocks_upper"] = 2**32
                elif broken == "qemu":
                    fold["memory"]["phases"]["rebuild"]["qemu_including_guest_bytes_upper"] = 1
                elif broken == "bool":
                    fold["disk"]["iso_allocated_bytes_upper"] = True
                elif broken == "digest":
                    fold["package_inventory_sha256"] = "0"*64
                resubject(value)
                with self.assertRaises(v.Invalid):
                    run(v.bounds, value)


class WatchdogTests(unittest.TestCase):
    def test_valid_generated_shape_never_releases(self):
        result = run(v.watchdog, fake_watchdog())
        self.assertEqual(result["status"], "SCHEMA_AND_CONSISTENCY_ONLY")
        self.assertEqual(result["receipt_id"], "invented-receipt")

    def test_reject_wrong_policy_and_missing_owner(self):
        for field, value in (("per_fold_timeout_seconds", 1800), ("concurrency_global", True),
                             ("retries_all_layers", 1), ("shared_parent_timeout_seconds", 3600),
                             ("preempting_parent_deadlines", True), ("timer_start", "enqueue")):
            with self.subTest(field=field):
                record = fake_watchdog()
                record["deployment"]["effective"][field] = value
                with self.assertRaises(v.Invalid):
                    run(v.watchdog, record)
        record = fake_watchdog()
        del record["authority"]["verified_contact_record_sha256"]
        with self.assertRaises(v.Invalid):
            run(v.watchdog, record)

    def test_reject_cross_lane_and_historical_ancestry(self):
        for broken in ("lane_id", "active_revision", "configuration_sha256", "chain", "cancel_operation_id"):
            with self.subTest(broken=broken):
                record = fake_watchdog()
                if broken == "chain":
                    record["historical_dispatch"]["chain"][-1]["parent_job_id"] = "foreign-parent"
                else:
                    record["timeout_receipt"][broken] = "f"*64
                with self.assertRaises(v.Invalid):
                    run(v.watchdog, record)

    def test_reject_missing_reaping_wrong_scope_and_live_processes(self):
        for broken in ("scope", "reaped", "surviving", "unreaped", "cyclic", "pid_reuse", "flat_tree"):
            with self.subTest(broken=broken):
                record = fake_watchdog()
                receipt = record["timeout_receipt"]
                if broken == "scope":
                    receipt["empty_or_removed_cgroups"].pop()
                elif broken == "reaped":
                    receipt["reaped_members"].pop()
                elif broken in {"surviving", "unreaped"}:
                    receipt[broken+"_members"] = receipt["members_observed"][:1]
                elif broken == "pid_reuse":
                    receipt["reaped_members"][0]["start_ticks"] += 1
                else:
                    for side in ("members_observed", "reaped_members"):
                        receipt[side][2]["parent_pid"] = 12 if broken == "cyclic" else 10
                with self.assertRaises(v.Invalid):
                    run(v.watchdog, record)

    def test_reject_time_order_success_retry_and_overlap(self):
        for field, value in (("deadline_ns", 300_000_010), ("durable_ns", 1), ("attempts", 2),
                             ("state", "success"), ("exit_code", 0), ("concurrent_folds_peak", 2)):
            with self.subTest(field=field):
                record = fake_watchdog()
                record["timeout_receipt"][field] = value
                with self.assertRaises(v.Invalid):
                    run(v.watchdog, record)

    def test_reject_duplicate_keys_even_with_matching_hash(self):
        original = v.canonical(fake_watchdog())
        duplicate = b'{"candidate_commit":"duplicate",' + original[1:]
        with self.assertRaisesRegex(v.Invalid, "duplicate JSON key"):
            v.watchdog(duplicate, v.digest(duplicate))

    def test_cli_uses_stdin_and_withholds_success_on_wrong_digest(self):
        body = v.canonical(fake_watchdog())
        command = [sys.executable, "-B", str(Path(v.__file__)), "watchdog", "--verified-sha256"]
        rejected = subprocess.run([*command, SYN], input=body, capture_output=True, check=False)
        self.assertEqual(rejected.returncode, 2)
        self.assertEqual(rejected.stdout, b"")
        self.assertIn(b"verified input digest", rejected.stderr)
        checked = subprocess.run([*command, v.digest(body)], input=body, capture_output=True, check=True)
        self.assertEqual(v.parse(checked.stdout)["status"], "SCHEMA_AND_CONSISTENCY_ONLY")


if __name__ == "__main__":
    unittest.main()
