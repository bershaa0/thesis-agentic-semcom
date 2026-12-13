# ENG — FD001 V2 read-only host recovery verification

**Overall disposition: HOLD.** SentinelX connectivity and host baseline inspection succeeded. The server is online and has substantial idle host memory and root-filesystem capacity. However, the FD001 guest is not present/running, the expected output mount is absent, the S2 worker service is not installed, and the external per-fold watchdog configuration/enforcement remains unverified. No scientific workload was started.

## 1. Identity and method

- Repository: `bershaa0/thesis-agentic-semcom`
- Branch: `eng/fd001-v2-resource-adequacy`
- Branch parent before this update: `00633931e2cbff3648bdd4acc4f952ac0e972518`
- Host: `rancher-server`
- SentinelX host: `host_1681c0106c31b35e`
- Agent: `0.23.60`
- Connectivity: `operational=true`; connected at `2026-12-13T16:43:51.574918Z`
- Host snapshot: `2026-12-13T16:53:31Z`
- One connectivity/status check and one sudo read-only bash inspection; inspection return code 0, 1.71 s.
- No reconnect/re-enrollment, configuration change, VM start, workload execution or protected data read.

Detailed sanitized evidence package: `handoffs/evidence/FD001_V2_host_recovery_20261213.md`.

## 2. Host resources

Observed `/proc/meminfo`:
- MemTotal: **64,978,284 kB** (61.97 GiB)
- MemAvailable: **59,612,028 kB** (56.85 GiB)
- MemFree: **58,211,708 kB** (55.52 GiB)
- Used (from `free -b`): **5,495,046,144 bytes** (5.12 GiB; approximately 8.3% of total)
- Swap: **0**
- Available memory at snapshot: **92%** of total, approximately.

This is idle point-in-time availability. There is no configured/verified host reserve policy and no simultaneous 12-GiB guest + QEMU + controller measurement. Thus host reserve adequacy is **NOT VERIFIED**, not PASS. A simple subtraction from the guest request would not establish a safe reserve.

Memory PSI: some/full avg10, avg60 and avg300 all **0.00**; cumulative totals 108 and 21 respectively. `/proc/vmstat` reports `oom_kill=0`, swap-in/out=0, allocstall counters=0, direct/kswapd scan and steal counters=0. Current-boot kernel journal search found no matching OOM/kill/memory-pressure lines. These are point-in-time/current-boot observations, not proof that no historical OOM occurred outside the current boot.

## 3. Effective guest allocation and inventory

`virsh list --all` found one defined domain: `minikube`, state **shut off**. Active guest count: **0**.

Its persistent XML says:
- vCPU: **4**
- memory: **16,777,216 KiB (16 GiB)**
- currentMemory: **16,777,216 KiB (16 GiB)**

This is not an FD001-named domain and is shut off. No FD001 guest/domain XML or effective 4-vCPU/12-GiB allocation was available. The 16-GiB minikube descriptor must not be misrepresented as the FD001 allocation.

**FD001 effective guest allocation: NOT VERIFIED.** No active guest resource contention was observed, but there was no running workload to qualify contention under load.

## 4. Disk and staging

| Path | Observed filesystem | Total bytes | Available bytes | Finding |
|---|---|---:|---:|---|
| `/` | ext4, /dev/nvme0n1p2 | 982,240,026,624 | 689,350,696,960 | Root volume |
| `/tmp` | same root ext4 | same | same | Not separate |
| `/var/tmp` | same root ext4 | same | same | Not separate |
| `/home/iot` | same root ext4 | same | same | Not separate |
| `/run` | tmpfs | 6,653,779,968 | 6,650,638,336 | Small tmpfs |
| `/run/s1/output` | absent | — | — | Expected output mount absent |
| `/dev/shm` | tmpfs | 31 GiB reported | 31 GiB reported | Capacity reported by findmnt |
| `/run/qemu` | tmpfs | 31 GiB reported | 31 GiB reported | Capacity reported by findmnt |

The large root free-space figure does not verify the required dedicated 32-GiB output allocation, media/evidence separation or phase peak. The output filesystem is **NOT VERIFIED**. Staging capacity is **PARTIAL**: shared root and tmpfs capacities observed, but no configured S2 staging mount or output mount is present.

## 5. Worker, controller and QEMU

- No `qemu-system` process was present.
- No `s2_trusted_controller` process was present.
- No `run_s2_trusted` worker process was present.
- `s2-trusted.service`: `LoadState=not-found`, `ActiveState=inactive`; no installed unit file.
- `systemctl show` reports `MemoryHigh=infinity` and `MemoryMax=infinity` for the not-found S2 unit query; no effective worker cgroup was available.
- No S2 worker cgroup directory or process memory high-water/current values were available.
- Host cgroup v2 root memory.max/current/peak/events files were unavailable in the inspected namespace.

The repository worker service template blob `10ebade04e345c566847e34d0029623d9ac88b11` enables memory accounting but does not set a MemoryMax. That is source configuration, not deployed enforcement. The host inspection confirms the S2 service is not installed. Controller/QEMU memory limits and current/high-water usage are **NOT VERIFIED**.

## 6. OOM and pressure

- Current `oom_kill=0`.
- Current-boot kernel journal search: no matching OOM kill or memory-pressure lines.
- Memory PSI averages: 0.00 across 10/60/300-second windows.
- No S2 worker cgroup events available.

Host idle pressure indicators: **PASS for this snapshot only**. Workload OOM/limit acceptance: **NOT VERIFIED**.

## 7. External watchdog

Read-only service/cron and filename discovery found no actual FD001 external runner/watchdog unit or timer, no runner config, and no benign cancellation record in the inspected permitted service/cron locations. The S2 worker service is not installed.

Therefore the following remain **NOT VERIFIED**:
- independent 2,400-second watchdog for each physical fold;
- concurrency=1;
- retry=0;
- absence of a shared 3,600-second parent timeout;
- deployed configuration provenance/hash;
- actual enforcement and timeout/cancellation evidence.

No candidate filename hits in historical/protected project directories were opened. No V1/protected scientific payloads or outcomes were read. Do not treat the repository worker service or GitHub Actions timeout as external watchdog proof.

## 8. Source and evidence identities

Repository source baseline: `b07f3da064f114f8b09da0388d09088e7c3a1ced`.

- Controller source blob: `816df651d97b6970e8404671680853789be39f3b`
- Worker source blob: `e00a7190ab315d3f7aba7d337df4b26bbcdb9b1b`
- Worker service template blob: `10ebade04e345c566847e34d0029623d9ac88b11`
- Prior read-only reconnection helper blob: `722a8a6f7fcf43fcde7d56b712f423780709af66`
- Detailed evidence file Git blob SHA: `ef47df1f3022482420d8a53dd4f63a1669a41cb2` (Git blob SHA).
- Evidence identity: Git blob SHA `ef47df1f3022482420d8a53dd4f63a1669a41cb2` (content-addressed Git object). No separate SHA-256 claim is made.

The detailed evidence file preserves the timestamp, exact raw values and source identities. It intentionally excludes paths from protected/historical directories surfaced by filename-only discovery.

## 9. Requirement disposition

| Requirement | Disposition | Reason |
|---|---|---|
| SentinelX connectivity | **PASS** | Existing host operational; one status check |
| Host RAM and point-in-time availability | **PASS** | Raw /proc values captured |
| Host reserve under target workload | **NOT VERIFIED** | No concurrent workload or reserve policy |
| FD001 effective guest 4 vCPU / 12 GiB | **NOT VERIFIED** | No FD001 domain; only unrelated shut-off minikube |
| Active guest count | **PASS** | Zero active libvirt guests |
| Dedicated 32-GiB output allocation | **NOT VERIFIED** | `/run/s1/output` absent |
| Temp/staging filesystem metadata | **PARTIAL** | Root/tmpfs measured; no dedicated S2 staging |
| Worker/controller/QEMU current and peak memory | **NOT VERIFIED** | No processes/service/cgroups |
| Deployed worker memory limit | **NOT VERIFIED** | Service not installed; source has no MemoryMax |
| Current host OOM/pressure indicators | **PASS (snapshot only)** | No current OOM/pressure evidence |
| Workload OOM/limit behavior | **NOT VERIFIED** | No workload run |
| External per-fold 2,400-s watchdog | **NOT VERIFIED** | No actual config/provenance |
| Concurrency=1, retry=0, no shared 3,600-s parent | **NOT VERIFIED** | Scheduler configuration unavailable |
| Benign timeout/cancellation proof | **NOT VERIFIED** | No record found |
| **Overall ENG resource/watchdog closure** | **HOLD** | Physical allocation, workload memory, output volume and watchdog remain unverified |

## 10. Minimum next actions

1. Have the deployment administrator identify the actual FD001 domain and intended output/staging mountpoints; then perform read-only XML and filesystem readback. Do not start a guest.
2. Have the service owner provide the deployed S2 worker/controller service units and effective cgroup configuration. Resolve why `s2-trusted.service` is absent before any workload authorization.
3. Have the external scheduler owner provide the actual runner configuration, deployed revision/hash, per-fold job records and benign cancellation evidence. Prove 2,400 seconds per fold, concurrency=1, retry=0, and no shared 3,600-second parent timeout.
4. Only after a separately approved nonprotected generated-only workload is authorized, measure simultaneous worker/controller/QEMU memory and OOM counters. This read-only task did not perform that measurement.

No Q32 repetition, protected access, V1 mutation, registry, deployment, SHIFT, TEST, scientific execution or main merge occurred.
