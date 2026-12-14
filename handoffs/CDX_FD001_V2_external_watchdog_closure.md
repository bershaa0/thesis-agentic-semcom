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
