# WRK-02 HOLD02 upstream watchdog investigation

**Disposition: HOLD.** SentinelX's live background-job path timed out and cleaned up the observed nonprivileged synthetic process trees. That same path admitted overlapping jobs in the agent's shared cgroup. The dedicated FD001 V2 scheduler has no verified deployment identity or authenticated upstream configuration in the accessible evidence.

## Verified execution path

The enrolled host was `rancher-server` (`host_1681c0106c31b35e`). The active `sentinelx-cloud-core.service` ran as `sentinelx` with MainPID 5425 and cgroup `/system.slice/sentinelx-cloud-core.service`. Its entrypoint was `/opt/sentinelx-cloud-core/.venv/bin/sentinelx-cloud-core`. The virtual environment's editable installation points to `/opt/sentinelx-cloud-core/src`. The installed checkout was `94f06bcbc9257ac1164fbca90e78af7df8a8ce52` with no tracked changes in the package source. Host file and source SHA-256 digests are recorded below. They identify inspected host bytes. The hub's running revision and configuration digest remain unavailable.

The service command connects to `https://mcp.sentinelx.app`. The inspected agent and live receipts establish this path.

1. The SentinelX hub dispatches a background `script_run` over the host agent's WebSocket. The hub supplies the job ID in the payload. The agent timestamps receipt before acknowledging and scheduling the background task. See host `client.py` around lines 617–715.
2. The agent script handler stages the script and passes the requested timeout to `executor_engine.run_process()`. The timeout wait starts after subprocess creation. The agent records a separate start timestamp before background execution, so the duration observation alone cannot establish timeout from hub dispatch. See `handlers/script.py` around lines 285–295 and 477–491 and `executor_engine.py` around lines 300–355.
3. `jobs.py` sets the 3,600-second background ceiling, which the script handler uses. Its source documents another hard-timeout/disconnect backstop at the hub. The hub's deadline start, runtime overrides, job-attempt lineage, retry settings and any shared parent are still unverified. The historical benign lifecycle receipt `job_20567451a5ed` returned `not_found` through the current inbox.
4. The timeout uses per-execution process groups and a best-effort descendant walk. The executor also has a task-cancellation cleanup path. The current connector exposes no supported job-scoped action to invoke and verify that path. The active service properties were `RuntimeMaxUSec=infinity`, `WatchdogUSec=0`, `KillMode=process` and `Restart=always`. The last is the agent service restart policy. Job retry behavior remains unverified.
5. The agent constructs a completion event, attempts to record it before transport, and sends it to the hub. The hub returned the three terminal notifications below. Job notifications report timeout status and exit code. The process readback is a separate observation. No upstream cleanup receipt binding a per-fold cgroup, scheduler cancel and cleanup completion was exposed.

## Live generated results

All three jobs used the actual connected SentinelX background script service. The two timeout scripts ran as the default agent identity with `sudo=false`, used synthetic Python processes and had finite lifetime. Their six process identities came from their own output. The host readback compared PID and kernel start time in `/proc` and found all six absent at `2026-12-16T09:46:48.890797Z`. The shared service cgroup still existed. This captures absence at the readback time for these processes. It cannot certify completeness or cessation at the timeout boundary for arbitrary jobs.

| Job | Requested timeout | Terminal status | Reported duration | Result |
| --- | ---: | --- | ---: | --- |
| `job_7db9bc8d9d0b` | 8 s | timeout, exit −1 | 8.01 s | Three recorded processes absent at readback |
| `job_e023d435d934` | 9 s | timeout, exit −1 | 9.01 s | Three recorded processes absent at readback |
| `job_57ed7e4ff5c4` | 2,400 s | succeeded, exit 0 | 0.27 s | Fresh normal job after both expiries, with requested timeout echoed |

The two agent-reported execution intervals overlapped by approximately **2.75 seconds**. Both job trees had different process groups and shared the agent's cgroup. The generic lane therefore does not enforce concurrency one. Accepting a 2,400-second parameter on a successful no-op shows admission of that parameter. Actual 2,400-second expiry and manual cancellation remain untested.

## Installed staging candidates and GitHub regression evidence

- The host unit `fd001-v2-qualification.service` is inactive and static. Its root-owned unit points to `/opt/fd001-v2-generated-qualification/worker.py`, which creates a paused, generated-only guest, and `cleanup.py`, which uses the generated UUID from a runtime-directory identity file. Effective properties include `RuntimeMaxUSec=40min`, `TimeoutStopUSec=30s`, `KillMode=control-group` and `Restart=no`. The unit is a generated qualification fixture. There was no binding from a SentinelX background job or an approved staging scheduler to this unit. Direct unit journal access returned insufficient permissions. This service was left inactive.
- A systemd readback of `fd001-v2-fold@wrk02-probe.service` and `fd001-v2-cleanup@wrk02-probe.service` returned `LoadState=not-found` for both. The project candidate uses a request-bound `fd001-v2-fold@.service`, its own per-fold cgroup, a host-global lock, and `OnFailure=fd001-v2-cleanup@%i.service`. A supported cancellation path must prove that cleanup runs for an operator cancellation as well as an expiry. The candidate's `OnFailure` configuration addresses the failed-unit path.
- Reused the exact candidate's successful GitHub Actions run `49764218485`, job `153306458868`. The retrieved logs confirm 14/14 focused tests and the job records a successful Python 3.13 compile step. Source commit `70b0470460ea15b26091abb35d7c40b01662c2c6`. No new candidate CI run was triggered because the candidate source was unchanged. [Candidate CI](https://github.com/bershaa0/thesis-agentic-semcom/actions/runs/49764218485) · [Candidate unit and runbook](https://github.com/bershaa0/thesis-agentic-semcom/tree/70b0470460ea15b26091abb35d7c40b01662c2c6/operational/s2/host-watchdog)

## Verified operational route and remaining closure work

The connected SentinelX integration can dispatch work and read job notifications. Its host-local API inventory returned `unsupported_op`. Diagnosis pointed to the dashboard's Activity detail and **Copy trace** action. The dashboard opened to sign-in. These routes provide access or escalation for activity records. Control-plane administration and a supported job-scoped cancellation action still require confirmation from the provider. The provider is Pensa Software's SentinelX team, with `support@sentinelx.app` as its published route. The account's built-in report path requires the owner to approve transmission. No provider request was sent. [SentinelX dashboard](https://mcp.sentinelx.app/dashboard) · [SentinelX support](https://get.sentinelx.app/support)

**Request for the SentinelX hub operator.** Identify the accountable administrator or operations team and confirm whether there is a supported tenant-scoped TH11x staging scheduler. Supply an authenticated export for the three synthetic job IDs below, and the historical lifecycle job ID if retained. Include service/deployment identity, scheduler config revision and digest, exact parent and attempt chain, the hub dispatch clock and timeout start, cancellation permission and operation, and effective retry/concurrency/parent limits. If the generic hub lane cannot supply the required policy, identify the supported route to a dedicated one-job-per-fold staging lane, with the coordinator outside any shared 3,600-second deadline. Preserve the active configuration and rollback revision when applying any change.

**Request for independent ENG verification.** Confirm the candidate source and logs, reproduce the overlap calculation and verify the PID/start-time joins below. Keep HOLD02 open pending an authenticated scheduler export and tests on the identified staging lane. Verify a normal run at the exact deployed configuration, an actual 2,400-second expiry measured from dispatch, supported explicit cancellation of a separate synthetic job, rejection or queuing of an overlapping submission, zero retry/redispatch at each layer, and a fresh run after cleanup. For the two termination paths, require terminal events and durable cleanup receipts linked to the exact attempt and cgroup, with before/after membership and absence of surviving descendants. Verify that the parent chain cannot end a later sequential fold prematurely. Publish the evidence before requesting closure.

No service was deployed, modified or restarted. No protected workflow or data was accessed. The host probes were transient generated scripts.

## Captured receipt fields

Times in the receipts are UTC. Creation times are Unix seconds as returned by the connector. `observed_overlap_seconds_rounded_to_ms` is calculated from the two agent-reported intervals.

```json
{
  "host": "rancher-server",
  "agent_version": "0.23.60",
  "agent_source_revision": "94f06bcbc9257ac1164fbca90e78af7df8a8ce52",
  "host_file_sha256": {
    "/etc/systemd/system/sentinelx-cloud-core.service": "27271df3ab7bb29d8897b6695f4c47a01faeb61112db4d3117aa3cc229e2fddb",
    "/etc/sentinelx/config.yaml": "ce9d8c7cb22f1cb7fb81c68f3ddb849dc339aec676a7404567d6280338d6bf47",
    "/etc/systemd/system/fd001-v2-qualification.service": "c6115a01f46da4c64eb77806b3275a0c2bbd12eb466dbca805e38a0da546413b",
    "/opt/fd001-v2-generated-qualification/worker.py": "6d0540616edf677fcf8b0fb436e0435c64605bfc2009894911ed99ad702756a8",
    "/opt/fd001-v2-generated-qualification/cleanup.py": "d6e656618996d927bbd38be2a8f7d64b3d02e46432389bf84b577d7fe97a429f"
  },
  "agent_source_sha256": {
    "client.py": "2210a952c692db5ec8a0a7cbbab04df464bfdcc94ff0670409a599dc1ba6c40a",
    "jobs.py": "0efdff4fb7776fd63602cbeb5169b0d399b080256465db92484bccedc40048e8",
    "executor_engine.py": "6fda81dddc89234355235a45523dae6e174c02736bb9fdd60e5ad16ee70da9a5",
    "handlers/script.py": "769311bdf88f3054db8a4f32713623231f5f5bfe6d3c1c1453ef0de85c597f59",
    "handlers/exec.py": "6d0c93ec475ee18c18d998df40c43d0aa36956d08d6adf408980dda2d41e2eb6"
  },
  "workflow_run": 49764218485,
  "workflow_job": 153306458868,
  "candidate_commit": "70b0470460ea15b26091abb35d7c40b01662c2c6",
  "observed_overlap_seconds_rounded_to_ms": 2.745,
  "jobs": [
    {
      "id": "job_7db9bc8d9d0b",
      "tool": "script_run",
      "source": "script_run@host_1681c0106c31b35e",
      "status": "timeout",
      "created_at": 1797414333.23682,
      "started_at": "2026-12-16T09:45:33.344861+00:00",
      "finished_at": "2026-12-16T09:45:41.351777+00:00",
      "duration_s": 8.01,
      "timeout_s": 8,
      "exit_code": -1,
      "error": null,
      "output_truncated": false
    },
    {
      "id": "job_e023d435d934",
      "tool": "script_run",
      "source": "script_run@host_1681c0106c31b35e",
      "status": "timeout",
      "created_at": 1797414338.5055504,
      "started_at": "2026-12-16T09:45:38.606373+00:00",
      "finished_at": "2026-12-16T09:45:47.615294+00:00",
      "duration_s": 9.01,
      "timeout_s": 9,
      "exit_code": -1,
      "error": null,
      "output_truncated": false
    },
    {
      "id": "job_57ed7e4ff5c4",
      "tool": "script_run",
      "source": "script_run@host_1681c0106c31b35e",
      "status": "succeeded",
      "created_at": 1797414371.5317924,
      "started_at": "2026-12-16T09:46:11.632011+00:00",
      "finished_at": "2026-12-16T09:46:11.899034+00:00",
      "duration_s": 0.27,
      "timeout_s": 2400,
      "exit_code": 0,
      "error": null,
      "output_truncated": false
    }
  ],
  "timeout_processes_before": [
    {
      "probe": "WRK02",
      "case": "overlap-timeout-a",
      "role": "parent",
      "pid": 20614,
      "ppid": 5425,
      "pgid": 20614,
      "start_ticks": 438535,
      "cgroup": "0::/system.slice/sentinelx-cloud-core.service"
    },
    {
      "probe": "WRK02",
      "case": "overlap-timeout-a",
      "role": "child",
      "pid": 20615,
      "ppid": 20614,
      "pgid": 20614,
      "start_ticks": 438536,
      "cgroup": "0::/system.slice/sentinelx-cloud-core.service"
    },
    {
      "probe": "WRK02",
      "case": "overlap-timeout-a",
      "role": "grandchild",
      "pid": 20616,
      "ppid": 20615,
      "pgid": 20614,
      "start_ticks": 438538,
      "cgroup": "0::/system.slice/sentinelx-cloud-core.service"
    },
    {
      "probe": "WRK02",
      "case": "overlap-timeout-b",
      "role": "parent",
      "pid": 20619,
      "ppid": 5425,
      "pgid": 20619,
      "start_ticks": 439061,
      "cgroup": "0::/system.slice/sentinelx-cloud-core.service"
    },
    {
      "probe": "WRK02",
      "case": "overlap-timeout-b",
      "role": "child",
      "pid": 20620,
      "ppid": 20619,
      "pgid": 20619,
      "start_ticks": 439062,
      "cgroup": "0::/system.slice/sentinelx-cloud-core.service"
    },
    {
      "probe": "WRK02",
      "case": "overlap-timeout-b",
      "role": "grandchild",
      "pid": 20621,
      "ppid": 20620,
      "pgid": 20619,
      "start_ticks": 439064,
      "cgroup": "0::/system.slice/sentinelx-cloud-core.service"
    }
  ],
  "timeout_processes_after": {
    "observed_at": "2026-12-16T09:46:48.890797+00:00",
    "processes": [
      {
        "pid": 20614,
        "start_ticks": 438535,
        "post_state": "absent"
      },
      {
        "pid": 20615,
        "start_ticks": 438536,
        "post_state": "absent"
      },
      {
        "pid": 20616,
        "start_ticks": 438538,
        "post_state": "absent"
      },
      {
        "pid": 20619,
        "start_ticks": 439061,
        "post_state": "absent"
      },
      {
        "pid": 20620,
        "start_ticks": 439062,
        "post_state": "absent"
      },
      {
        "pid": 20621,
        "start_ticks": 439064,
        "post_state": "absent"
      }
    ],
    "shared_cgroup_present": true
  },
  "staging_scheduler_revision": null,
  "staging_scheduler_config_sha256": null
}
```
