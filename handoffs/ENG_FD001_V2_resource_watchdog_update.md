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
