# PLNR Round32 — current V1 quarantine metadata and host recovery

**Date:** 2026-12-16  
**Branch:** `plnr/fd001-v2-round31-continuation`  
**Purpose:** continue the existing FD001 V2 project using the reconnected original host; reuse prior V1 evidence; no new initialization or protected workload.

## Result

The original `rancher-server` SentinelX host reconnected at `2026-12-16T08:43:02.573450Z`. PLNR used that existing host and the already-authorized narrow, read-only administrative scope to obtain a fresh current metadata receipt. No new VM, project, branch, environment or V1 run was initialized.

### Current quarantine access-control observations

At `08:57:58Z` and `08:58:40Z`, PLNR checked the exact previously recorded V1 control and Fold0 quarantine paths, including their two known immediate nested directories. The checks were limited to lstat/stat, immediate directory-entry metadata and getfacl; no file content was opened.

- Control directory `/home/iot/thesis-s2-c-protected`: UID/GID 1000, mode 0700, owner-only ACL.
- Existing control ledger `shift.sqlite`: UID/GID 1000, mode 0600, owner-only ACL.
- Quarantine root and Fold0 root: UID/GID 1000, mode 0700, owner-only ACL.
- Fourteen immediate Fold0 entries were enumerated by metadata only. The two known nested directories (`package` and `upstream`) contained 16 immediate regular files in total; all were UID/GID 1000, mode 0600, with no named ACL entries and no group/other access.
- No symlinks were found in the inspected immediate scopes.
- Parent `/home/iot` is mode 0751 (others execute-only; no directory listing permission); `/home` is 0755.
- The known V1 media sibling `/home/iot/thesis-s2-c-protected-shift-media` is mode 0700, owner-only ACL. Its base image is mode 0400 and the Fold0 media directory mode 0700. No media content was read.
- The exact historical Fold0 libvirt UUID query returned “failed to get domain”, confirming that exact UUID was absent at query time.

Current `iot` account metadata is UID/GID 1000 with `/home/iot` and `/bin/bash`; the current sudo group lists `iot`. This is current account state only and does not independently authenticate the natural person or historical appointment.

### Scope and limits

**Scoped current access-control sub-gate: PASS for the exact inspected paths and immediate objects.** This is a fresh current receipt, not merely a reuse of the December 15 snapshot.

It does not establish:
- complete external media, snapshots, exports, backups or copies inventory;
- retention policy or disposition of every copy;
- paths beyond the exact known roots and their immediate inspected entries;
- independently authenticated natural-person identity or historical custodian appointment.

No absence-of-copies claim is inferred from filesystem permissions. No payload contents or hashes were accessed. No mount, restore, mutation, recursive content search, V1 ledger change or guest operation occurred.

### Resource evidence recovery

A bounded filename-only metadata check was made at `/home/iot` and the two already-known work roots `/home/iot/fd001-v2-engwrk-20261214-smoke` and `/home/iot/fd001-empirical-03d0a6c-build`. It found no top-level file with an aggregate/resource/bounds/trajectory/support/attestation-style name. The known V2 work root contained only its existing generated lifecycle script/runtime/source inventory/development fixture and fixture directory. This is bounded non-recovery in those exact roots, not proof of absence elsewhere. No file contents were read.

### Watchdog control-plane status

The host is online, but its exposed SentinelX host-agent operations do not include upstream background-job ancestry/configuration export or job-scoped cancellation. The historical job `job_20567451a5ed` still has only the previously retained 3,600-second background-job ceiling record; no authenticated upstream scheduler revision, parent chain or deployed 2,400-second cancellation receipt was produced by this host reconnection. No local timer, service or scheduler was changed.

## Receipt identities

Sanitized machine-readable evidence: `evidence/plnr/fd001-v1-round32-quarantine-metadata-2026-12-16.json`.

SentinelX read-only job receipts:
- `script_job_7aca1acc377848289fc9c7243281aeb5` — exact control/quarantine roots, 14 immediate entries, account metadata.
- `script_job_091ad721f8fd46b0be4bd51234bd232b` — parent ACLs, two nested directory listings, bounded filename-only search.
- `script_job_50ac2610ddd44ebdbd92bd4a392d14d3` — 16 nested regular-file metadata and ACLs, media root and V2 work-root listing.
- `script_job_ba6a33ada85d471399fc0930bc6d47cb` — exact media root/base image/Fold0 media ACL metadata.
- `script_job_f24b1b78947f43ec81730fa518928fc0` — exact historical domain UUID absence query.

All five scripts returned exit 0. Timestamps, exact paths, scope and limitations are in the sanitized evidence JSON.

## Next actions — existing workstreams only

1. **ENG:** independently review the fresh Round32 metadata receipt and accept only the exact current access-control sub-scope or identify a precise exception. Do not reopen declaration intake.
2. **PLNR:** preserve the owner’s instruction that further evidence may be deferred; do not ask Amir to resubmit prior statements. Continue bounded recovery of the original five-fold aggregate and scheduler control-plane evidence from existing records.
3. **CDX/ENG:** reuse existing watchdog candidate tests and source review. No repeated test suite, host mutation or new timer.
4. **RES:** no new scientific review is requested. Its existing substantive scientific merits decision remains unchanged; only material new ENG-accepted provenance exceptions would be returned.
5. Keep V1 permanently quarantined. No protected payload access, V1 mutation, deployment, registry, custody release, SHIFT or TEST is performed by this Round32 work.

**PLNR Round32 disposition:** fresh scoped current quarantine access-control evidence obtained; the wider copy/retention and independent identity records are not established by this receipt. Existing V2 source, scientific freeze and previously accepted qualifications remain unchanged.


### Existing V2 development fixture — read-only reuse

PLNR also read the three exact existing nonprotected development metadata files in `/home/iot/fd001-v2-engwrk-20261214` (job `script_job_c0b0d53049fd4411aa95ce37770dcc97`, exit 0). The `S2-PRED` synthetic-audit fixture records 40 engines × 34 cycles, 174,802 output bytes, process `ru_maxrss` 168,550,400 bytes, 0.703 s fit and 0.038 s rebuild verification, with fit/rebuild equality. Runtime and source-manifest identities were read and their file digests recorded in the machine-readable evidence.

This is an existing development fixture, not a new run, not the five-fold aggregate, and not a protected-workload upper bound. It is retained only as a source-bound fixture observation; it does not close full resource adequacy.
