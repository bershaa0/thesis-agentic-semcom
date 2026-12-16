#!/usr/bin/env python3
"""Verify the retained generated-only watchdog evidence without running a job."""

import hashlib
import json
from datetime import datetime
from pathlib import Path
import subprocess


HERE = Path(__file__).resolve().parent
HOST = "host_1681c0106c31b35e"
AGENT_CGROUP = "0::/system.slice/sentinelx-cloud-core.service"
TIMEOUT_JOBS = ("job_7db9bc8d9d0b", "job_e023d435d934")


class EvidenceError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise EvidenceError(message)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def serialized_sha256(value):
    return sha256((json.dumps(value, sort_keys=True) + "\n").encode())


def json_lines(text):
    return [json.loads(line) for line in text.splitlines() if line.startswith("{")]


def load_evidence():
    manifest = json.loads((HERE / "source-manifest.json").read_bytes())
    docs = {}
    for key, entry in manifest["git"].items():
        ref = f'{entry["commit"]}:{entry["path"]}'
        blob_id = subprocess.check_output(["git", "rev-parse", ref], cwd=HERE).decode().strip()
        blob = subprocess.check_output(["git", "cat-file", "blob", ref], cwd=HERE)
        require(blob_id == entry["git_blob"], f"{key}: Git blob mismatch")
        require(sha256(blob) == entry["sha256"], f"{key}: SHA-256 mismatch")
        docs[key] = blob
    captures = {}
    for name, digest in manifest["captures"].items():
        data = (HERE / name).read_bytes()
        require(sha256(data) == digest, f"{name}: capture SHA-256 mismatch")
        captures[name] = json.loads(data)
    return docs, captures


def verify_generic_jobs(notifications, retained):
    before = []
    intervals = []
    for job_id, budget in zip(TIMEOUT_JOBS, (8, 9), strict=True):
        job = notifications[job_id]["job"]
        record = next(item for item in retained["jobs"] if item["id"] == job_id)
        require(job["host"] == HOST and job["source"] == f"script_run@{HOST}", "generic host join")
        require(all(job[key] == value for key, value in record.items()), "generic retained receipt join")
        require((job["timeout_s"], job["status"], job["exit_code"]) == (budget, "timeout", -1)
                and job["output_truncated"] is False, "generic timeout result")
        processes = json_lines(job["output"])
        parent, child, grandchild = processes
        require((parent["ppid"], child["ppid"], grandchild["ppid"]) == (
            5425, parent["pid"], child["pid"]
        ), "generic process parents")
        require(all(item["cgroup"] == AGENT_CGROUP and item["pgid"] == parent["pid"]
                    for item in processes), "generic shared cgroup and process group")
        before.extend(processes)
        intervals.append(tuple(datetime.fromisoformat(job[key]) for key in ("started_at", "finished_at")))
    require(before == retained["timeout_processes_before"], "generic process readback inputs")
    require(before[0]["pgid"] != before[3]["pgid"], "generic groups must be distinct")
    after = retained["timeout_processes_after"]
    expected_absence = [{"pid": p["pid"], "start_ticks": p["start_ticks"], "post_state": "absent"}
                        for p in before]
    require(after["processes"] == expected_absence and after["shared_cgroup_present"] is True,
            "generic PID/start-tick join to later shared-cgroup readback")
    overlap = min(end for _, end in intervals) - max(start for start, _ in intervals)
    require(overlap.total_seconds() == 2.745404, "generic reported overlap")
    recovery = notifications["job_57ed7e4ff5c4"]["job"]
    record = next(item for item in retained["jobs"] if item["id"] == recovery["id"])
    require(all(recovery[key] == value for key, value in record.items()), "generic recovery receipt join")
    require(recovery["host"] == HOST and recovery["timeout_s"] == 2400
            and recovery["status"] == "succeeded" and recovery["exit_code"] == 0
            and recovery["duration_s"] < 1 and AGENT_CGROUP in recovery["output"],
            "generic recovery is admission of the requested budget")
    require(notifications["job_20567451a5ed"]["error"] == "not_found", "historical notification readback")
    return overlap.total_seconds(), len(before)


def verify_staging_receipt(data, revision, status, roles):
    receipt, request, systemd = (data[key] for key in ("receipt", "request", "systemd"))
    require(receipt["request"] == request and serialized_sha256(request) == receipt["request_sha256"],
            "staging request digest and receipt binding")
    require(serialized_sha256(receipt) == data["receipt_sha256"], "staging receipt digest")
    unit = f'fd001-v2-wrk02-staging@{request["job"]}.service'
    cgroup = f"/system.slice/{unit}"
    require(request["unit"] == unit and request["deadline_seconds"] == 2400
            and request["revision"] == revision and receipt["cgroup"] == cgroup,
            "staging revision, request and unit binding")
    require(receipt["status"] == status and receipt["verified"] is True
            and receipt["remaining_cgroup_members"] == receipt["survivors"] == [],
            "staging terminal status and cleanup")
    require(all(systemd[key] == value for key, value in {
        "RuntimeMaxUSec": "40min", "KillMode": "control-group", "SendSIGKILL": "yes",
        "Restart": "no", "NRestarts": "0", "MainPID": "0", "ControlGroup": "",
        "Result": "timeout" if status == "timeout" else "success",
    }.items()), "staging effective properties and terminal systemd state")
    processes = receipt["before"]
    require(tuple(p["role"] for p in processes) == roles, "staging process roles")
    parent = 1
    seen = set()
    submitted = request["submitted"]["monotonic_usec"]
    cleanup_start = receipt["cleanup_started"]["monotonic_usec"]
    require(cleanup_start <= receipt["cleanup_finished"]["monotonic_usec"], "staging cleanup ordering")
    invocation = receipt["invocation_id"]
    require(bool(invocation), "staging invocation ID is required")
    for process in processes:
        identity = process["pid"], process["start_ticks"]
        require(identity not in seen and process["start_ticks"] > 0
                and process["invocation_id"] == invocation and process["cgroup"] == cgroup
                and process["ppid"] == parent
                and submitted <= process["observed"]["monotonic_usec"] < cleanup_start,
                "staging process identity or timing join")
        seen.add(identity)
        parent = process["pid"]
    if status == "cancelled":
        cancel = receipt["cancel"]
        require(cancel and cancel["invocation_id"] == invocation
                and processes[-1]["observed"]["monotonic_usec"] < cancel["requested"]["monotonic_usec"]
                < cleanup_start, "staging cancellation identity and ordering")
    else:
        require(receipt["cancel"] is None, "unexpected staging cancellation marker")
    if status == "succeeded":
        require((receipt["main_exit_code"], receipt["main_exit_status"]) == ("exited", "0"),
                "staging recovery exit")
    else:
        require((receipt["main_exit_code"], receipt["main_exit_status"]) == ("killed", "TERM"),
                "staging termination exit")
    return receipt


def verify_deadline(data, receipt):
    systemd = data["systemd"]
    submitted = receipt["request"]["submitted"]["monotonic_usec"]
    main_start = int(systemd["ExecMainStartTimestampMonotonic"])
    active = int(systemd["ActiveEnterTimestampMonotonic"])
    cleanup = receipt["cleanup_started"]["monotonic_usec"]
    require(systemd["InvocationID"] == receipt["invocation_id"] and systemd["ActiveState"] == "failed"
            and systemd["Slice"] == "system.slice" and systemd["TriggeredBy"] == "",
            "staging deadline invocation and manager")
    require(submitted < main_start < active < cleanup, "staging deadline boundary ordering")
    elapsed = cleanup - active
    require(elapsed == 2_400_152_621 and data["dispatch_to_cleanup_seconds"] == elapsed / 1_000_000,
            "staging expiry from systemd active entry")
    return elapsed


def verify_recovery(previous, recovery):
    require(previous["request"]["job"] != recovery["request"]["job"]
            and previous["invocation_id"] != recovery["invocation_id"]
            and previous["cleanup_finished"]["monotonic_usec"]
            < recovery["request"]["submitted"]["monotonic_usec"], "staging recovery must follow cleanup")


def verify_staging(docs, captures, notifications):
    revision = {f"{kind}_sha256": sha256(docs[f"staging_{kind}"]) for kind in ("program", "unit")}
    index, *rows = json_lines(docs["staging_receipts"].decode())
    observer = notifications[index["sentinelx_observer_job"]]["job"]
    require(index["host_id"] == observer["host"] == HOST and observer["status"] == "succeeded"
            and observer["exit_code"] == index["observer_exit_code"] == 0
            and observer["finished_at"] == index["observer_finished_at"]
            and observer["output_truncated"] is False, "staging observer identity")
    require(json_lines(observer["output"]) == rows[:2], "staging direct host observer receipt join")
    deadline, recovery, cancellation = (row["data"] for row in rows)
    tree = ("main", "child", "grandchild")
    timeout = verify_staging_receipt(deadline, revision, "timeout", tree)
    elapsed = verify_deadline(deadline, timeout)
    recovered = verify_staging_receipt(recovery, revision, "succeeded", ("main",))
    verify_recovery(timeout, recovered)

    ci = captures["staging-ci-extract.json"]
    require((ci["run_id"], ci["job_id"]) == (index["focus_ci_run"], index["focus_ci_job"]),
            "staging CI run and job join")
    ci_rows = [json.loads(row["json_line"]) for row in ci["records"]]
    ci = {row["check"]: row["data"] for row in ci_rows}
    require(ci["cancel_terminal"] == cancellation, "staging CI cancellation receipt join")
    cancelled = verify_staging_receipt(cancellation, revision, "cancelled", tree)
    job = cancelled["request"]["job"]
    require(ci["overlap_rejected"] == {"status": "busy", "active_job": job}
            and ci["explicit_cancel"] == {"status": "cancel_requested", "job": job}
            and ci["cancel_running"]["systemd"]["InvocationID"] == cancelled["invocation_id"],
            "staging CI overlap and explicit cancellation joins")
    after_cancel = verify_staging_receipt(ci["recovery_after_cancel"], revision, "succeeded", ("main",))
    verify_recovery(cancelled, after_cancel)

    reconnect = json.loads(docs["staging_reconnect"])
    host = reconnect["host"]
    require(host["configuration"] == revision and host["host"] == index["host"]
            and host["boot_id"] != reconnect["qualification_boot_id"], "staging post-boot config")
    for label, data in (("timeout", deadline), ("recovery", recovery)):
        live, prior = host["receipts"][label], data["receipt"]
        require(live["sha256"] == data["receipt_sha256"] and live["job"] == prior["request"]["job"]
                and live["invocation"] == prior["invocation_id"] and live["status"] == prior["status"]
                and live["recorded_pids"] == [item["pid"] for item in prior["before"]],
                "staging post-boot receipt identity and digest")
    for label, record in host["receipts"].items():
        require(label == record["status"] or (label == "recovery" and record["status"] == "succeeded"),
                "staging post-boot terminal status")
        require(record["verified"] is True and record["request_sha256_matches"] is True
                and record["cgroup_exists_now"] is False and record["receipt_survivors"] == []
                and record["receipt_remaining_cgroup_members"] == [] and record["recorded_current_survivors"] == [],
                "staging post-boot cleanup readback")
    require(reconnect["smoke"]["status"] == "succeeded" and reconnect["smoke"]["verified"] is True
            and reconnect["smoke"]["reservation_released"] is True, "staging post-boot smoke")
    return elapsed


def verify_offline_attempts(readback):
    hosts = [entry["result"] for entry in readback["reads"] if entry["tool"] == "sentinel_list_hosts"]
    require(hosts and all(item["hosts"] == [] and any(
        host["host_id"] == HOST and host["status"] == "offline" for host in item["offline"]
    ) for item in hosts), "initial enrolled host availability")
    attempts = [item["result"] for item in readback["reads"] if item["tool"] == "sentinel_read"]
    require(len(attempts) == 3 and all(item.get("error") == "agent_offline" for item in attempts),
            "requested reads must be recorded as inaccessible")


def parse_properties(output):
    return {entry["Id"]: entry for entry in (
        dict(line.split("=", 1) for line in block.splitlines()) for block in output.split("\n\n")
    )}


def verify_host_readback(readback, docs, retained):
    host, = readback["inventory"]["hosts"]
    require(host["host_id"] == HOST and host["operational"] is True
            and host["hostname"] == readback["host_state"]["hostname"] == retained["host"],
            "reconnected host identity")
    execs = {name: row["result"] for name, row in readback["exec"].items()}
    require(execs["unit_inventory"]["returncode"] == execs["production_properties"]["returncode"] == 0,
            "host unit inventory must complete")
    inventory = {line.split()[0] for line in execs["unit_inventory"]["output"].splitlines()}
    require(inventory == {"sentinelx-cloud-core.service", "fd001-v2-qualification.service",
                          "fd001-v2-wrk02-staging@.service"}, "host unit inventory scope")
    production = parse_properties(execs["production_properties"]["output"])
    require(set(production) == {"fd001-v2-fold@cdx2wd-readback.service",
                                "fd001-v2-cleanup@cdx2wd-readback.service"}
            and all(unit["LoadState"] == "not-found" and unit["FragmentPath"] == unit["DropInPaths"]
                    == unit["ControlGroup"] == "" and unit["MainPID"] == "0" for unit in production.values()),
            "production units are absent in the host manager")
    template_reads = readback["production_template_reads"]
    require(len(template_reads) == 2 and all(r["result"]["error"] == "not_found" for r in template_reads),
            "production template file readback")
    require(execs["candidate_paths"]["returncode"] == 1
            and execs["candidate_paths"]["output"].count("No such file or directory") == 3,
            "production dispatcher and cleanup paths")
    properties = parse_properties(execs["live_properties"]["output"])
    agent = properties["sentinelx-cloud-core.service"]
    init, agent_pid = readback["process_identity_projection"]["records"]
    require(init["pid"] == agent_pid["ppid"] == 1 and init["comm"] == "systemd"
            and str(agent_pid["pid"]) == agent["MainPID"] and agent_pid["start_ticks"] > 0
            and agent_pid["cgroup"] == f'0::{agent["ControlGroup"]}' == AGENT_CGROUP
            and agent["RuntimeMaxUSec"] == "infinity" and agent["KillMode"] == "process",
            "current host agent parent and cgroup")
    slices = parse_properties(execs["slices"]["output"])
    require(agent["Slice"] == "system.slice" and slices["system.slice"]["Slice"] == "-.slice"
            and all(unit["JobTimeoutUSec"] == unit["JobRunningTimeoutUSec"] == "infinity"
                    for unit in slices.values()), "current systemd slice hierarchy and job limits")
    require(execs["known_config_hashes"]["returncode"] == 0, "host config digest readback")
    hashes = json.loads(execs["known_config_hashes"]["output"])
    require(all(hashes[path] == digest for path, digest in retained["host_file_sha256"].items()
                if path in {properties["fd001-v2-qualification.service"]["FragmentPath"],
                            agent["FragmentPath"], "/etc/sentinelx/config.yaml"}),
            "current agent and generated qualification config digests")
    require(hashes["/etc/systemd/system/fd001-v2-wrk02-staging@.service"] == sha256(docs["staging_unit"])
            and hashes["/opt/fd001-v2-wrk02-staging/staging.py"] == sha256(docs["staging_program"]),
            "current staging bytes match pinned source")
    require(json.loads(execs["installed_agent_identity"]["output"])["revision"] == retained["agent_source_revision"],
            "installed agent checkout revision")
    require(execs["host_boot"]["output"] == json.loads(docs["staging_reconnect"])["host"]["boot_id"],
            "current host matches staging post-boot readback")
    return host["hostname"]


def main():
    docs, captures = load_evidence()
    readback = captures["sentinelx-readback.json"]
    verify_offline_attempts(readback)
    notifications = readback["notifications"]
    retained = json.loads(docs["wrk02_upstream"].decode().split("```json\n", 1)[1].split("\n```", 1)[0])
    hostname = verify_host_readback(captures["host-readback.json"], docs, retained)
    overlap, process_count = verify_generic_jobs(notifications, retained)
    elapsed = verify_staging(docs, captures, notifications)
    print(f"Verified {len(docs)} pinned Git blobs and {len(captures)} local captures")
    print(f"{hostname}: production fold and cleanup units and dispatcher verified absent at the live readback")
    print(f"Generic SentinelX: {overlap:.6f} s overlap, {process_count} PID/start-time joins")
    print(f"Generated staging: {elapsed / 1_000_000:.6f} s from active entry to cleanup start")
    print("Generated staging: receipt digests, cancellation, overlap rejection, recovery and post-boot readback verified")
    print("Production: NOT ACCEPTED. The captures supply no authenticated production deployment or receipts.")


if __name__ == "__main__":
    main()
