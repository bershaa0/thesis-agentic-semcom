# ENG — FD001 V2 independent resource and external runner update

**Disposition: HOLD.** This is a separate resource/operational assessment from the PR #11 code review. No Q32 rerun, protected access, VM/service start, mount/configuration change, deployment, scientific workload, registry, SHIFT or TEST occurred.

## 1. Current read-only host snapshot

Host: `rancher-server`; SentinelX ID `host_1681c0106c31b35e`. Agent online and operational. Snapshot time: **2026-12-14T10:05:43Z**.

- Libvirt inventory: only `minikube`; no FD001 Architecture C domain.
- Memory: MemTotal 64,978,288 kB; MemAvailable 59,477,492 kB (approximately 56.72 GiB available at this idle snapshot); no swap.
- Root filesystem: 982,240,026,624 bytes total; 689,356,619,776 bytes available (approximately 642 GiB).
- No FD001-specific runner/watchdog unit or timer was found in the filtered systemd inventory.
- Root and `iot` crontabs: no installed crontab.
- The host has MicroStack Cinder/Nova scheduler units; Cinder was active and Nova was failed in this snapshot. These are infrastructure schedulers and there is no evidence they own FD001 fold execution. Do not assign them as the FD001 scheduler.
- No QEMU FD001 process or S2 controller/worker process appeared in the filtered process inventory.

This is an idle host capacity snapshot, not an admission guarantee or simultaneous workload peak. The filesystem sample is for the general root filesystem; it does not identify the intended output/evidence mount device.

## 2. Output mount and effective allocation

The accepted Architecture C source contract defines guest-internal:
- `/run/s1/input` — ISO9660 read-only, label `S1_RESERVE`;
- `/run/s1/output` — ext4 read/write, label `S1_OUTPUT`.

The V2 controller's concrete output disk path is descriptor-derived. No approved nonprotected V2 fold descriptor (study/run/UUID/media paths) is available in the handoff. The host still exposes no matching FD001 domain. Therefore:
- exact intended host backing-file/mount identity: NOT ESTABLISHED;
- guest mount source, label, filesystem and free bytes: NOT OBSERVED;
- effective libvirt vCPU/RAM/currentMemory and actual guest allocation: NOT OBSERVED.

Do not mistake the absence of guest-internal `/run/s1/*` mounts in the host namespace for evidence that the guest image lacks them. The earlier identity reconciliation remains applicable.

## 3. Reused accepted Q32 evidence — no rerun

The accepted Q32 record remains one generated physical fold:
- scientific artifacts: 4,916,844,824 bytes;
- conditional exact-stimulus artifact envelope: 19,137,697,920 bytes;
- 32-GiB output capacity; 25.6-GiB 20%-reserve threshold: 27,487,790,694 bytes;
- worker cgroup peak: 8,026,198,016 bytes;
- guest MemTotal: 8,327,053,312 bytes;
- sampled QEMU maximum RSS: 8,584,511,488 bytes;
- zero worker OOM events.

These are retained Q32 observations, not a five-fold/general maximum. The envelope is conditional on its synthetic stimulus. No phase-by-phase package/ISO, output, extraction, reconstruction, staging/seal and cleanup filesystem high-water trace exists. The controller's original and reconstructed output dictionaries coexist; at the conditional envelope their two serialized sizes alone total 38,275,395,840 bytes before other memory consumers. That is arithmetic, not measured RSS.

The current idle host snapshot does not close these gaps. Controller RSS/cgroup peak, QEMU host cgroup peak, simultaneous host pressure, OOM/limit counters under maximum-envelope reconstruction, and concurrent workload high-water remain unavailable.

**Storage: CONDITIONAL / HOLD. Memory: HOLD. Effective allocation: HOLD.**

Minimum next evidence is one separately authorized nonprotected maximum-envelope development/generated fixture trace, source/fixture-hash bound, capturing phase disk high-water and simultaneous worker/controller/QEMU/host memory telemetry. It must not be a Q32 rerun or protected scientific workload.

## 4. External scheduler/watchdog owner

The inspected repository tree contains no FD001 external scheduler configuration. The PR's GitHub Actions workflow is only the generated-only verification workflow, with a 20-minute job timeout; it is not the physical per-fold runner.

The host snapshot found no FD001-specific systemd unit/timer and no root/iot crontab. MicroStack scheduler services are unrelated absent contrary evidence. The actual external scheduler owner and deployed configuration identity remain **UNIDENTIFIED**.

Consequently, no actual configuration hash or evidence establishes:
- independent 2,400-second timeout for each fold;
- sequential concurrency=1;
- retry=0;
- absence of a shared 3,600-second parent deadline;
- a benign 2,400-second cancellation event.

Do not infer any of these from the internal 1,800-second invocation ceiling, `Restart=no`, or the GitHub Actions verification workflow.

Minimum next action: deployment administrator names the actual external scheduler operator and supplies the deployed configuration/identity (or an authorized sanitized read-only export) and a benign per-fold cancellation record. ENG can then inspect the exact 2,400/1/0/3600 semantics and bind the result to the config hash.

## 5. Separate disposition

| Gate | Current result |
|---|---|
| PR #11 path-guard source logic, open-event scope | No direct matching defect identified |
| PR #11 complementary symlink regression | Missing — material test gap |
| FD001 output mount identity | HOLD — descriptor absent |
| Effective guest allocation | HOLD — no domain |
| Maximum-envelope storage | CONDITIONAL/HOLD — Q32 only |
| Simultaneous worker/controller/QEMU/host memory | HOLD — no maximum-envelope trace |
| External runner owner/config | UNIDENTIFIED |
| Independent 2,400-second watchdog | HOLD — no deployed config/cancellation evidence |

No operational action is authorized by this report.
