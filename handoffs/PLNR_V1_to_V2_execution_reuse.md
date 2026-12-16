# PLNR — V1 execution review and V2 operational reuse decision

**Date:** 2026-12-16  
**Coordinator branch:** `plnr/fd001-v2-round31-continuation`  
**Scope:** review of existing V1 execution evidence and exact accepted V2 S/T source only. No server operation, protected access, new initialization, V1 mutation or workload rerun was performed.

## Decision

**Reuse the V1 operational execution pattern, not its failed resource envelope or protected artifacts. Do not start a V2 protected fold yet.**

The V1 execution evidence is useful and decisive: the actual V1 SHIFT attempt stopped during output persistence because the 4-GiB ext4 output was almost full. It is not evidence that V1 completed, nor a valid five-fold resource maximum. The V2 accepted source has already moved protected SHIFT/TEST to a 4-vCPU, 12-GiB, 32-GiB descriptor envelope and enforces a 20% worker-usable output reserve. That addresses the known 4-GiB capacity defect at source level, but does not prove that the full V2 five-fold workload fits the new envelope.

No new project/control initialization, new run label, new V1 workspace, new V1 artifact read, or alternate control path is approved or proposed here. Use only the already-defined V2 namespace if/when existing gates permit execution.

## 1. V1 execution — exact retained evidence

Primary ENG record:
- Branch: `eng/fd001-empirical-shift-failure-reconciliation`
- Report: `handoffs/ENG_FD001_empirical_SHIFT_failure_reconciliation.md`
- Report blob: `fe85c1a3de96e82d5d291cc9153cfedda4fe8d55`
- ENG reconciliation commit: `59d6421342344ef573d5802181c13c236e251ab9`
- V1 implementation: `03d0a6ca8384e09d703399af00d4ade46a8ee337`
- V1 registry: `0a7468619201b5f716a5513ed3e546901fe869b6b10ef95951d92bfdaba1cc23`
- V1 PREREG lock: `45f15ebb1b488ed42c9ef5b45a872bbd44508ae109de73e28797a1f155d65833`
- Actual run notification: `job_15989b627486`, exit 1, 894.15 s, generic `SHIFT_EXECUTION_STOP`.

### Output exhaustion facts

The detached read-only ext4 output image had 1,048,576 blocks × 4,096 bytes, zero reserved blocks, and only 4,096 free blocks (16 MiB) at inspection. The host output image had 4,196,323,328 allocated bytes of 4,294,967,296 logical bytes. Overlay allocation was 24,715,264 bytes; ISO allocation was 53,137,408 bytes.

The metadata-only file inventory recorded:

| Artifact | Bytes |
|---|---:|
| protected-plan | 583,831 |
| probability-streams | 568,472 |
| replay-evidence | 166,284,672 |
| diagnostic-evidence | 3,339,445,641 |
| reporting-results | 619,978,752 |
| **Observed five-file subtotal** | **4,126,861,368** |

Diagnostic evidence alone was approximately 3.11 GiB. The worker's exact insertion order then attempted protected-result, directory sync and worker telemetry. Neither protected-result nor worker sidecar existed in the inspected output. The generic worker exception suppresses the failed syscall/errno, so the record supports **probable output-capacity exhaustion**, not a captured ENOSPC traceback or identification of the exact failed write. No protected file content or scientific result was opened.

The guest journal showed worker PID 673, generic failure and exit 1; service CPU was 830.250 s. There was no complete worker peak or QEMU sample series, so V1 does not establish a memory maximum or full invocation timing.

### Terminal and containment facts

The immutable read-only ledger had six stored events: precommit, authorize, consume, input-sealed, launch and quarantine. It had no terminal close event and no sealed result. Fold0 was quarantined; folds1–4 were not attempted. The exact expected STOP/NOT_ATTEMPTED close disposition was a recommendation, not an already-recorded close.

The report records restoration of the media ACL intent and a later metadata inventory with no pending grants or active thesis guest. It did not establish the exact QEMU shutdown reason or universal containment surveillance. The report explicitly prohibited retry, resizing/retry under the V1 lock, V1 mutation, TEST access and scientific salvage.

**Interpretation:** V1 is a failed, quarantined single-fold execution caused most likely by insufficient output capacity. It is not a successful execution template for scientific outcomes, not a basis for a V1 retry, and not a complete resource benchmark.

## 2. What can be reused operationally

The V1 and V2 source retain the same Architecture C operational pattern. Reuse these mechanics where they remain unchanged and are bound to the accepted V2 source/runtime/platform:

1. One pinned offline guest image/runtime and immutable source manifest; nonroot worker UID/GID 2111:2111.
2. Fixed read-only ISO input and private ext4 output mounts; no network, host filesystem or management mount in the guest.
3. Pinned KVM/QEMU/libvirt and media tools; exact domain descriptor, base/overlay/output hashes and effective XML.
4. One physical guest at a time; sequential per-fold controller invocations under the existing stage controller. The separate host-wide watchdog candidate supplies a global lock/lease, but its deployed upstream acceptance remains HOLD.
5. Durable one-use claims/consume before protected input is staged; interrupted or consumed work is never retried.
6. Existing worker sidecar, QEMU observer, paused admission, cgroup/RSS telemetry, shutdown/detach verification, read-only detached harvest, reconstruction, immutable seal, completion witness and exact cleanup/ACL restoration.
7. Stop immediately on the first failure; preserve the exact journal/claims/media evidence; close only through the existing exact controller reconciliation path. No next fold after a failed fold.

These are operational controls, not evidence that V1 scientific outputs are valid for V2. Reuse the implementation pattern and the already-accepted V2 code; do not copy V1 stage roots, V1 claims, V1 registry, V1 media, V1 payload, V1 output or V1 scientific results.

## 3. V2 accepted source — resource and namespace changes

The accepted integrated source/tooling identities are unchanged:
- Source S: `9aa6b0761e25342aa264475fe3413e6dbbd3bac4`
- Tooling T: `5d8d8a39e2d0658c5204638671801111b379ff3a`
- Accepted `tools/s2_trusted_controller.py` blob at T: `338b19301821dc6a26f78f0717e756e55343c366`
- Accepted `src/thesis_lab/s2_trusted.py` blob at T: `e4b1c834e4c2f11c99168ba83caacc7893bcf098`

The exact accepted source checks:
- `v2_allocation(record)` requires exactly 4 vCPU, 12,288 MiB and 32 × 2^30 output bytes for empirical-protected SHIFT/TEST.
- Protected descriptor preparation/validation allows 12,288 MiB and 32 GiB; nonprotected S1/generated limits remain separate.
- `require_v2_output_reserve` requires worker-usable free output space, after ext4 reserved blocks, to be at least 20% of the logical output disk.
- The protected whole-scope deadline remains at most 1,800 seconds. The resources record cannot authorize a larger internal deadline.
- The controller checks host admission for guest memory, media free capacity and evidence free capacity before release and again at launch.

This is a real V2 code-level correction of the V1 4-GiB output limit. It does **not** make the 12-GiB/32-GiB lifecycle smoke a full protected workload benchmark and does not establish the missing five-fold artifact/trajectory/support maxima.

### Important runbook mismatch found

The README included in the accepted 45-file S/T manifest remains stale in its empirical section:
- It specifies `resources.json` as 8,192 MiB and 4,294,967,296 output bytes.
- Its sample uses `CONTROL=/home/iot/thesis-s2-c-protected`, which is the V1 control root.
- The accepted V2 code defines `EMPIRICAL_CONTROL=/home/iot/thesis-s2-c-protected-v2` and rejects any other empirical control path. Its exact stage roots are `/home/iot/thesis-s2-c-protected-v2-shift` and `/home/iot/thesis-s2-c-protected-v2-test`, with corresponding `-media` siblings.

Therefore, **do not execute the stale README commands literally**. Do not point V2 at the V1 control path and do not silently initialize another root. The correct code-defined V2 path and 4/12-GiB/32-GiB tuple are recorded here as a documentation correction only. Because the README is part of the accepted source manifest, do not edit it in place without a separately reviewed source rebind. ENG should confirm this narrow operator addendum against exact S/T before it is used. This is not a request for new researcher authorization.

## 4. Existing V2 evidence — reuse without rerun

- Generated lifecycle smoke: 4 vCPU, 12,288 MiB RAM, 32-GiB output; 78.596892 s; QEMU max RSS 1,137,377,280 B; worker cgroup peak 248,872,960 B; zero worker OOM/OOM-kill; 33,499,631,616 B free at end. This is an allocation/lifecycle smoke (40 engines × 34 cycles; 2-MiB guest probe), not the heavy Q32 workload.
- Heavy Q32 generated qualification: 8,192 MiB RAM, 32-GiB output; 4,916,844,824 B generated output; worker cgroup peak 8,026,198,016 B; zero OOM; 28,584,865,792 B free at end. It does not measure Q32-scale peak at 12 GiB.
- Opaque-copy rehearsal `job_d3eabcf43939`: 19,137,697,920 B generated fixture, conditional copy/extraction/seal-staging scope only.
- Serializer/controller fixture: existing 48-slot generated receipt, exact fixture only.
- V2 watchdog candidates and generated receipts: candidate-only, not proof of actual upstream scheduler enforcement.

Do not rerun any of these accepted/recovered workloads.

## 5. Why V2 protected execution still cannot start

The existing V2 gates remain in force; V1's failure does not waive them:

1. **HOLD01 — resource adequacy:** the authenticated non-outcome five-fold aggregate (trajectory maxima/sums, support row/encoded-width/occurrence maxima and complete artifact/phase bounds) has not been recovered. Existing sizing validator returned `MISSING_AGGREGATE`. The V1 one-fold partial output is a lower-bound observation, not the five-fold maximum.
2. **HOLD02 — external watchdog:** generated 2,400-second local/systemd candidate evidence exists, but authenticated actual upstream scheduler identity, active configuration, dispatch-relative deadline, concurrency=1, retry=0, no shared parent deadline and job-scoped cancellation/timeout receipt are absent.
3. **HOLD03 — factual provenance:** independently authenticated person-to-`iot` identity/authority/period and current quarantine/copy/export/backup/retention completeness records remain absent.
4. **HOLD04 formal concurrence:** RES scientific merits are PASS conditional; formal concurrence remains HOLD solely through material HOLD03.
5. **Phase 5 adoption/PREREG lock:** the final supplement is prepared, but researcher adoption and the distinct exact PREREG lock are not recorded as effective. Custody release, registry and SHIFT are later distinct gates.

These are existing gates, not new approval requests created by this review. Standing authorization for routine preparation is respected; it cannot substitute for a missing evidence record or a separate already-defined execution decision.

## 6. PLNR execution decision

- **No new initialization:** no new branch, project, run label, V1 workspace, control path or alternate resource policy.
- **No V1 operation:** no V1 mutation, retry, reopening, artifact reuse, scientific salvage or protected payload inspection.
- **No protected V2 launch today:** the existing evidence still supports HOLD at the protected-execution boundary.
- **Next action:** continue the already-open ENG/CDX reviews and existing evidence recovery; have ENG verify the exact V1-to-V2 operational mapping and the runbook mismatch against S/T. Once the existing gates are actually closed, use only the code-defined V2 control namespace and the accepted V2 physical five-fold controller sequence, stopping on first failure. Do not ask the researcher to repeat an authorization or declaration already supplied.

**Final disposition:** V1 execution was an infrastructure STOP due to near-exhausted 4-GiB output; V2 has a source-level 12-GiB/32-GiB protected envelope and reserve guard, but the authenticated maximum and existing governance/operational gates remain incomplete. No V2 protected execution was launched in this review.
