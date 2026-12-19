# ENG — FD001 V2 independent live smoke preflight, 2026-12-19

**Decision: NOT RELEASED — one required volatile concurrency lock is absent.** Connectivity blocker resolved. All completed live checks other than the lane-lock check PASS; no guest started. Supersedes only the offline disposition in ENG commit ff6fb6f6efb5871f5338a04a29d63761fc279afb; unchanged owner authorization 039aa19899d35799e69bc5f67b868d02ae0d9178 remains conditional. Reviewed CDX runner 1cf568962c2b3fca450492e5ef7ff54c4b9b2f6b, verification d580703625bd466ffcb718bc586695de741fdc34 and PLNR register 3bfffe1fcc854acf0a5c2ed38137898fc0b3e303.

## Independent live evidence

SentinelX capabilities and state succeeded on exact host host_1681c0106c31b35e, rancher-server, agent 0.23.60, kernel 6.11.0-26-generic x86_64, UTC 2026-12-19T09:57:51.607878Z, uptime 1900.52 s. Machine-id digest 499c3dc2365ce33323100ab57b0e29acc5581ea8a3a2b49aea06b6722e0384f7 matched; iot UID/GID 1000:1000, 16 logical CPUs, /dev/kvm present 0660 root:993; MemAvailable 60633174016 B, zero swap.

First read-only SentinelX exec (7.33 s, exit 1 deliberately stopped by FileNotFoundError on required lock): verified canonical paths/same root filesystem, expected deployment and control/media modes, pristine original SHA ce8aacfc51dca2628edf87901336f21d0443bb9961d8523e727f33d76c2c77e2, customized master and separate base each SHA dc1f6002cb6c0d97d52a99231cf9628f2def1429db1c5b3ae208cc34eae65d3c, clean standalone QCOW2, 3758096384 B virtual. Pool UUID 1026e6e6-8374-48db-8783-ebca11bc410d, active/persistent/no autostart, /dev/nvme0n1p2 ext4. Manifest SHA 6e1593e91910128d8f278c4b81b65fcd235c85bcde0113e4107e5196c32d2366, root:root 0444 single link; all 11056 listed file digests matched, no unlisted regular files in deployment other than the manifest. Actual runner git blob 67f8c045733afdd24642c18639c8e9bfd29d68d5 and watchdog blob 834b086c403e866c895a134dc248994b717ec5a7 matched the reviewed commit. Both root:root 0555. All ten control/media fold directories empty and iot:1000 0700; generated roots contain only pinned records and base, no one-use claim or terminal files. No protected paths traversed.

Second read-only SentinelX exec (3.42 s, exit 0): 1047 deployment symlinks all existing and internal; lock absent, claim absent. Only minikube domain (shut off); default and mk-minikube networks unchanged from prior inventory. Smoke unit LoadState=not-found, ActiveState=inactive. Production watchdog and production interpreter paths absent; only existing static qualification and staging unit files. Fresh runtime record, source manifest, platform, executable digests:
- runtime dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b
- source 2e786fbd409fdd759e2d03cfda55c645d9f4f61d35d4926d7aa880c5bd6e3deb
- platform 2a8d6e18a30372da08fefc28b994bf162e4b06042402e89d80bdfed4b99f7643
- Python c243a3ad6dc86fcde244245aca621adee9766759c7524ca89f1b3a44ff4fdc24
- runtime-declared dependency inventory 30868dbb9b137f3b7e4654406799789415a0f8c50d79eceeaecfb36a5447180c and lock 988aa2dab080afe68de76a0c79f063c9b3059717e2d3e7c423af9321ecfc94ba; manifest members verified and pinned config accepted. No claim of live guest ABI until smoke measurement.

Exact command used for preflight only (as iot, no watchdog invocation):
```sh
runuser -u iot -- /opt/fd001-v2-generated-smoke/venv/bin/python3.13 -IB /opt/fd001-v2-generated-smoke/run_fd001_v2_generated_lifecycle.py --root /home/iot/fd001-v2-physical-generated-smoke --code-root /opt/fd001-v2-generated-smoke/source --python /opt/fd001-v2-generated-smoke/venv/bin/python3.13 --preflight-only
```
Exit 0, stderr empty, JSON result:
```json
{"available_bytes":679167311872,"base":"dc1f6002cb6c0d97d52a99231cf9628f2def1429db1c5b3ae208cc34eae65d3c","pending_bytes":40802189312,"platform":"2a8d6e18a30372da08fefc28b994bf162e4b06042402e89d80bdfed4b99f7643","runtime":"dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b","source":"2e786fbd409fdd759e2d03cfda55c645d9f4f61d35d4926d7aa880c5bd6e3deb","total_bytes":982240026624}
```
Post-charge residual 638365122560 B (64.9907%), 20% floor 196448005325 B, margin 441917117235 B. This is live preflight arithmetic, not reserved or measured workload disk use.

## Single remaining smoke blocker and remediation

Required /run/lock/fd001-v2-protected-lane.lock does not exist (first readback returned FileNotFoundError; second confirmed absent). The prior staging script creates that exact lock with O_CREAT|O_EXCL|O_WRONLY, fchown 0:1000, fchmod 0660; /run is volatile and host uptime indicates recent reboot, a plausible cause, not a proven causal trace. The pinned root watchdog requires a non-symlink root:1000 0660 single-link lock and exclusive flock before its one-use marker or transient unit. The standalone preflight does not test the lane lock; its PASS is insufficient for release.

CDX/PLNR: restore only the original lock under the existing staging scope, with the original exclusive creation semantics and only after checking no concurrent protected/generated lane activity; do not overwrite any existing inode or change the reviewed manifest/runner, start service/guest, or rerun staging. ENG must independently verify regular file, ownership/mode/link count, no symlink, nonblocking exclusive lock availability then release it, unused claim, clean lane and fresh capacity/preflight as needed. Publish explicit RELEASE only after that check. No new owner approval required for unchanged scope. ENG performed no deployment mutation; restoration is assigned to CDX/PLNR to preserve independent review.

No protected payload access, SHIFT/TEST, production activation, guest launch, claim creation or Minikube modification. No tests repeated except the specifically required fresh preflight. HOLD01–HOLD04 remain CLOSED, maximum-envelope and empirical resource acceptance remain NOT ISSUED.
