# CDX2-WD — TH11x FD001 V2 — ACTUAL PRODUCTION WATCHDOG VERIFICATION

Repository: `bershaa0/thesis-agentic-semcom`
Branch: `cdx2/fd001-v2-production-watchdog-verification`
Role: Independent infrastructure/deployment verification engineer.
Reviewer: ENG. Coordinator: PLNR.

## Mission
Establish the identity and effective configuration of the actual upstream production scheduler/watchdog intended to supervise V2 fold execution. Verify the per-fold 2,400-s deadline, concurrency 1, retries 0, absence of a conflicting shared 3,600-s parent deadline, durable timeout receipt and complete process/cgroup cleanup. Do not substitute the generated staging watchdog or local candidate code for production evidence.

## Access and authority
Use the connected GitHub and SentinelX integrations with existing authorized permissions. Read-only inspection of host/systemd/scheduler/deployment configuration and logs is authorized within exposed paths and commands. Do not claim new credentials or full root authority unless connector evidence proves it. If production configuration belongs to an external scheduler/provider or requires an administrator export, identify the exact administrator/system, required export and minimum request. Do not guess identities or contact routes.

## Reuse first
Inspect:
- Existing ENG deployment identity reconciliation.
- Existing CDX external-watchdog closure and WRK-02 generated-only staging qualification.
- ENG final acceptance report.
- Actual SentinelX host inventory, deployed unit files, scheduler parent chain, prior run receipts and Issue #10.
Preserve the staging watchdog PASS strictly for generated-only staging scope; it is not production acceptance.

## Required work
1. Trace the actual execution chain end-to-end: submission API/client -> connector/job broker -> host agent -> dispatcher -> system scheduler/service -> guest/controller -> worker. Identify every timeout, retry, concurrency gate, parent process/cgroup and cancellation layer.
2. Establish exact production deployment identity: provider/service, account/project, scheduler or systemd unit name, immutable revision, configuration export/hash, host/VM/image/runtime identity, effective properties, deployment timestamp and responsible administrator evidence.
3. Verify effective values, not just intended source settings:
   - per-fold outer deadline exactly 2,400 s from defined execution boundary;
   - concurrency 1;
   - retries/re-dispatch 0 at every layer;
   - no shared 3,600-s parent deadline that pre-empts the fold;
   - deadline and explicit cancellation terminate the entire process tree/cgroup;
   - durable, attempt-bound terminal receipts;
   - cleanup and post-cleanup recovery;
   - no false success on timeout or partial cancellation.
4. Reuse the already completed generated staging qualification; do not repeat its 2,400-s run. If a distinct actual production staging integration exists, use only a harmless generated workload and only after confirming the runner is nonprotected and authorized.
5. Do not change deployed production configuration, restart/stop host services, promote staging, launch a protected guest, or access protected payloads. You may prepare a minimal candidate patch and bounded tests on this isolated branch, clearly marked not deployed.
6. If no production deployment exists, say exactly that and distinguish “not deployed” from “inaccessible”. If the actual external provider is inaccessible, state the precise evidence needed from its administrator; do not invent an administrator or fabricate a config export.
7. Obtain an independent review of every identity, digest, timeout boundary, process identity join and receipt.
8. Commit the evidence report and tests; update Issue #10 and route the exact commit to ENG.

## Acceptance criteria
- Actual production scheduler/deployment identity authenticated.
- Effective timeout, concurrency, retries and parent deadline evidenced.
- Full cancellation and durable terminal receipt verified at the production boundary.
- Independent verification complete.
- If any item is absent, decision remains NOT ACCEPTED with exact blocker.

## Prohibitions
No protected scientific workloads or outcomes, no SHIFT, no TEST, no custody release, no V1 salvage, no Q32 rerun, no production mutation, no service restart/stop, no unsupported external API calls, no fabricated authority. Do not reopen HOLD01–HOLD04.

## Deliverables
1. End-to-end scheduler/parent-chain diagram and identity register.
2. Exact read-only config exports or authenticated admin evidence, with SHA-256.
3. Generated-only test receipts if a distinct authorized route exists.
4. Independent verifier and report.
5. Explicit final decision and smallest external dependency.
6. Commit SHA, branch, report URL and Issue #10 update.

Execute now.