# WRK-02 live staging qualification status — 2026-12-16

**Disposition: HOLD02 remains OPEN pending actual 2,400-second expiry receipt, post-expiry recovery and independent ENG acceptance.**

## Current staging lane

- Host: `rancher-server`
- Scheduler: host systemd manager (PID 1), not the SentinelX script-runner timeout.
- Service: `fd001-v2-wrk02-staging@93ec1add63de41708ede7da101caad7e.service`
- Job: `93ec1add63de41708ede7da101caad7e`
- Invocation ID: `04967cc10c7442bdb3eaab56c96c733a`
- Active-enter time: `2026-12-16 13:47:10 +0330`
- Active-enter monotonic usec: `6282873977`
- Configured runtime: 2,400 seconds (40 minutes) from systemd active-entry.
- Stop budget: 15 seconds.
- `KillMode=control-group`, `Restart=no`, `NRestarts=0`.
- Control group: `/system.slice/fd001-v2-wrk02-staging@93ec1add63de41708ede7da101caad7e.service`.
- Request-bound program SHA-256: `0812644592d03c803cfcf7cd9c02076371dee2bdf465d8c47f23684a355b1574`.
- Unit SHA-256: `2c8d0cd33775e34c175f80e53a8463afe33850ef5f45be8f6cb6566d360b91a7`.

## Live read-only SentinelX verification

Direct root readback on `rancher-server` observed the unit in `ActiveState=active`, `SubState=running`. The active reservation points to the same job. The exact cgroup contained the recorded main, child and grandchild processes (PIDs 21911, 21912, 21913), with matching job invocation and process group.

The request, main, child and grandchild identity records were present. No completion or timeout receipt existed at the time of this readback. The process elapsed time was approximately 1,009 seconds, so the 2,400-second deadline had not yet elapsed.

This is evidence that the actual systemd staging execution is running under its own per-job unit/cgroup. It is **not** evidence that timeout expiry or cleanup has succeeded.

## Focused CI

GitHub Actions run `49773808687`, job `153339052511`, on commit `c44208ffa573a65ad15319d76eb188c995dae85f`: **success**. Steps passed:
- compile dispatcher and qualification harness;
- install on disposable runner;
- generated normal completion, overlap rejection, explicit cancellation and recovery.

Earlier host-side cancellation fixture exposed a stop-post timeout and two surviving children; the corrected later cancellation/recovery fixtures passed. The original failed receipt and rollback revision were retained.

## Exact remaining closure actions

1. Allow this exact invocation to reach its actual systemd RuntimeMaxSec deadline; do not restart or replace it.
2. Run the qualification finish check using this job ID, active-enter monotonic timestamp and invocation ID.
3. Verify durable timeout receipt, exact cgroup/process-tree cleanup, no survivors, reservation release and a fresh normal recovery job.
4. Have ENG independently review the deployment identity, source/unit digests, dispatch-to-active-entry timestamps, expiry receipt and recovery receipt.
5. Update HOLD02 only after those facts are accepted.

No protected payload, scientific outcomes, V1, SHIFT or TEST. The current workload is generated-only synthetic staging. No host configuration mutation was performed during this live readback.
