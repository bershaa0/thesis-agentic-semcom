# WRK-02 HOLD02 staging watchdog qualification

**WRK-02 technical disposition: PASS for the deployed, generated-only FD001 V2 staging scheduler.** Systemd enforced the full per-job deadline on the enrolled host. The generated job finished as a timeout with zero restarts, cleanup verified the process tree was gone, and the next job succeeded. This completes the execution checks that were pending in the live staging status report. Formal ENG concurrence is tracked separately in the project coordination issue.

## Scheduler and active configuration

The tested dispatch route is the systemd system manager on `rancher-server` (systemd 255.4, PID 1). The job runs under `system.slice` in its own service and cgroup. The long worker's recorded parent was PID 1. SentinelX submitted the systemd job and returned. The separate SentinelX observer ran the completion checks and was outside the execution parent chain.

- Unit template `fd001-v2-wrk02-staging@.service`
- Deployed program SHA-256 `0812644592d03c803cfcf7cd9c02076371dee2bdf465d8c47f23684a355b1574`
- Deployed unit SHA-256 `2c8d0cd33775e34c175f80e53a8463afe33850ef5f45be8f6cb6566d360b91a7`
- Effective `RuntimeMaxUSec=40min`, `Restart=no`, `NRestarts=0`, `KillMode=control-group`, `SendSIGKILL=yes`
- The active reservation serializes admission until verified cleanup. Each admitted instance gets its own runtime limit. The staging submitter has no retry loop or shared 3,600-second parent service.
- Access used the project's authorized root operation through the connected SentinelX host. Production promotion and protected scientific execution have their existing separate approval boundaries.

The deployed code and unit match the pinned project files. [Source and deployment notes](https://github.com/bershaa0/thesis-agentic-semcom/tree/c44208ffa573a65ad15319d76eb188c995dae85f/operational/s2/wrk02-staging)

## Live results

| Check | Result |
| --- | --- |
| Normal completion | Host and focused CI completed a normal generated job and verified its receipt. |
| Concurrency one | A second submission returned `busy` with the active job ID while the first job held the reservation. Host case `aee777ff2b624b329c06a26d74cf0794`. |
| Explicit cancellation | Host and focused CI targeted the active invocation. The corrected stop-post handler signalled the two remaining cgroup members, verified all three recorded identities were gone and released the reservation. A fresh host job then succeeded. |
| Full configured deadline | Job `93ec1add63de41708ede7da101caad7e`, invocation `04967cc10c7442bdb3eaab56c96c733a`, reached systemd `Result=timeout`. The main process exit was reported as `killed` with `TERM`. The receipt had no explicit cancel marker. |
| Timeout cleanup | All three recorded processes were gone. The receipt recorded empty remaining member and survivor lists. Terminal systemd state had zero restarts, MainPID 0 and an empty cgroup property. |
| Admission after timeout | Fresh job `dd1ae1c2edb742c7bb9f96777c2ce79d` was admitted after cleanup, exited 0 and produced a verified success receipt. |
| Regression | Both focused CI runs passed compile, disposable installation, overlap rejection, explicit cancellation and recovery. |

Active entry was monotonic `6282873977` µs. Cleanup began at `8683026598` µs, **2,400.152621 seconds** after active entry, and finished at `8683127287` µs. The SentinelX observer returned exit 0 at `2026-12-16T10:57:14.236490Z` after also checking recovery.

- Timeout receipt SHA-256 `6d7133d4f2f773040261772cdee8b7ddf909b33ab6a24f844873402fed3d0eb7`
- Recovery receipt SHA-256 `1af606eb59ca217d2a05fc1d93e852833f77767436d0e08b04eeb099303bab9d`

Both hashes were independently recomputed from the exact serialized receipt bytes returned in the observer output and matched the recorded file hashes. The evidence file preserves the original integer timestamps. [Machine-readable receipts](https://github.com/bershaa0/thesis-agentic-semcom/blob/3921d4001cc4e53f7b5fc4794e70d8893b400a19/evidence/wrk02/fd001-v2-staging-deadline-20261216.jsonl) · [Focused CI](https://github.com/bershaa0/thesis-agentic-semcom/actions/runs/49773808687)

## Correction, rollback and handoff

The first generated cancellation left two SIGTERM-resistant children alive when stop-post ran. Admission stayed blocked. A scoped operator cleanup reaped those exact fixture processes and retained the failed receipt. The corrected helper signals residual members of the exact job cgroup and verifies process identity and absence before clearing admission. The first revision was archived for audit. The deployment rollback baseline is the prior absence of the staging template. [Rollback procedure](https://github.com/bershaa0/thesis-agentic-semcom/blob/c44208ffa573a65ad15319d76eb188c995dae85f/operational/s2/wrk02-staging/README.md#rollback)

The completion receipt was delivered before the host's SentinelX connection dropped. The later host inventory showed the agent offline, so this report uses the delivered terminal host evidence and makes no current availability claim.

**ENG verification request.** Review the source and unit digests, the PID 1 to per-job cgroup dispatch, the active-entry and cleanup timestamps, the process start-time joins, and the admission of the recovery job after the timeout receipt. Record concurrence for the generated staging scope in the coordination issue. [Project coordination issue](https://github.com/bershaa0/thesis-agentic-semcom/issues/10)
