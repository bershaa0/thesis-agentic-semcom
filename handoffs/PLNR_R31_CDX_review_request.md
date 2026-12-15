# CDX request — Round31 independent watchdog candidate review

**To:** CDX  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Existing technical branch:** `cdx/fd001-v2-technical-closure`  
**Current verified CDX technical HEAD:** `e8253e776be13bd84861c2a6b6af4849e9266994`  
**Coordinator:** PLNR  
**Status:** review request prepared; no CDX verdict is presumed.

## Objective

Independently review the existing PLNR host-watchdog candidate implementation and its exact generated evidence. Determine whether the source/policy is internally coherent and whether any concrete code-level defect remains. This is a review-only task unless a demonstrable defect justifies a narrow generated-only correction.

## Exact candidates

### Runner guard
- Branch: `plnr/fd001-v2-watchdog-runner-candidate`
- HEAD: `b89e0f08e8690dea59a766b8c45c1c897edda557`
- Base: `5419381b78157fead3ac89a1af786746f690c40b`
- File: `tools/s2_trusted_controller.py`
- Last candidate commit fixes the literal escaping in the exact systemd unit-name regex.
- Existing evidence: `958ce9e36af1fc16bd2457a0295540147b65658f`, five mocked guard tests reported passing.

### Dispatcher and cleanup
- Branch: `plnr/fd001-v2-watchdog-dispatcher-candidate`
- HEAD: `e6ef80d212bf8c4e700ef10cdccbe8d4b2f716db`
- Base: `6038e25a8968e0d6efca9f07826546d178da6ab3`
- Source files:
  - `tools/s2_watchdog_common.py`
  - `tools/s2_watchdog_dispatch.py`
  - `tools/s2_watchdog_cleanup.py`
  - `tools/s2_watchdog_submit.py`
  - `tools/s2_trusted_controller.py`
  - `operational/s2/host-watchdog/fd001-v2-fold@.service`
  - `operational/s2/host-watchdog/fd001-v2-cleanup@.service`
  - `operational/s2/host-watchdog/test_watchdog_candidate.py`
  - `operational/s2/host-watchdog/README.md`
- Existing evidence commit: `e37f697f94522dca58f7760f5f4faae980a574fd`.
- Reported candidate checks: 12 tests passed; `systemd-analyze verify` passed; generated fake-controller SIGKILL invoked OnFailure cleanup; pending media resolved, three cgroup PIDs reaped, no survivors, lease cleaned and global lock released.
- This end-to-end case is not a 2,400-second timer expiry.

## Required review

Inspect exact source at both HEADs and evaluate:
1. One authorized dispatcher entrypoint and strict request/unit/invocation binding.
2. Correct policy parsing, root-owned immutable source/venv expectations and digest binding.
3. Global exclusive lock, inherited descriptor and lease lifecycle; no second fold while a lease or cleanup remains unresolved.
4. Effective systemd policy: 2,400-second runtime, no restart/retry, cgroup-wide kill, SIGKILL after grace, independent OnFailure cleanup.
5. Exact cleanup binding to request ID, unit, invocation ID and durable lease; no guessed guest/media cleanup.
6. Timeout/failure terminal status is nonzero and durable; no success relabeling, no retry, no overlap or surviving process/cgroup member.
7. Controller's existing 1,800-second internal ceiling remains separate from the external 2,400-second unit ceiling.
8. No conflict with accepted S/T, frozen protocol, role membership, reporting or scientific behavior.
9. Candidate vs deployed distinction remains explicit. The generated full-duration receipt `job_40b031c9e435` proves a generated local unit at its recorded scope, not the actual upstream scheduler.

Do not infer upstream scheduler identity/configuration, deployment, admin or contact from the host agent or Unix account. Do not deploy or mutate host/scheduler state.

## Testing and changes

Reuse the existing five guard tests, 12 dispatcher/cleanup tests, systemd verification and generated receipts. Do not rerun them unchanged. If static review identifies a concrete defect, implement only the smallest isolated CDX correction and add focused generated-only regression tests for that defect. Do not change accepted S/T or merge to main.

## Deliverable

Commit a concise source-bound CDX review on the existing technical branch (or a narrowly isolated CDX branch if a correction is necessary) with:
- exact candidate heads/bases and inspected source blob hashes;
- file-by-file findings;
- source/policy disposition PASS/HOLD;
- any concrete defect and exact diff/test results;
- explicit statement that deployed upstream watchdog remains HOLD pending authenticated scheduler evidence.

No protected data, V1 mutation, deployment, scheduler/host operation, registry, custody release, SHIFT, TEST or main merge.
