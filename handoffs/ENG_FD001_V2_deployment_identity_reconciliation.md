# ENG — FD001 V2 deployment identity and mount reconciliation

**Disposition: PARTIAL / HOLD.** The nonprotected source records define the Architecture C identity pattern and guest-side mount/service contract, but do not publish one fixed FD001 domain UUID. A targeted live host readback found no domain matching the implementation's domain-name prefix. No guest exists to inspect for its internal mounts or worker unit. The prior host-level checks for guest mountpoints and guest systemd service were not correctly scoped; their absence on the host must not be interpreted as proof that the guest image lacks them.

## 1. Exact source-derived intended identity

Repository: `bershaa0/thesis-agentic-semcom`.

Branch: `eng/fd001-v2-resource-adequacy`.

Prior host recovery report: `1df433f61f5de30711fe8857322050c537acf286`.

Nonprotected deployment and implementation sources reviewed at `b07f3da064f114f8b09da0388d09088e7c3a1ced`:

| Source | Blob SHA | What it establishes |
|---|---|---|
| `handoffs/PLNR_FD001_V2_authority_preparation.md` | `ee0b6942477001a994b2d03117bf94c8cb2ea815` | Fixed V2 control root `/home/iot/thesis-s2-c-protected-v2`; root-owned decision store `/etc/thesis-s2-protected-v2`. This is authority/control metadata, not a guest descriptor. |
| `operational/s2/architecture_c/README.md` | `4b497484853b413bf137c1c685540da8457c2f00` | S2 guest build, intended guest-side layout and worker service; one stage guest at a time. |
| `tools/s2_trusted_controller.py` | `816df651d97b6970e8404671680853789be39f3b` | Descriptor construction and resource identity. Domain name is `s1c-{study}-{run}`; descriptor carries its own UUID. |
| `tools/s1_trusted_controller.py` | `16c9548bde8e25d43b442fcef47825f8f21a65ff` | Fold media path derivation and Architecture C domain template binding. |
| `operational/s1/architecture_c/domain.xml` | `828818cb7640a006790b011282846fd55dbdb902` | Domain XML is rendered from descriptor fields `name`, `uuid`, `memory`, vCPU and disk paths; it is a template, not a concrete domain identity. |
| `operational/s2/architecture_c/s2-trusted.service` | `10ebade04e345c566847e34d0029623d9ac88b11` | Fixed worker service installed inside the S2 guest image. |
| `operational/s2/architecture_c/build_guest_base.sh` | `1b761a6eb8eac0a9454229643c1ebd287b2f6faa` | Guest builder creates worker account, guest directories, tmpfiles/fstab mount rules and installs/enables the S2 worker service inside the guest. |

### Domain name and UUID

The implementation creates the domain name as:

```text
s1c-<study>-<run>
```

The concrete `study`, `run` and `uuid` are per-fold descriptor values. The XML template substitutes `{name}` and `{uuid}`; it does not prescribe a single permanent FD001 domain name or UUID. The controller checks the descriptor UUID as a canonical UUID and binds the rendered effective XML to it.

**Exact concrete domain name/UUID: NOT AVAILABLE in the reviewed nonprotected deployment records.** The only valid source for a concrete pair is the already-authorized nonprotected descriptor/deployment record for the intended V2 stage/fold. That record is not in the published handoff. The V2 control root named above must not be traversed under this assignment's no-protected-directory-traversal restriction. No identity has been guessed.

### Guest mountpoints and service

The builder and worker unit establish these guest-internal paths:

- `/run/s1/input` — ISO9660 read-only input mount, label `S1_RESERVE`.
- `/run/s1/output` — ext4 read/write output mount, label `S1_OUTPUT`.
- `/var/lib/s1-worker` — worker HOME, TMPDIR and working directory.
- `s2-trusted.service` — guest oneshot worker, `User=s1-worker`, `Group=s1-worker`, `Restart=no`, invokes `/opt/s1/venv/bin/python -IB /opt/s1/source/tools/run_s2_trusted.py`.

The S2 README specifies the control roots `/home/iot/thesis-s2-c-control`, `-pred`, and `-tune` for the earlier role workflow and exact dedicated `-media` siblings. The V2 authority handoff separately specifies `/home/iot/thesis-s2-c-protected-v2` and `/etc/thesis-s2-protected-v2`. It does not publish the concrete V2 per-fold media root or descriptor identity. Do not combine these historical/V1 roots with the V2 namespace by inference.

There is **no host-side controller systemd service unit** in the reviewed S2 design. The controller is invoked as a host-side Python CLI (`tools/s2_trusted_controller.py`) with explicit `--control` and `--stage` arguments. The guest worker is the systemd oneshot unit.

## 2. Targeted live host verification

Host: `rancher-server`; SentinelX ID `host_1681c0106c31b35e`.

Read-only check timestamp: **2026-12-13T17:00:19Z**. One sudo one-off script; exit 0; 1.19 seconds. Raw transcript: `handoffs/evidence/FD001_V2_deployment_identity_20261213.md` (Git blob `64da0a82cca64632d985ebf0c4ac2633f4cd57de`).

| Target | Live observation | Disposition |
|---|---|---|
| Libvirt domain matching `s1c-<study>-<run>` | No match; inventory returned only `minikube` | **NOT DEPLOYED / NOT DEFINED on this host under the source-defined name pattern** |
| Concrete FD001 UUID | No matching domain; no approved nonprotected descriptor supplied in handoff | **NOT IDENTIFIED** |
| Guest `/run/s1/input` | Absent in host namespace | **NOT TESTABLE on host**; guest mount |
| Guest `/run/s1/output` | Absent in host namespace | **NOT TESTABLE on host**; guest mount |
| Guest `s2-trusted.service` | Host systemd says `not-found` | **NOT TESTABLE on host**; unit is installed inside guest image |
| Guest `/var/lib/s1-worker` | Absent in host namespace | **NOT TESTABLE on host**; guest directory |
| Host controller service unit | No matching FD001/S2 controller unit | **EXPECTED**; controller is a CLI, not a systemd unit |
| Legacy host `s1-worker.service` | `not-found` | Not the intended V2 guest worker identity |

The lack of an FD001 libvirt domain is the decisive live observation: without a running or defined matching guest, guest-internal mounts, worker unit state and effective guest resources cannot be inspected. This inspection did not establish whether an image has been built but not instantiated, whether a guest is defined under a different unrecorded name, or whether the V2 deployment was never installed.

## 3. External runner/scheduler ownership

The reviewed source and deployment handoffs specify sequential folds and an external 2,400-second per-fold watchdog requirement, but do not identify a named scheduler service, deployed runner configuration, configuration hash or accountable scheduler owner. No runner owner/config identity can be established from the reviewed nonprotected repository records.

**Accountable owner: UNASSIGNED in available records.** PLNR is the workflow coordinator, not evidenced as the host's external scheduler operator. The deployment/host administrator must name the actual scheduler operator and provide the deployed configuration identity. Do not attribute ownership to PLNR or infer GitHub Actions is the physical runner.

## 4. Corrected interpretation of previous host recovery

The earlier host recovery found `/run/s1/input`, `/run/s1/output`, `s2-trusted.service` and `/var/lib/s1-worker` absent in the host namespace. The source establishes these are **guest-internal** resources created by the guest image builder and mounted when the guest runs. Their absence on the host is expected and is not itself a deployment defect. The earlier conclusion that the worker service was "not installed" was too strong: only its absence from host systemd was verified. The guest image's service installation remains unverified because no guest was available for inspection.

## 5. Minimum next action

1. Deployment owner supplies the exact nonprotected V2 stage/fold descriptor (or sanitized identity projection containing `study`, `run`, `uuid`, descriptor hash and media paths) and confirms which already-approved V2 deployment root it belongs to. No protected payload or directory listing is needed.
2. With that identity, ENG performs one targeted read-only libvirt check for the exact domain name/UUID, persistent/live XML, attached disk sources and effective vCPU/RAM. If no domain exists, deployment owner clarifies whether the guest image is only built or deployment has not occurred.
3. Only if the exact guest is running and separately authorized for read-only inspection, use the hypervisor's guest agent/console or a non-invasive guest introspection route to verify the two guest mounts, labels/filesystem sizes, `s2-trusted.service` installation and `/var/lib/s1-worker`. Do not start it.
4. Scheduler/deployment owner supplies the actual external runner configuration and deployed hash plus benign per-fold cancellation evidence; records must name the owner, enforce 2,400 seconds independently per fold, concurrency=1, retry=0 and no shared 3,600-second parent timeout.

No VM/service was started; no mount or configuration was changed; no protected path was traversed; no scientific workload, Q32, SHIFT or TEST was run. No V1 or main branch change occurred.
