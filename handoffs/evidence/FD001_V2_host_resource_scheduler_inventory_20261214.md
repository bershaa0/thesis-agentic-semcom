# FD001 V2 host resource and scheduler inventory — read-only evidence

Timestamp UTC: 2026-12-14T10:05:43Z  
Host: rancher-server  
SentinelX host ID: host_1681c0106c31b35e  
Command: one-off sudo bash script; exit 0; duration 1.25s.

```text
=== HOST IDENTITY / TIME ===
2026-12-14T10:05:43Z
rancher-server
=== MEMORY SNAPSHOT ===
MemTotal:       64978288 kB
MemAvailable:   59477492 kB
SwapTotal:             0 kB
SwapFree:              0 kB
=== FILESYSTEM CAPACITY (NO DIRECTORY TRAVERSAL) ===
/dev/nvme0n1p2 ext4 982240026624 242912890880 689356619776 27% /
/dev/nvme0n1p2 ext4 982240026624 242912890880 689356619776 27% /
/dev/nvme0n1p2 ext4 982240026624 242912890880 689356619776 27% /
/dev/nvme0n1p2 ext4 982240026624 242912890880 689356619776 27% /
=== LIBVIRT INVENTORY ===
minikube
=== SCHEDULER UNIT/TIMER INVENTORY ===
18 timers listed; only OS maintenance timers shown.
--- matching installed units ---
snap.microstack.cinder-scheduler.service enabled enabled
snap.microstack.nova-scheduler.service enabled enabled
udisks2.service enabled enabled
--- matching active services ---
cups.service active running CUPS Scheduler
snap.microstack.cinder-scheduler.service active running
snap.microstack.nova-scheduler.service failed
udisks2.service active running
=== PROCESS INVENTORY (FILTERED) ===
No FD001/S2 runner, QEMU guest or worker/controller process matched.
=== CRONTAB PRESENCE (NO CONTENT DUMP) ===
root: no crontab for root
iot: no crontab for iot
=== END ===
```

Interpretation:
- Memory and root-filesystem free-space are single-time idle snapshots.
- The filesystem identity is only the root filesystem; no FD001 output disk is mounted/identified.
- The libvirt inventory has no FD001 guest.
- MicroStack Cinder/Nova scheduler services have no established relationship to FD001.
- This inventory does not identify an external scheduler hosted elsewhere.
- No scheduler configuration file was opened, no protected directory traversed, and no configuration changed.
