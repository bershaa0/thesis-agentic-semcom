# ENG — RELEASE: exactly one authorized FD001 V2 generated-only physical smoke

**Decision: RELEASE** — owner condition precedent satisfied for the unchanged isolated generated-only smoke; no remaining pre-launch smoke blocker observed. This is not physical acceptance, maximum-envelope qualification, empirical resource acceptance, production approval, PREREG lock, custody release, SHIFT or TEST authorization.

## Commit bindings

- Owner authorization: 039aa19899d35799e69bc5f67b868d02ae0d9178; [owner record](https://github.com/bershaa0/thesis-agentic-semcom/issues/10#issuecomment-7850583517).
- CDX exact runner: 1cf568962c2b3fca450492e5ef7ff54c4b9b2f6b; prospective verification d580703625bd466ffcb718bc586695de741fdc34.
- PLNR register 3bfffe1fcc854acf0a5c2ed38137898fc0b3e303 and restored lock evidence 88beefa645b09fa99ceb3352dfedc991421037c9.
- ENG offline disposition ff6fb6f6efb5871f5338a04a29d63761fc279afb; ENG independent live preflight 978deae314ef9dab22cf1925f920b26188f7e66c (11,056 actual manifest member hashes, 1,047 internal symlinks, original/master/base, source/runtime/platform/Python and exact runner/watchdog blobs verified, fresh preflight-only exit 0). This release supersedes only their NOT RELEASED smoke disposition, not other outstanding gates.
- Exact reviewed manifest SHA-256 6e1593e91910128d8f278c4b81b65fcd235c85bcde0113e4107e5196c32d2366.

## Independent final lock and clean-lane acceptance

SentinelX exact host host_1681c0106c31b35e, rancher-server, agent 0.23.60. State 2026-12-19T10:04:10.549020Z, uptime 2279.46 s. Independent read-only exec verified host name and prior machine-id SHA-256, then lstat/open(O_RDONLY|O_NOFOLLOW)/fstat of the restored lock, matching PLNR inode/device, regular file, root:1000, 0660, 1 link and zero bytes. Nonblocking exclusive flock acquired, held while verifying unused claim and terminal artifact absence, all ten fold directories empty and canonical generated roots unchanged, manifest digest unchanged, no active FD001 V2 services, no smoke unit, only stopped minikube domain and unchanged networks, fresh host disk reserve. Inode unchanged during check, flock released; no attempt marker created. Reused previous accepted live preflight; did not rerun unrelated tests. Exact connector receipt (exit 0, 0.76 s):
```json
{
  "observed_utc": "2026-12-19T10:04:43.717095+00:00",
  "host": "rancher-server",
  "lock": "/run/lock/fd001-v2-protected-lane.lock",
  "uid": 0,
  "gid": 1000,
  "mode": "0660",
  "links": 1,
  "size": 0,
  "inode": 11,
  "device": 29,
  "exclusive_flock_acquired": true,
  "claim_absent": true,
  "terminal_artifacts_absent": true,
  "all_ten_fold_dirs_empty": true,
  "manifest_sha256": "6e1593e91910128d8f278c4b81b65fcd235c85bcde0113e4107e5196c32d2366",
  "domains": "Id   Name       State\n---------------------------\n -    minikube   shut off",
  "networks": "Name          State    Autostart   Persistent\n------------------------------------------------\n default       active   yes         yes\n mk-minikube   active   yes         yes",
  "smoke_unit": "LoadState=not-found\nActiveState=inactive",
  "active_fd001_v2_services": "",
  "host_available_bytes": 679167217664,
  "host_total_bytes": 982240026624,
  "pending_bytes": 40802189312,
  "residual_bytes": 638365028352,
  "reserve_floor_bytes": 196448005325,
  "exclusive_flock_released": true,
  "decision": "PASS"
}
```
Observed residual after full 38 GiB charge 638365028352 B, 20% floor 196448005325 B, margin 441917023027 B (~64.9907% remaining). Not a reservation or physical measurement. The launch wrapper's repeated identity, reserve, exclusive lock and one-use admission checks remain mandatory.

## RELEASE instruction to CDX

CDX is released for **one** invocation only, on rancher-server, using the existing reviewed root wrapper and manifest argument:
```sh
sudo /opt/fd001-v2-generated-smoke/run_fd001_v2_generated_watchdog.sh /opt/fd001-v2-generated-smoke 6e1593e91910128d8f278c4b81b65fcd235c85bcde0113e4107e5196c32d2366
```
Fixed 4 vCPU, 12288 MiB RAM, 34359738368 B output, 1800 s inner and 2400 s outer, one lane, zero automatic or manual retries/expansion, both 20% reserves, 5 GiB controller watchdog limit. Preserve immutable original/master and independent base, generated-only disposable overlay and challenge, capture effective allocations, co-timed measurements, disk/worker reserve, elapsed deadlines, terminal status/journal, durable cleanup and ACL restoration. Abort fail-closed on any failed entry condition, capacity, identity, deadline or cleanup issue; no retry or protected fallback. If any identity or lane changes or lock disappears before dispatch, this release does not authorize proceeding; obtain ENG re-verification of the changed state, not duplicate owner permission.

ENG did not execute the wrapper, create any claim, start guest or mutate deployment. No protected data access, SHIFT, TEST, production activation, Minikube modification, cap expansion or maximum-envelope campaign. HOLD01–HOLD04 remain CLOSED. CDX must publish terminal evidence for independent post-smoke review; successful smoke is generated integration evidence only.
