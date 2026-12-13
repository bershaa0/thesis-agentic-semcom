# FD001 V2 — Read-only host recovery evidence

Schema: fd001-v2-host-recovery-evidence-v1

## Collection identity

- Hostname: rancher-server
- SentinelX host ID: host_1681c0106c31b35e
- Agent: 0.23.60
- Connectivity check: successful; operational=true; connected_at=2026-12-13T16:43:51.574918Z
- Host inspection timestamp: 2026-12-13T16:53:31Z
- Command: one SentinelX one-off bash script, invoked as sudo bash; return code 0; duration 1.71 s.
- Scope: read-only host/process/libvirt/filesystem/cgroup/journal/config metadata. No workload, VM, service, configuration or watchdog was started or modified.

## Raw observed values

### Host identity and memory

```text
hostname=rancher-server
Linux rancher-server 6.11.0-26-generic #26~24.04.1-Ubuntu SMP PREEMPT_DYNAMIC Thu Apr 17 19:20:47 UTC 2 x86_64
MemTotal:       64978284 kB
MemFree:        58211708 kB
MemAvailable:   59612028 kB
Buffers:          101052 kB
Cached:          1888812 kB
SwapTotal:             0 kB
SwapFree:              0 kB
free -b:
Mem total 66537762816; used 5495046144; free 59608788992;
shared 39690240; buff/cache 2139283456; available 61042716672
Swap total=0 used=0 free=0
```

Conversions: MemTotal=66,539,810,816 bytes (61.97 GiB); MemAvailable=61,043,740,672 bytes (56.85 GiB); MemFree=59,608,? bytes (the exact raw kB value above is authoritative).

### Memory pressure and OOM

```text
/proc/pressure/memory:
some avg10=0.00 avg60=0.00 avg300=0.00 total=108
full avg10=0.00 avg60=0.00 avg300=0.00 total=21

/proc/vmstat:
pswpin=0
pswpout=0
allocstall_dma=0
allocstall_dma32=0
allocstall_normal=0
allocstall_movable=0
allocstall_device=0
pgmajfault=5513
pgsteal_kswapd=0
pgsteal_direct=0
pgsteal_khugepaged=0
pgscan_kswapd=0
pgscan_direct=0
pgscan_khugepaged=0
pgscan_direct_throttle=0
pgscan_anon=0
pgscan_file=0
pgsteal_anon=0
pgsteal_file=0
oom_kill=0
```

The host uses cgroup v2. Root cgroup memory.max/current/peak/events files were unavailable; memory.pressure was readable and matched the PSI values above. Kernel journal search for OOM/kill/memory-pressure messages returned no matching lines for the current boot.

### Libvirt inventory

```text
virsh list --all:
Id   Name       State
-    minikube   shut off

Domain minikube:
State=shut off
CPU(s)=4
Max memory=16777216 KiB
Used memory=16777216 KiB
Autostart=disable

Live/persistent XML readback:
<memory unit='KiB'>16777216</memory>
<currentMemory unit='KiB'>16777216</currentMemory>
<vcpu placement='static'>4</vcpu>
```

This is the only listed libvirt domain. It is named minikube, not FD001, and is shut off. Active guest count=0. Its persistent XML is not evidence of an allocated/running FD001 guest.

No qemu-system process, S2 controller process or S2 worker process was present in the process snapshot. Two libvirtd processes were present (RSS 35,276 KiB and 20,788 KiB).

### S2 service and cgroup status

```text
systemctl show s2-trusted.service:
Restart=no
CPUAccounting=yes
MemoryAccounting=yes
MemoryHigh=infinity
MemoryMax=infinity
LoadState=not-found
ActiveState=inactive
SubState=dead
No files found for s2-trusted.service.

systemctl show s1-worker.service:
LoadState=not-found
MemoryAccounting=yes
MemoryHigh=infinity
MemoryMax=infinity
```

No S2 worker service cgroup directory was present. No worker/controller/QEMU workload process or per-process cgroup memory limit/current/peak could be observed. The host cgroup root did not expose memory.max/current/peak/events in the inspected namespace.

The repository worker unit source blob is separately identified as 10ebade04e345c566847e34d0029623d9ac88b11. It enables MemoryAccounting but contains no MemoryMax. The host inspection establishes that this unit is not installed as s2-trusted.service at collection time.

### Filesystem observations

```text
/ on /dev/nvme0n1p2 ext4:
1B-blocks=982240026624
Used=242918813696
Available=689350696960
Use%=27%

/run tmpfs:
1B-blocks=6653779968
Used=3141632
Available=6650638336
Use%=1%

/tmp and /var/tmp resolve to / on /dev/nvme0n1p2 ext4.
/home/iot resolves to / on /dev/nvme0n1p2 ext4.
/var/lib/libvirt and /var/lib/libvirt/images resolve to / on /dev/nvme0n1p2 ext4.
/run/s1/output: MISSING.

findmnt also reported /dev/shm tmpfs total 31G and /run/qemu tmpfs total 31G.
```

There is no mounted FD001 output filesystem at /run/s1/output. The root filesystem has 689,350,696,960 bytes available; this is not an output-volume allocation or a qualified media/evidence split. /run has 6,650,638,336 bytes available. /tmp and /var/tmp share root storage rather than independent staging volumes.

### External runner/watchdog discovery

Read-only filename discovery was performed under system service/cron locations and /home/iot. No FD001/fold/watchdog/runner-specific systemd unit or timer, cron entry, or external runner configuration file was identified in the permitted inspection. No benign timeout/cancellation record was located in those service/cron locations.

The filename search under /home/iot produced hits in project and historical fold directories. Their contents were not opened; protected scientific, V1 and outcome data were not read. No conclusion is made about files in those excluded locations.

The systemd service inventory did not show an FD001 runner/watchdog unit. The S2 guest worker service was not installed. No external scheduler provenance, deployed configuration hash, per-fold 2400-second enforcement, concurrency=1, retry=0, or parent-timeout behavior could be verified.

## Source identities reviewed (Git blob SHA)

- Repository: bershaa0/thesis-agentic-semcom
- Branch at collection: eng/fd001-v2-resource-adequacy
- Source baseline: b07f3da064f114f8b09da0388d09088e7c3a1ced
- Controller: tools/s2_trusted_controller.py — 816df651d97b6970e8404671680853789be39f3b
- Worker: tools/run_s2_trusted.py — e00a7190ab315d3f7aba7d337df4b26bbcdb9b1b
- Worker service template: operational/s2/architecture_c/s2-trusted.service — 10ebade04e345c566847e34d0029623d9ac88b11
- Prior ENG reconnection helper: tools/fd001_v2_readonly_host_reconnect.sh — 722a8a6f7fcf43fcde7d56b712f423780709af66

## Limitations

This snapshot is a point-in-time host inspection, not a workload measurement. No target guest was running; no FD001 output filesystem was mounted; no worker/controller/QEMU process was active. Host memory available now cannot be treated as simultaneous workload reserve. No external watchdog configuration or benign cancellation proof was found in the inspected permitted locations. No scientific workload was executed.
