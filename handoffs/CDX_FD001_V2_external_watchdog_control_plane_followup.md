# FD001 V2 external watchdog — control-plane follow-up

**Owner:** CDX  
**Branch:** `cdx/fd001-v2-external-watchdog-closure`  
**Starting HEAD:** `a7b4ffc7e0168881f076354fa3b0697b906f0360`  
**Scope:** upstream SentinelX/job-control-plane evidence only. This is a continuation of the completed local candidate investigation, not a new watchdog implementation assignment.

## Verified work to reuse — do not repeat

The preceding CDX result at `a7b4ffc7e0168881f076354fa3b0697b906f0360` already contains:
- candidate policy SHA-256 `4fdc918d39309d3a1ba4e4b258488ec83af25d6c227d913f96bbff59f780cdf7`;
- local generated Linux process-group/subreaper candidate;
- eight generated-only regression checks passing in 0.562 s;
- accelerated 300-ms cancellation receipt with exit 124, all three fixture PIDs reaped and no survivors;
- normal completion, interruption, race, duplicate admission, retry denial, parent-deadline refusal, orphan cleanup and fail-closed interruption checks;
- explicit `deployed_execution=false` and deployed watchdog HOLD.

Do not rerun those tests, recreate the candidate, rescan host systemd/cron, or repeat the already recorded host inventory.

## Fresh access boundary observed by PLNR

At 2026-12-14T16:35:46Z the enrolled `rancher-server` host `host_1681c0106c31b35e` was online (SentinelX agent 0.23.60). The exposed host capabilities are agent operations (exec/read/list/search/service/state etc.); they do not expose a SentinelX job-control-plane inspection or cancellation operation. The notifications pool reported zero running jobs and no new notifications. This does not expose the upstream job database, scheduler configuration or administrator records.

The historical lifecycle job remains `job_20567451a5ed`. Its background execution path is reported with a 3,600-second ceiling. That ceiling is not evidence of the effective per-fold 2,400-second deadline, nor of its owner, start boundary, parent ancestry, concurrency, retry or cancellation behavior.

## Required follow-up — evidence first

1. Reconcile the exact submission path for `job_20567451a5ed` using only authenticated, read-only sources actually available to CDX: job-control-plane metadata, audit records, deployment/configuration manifests, documented authenticated APIs, and repository-owned integration code. Distinguish host agent, background-job broker, worker, API gateway and parent orchestration if those layers exist.
2. Identify the actual layer that enforces the 3,600-second ceiling and the natural-person or service administrator accountable for that layer. Use authenticated ownership/audit records. Do not infer identity from the GitHub committer, researcher, local `sentinelx` Unix account or host agent name.
3. Obtain the effective deployed configuration for the FD001 job lane, including immutable revision/config digest and observed effective values for:
   - per-fold timeout = 2,400 seconds and exact timer start event;
   - concurrency = 1 across all launchers;
   - retries = 0 across all layers;
   - parent timeout absent or demonstrably non-preemptive;
   - full process-tree/cgroup cancellation semantics and a durable terminal receipt.
4. Identify a supported cancellation API that targets the exact job/scope and remains effective if the local supervisor exits. Do not substitute local `timeout`, systemd timers, the SentinelX agent's restart behavior, a generic kernel watchdog, or a second host-side monitor.
5. Only if authenticated control-plane access and the real deployed cancellation interface are available, propose the smallest harmless generated-only same-runner cancellation check. First show the exact target job lane, immutable configuration and cleanup semantics; do not start a 2,400-second wait or new background job until those prerequisites are established. No deployed configuration changes.
6. If the upstream control plane or authenticated ownership records are not accessible, stop. Record the exact missing API/role/export and the minimum scheduler-issued evidence package required. Do not invent an administrator, contact route, endpoint, configuration hash or cancellation receipt. Do not produce another local-only wrapper or repeat local tests.

## Required scheduler-issued evidence package if access is unavailable

The accountable administrator must provide an authenticated export tied to this job lane containing:
- scheduler/service identity and responsible administrator/team plus verified operational contact route;
- job ID correlation and the full parent/child submission chain;
- immutable deployed configuration revision and digest;
- effective timeout, start boundary, concurrency, retry and parent-deadline settings;
- supported cancel API/action and its scope semantics;
- a benign generated cancellation receipt showing deadline, terminal nonzero timeout status, complete process-tree/cgroup membership before/after, no survivors, cleanup/reap result, no retry and no overlapping fold.

The export must be attributable to the actual scheduler, not a manually typed summary.

## Restrictions

No protected scientific data, Q32 rerun, registry/precommit, V1 change, SHIFT, TEST, deployment, host/scheduler configuration mutation, service restart, main merge, secrets extraction, or access escalation. The owner-approved values remain accepted; do not request another approval.

## Return

Commit a concise evidence disposition to this branch. Report exact sources, timestamps, job IDs, config revision/hash, administrator evidence or precise missing access dependency, and whether a same-runner generated cancellation check is actually authorized and possible.

**Acceptance:** deployed watchdog remains HOLD unless effective upstream configuration and a benign full-process-tree cancellation receipt from that same deployed scheduler lane are evidenced. Existing local candidate PASS must not be promoted to deployed PASS.