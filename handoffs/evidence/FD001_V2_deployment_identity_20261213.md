# FD001 V2 deployment identity — read-only host transcript

Schema: fd001-v2-deployment-identity-readback-v1

## Collection identity

- Host: rancher-server
- SentinelX host ID: host_1681c0106c31b35e
- Agent: 0.23.60
- Timestamp UTC: 2026-12-13T17:00:19Z
- Command: one SentinelX one-off bash script invoked as sudo bash
- Exit: 0
- Duration: 1.19 seconds
- Read-only scope: libvirt domain inventory filtered for the documented Architecture C name prefix; exact guest mountpoint existence; exact systemd unit queries; worker work-directory metadata.
- No VM or service was started. No mount, file, configuration, or permission was changed. No protected directory was traversed.

## Raw output

```text
=== IDENTITY ===
timestamp_utc=2026-12-13T17:00:19Z
rancher-server
=== EXACT FD001 DOMAIN PATTERN ===
minikube
fd001_domain_pattern_match=0
=== EXACT REQUIRED GUEST MOUNTS ===
--- /run/s1/input
PATH_ABSENT
--- /run/s1/output
PATH_ABSENT
=== EXACT GUEST WORKER UNIT ===
Restart=no
ControlGroup=
WorkingDirectory=
User=
Group=
RequiresMountsFor=
LoadState=not-found
ActiveState=inactive
SubState=dead
FragmentPath=
UnitFileState=
No files found for s2-trusted.service.
=== LEGACY WORKER UNIT (COMPARISON ONLY) ===
ControlGroup=
LoadState=not-found
ActiveState=inactive
SubState=dead
FragmentPath=
UnitFileState=
=== CONTROLLER UNIT NAME DISCOVERY ===
NO_MATCHING_HOST_CONTROLLER_OR_FD001_UNIT
=== WORKER WORKDIR ===
/var/lib/s1-worker=ABSENT
=== END ===
```

Interpretation limits:
- The only libvirt domain returned by the host inventory was `minikube`; no domain name matching the implementation's `s1c-<study>-<run>` convention was present.
- The source architecture places `/run/s1/input`, `/run/s1/output`, `s2-trusted.service` and `/var/lib/s1-worker` inside the guest image. They are not host mountpoints or host systemd units. Their absence on the host namespace is expected and cannot establish guest-image absence.
- Because no matching guest domain was present, no guest-side mount, worker unit, guest UUID or guest effective resource could be read.
- No protected/control namespace was traversed and no descriptor was opened.
