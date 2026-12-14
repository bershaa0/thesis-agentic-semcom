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
## CDX result — deployed watchdog HOLD

Read-only review on 2026-12-14 at approximately 16:42 UTC. The GitHub branch started at `ad128059a941ec0edf04ed49be7da4ef2323b3a4`, directly after the local evidence publication `a7b4ffc7e0168881f076354fa3b0697b906f0360`. The ENG and PLNR branch tips matched `0cca5934453f5afdd38e5303e66386128f349e77` and `87539551401f884ab1270f6739228ce5e08223d3` respectively. The candidate implementation, policy, transcript and JSON receipt at the follow-up base were byte-identical to the prior publication. The recorded local result is eight passing tests and a 300-ms timeout with exit 124, three reaped PIDs and no survivors. The receipt explicitly records `deployed_execution=false`. [Local receipt at its publication commit](https://github.com/bershaa0/thesis-agentic-semcom/blob/a7b4ffc7e0168881f076354fa3b0697b906f0360/evidence/cdx/fd001-v2-watchdog-local-2026-12-14.json)

### Execution chain established from retained evidence

| Question | Finding |
| --- | --- |
| Which service created and supervised `job_20567451a5ed`? | The dispatch is recorded as a SentinelX background job sent to `rancher-server` (`host_1681c0106c31b35e`). It began at 14:47:23.156585 UTC, finished at 14:48:44.523301 UTC and exited zero after 81.37 seconds. The upstream job-creation service, broker and worker identities and their relationship to the host agent are unavailable. |
| Who enforces 3,600 seconds and where does that timer start? | The accepted ENG manifest records 3,600 seconds in the background-job metadata. The enforcer, actual start event, deadline event and enforcement trace are unavailable. The lifecycle harness source matches the receipt SHA-256 `6b252c1d2dea104d4963edd34444b95ab9986aab3371be1f442477de3058d29aab`. Its own 2,400-second timer starts after fixture preparation and before media preparation. That is the local harness boundary. |
| Who owns termination and what does it cover? | The upstream termination owner, supported job-scoped cancellation action and evidence of complete scope termination, reaping and durable timeout receipts are unavailable. The known service file `/etc/systemd/system/sentinelx-cloud-core.service` has retained SHA-256 `27271df3ab7bb29d8897b6695f4c47a01faeb61112db4d3117aa3cc229e2fddb`. Its retained settings are `RuntimeMaxUSec=infinity`, `WatchdogUSec=0` and `KillMode=process`. Those are host-agent properties. Post-success cleanup in the lifecycle receipt does not establish cancellation behavior. |
| Can a parent pre-empt a fold, can any layer retry, and is concurrency globally one? | The parent chain, inheritance rules, queue or lease scope across launchers, attempt history and retry behavior are unavailable. A pool snapshot with zero running jobs establishes only the recorded instantaneous occupancy. |
| Who is accountable and how can they be reached? | The recorded `sentinelx` account is the host agent's Unix identity. No upstream ownership record identifies an administrator or team or gives a verified operational contact route. |
| What configuration is deployed? | The effective FD001 lane configuration, immutable revision and configuration SHA-256 are unavailable. The committed candidate policy SHA-256 `4fdc918d39309d3a1ba4e4b258488ec83af25d6c227d913f96bbff59f780cdf7` identifies local candidate bytes. |

[ENG lifecycle receipt](../evidence/eng/fd001-v2-generated-lifecycle-2026-12-14.json) · [ENG watchdog metadata](../evidence/eng/fd001-v2-storage-watchdog-2026-12-14.json) · [Retained host inventory](evidence/FD001_V2_host_resource_scheduler_inventory_20261214.md) · [Issue #10 dispatch](https://github.com/bershaa0/thesis-agentic-semcom/issues/10#issuecomment-7702945288) · [Issue #10 completion](https://github.com/bershaa0/thesis-agentic-semcom/issues/10#issuecomment-7703202657)

### Access boundary and exact dependency

- Authenticated GitHub retrieval of Issue #10 succeeded. A repository issue search for the exact job ID returned Issue #10 only. The latest control-plane comment and the pinned PLNR roadmap carry the same 16:35:46 UTC capability observation. Agent 0.23.60 was online and the exposed operations did not include upstream job inspection or cancellation. The comment body as retrieved has SHA-256 `3283b261e49c11118bd889d58bee5025050089cd9d5afd8f8e183024582de43b`. [Issue #10 follow-up](https://github.com/bershaa0/thesis-agentic-semcom/issues/10#issuecomment-7706349442) · [Pinned PLNR roadmap](https://github.com/bershaa0/thesis-agentic-semcom/blob/87539551401f884ab1270f6739228ce5e08223d3/handoffs/PLNR_FD001_V2_roadmap_reconciliation.md)
- The exact checkout exposes the historical harness and the local candidate. The inspected repository operational code supplies no authenticated upstream job-control endpoint or deployed integration for this job ID. Current Cloud tool discovery exposes no SentinelX control-plane connector, and the environment status provides no scheduler identity or connection binding. There was no authenticated scheduler endpoint to call, so no scheduler permission denial was observed. These findings describe the accessible interface. They do not establish whether the service offers an internal API.
- **Closure depends on an authenticated export from the service that owns the background-job lane**, or a documented, existing read-only control-plane route to that export for the job ID and its lane. Access to the host agent alone cannot provide that correlation. The cancellation action and authority for a generated job on that same lane also remain unestablished. No candidate code or test was run, no host inventory was repeated, and no job or cancellation request was issued.

### Scheduler-issued evidence request — prepared for the verified operator channel

1. Provide the control-plane service and runner-lane identities, deployment or tenant identifier, accountable administrator or on-call team and verified operational contact route.
2. Export `job_20567451a5ed` and its job, attempt, dispatch and parent identifiers, correlating submission through agent handoff and terminal state. Identify the component and configuration source imposing 3,600 seconds, its timer start and whether any parent deadline can pre-empt a fold. Include scheduler or audit event IDs and timestamps.
3. Export the effective revision and exact sanitized configuration bytes with scheduler-issued SHA-256 for the corresponding FD001 lane. Show how the export is bound to the active revision, including applicable parent, gateway and worker overrides. Show the 2,400-second per-fold execution-start boundary, global concurrency 1 across launchers, zero retries at all layers and absence of a conflicting shared parent deadline.
4. Provide the supported job-scoped cancellation operation and permission name or scope. Identify the authority that keeps working after the local supervisor exits, how it finds the complete process tree or delegated cgroups including any managed child scope, and how it proves termination, reaping and receipt durability.
5. Provide an existing benign same-lane cancellation receipt if available. Otherwise, after the deployment and permissions are verified, use only the supported cancellation path with one bounded generated process tree. Supply the job, attempt, lane and revision correlation, start, deadline or cancellation timestamp, terminal nonzero state and reason, and scope/PID identity and membership before and after with reaping, no survivors, no retry or overlap, and receipt ID/hash. A manual cancellation demonstrates propagation. Evidence of the effective execution-start timer and its deadline-triggered path is also required. No 2,400-second wait is needed for this follow-up.

Request prepared in this handoff. No verified recipient or route was established, and nothing was sent. **Final disposition: deployed watchdog HOLD.**
