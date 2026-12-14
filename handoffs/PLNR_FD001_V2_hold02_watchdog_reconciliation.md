# PLNR — HOLD 02 External Watchdog Reconciliation

**Disposition: HOLD.** This is the second gate in the pre-execution sequence. Resource evidence already submitted by the project owner remains retained; do not ask for it again.

## What is already reusable

- V1 internal watchdog implementation: `03d0a6ca8384e09d703399af00d4ade46a8ee337`.
- V1 internal monotonic controller deadline: 1,800 seconds. Reuse accepted for instrumented controller stages and local fail-closed handling.
- V2 internal protected invocation ceiling: 1,800 seconds.
- V2 external candidate policy SHA-256: `4fdc918d39309d3a1ba4e4b258488ec83af25d6c227d913f96bbff59f780cdf7` (candidate only).
- Existing local generated qualification: eight tests passed; 300-ms timeout fixture exit 124; three child PIDs reaped; no survivors. Receipt says `deployed_execution=false`. Do not rerun.
- Historical lifecycle job `job_20567451a5ed`: 81.37 s, exit 0; background metadata reports 3,600-second ceiling.

## What remains unproven

No evidence identifies the upstream 3,600-second enforcer, effective deployed 2,400-second policy, immutable active configuration, parent ancestry, global concurrency, retry behavior, accountable scheduler administrator, supported cancellation API, or a deadline-triggered same-lane cancellation receipt.

The host agent `sentinelx-cloud-core.service` is not the independent per-fold watchdog: retained `RuntimeMaxUSec=infinity`, `WatchdogUSec=0`, `KillMode=process`.

Fresh read-only PLNR inspection: `rancher-server` agent 0.23.60 online; no declared local API; local API endpoint listing returned unsupported_op; no upstream scheduler inspect/cancel operation exposed by available tools; notifications had no running jobs. This is an access-boundary finding, not proof no internal API exists.

## Exact external evidence required

An authenticated export from the real background-job lane owner containing:
1. Scheduler/runner identity, accountable administrator/team and verified contact route.
2. Job/attempt/dispatch/parent chain for `job_20567451a5ed` and the component/start event enforcing 3,600 seconds.
3. Immutable active FD001 lane configuration revision and scheduler-issued digest, including parent/gateway/worker overrides.
4. Effective per-fold deadline 2,400 seconds from dispatch, concurrency 1 across all launchers, retries 0 at every layer, and no conflicting shared parent deadline.
5. Supported job-scoped cancellation action/permission that remains effective after local supervisor loss and terminates the entire scope.
6. Same-lane benign generated cancellation receipt: terminal nonzero timeout, process/cgroup membership before/after, full reaping, no survivors, no retry/overlap and durable receipt. Deadline-start and deadline-triggered path must also be evidenced.

A manual cancel alone does not prove timer enforcement. The local candidate's 8/8 tests and policy hash do not prove deployment.

## Next action

Obtain the scheduler-issued evidence package through a verified administrator/operator route. Until that route or an authenticated read-only control-plane export is available, deployed watchdog remains HOLD. Do not build another local watchdog, rerun tests, start a new job, create a second host monitor, alter host/scheduler configuration, restart services, deploy, touch V1, access protected data, run SHIFT/TEST or merge main.

This is an external evidence/access dependency, not an unfinished local implementation.
