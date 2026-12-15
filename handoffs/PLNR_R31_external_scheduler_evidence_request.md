# Private upstream scheduler evidence request — FD001 V2 watchdog

**Prepared by:** PLNR  
**Date:** 2026-12-15  
**Delivery status:** NOT SENT — the actual upstream scheduler owner and verified private contact route are not identified in current evidence.  
**Use:** authenticated service-owner route or approved read-only control-plane export only.

## Request

Identify the actual external background-job scheduler/runner that dispatches FD001 V2 folds and provide a sanitized, scheduler-issued evidence package. The host agent, Unix account, GitHub Actions and infrastructure agent are not accepted as substitutes for the scheduler identity.

### A. Ownership and active configuration

Provide:
1. Scheduler/service identity and exact FD001 lane/queue identifier.
2. Accountable administrator/team and verified private contact route.
3. Immutable active configuration revision and scheduler-issued digest/hash, including parent/gateway/worker overrides.
4. Effective deadline and start event: exactly 2,400 seconds from actual fold dispatch, not from a later local process start.
5. Global concurrency=1 across all launchers and retries=0 at every layer.
6. Evidence that no shared 3,600-second parent timeout can preempt or supersede the per-fold deadline.
7. Supported job-scoped cancellation API/permission and proof it remains effective after local supervisor loss.

### B. Dispatch/attempt/parent chain

For the existing generated qualification or a safe same-lane generated receipt, include:
- job ID, attempt ID, dispatch event ID and timestamp;
- execution-start event and timestamp;
- parent/gateway/worker IDs and their effective timeout values;
- active config revision/hash;
- administrator identity or authenticated control-plane issuer.

Do not manufacture parent IDs or infer them from local process metadata.

### C. Same-lane deadline-triggered cancellation evidence

Provide a durable generated-only receipt bound to the exact active revision and lane, demonstrating:
- deadline measured from real dispatch and expiry at 2,400 seconds;
- terminal nonzero timeout status, never success;
- full process-tree/cgroup membership before and after;
- every child/VM/QEMU process reaped and no survivor;
- no retry, duplicate attempt or overlapping fold;
- OnFailure/scope cancellation and cleanup receipt;
- immutable receipt digest and timestamps.

A manual cancellation or generated local systemd unit is not a substitute for the actual upstream scheduler deadline path.

## Existing candidate evidence — reuse, do not repeat

- Runner guard candidate: `b89e0f08e8690dea59a766b8c45c1c897edda557`.
- Dispatcher/cleanup candidate: `e6ef80d212bf8c4e700ef10cdccbe8d4b2f716db`.
- Generated full-duration local qualification: `job_40b031c9e435`, 2,401.19 seconds, systemd `RuntimeMaxUSec=40min`, generated VM/process terminated, no QEMU PID remained.
- Generated fake-controller OnFailure cleanup: evidence `e37f697f94522dca58f7760f5f4faae980a574fd`, 12 tests, unit verification and generated SIGKILL cleanup at its exact scope.

These are candidate/local generated evidence only; they do not prove the actual upstream scheduler.

## PLNR disposition rule

If the authenticated control-plane record is unavailable, identify the exact upstream owner/system and missing export, and retain HOLD02. Do not deploy, mutate, restart or configure any service. No new local watchdog, timer, test workload or host scan is requested.
