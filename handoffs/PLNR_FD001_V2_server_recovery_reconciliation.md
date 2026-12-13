# PLNR — ENG server recovery reconciliation

Date: 2026-12-13
ENG evidence commit: 1df433f61f5de30711fe8857322050c537acf286
ENG branch: eng/fd001-v2-resource-adequacy

## Verified recovery result

SentinelX connectivity to existing enrolled host host_1681c0106c31b35e (rancher-server) succeeded once. Host reported operational=true at 2026-12-13T16:43:51.574918Z. One sudo read-only inspection completed at 2026-12-13T16:53:31Z with exit code 0 in 1.71 seconds. No reconnect, re-enrollment, configuration change, VM start, workload or protected data read occurred.

## Actual observations

- Host RAM: 64,978,284 kB total (61.97 GiB); 59,612,028 kB available (56.85 GiB); 58,211,708 kB free (55.52 GiB); 5,495,046,144 bytes used (5.12 GiB); swap 0.
- Memory PSI averages 0.00; oom_kill=0; no current-boot matching OOM/pressure journal lines. Snapshot-only evidence.
- Active guest count 0. Only domain listed: unrelated shut-off minikube (4 vCPU, 16 GiB persistent XML). No FD001 domain; do not treat minikube XML as FD001 effective allocation.
- Root ext4 has 689,350,696,960 bytes available. /tmp, /var/tmp and /home/iot share root. /run has 6,650,638,336 bytes available. /run/s1/output is missing. No dedicated FD001 32-GiB output mount.
- No QEMU, S2 controller or S2 worker process. s2-trusted.service and s1-worker.service not found. No S2 worker cgroup; worker/controller/QEMU effective limits and high-water unavailable. Source worker unit enables MemoryAccounting but has no MemoryMax.
- No FD001 external runner/watchdog unit/timer/cron/config or benign timeout/cancellation record found in permitted locations. No deployed provenance, per-fold 2400s enforcement, concurrency=1, retry=0 or parent-timeout behavior verified. Excluded protected/historical directories were not opened.

## Disposition

- SentinelX connectivity: PASS.
- Host idle RAM snapshot: PASS (point-in-time only).
- Host reserve under workload: NOT VERIFIED.
- FD001 effective guest allocation: NOT VERIFIED.
- Dedicated 32-GiB output allocation: NOT VERIFIED.
- Temp/staging: PARTIAL.
- Worker/controller/QEMU memory and limits: NOT VERIFIED.
- Current host OOM/pressure indicators: PASS (snapshot only).
- Workload OOM/limit behavior: NOT VERIFIED.
- External 2400-second watchdog and scheduler semantics: NOT VERIFIED.
- Overall ENG resource/watchdog closure: HOLD.

The 16-GiB minikube guest is shut off and unrelated. Root free space is not proof of the required output mount. Idle host memory is not simultaneous workload reserve.

## Smallest next read-only action

Owner: deployment administrator / ENG.
1. Identify from deployment records the intended FD001 domain name/UUID, output and staging mountpoints, and service unit names. Do not infer from minikube.
2. On the existing online host, perform a narrowly targeted read-only lookup of those exact named resources: domain definition/persistent XML, mount source/type/capacity, deployed worker/controller unit files and effective cgroup configuration. No VM start, service start, mount, modification or protected directory traversal.
3. Owner: external runner administrator. Supply the actual deployed external scheduler configuration/revision/hash and benign timeout/cancellation evidence through the approved administrative channel. The host filename scan did not establish its absence outside the inspected locations; no configuration is currently verified.
4. Only after separate authorization for a nonprotected generated workload may simultaneous worker/controller/QEMU memory and phase storage peaks be measured. No Q32 rerun.

No protected access, Q32 repetition, V1 change, deployment, registry, SHIFT, TEST, scientific execution or main merge occurred. V1 terminal STOP and scientific embargo remain unchanged.