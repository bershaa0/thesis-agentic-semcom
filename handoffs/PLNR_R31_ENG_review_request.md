# ENG request — Round31 independent evidence and candidate review

**To:** ENG  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Existing branch:** `eng/fd001-v2-resource-adequacy`  
**Current verified ENG HEAD:** `e46f5a9cdaf9ffe7735aaad88a9bf95b52b415ab`  
**Coordinator:** PLNR  
**Status:** review request prepared; no new ENG result is presumed.

## Objective

Continue from the exact current ENG head. Independently close only the sub-gates supported by existing evidence. Do not restart the resource campaign, declaration intake or scientific review.

## Task A — Round25 quarantine metadata receipt

Review the exact existing receipt `script_job_81874dbef41a48618cc20416fb329ccb` and report `handoffs/PLNR_FD001_V2_round25_quarantine_metadata_verification.md` (blob `efac14c4aa9be8df31e20f5c368d4dd6fccd6c99`).

Compare it with historical ENG containment report `59d6421342344ef573d5802181c13c236e251ab9`, ENG final factual report `e46f5a9cdaf9ffe7735aaad88a9bf95b52b415ab`, and RES final adjudication `d13f87e4f086636e5451fe5ef4549a97bc8525ff`.

The receipt scope is exactly the previously known Fold0 namespace/control ledger and 14 immediate entries: owner-only modes, no symlinks, no named/default ACL grants, group/other denied. The separate domain-absence receipt `script_job_56127738da6949cfb598cecfb8d9b5b2` proves only exact UUID absence at its recorded query/time.

**Required disposition:** commit either (a) PASS for that exact observed access-control sub-scope, with exact limitations, or (b) the precise material exception. Do not promote it to full quarantine/copy/retention completeness. Do not infer no copies from ACLs. No broad rescan, payload open/hash, mount, restoration or host command is requested.

## Task B — independent source/policy review of PLNR watchdog candidates

Review the exact complete candidate source at these branch tips, not merely the last one-line test/regex diff:

1. Runner guard:
   - Branch `plnr/fd001-v2-watchdog-runner-candidate`
   - HEAD `b89e0f08e8690dea59a766b8c45c1c897edda557`
   - Base `5419381b78157fead3ac89a1af786746f690c40b`
   - Source `tools/s2_trusted_controller.py`
   - Candidate report/evidence references: comment `7738796263`; guard evidence `958ce9e36af1fc16bd2457a0295540147b65658f`.

2. Dispatcher/cleanup:
   - Branch `plnr/fd001-v2-watchdog-dispatcher-candidate`
   - HEAD `e6ef80d212bf8c4e700ef10cdccbe8d4b2f716db`
   - Base `6038e25a8968e0d6efca9f07826546d178da6ab3`
   - Files: `tools/s2_watchdog_common.py`, `tools/s2_watchdog_dispatch.py`, `tools/s2_watchdog_cleanup.py`, `tools/s2_watchdog_submit.py`, `tools/s2_trusted_controller.py`, and `operational/s2/host-watchdog/*`.
   - Existing candidate evidence: `e37f697f94522dca58f7760f5f4faae980a574fd`; 12 tests and `systemd-analyze verify` passed; generated fake-controller SIGKILL path passed cleanup. This was not a 2,400-second expiry.

Review:
- empirical execute fails closed outside the exact dedicated systemd main-process/cgroup identity;
- unit properties and actual policy match 2,400 seconds, `Restart=no`, `KillMode=control-group`, SIGKILL cleanup and correct service identity;
- global lock and lease prevent overlap/retry and remain held/reconciled through guest/media cleanup;
- OnFailure cleanup binds exact request/unit/invocation/lease, only closes exact pending media, and leaves unresolved state blocking;
- durable terminal nonzero timeout receipt, complete process-tree/cgroup reaping, no survivors, no retry/overlap;
- no shared 3,600-second parent deadline is claimed without upstream evidence;
- candidate source/policy is distinct from deployment acceptance.

**Required disposition:** commit a source-bound ENG PASS/HOLD for the candidate implementation and exact policy semantics. Explicitly separate candidate-source acceptance from deployed upstream watchdog acceptance. No deployment, scheduler mutation, service restart, new timer, 2,400-second rerun or host operation.

## Task C — preserve resource evidence scope

Reuse:
- Q32 `115e3f457c9ec5f92ac71a738c9c1febb62e6054` (8-GiB guest; not a 12-GiB max);
- opaque-copy job `job_d3eabcf43939` (19,137,697,920-B generated envelope; conditional only);
- 12-GiB/32-GiB lifecycle result SHA-256 `2b2558fe6a923ba59f501ef44844c2abeced7c025082f1e3cdfd5f642373840f` (generated 40×34 smoke, not Q32);
- serializer 48-slot fixture and existing source-bound CDX package.

Do not rerun these. The authenticated five-fold aggregate still returns `MISSING_AGGREGATE`; do not manufacture a maximum. If a valid original aggregate is recovered, independently validate it; otherwise state exact missing issuer/record.

## Deliverable

Commit on the existing ENG branch:
1. Round25 receipt scoped acceptance/exception.
2. Exact candidate runner and dispatcher source/policy review.
3. Per-gate verdicts and precise limitations.
4. Any source hashes/diffs actually inspected.
5. Exact next external dependency only.

No protected access, V1 mutation, deployment, registry, custody release, SHIFT, TEST or main merge. Do not repeat already-completed tests absent a concrete regression.
