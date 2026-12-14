# FD001 V2 external watchdog closure — CDX assignment

**Owner:** CDX  
**Branch:** `cdx/fd001-v2-external-watchdog-closure`  
**Base:** `0cca5934453f5afdd38e5303e66386128f349e77`  
**Scope:** watchdog only; do not combine with storage-envelope closure.

## Objective

Establish whether the actual external supervisor for FD001 fold jobs enforces the owner-approved contract:

- 2,400 seconds maximum for each fold, measured from the real execution start boundary.
- Concurrency exactly 1.
- Retries exactly 0.
- No shared 3,600-second parent timeout that can pre-empt or supersede the per-fold deadline.
- On deadline, cancellation reaches the complete fold process tree/cgroup and leaves an independently verifiable cancellation receipt.
- Normal completion and benign cancellation are distinguishable; no false success or retry is possible.

## Reuse first

Retrieve and inspect existing evidence before doing anything new:

- Lifecycle job: `job_20567451a5ed` (SentinelX job ceiling reported as 3,600 s).
- Host inventory: `/etc/systemd/system/sentinelx-cloud-core.service`, SHA-256 `27271df3ab7bb29d8897b6695f4c47a01faeb61112db4d3117aa3cc229e2fddb`.
- Prior host inventory finding: `RuntimeMaxUSec=infinity`, `WatchdogUSec=0`, `KillMode=process`; this is the SentinelX agent service, not an FD001 per-fold watchdog.
- Prior evidence manifest: `evidence/eng/fd001-v2-storage-watchdog-2026-12-14.json`.
- Accepted owner parameters: 2,400 s per fold, concurrency 1, retries 0, no shared 3,600 s parent. These values are already approved; do not ask for another approval.

## Required work

1. Trace the actual job submission and supervision chain for `job_20567451a5ed`: identify the external scheduler/service that owns the 3,600-second job ceiling, where its configuration is deployed, and whether a parent job, API gateway, agent, or orchestration layer imposes another timeout or retry.
2. Identify the accountable human/service administrator from authenticated existing records. Do not infer a human from the local `sentinelx` service account. If the identity or verified contact route is unavailable, state the exact missing fact; do not fabricate it.
3. Retrieve the actual deployed per-fold timeout, concurrency, retry, parent-deadline and cancellation configuration, including immutable revision/config hash and effective runtime values. Distinguish configuration intent from effective deployed state.
4. If the actual supervisor is available and the required behavior is absent, implement the smallest isolated candidate wrapper/configuration on this branch. It must enforce 2,400 s per fold, concurrency=1, retries=0, no conflicting shared parent deadline, and terminate the full process group/cgroup.
5. Test only with a harmless generated workload (for example, a bounded sleep child tree) on an authorized nonprotected runner. Verify:
   - normal completion receipt;
   - deadline-triggered cancellation receipt;
   - all child processes/cgroup members are gone;
   - exit status is unambiguously timeout/cancel, not success;
   - no retry or concurrent second fold occurs;
   - the 2,400-second deadline is measured from the correct start boundary;
   - cancellation/cleanup is idempotent.
6. If the external supervisor cannot be accessed or has no supported cancellation API, do not substitute a local timer, SentinelX agent restart, generic kernel watchdog, or unrelated service. Produce a concrete integration patch or interface proposal and identify the actual administrator/evidence dependency that remains.
7. Add tests for boundary races, delayed child startup, child-process spawning, parent timeout interaction, and cleanup after controller interruption. Keep tests bounded and generated-only.
8. Commit implementation, tests, deployed configuration evidence (if actually available), cancellation receipts and a concise report to this branch. Record exact commands, run IDs, timestamps, hashes and actual results.

## Restrictions

- Watchdog workstream only. Do not modify the storage branch or combine its findings with this assignment.
- No protected scientific data or empirical fold.
- No registry, precommit, stage consumption, SHIFT or TEST.
- No Q32 rerun.
- No V1 changes, deployment, host service restart/stop, or main merge.
- Do not change deployed host/scheduler configuration. Candidate implementation and generated-only tests only.
- No claim of deployed watchdog acceptance without actual effective configuration and cancellation evidence.
- Do not claim a human administrator without authenticated evidence.
- Keep the 2,400 s / concurrency 1 / retries 0 values as already approved; do not request duplicate researcher approval.

## Return

Return one exact commit SHA, changed-file list, test commands and actual outcomes, immutable configuration/revision hashes, identified administrator and evidence source (or exact missing identity/contact dependency), timeout/cancellation receipts, and a commit-bound PASS/HOLD disposition.

**Acceptance rule:** The watchdog gate remains HOLD unless the actual external supervisor's deployed per-fold behavior and benign full-process-tree cancellation are evidenced. A candidate patch or local sleep test alone is not deployment proof.

## CDX execution record — 2026-12-14

**HOLD for deployed watchdog. Eight local candidate checks passed.** The checkout and GitHub branch started at `927baed6679b38a6d3635d4445b50e4c70f48ef1`. The available record traces the successful generated lifecycle job to the SentinelX background-job lane and the `rancher-server` agent. The external scheduler implementation, effective policy and administrator remain unidentified.

### Actual submission and supervision evidence

| Layer | Retained evidence | Disposition |
| --- | --- | --- |
| Background job | `job_20567451a5ed`, host `host_1681c0106c31b35e`, started 2026-12-14T14:47:23.156585Z, finished 2026-12-14T14:48:44.523301Z, succeeded with exit 0 in 81.37 s. Stored lifecycle result SHA-256 `2b2558fe6a923ba59f501ef44844c2abeced7c025082f1e3cdfd5f642373840f`. | Historical successful execution receipt. Background-job metadata reports a 3,600-s timeout ceiling. Its enforcement owner, timer start event and parent ancestry are unavailable. |
| Host agent | `/etc/systemd/system/sentinelx-cloud-core.service`. Retained SHA-256 `27271df3ab7bb29d8897b6695f4c47a01faeb61112db4d3117aa3cc229e2fddb`. Account `sentinelx`, `RuntimeMaxUSec=infinity`, `WatchdogUSec=0`, `KillMode=process`. | The hash binds the known agent service. The host inventory found no FD001-specific unit, timer or cron. The account gives no accountable human or service administrator for the upstream supervisor. |
| Lifecycle harness and controller | The lifecycle descriptor records a 2,400-s harness budget and the controller a separate 1,800-s internal ceiling. | Both are inside the historical background execution. Neither determines the upstream 3,600-s policy, concurrency or retries. |

The recorded lifecycle, watchdog and host-inventory blobs are `2c1f88fca4931f4baa901c79d374440b17f3682d`, `f3c2f7232799c7cb955c24d2a34dc2db97417b79` and `dead50bd08901591db6ca88f963ce75262fb7d65`. [Lifecycle receipt](../evidence/eng/fd001-v2-generated-lifecycle-2026-12-14.json) · [Storage and watchdog manifest](../evidence/eng/fd001-v2-storage-watchdog-2026-12-14.json) · [Read-only host inventory](evidence/FD001_V2_host_resource_scheduler_inventory_20261214.md)

The exact repository tree has no deployed external runner configuration for this path. This Codex Cloud session exposes no SentinelX job connector, authenticated endpoint or credentials for inspecting job ancestry or effective scheduler configuration. The retained inventory reports no supported cancellation action. No further live retrieval or cancellation was possible through the available access. The deployed configuration revision/hash and operational cancellation receipt are unavailable. The verified administrator identity and contact route are also unavailable. A fresh observation requires authenticated access to the actual scheduler's control plane or a scheduler-issued export tied to this job and attested by its accountable administrator.

### Isolated candidate and integration boundary

`operational/s2/watchdog-candidate/policy.json` pins 2,400 seconds, concurrency 1, retries 0 and a null shared parent deadline. Its SHA-256 is `4fdc918d39309d3a1ba4e4b258488ec83af25d6c227d913f96bbff59f780cdf7`. This is a candidate hash.

`fold_watchdog.py` provides the scheduler-side control logic. It exclusively claims each stable fold identity and allows one active scope in a shared private state directory. A durable inflight barrier survives an unwitnessed supervisor exit. The candidate binds the scope identity before releasing it, starts the monotonic deadline at the gated execution boundary, treats exits first observed at or after the deadline as timeout, and retains a durable failure receipt. The barrier clears only with verified cleanup and a durable receipt. The candidate rejects an effective shared parent deadline reported by its integration and makes no retry.

The production adapter must be supplied at the actual scheduler that starts each fold. Before admission, that scheduler must authenticate the deployed configuration and effective parent deadline, concurrency and retry policy. All launchers in the scheduling lane must share this admission state or use the scheduler's equivalent globally fenced admission. The adapter must hold the scope at the execution gate, bind a dedicated cgroup and controller identity, arm the absolute deadline passed to `release`, and prevent workload execution until scope binding and deadline enforcement are in place. The scheduler must be able to cancel the complete scope across session changes and the death of the local supervisor. It must tie cancellation to the exact cgroup, confirm termination and reaping, retain terminal membership and cleanup evidence, and map timeout to a nonzero job status. A retry or additional parent timer cannot be inferred from the candidate's parameters. Scope recovery after an unwitnessed interruption requires verification by the scheduler before the inflight barrier is removed.

The generated adapter uses a dedicated Linux process group and a subreaper for its known tree. The Cloud cgroup mount was read-only. The receipts record actual cgroup membership and process identities, with all fixture processes in the Cloud cgroup. This verifies the closed generated process tree. Deployed cgroup containment, escaped-process handling and independent hard deadline enforcement remain integration requirements. No host configuration, scheduled job, service or agent was changed.

### Generated cancellation evidence

```sh
timeout --kill-after=3s 30s python3 -B \
  operational/s2/watchdog-candidate/test_fold_watchdog.py
```

All eight tests passed in 0.562 seconds under Python 3.12.14. Normal completion used the exact 2,400-s policy. The generated cancellation case injected a 300-ms duration at the same orchestration boundary. Scope setup ran before the deadline began and a delayed child fork ran after the gate opened. The timeout case started at 2026-12-14T15:27:29.392Z. Its start, deadline, observation and cancellation signal were monotonic ns `977696091052`, `977996091052`, `977996344512` and `978001444113`. PIDs `3662`, `3664` and `3666` were reaped with status `-9`. Group and PID-identity readback found no survivors. The timeout receipt carried exit 124. Independent competing admission and reuse of the same fold identity were denied before spawn, with one recorded attempt. Repeating cleanup returned identical evidence and the group remained empty.

The other checks verified normal exit zero, exit zero at the exact deadline becoming timeout, leader-first exit zero with live descendants becoming failure after cleanup, SIGINT cancelling all three processes with result 130, refusal of a modeled shared 3,600-second parent and changed policy, and a closed gate after unwitnessed supervisor exit or unverified cleanup. The test removes its own temporary state. It issued no protected execution, Q32 rerun, registry, precommit, V1 change, SHIFT, TEST, deployment, agent stop/restart or host modification.

[Raw process receipts and timings](../evidence/cdx/fd001-v2-watchdog-local-2026-12-14.json), SHA-256 `7cedad682b3f120b0bd0cfa186576586cfd0cf7552ec4f3d5c8391e2ea360bac). [Test transcript](../evidence/cdx/fd001-v2-watchdog-local-2026-12-14.txt), SHA-256 `36e2bf0186b05f179316485f7866af579ea18c4a0d49ba0aca3cc3f8c11db018`.

**Remaining closure dependency:** administrator-authenticated effective runner export for this job path with parent and retry metadata, immutable configuration revision/hash and execution-boundary semantics, followed by a generated cancellation receipt from that same deployed runner binding the config, terminal job status, timing, complete cgroup membership cleanup, and absence of retry or overlap. The approved parameters stand. The deployed gate remains **HOLD**.

## Control-plane follow-up disposition

**Deployed watchdog HOLD.** The follow-up reconciled the authenticated GitHub issue, the pinned PLNR roadmap and retained ENG job and agent evidence. The record identifies SentinelX's background-job lane and its reported 3,600-second ceiling. It does not identify the upstream enforcer, effective deployed policy or administrator. The exact dependency is an authenticated scheduler-issued job/ancestry and effective configuration export, the supported full-scope cancellation interface and a same-lane terminal cancellation receipt. The eight local tests remain reused at `a7b4ffc7e0168881f076354fa3b0697b906f0360`. No tests, host scans or jobs were repeated. [Control-plane findings and evidence request](CDX_FD001_V2_external_watchdog_control_plane_followup.md#cdx-result--deployed-watchdog-hold)

## V1 and V2 watchdog compatibility — master readiness review

**PASS for reuse of the internal controller deadline and fail-closed stage handling. HOLD for the independent deployed watchdog.** The V1 implementation recorded for `job_15989b627486` is `03d0a6ca8384e09d703399af00d4ade46a8ee337`. The controller, trusted deadline/ledger source and guest unit at that revision are Git blobs `c568a6ea773842073f32579140e52645c4916a0e`, `5f7568878d6f5e74f9d3ae7208040afb5ea76f10` and `10ebade04e345c566847e34d0029623d9ac88b11`. The historical failure record identifies a nonzero terminal job report around 894.15 seconds, quarantine, restored ACLs and an absent domain. The reported failure preceded both 1,800 and 2,400 seconds. Neither deadline enforcement nor the cause of QEMU shutdown was observed. [Historical ENG failure reconciliation](https://github.com/bershaa0/thesis-agentic-semcom/blob/59d6421342344ef573d5802181c13c236e251ab9/handoffs/ENG_FD001_empirical_SHIFT_failure_reconciliation.md)

| Boundary | V1 source and evidence | V2 reuse and limit |
| --- | --- | --- |
| Internal deadline | `execute_fold` samples the monotonic clock after preliminary descriptor/media checks and before headroom and one-use consume, attach and launch. `remaining()` caps the attested interval at 1,800 seconds. `BudgetTools.call` feeds remaining time to individual subprocess calls and the monitored shutdown path. | Same internal deadline and launch design. It bounds instrumented calls and stage logic. Independent whole-scope enforcement is still required. |
| One-use and cleanup | Ledger authorization, consume and launch enforce local scope ordering. Exceptions quarantine and invoke exact-scope restoration when a media intent is pending. Guest unit has `Restart=no`. Historical Fold0 quarantine and absent domain are documented. | Keep these controls and durable records. Local ledger uniqueness and guest restart settings leave external queue behavior and global concurrency to the scheduler. |
| Existing verification | V1 test source includes `test_deadline_tightening_only`, `test_s2_stage_consumption_and_restart_quarantine`, and `test_cleanup_failure_quarantines_and_joins`. | Reuse historical source and execution records. The prior V2 candidate's eight local checks cover its synthetic process tree and are separate from V1. |
| External supervision | The reviewed V1 implementation, controller instructions and historical error receipt expose no independently verified 2,400-second deployed policy or end-to-end cancellation trace. The later Q32 2,400-second outer requirement applied to a generated procedure. | Reuse the internal enforcement and existing adapter boundary. No new watchdog implementation is needed during this evidence gap. Bind a real external adapter only after the scheduler and its scope semantics are authenticated. |

The V2 scheduler must start its independent 2,400-second budget at actual fold dispatch into the contained execution scope, separate from the inner controller interval. It must enforce one globally active fold, zero retries and no preempting shared parent deadline, including control of descendants in any delegated execution or libvirt-managed scope. The real cancellation mechanism must remain operative after loss of the local process and generate a durable failure receipt and reap/empty evidence. The prior control-plane findings still apply to `job_20567451a5ed`. Provider access, accountable owner, effective revision/hash and same-lane cancellation receipt are unavailable. The [existing scheduler evidence request](CDX_FD001_V2_external_watchdog_control_plane_followup.md#scheduler-issued-evidence-request--prepared-for-the-verified-operator-channel) remains the minimum dependency. No contact route was inferred or used. No V1 modifications, host operations, new adapters, executions or test reruns occurred.
