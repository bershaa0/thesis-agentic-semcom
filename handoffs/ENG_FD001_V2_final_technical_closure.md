# ENG — FD001 V2 final technical closure

**Overall disposition: HOLD.** The latest CDX generated-only integration evidence closes a bounded portion of the authority/interface test gap. It does not close physical storage high-water, simultaneous host memory, live effective allocation or the independent external watchdog. The enrolled host is offline; no physical measurements are claimed.

## Identity and scope

Repository `bershaa0/thesis-agentic-semcom`; branch `eng/fd001-v2-resource-adequacy`. Prior ENG resource review `3739d0f6680db98beda8a1566c3d7254315c139e`; integrated ENG baseline `3befba3fc72e301143efcd0346bcc7fbfb19b39a`; V2 authority candidate `1b8a134f15fca6d809aafeec3d7104abf633cbc9`; latest CDX generated-integration commit reviewed `8bf9aad3c809e48733ccdfd74b78d3e9782a2194`; Q32 accepted generated qualification `115e3f457c9ec5f92ac71a738c9c1febb62e6054`.

Reviewed blob identities: CDX result report `b8f8d4bfa2982c63901bd77759092cc201e802b7`; generated workflow `19f69abb3804980ae019680016995deb77e99737`; updated authority source `31d71b29e028cbc90b3207c160cc1ae5bda9ce86`; updated controller `1733e1f8a89c43cd89a10c990dc9dd9b7d7b11e4`.

No Q32 repetition, protected access, extraction, registry creation, deployment, SHIFT, TEST, V1 mutation or main merge occurred.

## 1. Latest CDX generated-only integration

CDX's retained transcript reports the exact four-file pytest command using a temporary collection filter: **111 collected, 61 passed, 50 skipped, zero failures, 9.93 s, exit 0**. Per-file passed/skipped: 48/7, 8/23, 3/4, 2/16. `python -m compileall src/thesis_lab tools tests` and `git diff --check` both exited 0.

This is partial generated-only verification, not a full focused-suite pass. The 50 skipped tests could construct protected fixture packages, write SQLite journals, extract rows, fit models or generate scientific outputs, including through shared setup. CDX explicitly filtered them before setup. The temporary filter was not committed. GitHub reports no Actions run for the reviewed CDX commit; the report says its publish commit used `[skip ci]` because the added push workflow would run the unfiltered suite. Thus the results are a retained Codex Cloud local-runner transcript, not a GitHub Actions attestation.

Targeted delta read:
- `src/thesis_lab/s2_trusted.py`: V1/V2 control and decision-store overlap checks, V2 mount-target rejection, purpose/attempt/document bindings for the three V2 prerequisite attestations, and explicit missing SHIFT closure rejection before TEST acceptance.
- `tools/s2_trusted_controller.py`: protected ceilings 4 vCPU/12,288 MiB/32 GiB; nonprotected ceilings 4 vCPU/8,192 MiB/4 GiB; descriptor, rendered XML and worker telemetry checks.
- `tools/prepare_s2_empirical_custody.py`: role-scoped empirical extraction interface retained.
- `tests/test_s2_empirical_custody.py` and `tests/test_s2_protected_controller.py`: fabricated-only authority, namespace overlap/alias, audit-guard and premature TEST tests.

Authority verdict: **CONDITIONAL PASS for the bounded generated-only tests and reviewed source delta; not operational authority acceptance.** The fabricated records and in-memory decision provider do not prove root provenance, signatures, factual attestations, live mount layout, kernel enforcement or durable SQLite crash recovery. No protected files were opened.

## 2. Storage

Retained Q32 observations for one generated physical fold:
- scientific artifacts: **4,916,844,824 bytes**;
- output logical capacity: **34,359,738,368 bytes (32 GiB)**;
- guest filesystem free after execution: **28,584,865,792 bytes**;
- Q32 conditional artifact envelope: **19,137,697,920 bytes**;
- 20%-reserve threshold: **27,487,790,694 bytes (25.6 GiB)**.

The conditional envelope is 8,350,092,774 bytes below the threshold. It is an assumption checked against the Q32 synthetic stimulus, not a universal bound. Q32 physically exercised fold 0 only.

Source review of the harvest path: media admission requires free space of 3× output when media/evidence share a filesystem, otherwise 1× output on media and 2× output on evidence. Output downloads are placed in a temporary directory, read into a host dictionary, and the temp directory is removed before rebuild. The downloaded dictionary remains live while a second rebuilt dictionary is constructed; a separate seal-staging tree is then written and verified. Existing evidence does not retain phase-by-phase filesystem high-water across package/ISO, output, extraction, reconstruction, staging/sealing and cleanup, nor concurrent host disk use.

**Storage: CONDITIONAL, not PASS.** Minimum closure: one nonprotected maximum-envelope development/generated fixture trace, bound to source and fixture hashes, recording allocated bytes and filesystem identity at each phase and simultaneous peaks. Demonstrate peak <=25.6 GiB and satisfy media/evidence headroom separately. No Q32 rerun.

## 3. Memory

Q32 retained measurements: worker cgroup peak **8,026,198,016 bytes**; guest MemTotal **8,327,053,312 bytes**; QEMU sampled maximum RSS **8,584,511,488 bytes**; zero worker OOM events. QEMU host cgroup peak and controller high-water were not retained. These are one 8-GiB-class generated run, not 12-GiB empirical bounds.

The latest CDX tests validate synthetic 12-GiB descriptor/worker telemetry predicates and reject a one-byte-over value; no guest was allocated. Controller source retains input projections, downloaded artifact bytes and simultaneously reconstructed output dictionaries. No controller RSS/cgroup peak, QEMU host cgroup peak or simultaneous host pressure record exists. Host admission checks MemAvailable >= guest memory, not a separately measured allowance for QEMU, controller, extraction, serialization and cache.

**Memory: HOLD.** Minimum closure: a nonprotected maximum-envelope measurement capturing worker cgroup peak, QEMU RSS and host cgroup peak, controller RSS/cgroup high-water, and host MemAvailable throughout simultaneous peak; include OOM/limit counters, concurrent workload inventory and an explicit host reserve above 12 GiB. Keep guest and host measurements separate.

## 4. Effective resource enforcement

Source-level protected binding is verified for **4 vCPU, 12,288 MiB guest RAM, 34,359,738,368-byte output, one guest and maximum 1,800 seconds**. The controller checks protected versus nonprotected caps, descriptor identity, rendered libvirt memory/currentMemory and static vCPU, and sizes the output image from descriptor bytes. Nonprotected PRED/TUNE remains 4 vCPU, 8,192 MiB and 4 GiB. CDX generated tests exercised accepted boundaries and rejection of +1 MiB, +1 output byte and +1 vCPU, plus rendered XML and synthetic telemetry.

This proves source/test configuration binding only. No live guest/domain XML or physical allocation readback was possible. **Effective physical allocation: HOLD.**

## 5. External watchdog

The repository has no actual protected fold scheduler configuration. The added GitHub Actions workflow is only a generated test workflow with a 20-minute job timeout, not the physical fold runner. It does not prove a distinct 2,400-second timeout per fold. No benign cancellation record exists. Internal source enforces a maximum 1,800-second protected invocation and worker service `Restart=no`; that does not prove the outer watchdog.

SentinelX host `host_1681c0106c31b35e` (`rancher-server`) was offline: last connected 2026-12-13 08:56:14 UTC; disconnected 09:05:10 UTC; reason `connection_lost`. No host command was run.

**External watchdog: HOLD.** Minimum closure: inspect/hash the actual external runner config and prove independent per-fold timeout=2400s, concurrency=1, retry=0, no shared 3600s parent timeout, plus one benign cancellation record.

## 6. Reused evidence, boundaries and verdict

Reused Q32, prior ENG V2 source review and CDX generated-only results; no repeated qualification. No protected paths/artifacts, empirical data, registry, lock, custody release, deployment, SHIFT, TEST, V1 or frozen science were touched.

| Gate | Verdict |
|---|---|
| Bounded V2 authority/generated integration | CONDITIONAL PASS |
| 32-GiB storage adequacy | CONDITIONAL — modeled Q32 envelope only |
| 12-GiB guest memory adequacy | HOLD |
| Controller/QEMU/host memory headroom | HOLD |
| Source-level 4-vCPU/12-GiB/32-GiB binding | PASS |
| Effective physical allocation | HOLD |
| Internal 1,800-second deadline | PASS — source-level |
| External independent 2,400-second watchdog | HOLD |
| **Overall V2 technical/resource acceptance** | **HOLD** |

Only three closure actions remain: (1) one nonprotected maximum-envelope run for phase-by-phase disk high-water and simultaneous worker/controller/QEMU/host memory telemetry; (2) live effective domain allocation and host headroom readback when the host reconnects; (3) actual external runner configuration and one benign per-fold watchdog cancellation record. ENG acceptance remains separate from RES concurrence and researcher adoption.
