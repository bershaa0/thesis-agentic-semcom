# ENG — Minimum V2 resource closure update

**Disposition: HOLD.** No representative maximum-envelope fixture was run because the only available nonprotected execution environment is materially below the required storage and memory envelope. No physical host retry was attempted. This update records the measured runner limitation, repository/deployment-record search, and the minimum read-only reconnection procedure.

## 1. Identity

- Repository: `bershaa0/thesis-agentic-semcom`
- Branch: `eng/fd001-v2-resource-adequacy`
- Starting commit: `b07f3da064f114f8b09da0388d09088e7c3a1ced`
- Reviewed source commit: same starting commit.
- Controller source blob: `tools/s2_trusted_controller.py` — `816df651d97b6970e8404671680853789be39f3b`
- Worker source blob: `tools/run_s2_trusted.py` — `e00a7190ab315d3f7aba7d337df4b26bbcdb9b1b`
- Worker service blob: `operational/s2/architecture_c/s2-trusted.service` — `10ebade04e345c566847e34d0029623d9ac88b11`
- Resource assessment blob: `handoffs/ENG_FD001_V2_resource_adequacy.md` — `096a67494ae81599b2bad77eb109636fce61a6e7`
- Read-only reconnection script blob: `tools/fd001_v2_readonly_host_reconnect.sh` — `722a8a6f7fcf43fcde7d56b712f423780709af66`

## 2. Available runner measurement — actual, nonrepresentative

Measured in the available isolated Linux execution container, not on `rancher-server`:

| Measurement | Observed |
|---|---:|
| Filesystem total bytes | 33,770,192,896 |
| Filesystem available bytes | 32,029,917,760 |
| Filesystem used bytes | 5,488,640 |
| Filesystem type | overlay |
| Host-visible MemTotal | 6,236,819,456 bytes (6,090,644 KiB) |
| Host-visible MemAvailable | 5,041,397,760 bytes (4,919,848 KiB) |
| Container cgroup memory.max | 4,294,967,296 bytes (4 GiB) |
| Container cgroup memory.current | 517,734,400 bytes |
| Container cgroup memory.peak at snapshot | 553,226,240 bytes |
| Container cgroup memory.events | low=0, high=0, max=0, oom=0, oom_kill=0, oom_group_kill=0 |
| Container cgroup cpu.max | 400000 100000 (4 CPU quota) |

The overlay filesystem total is below the requested 32-GiB output capacity (34,359,738,368 bytes). The container cgroup memory limit is 4 GiB, below the 12-GiB guest allocation, and the host-visible RAM is also below 12 GiB. Consequently this runner cannot hold the target output disk, satisfy deployment admission headroom, or exercise the target guest memory envelope.

No maximum-envelope generated fixture was created or executed. No phase-by-phase download/extraction/reconstruction/staging/sealing/cleanup disk trace, worker high-water, controller high-water or target-workload OOM result is claimed. The memory counters above describe only the idle execution container at inspection time, not an S2 workload. There is therefore no fixture hash: no workload fixture was run. The environment snapshot is bound to the exact repository/source/script identities listed in §1. The script blob SHA is a Git object identity, not represented as a SHA-256 digest.

**Runner representativeness: FAIL.** Running a smaller or sparse-file fixture here would not answer the requested maximum-envelope question and was intentionally not substituted.

## 3. Source/fixture binding

The exact controller, worker and service blobs are recorded in §1. The attempted measurement did not execute those sources, so no false claim is made that their hashes bind a workload result. The host reconnection script is a read-only diagnostic; it does not invoke the worker, prepare packages, launch guests, modify files, or enter protected directories.

The previously accepted Q32 observations remain reused by reference only. Q32 was not repeated.

## 4. Runner/watchdog configuration search

Inspected the complete recursive repository tree at the starting commit and the retained Q32 procedure branch tree. No external fold-runner, scheduler, watchdog, timer, or deployment-runner configuration file was found.

Inspected:
- `operational/s2/architecture_c/README.md`: operational procedure and resource requirements, not an external runner configuration.
- `operational/s2/architecture_c/s2-trusted.service`: guest worker unit; `Restart=no`, CPU and memory accounting enabled. It is not the external per-fold scheduler.
- `handoffs/ENG_FD001_V2_resource_adequacy.md`: explicitly records that the external runner configuration was unavailable.
- The retained Q32 procedure and deployment-oriented repository paths: they document the 2,400-second per-fold watchdog requirement, but do not supply a live configuration, config hash, job record or benign cancellation result.
- GitHub Actions: the only located workflow is the generated-only checks workflow with a 20-minute job timeout. It is not accepted as the physical runner or as evidence for the 2,400-second watchdog.

No deployment-record store or external scheduler inventory is connected/readable from this session. Thus the defensible conclusion is: **no actual external runner configuration is present in the inspected repository/deployment records available here**. This does not prove that no configuration exists on the offline host.

### Accountable owner

No named accountable owner for the external scheduler/watchdog is established in the inspected repository. The accountable role must be the administrator/system owner who controls the `rancher-server` deployment host and its external job scheduler, including its configuration and cancellation logs. The researcher/system owner must assign a named individual and obtain that person's attestation. Do not assign accountability to the guest worker service or GitHub Actions. Until named, owner accountability is OPEN.

## 5. Minimum read-only host reconnection procedure

Added `tools/fd001_v2_readonly_host_reconnect.sh` (blob above). It gathers:
- live libvirt domain inventory, state, XML vCPU, memory/currentMemory and block-device capacity;
- host MemTotal/MemAvailable and QEMU process RSS;
- controller process RSS;
- worker and QEMU cgroup current/peak/max/events where readable;
- output filesystem identity/capacity/free space using a caller-supplied mount path;
- exact external runner config SHA-256 and relevant timeout/concurrency/retry/fold lines when the owner supplies the exact config path;
- benign cancellation record hash and contents when supplied;
- matching S2/FD001/fold/watchdog/runner systemd/cron service candidates.

The script is read-only. It does not open protected files, create/cancel jobs, launch or stop guests, change service state, or run a timeout test. The supplied output mount path is used only for filesystem metadata. Run only after host reconnection and authorized operator review:

```bash
V2_OUTPUT_FS='<approved output filesystem mountpoint>' \
V2_EXTERNAL_RUNNER_CONFIG='<actual external runner config path>' \
V2_WATCHDOG_CANCEL_RECORD='<existing benign cancellation record path>' \
bash tools/fd001_v2_readonly_host_reconnect.sh
```

If the external runner config or cancellation record does not exist, the script reports it as unavailable; it does not fabricate either. The actual config hash and benign per-fold 2,400-second cancellation evidence remain separate acceptance requirements.

## 6. Minimum remaining closure

1. **Nonprotected maximum-envelope runner:** provide an available runner with at least the 32-GiB output capacity plus controller/media/evidence headroom, and host RAM sufficient for a 12-GiB guest plus measured QEMU/controller reserve. Run one generated-only fixture; bind every phase trace and memory sample to the exact source and fixture SHA-256.
2. **Host reconnection:** execute the read-only script on `rancher-server`; verify live domain allocation, output filesystem free capacity, worker/controller/QEMU memory, host reserve and active guest inventory.
3. **External watchdog:** the named host/scheduler administrator supplies the actual runner config and SHA-256, proves one fold per independent 2,400-second job, concurrency=1, retry=0, and absence of a shared 3,600-second parent timeout; retain an existing benign cancellation record or conduct a separately approved benign test. Do not substitute GitHub Actions' 20-minute timeout or the internal 1,800-second deadline.

## 7. Final disposition

| Gate | Result |
|---|---|
| Available runner capability snapshot | Measured |
| Maximum-envelope phase storage trace | NOT RUN — runner undersized |
| Worker/controller workload high-water | NOT RUN |
| Host memory pressure under target workload | NOT RUN |
| Effective physical allocation | HOLD |
| Live host headroom and active guest inventory | HOLD — host offline |
| External runner configuration/hash | NOT FOUND in inspected repository records; host records unavailable |
| Named accountable watchdog owner | OPEN |
| Benign per-fold 2,400-second cancellation evidence | NOT AVAILABLE |
| **Overall V2 resource/watchdog acceptance** | **HOLD** |

No protected access, Q32 rerun, registry, deployment, SHIFT, TEST, V1 change or main merge was performed.
