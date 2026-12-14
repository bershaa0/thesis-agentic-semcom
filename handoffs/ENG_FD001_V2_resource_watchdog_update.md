# ENG — FD001 V2 resource adequacy and external watchdog status

**Disposition: HOLD.** This report separates resource adequacy from the PR #12 technical PASS. No Q32 rerun, protected access, SentinelX, server inspection, VM/service start, mount/configuration change, deployment, scientific workload, registry, SHIFT or TEST occurred.

## 1. Reused Q32 evidence — no rerun

The retained Q32 evidence is:
- Run identity: `115e3f457c9ec5f92ac71a738c9c1febb62e6054`
- Job: `job_098db20db9e9`
- Seal: `ae79103611c293b85a83cc93bafb314b2dd464b6a5aa936f49c948ad5e7cc231`
- Fixture recipe SHA-256: `d51bdfcc33f6a9834fc3033d80645cac36d368b72980277e3d7f53e6bc1d59ab`
- Q32 approval package SHA-256: `cb5c07a3a7d09eca3e49ac0dedf6727577360be48ee183896c645c260e9d9a0e`

One generated fold, 20 invented IDs × 362 cycles, 1,280 traces, 3,318 reporting entries.

| Measurement | Reused actual evidence |
|---|---:|
| Science artifacts | 4,916,844,824 bytes plus 2,616-byte sidecar |
| Detached disk allocated | 5,190,086,656 bytes |
| Detached disk free | 28,584,865,792 bytes |
| Worker peak RSS | 7,994,621,952 bytes |
| Worker cgroup peak | 8,026,198,016 bytes |
| Guest MemTotal | 8,327,053,312 bytes |
| Sampled QEMU peak RSS | 8,584,511,488 bytes |
| Worker runtime | 216.870096029 seconds |
| Host runtime | 546.003537137 seconds |
| Witness interval | 551.836346282 seconds |
| Operator-reported outer runtime | 574.43 seconds, exit 0 |

These are one generated workload observations only. They are not universal per-fold or maximum-envelope bounds.

## 2. Candidate storage and memory gates

Candidate: 4 vCPU, 12 GiB guest RAM, 32 GiB output, one guest, existing Architecture C and serialization.

- 20%-reserve output usage ceiling: 27,487,790,694 bytes.
- Conditional artifact allowance: 19,137,697,920 bytes.
- Two such serialized dictionary copies would total 38,275,395,840 bytes by arithmetic alone; this is not measured RSS and does not determine disk overlap.

No phase-by-phase maximum-envelope disk high-water exists for package/ISO, staging, serialization, output, extraction, reconstruction, sealing and cleanup. Exact output mount identity is not confirmed.

No aligned controller RSS/cgroup peak, QEMU host cgroup peak, effective V2 process/ancestor limits or simultaneous host pressure record exists. Guest RAM and QEMU RSS overlap and must not be added as independent physical allocations.

**Storage: CONDITIONAL/HOLD. Memory/effective allocation: HOLD.** A generated Q32 PASS for its observed stimulus does not establish adequacy of the 32-GiB/12-GiB candidate.

## 3. Runner capability evidence and next valid measurement

CDX's retained local Codex runner probe (runner identity `8b59d6cbcc26`, 2026-12-14 10:26:44 UTC) reported:
- 2 CPU equivalents across CPUs 0–2;
- cgroup `memory.max`: 8,589,934,592 bytes;
- cgroup current: 106,893,312 bytes;
- nominal memory margin: 8,483,041,280 bytes;
- shared workspace/tmp overlay free: 7,910,862,848 bytes;
- no KVM device and no QEMU executable on PATH.

This runner cannot host the required four-vCPU, 12-GiB guest and 32-GiB output disk. No substitute workload was run. Actions runtime measures verification only. This probe is reused; it was not repeated.

**Required next action:** an authorized nonprotected Architecture C runner operator must provide a matching capable runner and perform one source- and fixture-hash-bound generated maximum-envelope lifecycle trace. It must preserve existing architecture, CPU, serialization and scientific settings, with 4 vCPU, 12 GiB, 32 GiB output and one guest. Use a dedicated generated harness only; no registry or scientific stage execution.

Record:
1. Monotonic phase timings and per-mount minimum free bytes for staging, package/ISO, serialization, output, extraction, reconstruction, sealing and cleanup, including overlapping temporary copies. Demonstrate at least 20% output free throughout and cleanup baseline.
2. Aligned worker, controller and QEMU RSS/cgroup peaks; effective libvirt XML, process and ancestor limits; OOM/limit counters; minimum host available memory.
3. Full elapsed time through cleanup and timed invocation through witness.
4. Runner identity, architecture, fixture/source hashes, exact commands, units, raw logs and evidence digests.

If no capable authorized runner is made available, these resource gates remain NOT VERIFIED/HOLD. Do not run an undersized surrogate or infer adequacy from idle host snapshots.

## 4. Host and deployment identity

Prior ENG read-only inventory at commit `eb5aab0147c09a3d2bcf782c5fbc37b85fef3f38` recorded the rancher-server idle snapshot at 2026-12-14 10:05:43 UTC:
- MemAvailable 59,477,492 kB, no swap;
- root filesystem available 689,356,619,776 bytes;
- only `minikube` in libvirt inventory; no FD001 guest;
- no FD001-specific systemd unit/timer or root/`iot` crontab;
- no FD001/QEMU/worker/controller process.

This is an idle snapshot only. It does not identify the intended output backing mount or prove loaded headroom. The exact guest descriptor and effective guest allocation remain unavailable. No host inspection was repeated.

## 5. External watchdog — owner unidentified, HOLD

The nonprotected repository, Architecture C operational records, Q32 procedure, ENG resource records and PLNR roadmap contain no named external scheduler operator, deployed configuration revision/hash, independent enforcement evidence or benign cancellation record.

Do not infer ownership from:
- the internal 1,800-second protected invocation ceiling;
- worker `Restart=no`;
- the GitHub Actions generated-verification workflow's 20-minute job timeout;
- MicroStack Cinder/Nova scheduler units;
- the Q32 job account.

**Actual external watchdog administrator: UNIDENTIFIED in available evidence.** The responsible role is the deployment-system administrator who controls the external FD001 fold-job scheduler for rancher-server, but no individual's identity or service ownership is documented. ENG cannot truthfully name a person or service from current records.

### Exact evidence request to the deployment-system owner

The owner must supply a sanitized read-only effective scheduler export containing:
- scheduler and job identity, responsible administrator/operator;
- deployed revision and SHA-256, including active overrides;
- proof of a fresh independent 2,400-second deadline per fold;
- sequential concurrency=1 and retry=0;
- proof there is no shared 3,600-second parent deadline.

Also supply one benign generated-only timeout/cancellation record bound to that exact revision, containing job and parent IDs, start/deadline/cancel/exit timestamps, outside-guest enforcement source, timeout reason, termination/cleanup evidence, and proof of no retry or surviving child, plus evidence digest.

No scheduler change or timeout run is authorized or has been performed. Once supplied, ENG can verify the exact configuration and cancellation record. Until then watchdog remains HOLD.

## 6. Separate gate status

| Gate | Disposition |
|---|---|
| PR #12 bounded generated regression/workflow | PASS at exact head 70061bc |
| Q32 observed generated workload | PASS for observed stimulus only; reused |
| 32-GiB maximum-envelope storage | CONDITIONAL/HOLD |
| 12-GiB effective guest allocation | HOLD |
| Simultaneous worker/controller/QEMU/host memory | HOLD |
| Loaded host headroom / output mount identity | HOLD |
| Maximum-envelope runtime | HOLD |
| External scheduler administrator | UNIDENTIFIED |
| Independent 2,400-second watchdog | HOLD |

Next owners:
- **Deployment-system administrator:** identify scheduler owner and provide the sanitized deployed config plus benign cancellation record.
- **Authorized Architecture C runner operator:** provide the capable nonprotected runner and execute the single generated maximum-envelope lifecycle trace.
- **ENG:** independently verify those evidence packages and update the resource/watchdog gates.

No operational action is authorized by this report.


## WRK generated-only controller copy-envelope execution — 2026-12-14

**Result: PASS for the bounded synthetic disk/copy subtest only. Overall V2 resource adequacy remains CONDITIONAL/HOLD.** This is a new generated-only host-side rehearsal, not a Q32 rerun and not a physical V2 fold.

### Execution identity and boundaries

- Host: `rancher-server`, SentinelX `host_1681c0106c31b35e`.
- SentinelX job: `job_d3eabcf43939`; exit 0; duration 67.65 s; completed 2026-12-14 13:44:37 UTC.
- ENG source context: commit `75eb972edade19c3af78cb4b34f5108d70a50b83`.
- Source blobs recorded: S2 controller `816df651d97b6970e8404671680853789be39f3b`; S1 media controller `16c9548bde8e25d43b442fcef47825f8f21a65ff`; fixture generator `023ba05a989af1037c3a761ab6d686ffbab22b61`.
- Reused accepted Q32 identity: `115e3f457c9ec5f92ac71a738c9c1febb62e6054`; Q32 was not repeated.
- Synthetic size-envelope identity: SHA-256 `2a45a7988b234bbedc2a23c1c26e3ce9cfda0787c5d7b887f31b5ae5314079e9`.
- Four opaque generated byte files totalled `19,137,697,920` bytes, matching the conditional Q32 planning-size tuple (replay 3,795,845,120; diagnostics 6,194,041,440; reporting 8,074,069,536; remaining group 1,073,741,824 bytes).

No scientific payload, protected result, registry, approval, precommit, guest launch, SHIFT, TEST or V1 path was accessed. The harness used opaque byte payloads rather than actual serialized JSON and did not invoke the protected controller or worker. It measured the host-side output extraction/two-dictionary comparison/seal-copy resource pattern only. The conditional Q32 planning sizes are not a proven universal V2 maximum.

### Actual measurements

| Phase / metric | Result |
|---|---:|
| Logical output disk capacity | 34,359,738,368 B (32 GiB) |
| ext4 filesystem total | 33,501,757,440 B |
| Synthetic payload written | 19,137,697,920 B |
| Output filesystem available after payload | 14,347,235,328 B |
| Output filesystem free percentage | 41.756% |
| Raw disk host allocation | 19,411,292,160 B |
| Extracted temporary copy allocation | 19,137,720,320 B |
| Seal-staging copy allocation | 19,137,720,320 B |
| Peak root-filesystem consumption during harness | 38,562,574,336 B |
| Controller-copy process VmHWM / ru_maxrss | 38,293,143,552 B |
| First dictionary bytes | 19,137,697,920 B |
| Second dictionary bytes | 19,137,697,920 B |
| Minimum host MemAvailable during harness | 22,573,543,424 B |
| Byte-for-byte reconstruction comparison | PASS |
| Total harness elapsed | 67.559 s |

Phase timings: payload write 20.265 s; extraction copy 14.412 s; first dictionary load 6.622 s; second dictionary load 8.489 s; byte comparison 0.688 s; seal staging 11.251 s.

The SentinelX service cgroup reported `memory.peak=60,581,097,472` B and `memory.max=max`. This is the enclosing SentinelX service cgroup (including file cache and other service processes), not an isolated worker/controller cgroup measurement. It must not be represented as guest worker peak.

### Cleanup verification

A separate read-only cleanup check completed successfully:
- no `/var/tmp/fd001-v2-copy-envelope-*` directories remained;
- no matching mount remained in `/proc/self/mountinfo`;
- zero active libvirt guests;
- root filesystem available returned to `689,279,746,048` B.

### Reconciliation and remaining HOLDs

1. **32-GiB storage:** PASS for this conditional opaque-byte envelope only. It retained 41.756% output filesystem free space, above the 20% reserve requirement. Host extraction and seal copies were measured sequentially as the implementation does; package/ISO staging and a real serialized maximum artifact were not exercised.
2. **Controller memory:** the two opaque dictionaries reached 38.293 GB process RSS. This measures the byte-copy component, not DataFrame, parsing, serialization or real controller reconstruction overhead. It is not a full controller upper bound.
3. **12-GiB / 4-vCPU / 32-GiB effective allocation:** reuse WRK live allocation trial in Issue #10 comment `7700393933`: live paused KVM XML confirmed 4 vCPU, 12,582,912 KiB RAM and 34,359,738,368-byte disk; QEMU VmHWM 12,633,076 KiB; the transient guest and scratch media were removed. This is an allocation PASS only, not loaded worker acceptance.
4. **Combined worker/controller/QEMU/host headroom:** HOLD. The new copy test's minimum MemAvailable was 22,573,543,424 B, but the 12-GiB QEMU allocation trial was separate. Their peaks were not co-timed. The Q32 worker peak (8,026,198,016 B) remains reused evidence from its earlier 8-GiB guest, not a simultaneous V2 measurement.
5. **Full lifecycle runtime:** HOLD. The 67.559-second result is only the synthetic host copy harness; it is not the V2 fold runtime or the internal 1,800-second invocation.
6. **External 2,400-second watchdog:** HOLD. Owner acceptance of the 2,400-second target is recorded, but no deployed scheduler identity/configuration hash or benign cancellation trace is available. The external administrator remains unidentified. Do not infer deployment from the target value or from this harness.

**ENG/WRK disposition: CONDITIONAL/HOLD.** The new evidence closes only the synthetic output-size/copy-path subtest and reinforces the 32-GiB storage reserve for that conditional envelope. It does not establish a source-derived maximum workload, real worker/controller/QEMU co-timed high-water, complete Architecture C lifecycle, or deployed external watchdog. The smallest remaining resource action is one standalone generated-only full-lifecycle harness using the actual pinned worker/controller code and a development-derived bounding fixture, with no registry/precommit or protected data, while sampling guest worker, controller, QEMU and host on one time axis. Reuse the Q32 result and the paused allocation trial; do not rerun Q32.


## Standalone generated-only full-lifecycle harness — implementation committed, execution interrupted

**Disposition: HOLD. No physical lifecycle acceptance receipt was returned.** This section records the implementation and the interrupted attempt without treating a disconnected job as PASS.

### Implementation identity

- ENG branch code/harness head at this report update: `6cec30f87dea4256a833b57349351cdd2f4fc0f8`.
- New standalone host orchestrator: `operational/s2/architecture_c/run_fd001_v2_generated_lifecycle.py`.
- Local staged harness SHA-256: `6b252c1d2dea104d4963edd344b95ab9986aab3371be1f442477de3058d29aab`.
- Guest source export: exactly 45 allowlisted source members cross-checked against GitHub commit `75eb972edade19c3af78cb4b34f5108d70a50b83`; all 45 Git blob identities matched after refreshing the three stale S1/S2 controller/runtime files.
- Source manifest SHA-256 / guest runtime `code`: `ca39ca3e34135821b777127db7e565f1114dfea226e7b1a2f1482132cd797b94`.
- Corrected guest runtime SHA-256: `a03ea49084b56689134a9c5efa2599ff785a4f750900a52dd4bff8a84a2ab764`.
- Platform identity SHA-256: `db89859d00f2bc7b3c02bad17485725f2c406777fbe98ff47f38591788570e7d`.
- The new isolated code-only base is a clone of the prior code-only Architecture C base, with its source tree, manifest and runtime rebound to the exact 45-member source identity above. The prior Q32 run was not repeated and its control/claim/output directories were not opened.

The harness derives a 40-engine × 34-cycle S2-PRED synthetic development fixture from the repository's `tests/test_s2_scope.py::generated_frame` contract, runs the actual predictor/rebuild/OOF verification code in a separate host subprocess, and then orchestrates the physical code-only worker smoke using the pinned `run_s2_trusted.py`, `s2-trusted.service`, and the existing controller/media primitives. The physical worker is telemetry-smoke only; it is not an S2-PRED scientific execution or S2-TEST/SHIFT. The harness explicitly avoids the protected CLI, StageLedger, registry, approvals, precommit, protected payloads and V1.

The physical descriptor is set to 4 vCPU, 12,288 MiB guest RAM, 32 GiB logical output disk and a 2,400-second standalone outer job deadline. The existing pinned controller's own internal command budget remains 1,800 seconds; it was not changed. The 2,400-second one-off harness deadline is not evidence of a deployed external watchdog.

### Prerequisite and read-only prelaunch evidence

- `guestfish` was installed as the missing pinned host utility. Its supermin appliance initially could not read the root-only host kernel image. A temporary read ACL for operator UID 1000 on `/boot/vmlinuz-7.0.0-44-generic` allowed the appliance cache to build; that ACL was removed immediately and a subsequent operator-user guestfish cache-reuse check passed.
- Operator UID/GID 1000:1000, libvirt group access, KVM, QEMU, and the pinned media tools were present.
- The corrected host-side `controller.config` / `verify_code_runtime`, pinned platform, and media inventory all passed. Media inventory contained the five expected fold slots; pending media was empty; fold0 was empty before execution.
- Host prelaunch snapshot: MemAvailable 59,279,108 KiB; root filesystem available 685,844,045,824 B. The only libvirt domain listed was `minikube`, which was shut off. No FD001 thesis guest was active.
- No Q32 rerun, protected data access, registry creation, precommit, SHIFT, TEST, deployment or main merge occurred in the preparatory checks.

### Physical execution attempt — NOT ACCEPTED

- SentinelX job: `job_2fba887b7cb2`.
- Host: `rancher-server`.
- The script job failed after 47 seconds with no stdout, no exit code and no result receipt: `The agent's connection closed while this call was in flight`.
- A subsequent `sentinel_ping` returned `agent_offline`; the host was no longer reachable for inspection.
- A separate read-only watchdog inventory request also lost its host connection before returning results.

The interrupted run may have stopped before launch or may have left an exact generated guest/media grant requiring reconciliation. Do not assume either state. Do not rerun the harness and do not delete, remount, chown, or repair any media until the host is reachable and the exact state is inspected.

### Required recovery sequence — same ENG/WRK owner only

1. Wait for `rancher-server` SentinelX agent connectivity to return.
2. Perform read-only host identity, systemd service, libvirt domain/process, mount and media-pending inspection first.
3. If the exact harness launch is pending, use the committed harness `--cleanup-only` path to reconcile only that recorded scope; verify no active guest, no pending ACL grant and no mount.
4. If and only if the private smoke root is clean and no launch marker exists, rerun the committed harness once with the 2,400-second outer deadline.
5. Collect the worker before/after cgroup telemetry, controller RSS, QEMU RSS samples, host MemAvailable time series, output disk allocation/free/cleanliness and receipt digest.
6. Recheck the deployed external scheduler only from its actual effective configuration and benign cancellation evidence. The administrator remains unidentified; no deployed config or cancellation record was obtained.

**Current ENG/WRK disposition: HOLD.** The harness implementation is committed and prelaunch identity checks passed, but the physical full-lifecycle execution and co-timed measurements are unverified due to host-agent loss. The earlier conditional opaque-byte storage/copy-envelope result and paused guest allocation evidence remain unchanged. Q32 remains reused, not rerun. No next owner has been dispatched.


## Generated-only full-lifecycle execution receipt — PASS (2026-12-14)

**Actual SentinelX execution:** `job_20567451a5ed` on `rancher-server`; status `succeeded`, exit code 0, wall duration 81.37 s; harness-measured lifecycle 78.596892 s. No duplicate execution was started.

### Evidence identity and independent verification

- Evidence manifest committed at `evidence/eng/fd001-v2-generated-lifecycle-2026-12-14.json` (commit `5acbb4a2f2da38192c0a74a275d3a60a03049b5e`).
- Exact harness SHA-256: `6b252c1d2dea104d4963edd34444b95ab9986aab3371be1f442477de3058d29aab`.
- Canonical result and result-file SHA-256: `2b2558fe6a923ba59f501ef44844c2abeced7c025082f1e3cdfd5f642373840f`; file size 595,139 bytes.
- Host telemetry SHA-256: `bf052f4dd61e0839da4e131c0d2c42d66281a779b86947e1a1611ed147c9d66a`; 575,639 bytes, 1,254 samples at 50 ms.
- Fixture identity: `01344c7acf3185efe16a8890578cbdd2abdb475338ac009f838c680f8aff293a`; synthetic-audit S2-PRED development fixture, 40 engines × 34 cycles, 167,920 row bytes, 174,802 output bytes, fit/rebuild equality true.
- Source/code digest `ca39ca3e34135821b777127db7e565f1114dfea226e7b1a2f1482132cd797b94`; runtime `a03ea49084b56689134a9c5efa2599ff785a4f750900a52dd4bff8a84a2ab764`; platform `db89859d00f2bc7b3c02bad17485725f2c406777fbe98ff47f38591788570e7d`.
- Independently recomputed canonical result hash matches both the job summary and stored result file. Host telemetry JSON exactly matches the telemetry embedded in the result. Effective libvirt XML independently parsed as 4 vCPU and 12,582,912 KiB (12 GiB).

### Measured resources

| Measurement | Actual value |
|---|---:|
| Configured VM | 4 vCPU / 12 GiB |
| Worker cgroup peak | 248,872,960 B (237.3 MiB) |
| Worker RSS HWM | 171,372,544 B |
| Controller max RSS | 172,134,400 B |
| QEMU max RSS | 1,137,377,280 B (1.06 GiB) |
| Host minimum MemAvailable | 59,830,263,808 B |
| Host minimum root free space | 685,216,243,712 B |
| Host samples | 1,254 at 50 ms |
| Output logical capacity | 34,359,738,368 B (32 GiB) |
| Output allocated blocks | 275,161,088 B |
| Output free space after run | 33,499,631,616 B |
| Output filesystem | clean |

Worker OOM and OOM-kill counters were both zero. QEMU was observed over 41 samples; controller, QEMU and host measurements were co-timed on the host monotonic clock. Effective domain XML SHA-256: `ebd5f9bd51731de63f539e6f29ba286150bfff81d863f59da2ebcd96aedd21a0`; requested domain XML SHA-256: `7430bef46d1cf39c53f9cf5d6b0902d33f8559426ada0a0ee7786bcf42e4bda8`.

### Cleanup and boundary verification

- Media ACL restoration record present; intent digest `a4cc6913c1c0e4aec6a94e97d6c7907ce0437f13435277a96aa76f6e653f0440`.
- No pending media grants, no active FD001 guest, no remaining QEMU/harness/controller process, and no active FD001 libvirt domain after the run.
- The only remaining libvirt domain was unrelated `minikube`, shut off.
- No Q32 rerun, protected data, registry, precommit, SHIFT, TEST, V1 change, deployment or main merge.

### Acceptance boundary — do not overstate

**PASS:** the exact generated-only full-lifecycle harness completed, its result and telemetry hashes independently validated, the effective 4-vCPU/12-GiB VM booted and ran the pinned generated worker smoke, and a clean 32-GiB logical output filesystem completed create/launch/shutdown/restore/harvest/cleanliness checks.

**Not proven by this run:** the synthetic fixture is not protected empirical fold data and does not establish the peak memory of a future protected empirical fold. The 32-GiB output disk was logically provisioned and clean, but only 275,161,088 bytes were physically allocated; a full 32-GiB physical-fill / maximum temporary-copy stress was not exercised. The worker's service cgroup reports `memory.max=max` and `cpu.max=max 100000`; the enclosing VM was independently verified at 12 GiB / 4 vCPU, but there is no tighter per-service cgroup cap.

### External watchdog — remains HOLD

A fresh read-only host inventory found no FD001-specific external watchdog service, systemd timer, cron entry or cancellation evidence. The host kernel `watchdogd` process is not proof of an independent FD001 watchdog. `atq` was not installed, so at-queue state was not queried. No external watchdog administrator or effective deployed configuration was identified. The harness's 2,400-second outer job deadline and pinned controller's 1,800-second internal ceiling are not substitutes for a separately deployed external watchdog.

**ENG disposition:** generated-only physical lifecycle and the 4-vCPU/12-GiB/32-GiB logical configuration smoke PASS. Peak empirical-fold memory, maximum physical storage/temporary-copy envelope, and independent external watchdog remain bounded HOLDs; no claim of overall resource/watchdog closure is made. Reuse this execution receipt; do not repeat it or rerun Q32 without a specific invalidated dependency.


## Storage-envelope reuse and external watchdog audit — 2026-12-14

### Storage: reuse existing generated-only job; no duplicate run

The minimum additional storage evidence was already produced by SentinelX job `job_d3eabcf43939` and is reused. No storage workload was started in this follow-up.

- Status: succeeded; exit 0; wall duration 67.65 s; harness elapsed 67.559 s.
- Method: generated opaque byte-size replay of output write/extraction, two in-memory dictionaries, byte comparison, seal staging and cleanup. No scientific payload, guest launch, registry or precommit.
- Fixture SHA-256: `2a45a7988b234bbedc2a23c1c26e3ce9cfda0787c5d7b887f31b5ae5314079e9`; source commit `75eb972edade19c3af78cb4b34f5108d70a50b83`; reused Q32 `115e3f457c9ec5f92ac71a738c9c1febb62e6054` without rerun.
- Four generated file sizes sum exactly to 19,137,697,920 B.
- Output logical capacity 34,359,738,368 B; output free after payload 14,347,235,328 B (41.756% of logical capacity), above the 20% reserve threshold.
- Extraction copy 19,137,720,320 B; seal-staging copy 19,137,720,320 B.
- Peak root-filesystem used delta 38,562,574,336 B; peak process RSS 38,293,143,552 B; minimum host MemAvailable 22,573,543,424 B.
- Byte comparison equal. During cleanup, root free space rose from 700,709,838,848 B at staging peak to 719,847,550,976 B; this is approximately 19.14 GB of staging-copy reclamation. The generated output disk image/payload remained allocated; do not claim root free space returned to its pre-run baseline. Output filesystem free after cleanup was 14,364,012,544 B.
- Exact compact notification result was 3,609 bytes; independently recomputed SHA-256 of the notification/canonical JSON: `03ea2c46462ef46c7e4fa1deb61e87af5be3190b982e16edc3830fcbfabaaeb5`.

Evidence manifest: `evidence/eng/fd001-v2-storage-watchdog-2026-12-14.json`; final manifest commit `802dacdc318bd2d5a3cd5dad9a07324f7fc0fdf5`.

**Storage disposition:** conditional PASS for the exact 19,137,697,920-byte generated copy envelope and its measured extraction/staging phases. This does not prove a universal serialized maximum, actual JSON serialization/log overhead, a full 32-GiB physical fill, or protected empirical artifact sizes. Do not upgrade overall storage/resource closure from this conditional result.

### External watchdog: actual local and job-supervisor facts

A new read-only host inspection and the existing job receipt establish:

1. The host's only matching runner/agent unit is `/etc/systemd/system/sentinelx-cloud-core.service`, SHA-256 `27271df3ab7bb29d8897b6695f4c47a01faeb61112db4d3117aa3cc229e2fddb`. It runs as service account `sentinelx`, restarts on failure after 5 seconds, has 90-second start/stop timeouts, `RuntimeMaxUSec=infinity`, `WatchdogUSec=0`, and `KillMode=process`.
2. That unit is the SentinelX host agent, not a per-fold scheduler/watchdog. Its restart policy is agent recovery, not a 2,400-second workload deadline. `KillMode=process` does not provide a child-job cancellation boundary.
3. The actual completed full-lifecycle job `job_20567451a5ed` reports a SentinelX background job timeout ceiling of 3,600 seconds. This is not an independently configured 2,400-second per-fold watchdog. It does not establish whether an upstream shared parent deadline or automatic retry exists.
4. Host inventory found no FD001-specific systemd service/timer or cron entry. Root and iot crontabs are absent. `atq` is not installed, so at-queue state was not checked. The kernel `watchdogd` process is not evidence of an FD001 watchdog.
5. The available SentinelX integration exposes no dedicated job-cancel action; no benign cancellation trace or cancellation receipt exists. No attempt was made to stop/restart the agent or manufacture a local timer test, since that would not prove the actual external scheduler's behavior.
6. The local technical service identity is `sentinelx`; this does not identify a human administrator. The external scheduler administrator remains **UNASSIGNED / NOT IDENTIFIED** in available host and repository evidence.

**Watchdog disposition: HOLD.** No actual deployed per-fold 2,400-second configuration, owner/admin identity, configuration revision/hash, concurrency=1/retry=0 proof, absence of shared 3,600-second parent timeout, or benign cancellation evidence has been established. The local agent unit and its 3,600-second job ceiling are explicitly not accepted as substitutes.

### Follow-up boundaries

- Reuse `job_20567451a5ed` and `job_d3eabcf43939`; no duplicate lifecycle or storage run.
- No Q32 rerun, protected access, registry, precommit, SHIFT, TEST, V1 change, deployment or main merge.
- No host configuration changed; the watchdog inspection was read-only.
- No additional owner dispatched. The next dependency is the actual external runner administrator providing the deployed per-fold scheduler configuration and a benign cancellation record, not another ENG simulation.
