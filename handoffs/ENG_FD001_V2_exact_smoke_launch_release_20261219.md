# ENG — FD001 V2 exact smoke launch release review

## Decision: NOT RELEASED — fresh independent host verification blocked

Owner authorization is valid for one unchanged generated-only smoke conditional on ENG exact manifest and fresh capacity/preflight acceptance. No duplicate approval is required. The condition precedent is not satisfied: the enrolled rancher-server is disconnected. No launch, claim creation, host mutation or protected access was performed by ENG.

Reviewed exact commits:
- CDX runner `1cf568962c2b3fca450492e5ef7ff54c4b9b2f6b` (bindings, staging receipt, runner, watchdog, staging script and controller delta).
- CDX verification `d580703625bd466ffcb718bc586695de741fdc34` (prospective attestation verifier, report).
- PLNR register `3bfffe1fcc854acf0a5c2ed38137898fc0b3e303`.
- Owner authorization `039aa19899d35799e69bc5f67b868d02ae0d9178`; [record](https://github.com/bershaa0/thesis-agentic-semcom/issues/10#issuecomment-7850583517), GitHub author association OWNER. Prior ENG `dff0caad5f3e619cb6aea47ed218cf62c727f179` remains applicable.

## Documentary checks (not live verification)

- CDX job `job_6de8d22468bb`, exit 0, verifies 12,991 payload entries and preflight as iot; no guest started. Its binding set exactly matches PLNR's generated-smoke binding set.
- Reviewed manifest SHA-256 `6e1593e91910128d8f278c4b81b65fcd235c85bcde0113e4107e5196c32d2366`; root `/home/iot/fd001-v2-physical-generated-smoke`, sibling `-media`, deployment `/opt/fd001-v2-generated-smoke`. Candidate master and independent base SHA-256 `dc1f6002cb6c0d97d52a99231cf9628f2def1429db1c5b3ae208cc34eae65d3c`.
- Controller source `2e786fbd409fdd759e2d03cfda55c645d9f4f61d35d4926d7aa880c5bd6e3deb`; runtime `dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b`; Python `c243a3ad6dc86fcde244245aca621adee9766759c7524ca89f1b3a44ff4fdc24`; dependency inventory `30868dbb9b137f3b7e4654406799789415a0f8c50d79eceeaecfb36a5447180c`; platform `2a8d6e18a30372da08fefc28b994bf162e4b06042402e89d80bdfed4b99f7643`.
- Exact source runner constructs code-only challenge ISO, disposable overlay and 32-GiB output; separate generated 40-engine x 34-cycle PRED fixture, not SHIFT or TEST. It calls pinned smoke/media primitives rather than protected CLI. The new empirical refuse change and standalone attestation verifier are prospective source, not a basis for assuming the deployed older 45-member export incorporates them; the smoke is scoped to the staged pinned export.
- Fixed target 4 vCPU, 12288 MiB RAM, 34359738368 B output, 1800 s inner, 2400 s outer, one lane, zero automatic retry. Root wrapper verifies manifest, acquires exclusive lane, performs preflight as iot, durably records one-use claim before transient unit, 5 GiB controller memory limit, CPUQuota=400%, Restart=no, KillMode=control-group, 15 s stop grace, terminal journal and cleanup readback. These are reviewed source controls, not evidence of physical enforcement or successful rollback.
- CDX staging receipt: root available 678587170816 B of 982240026624 B; charge 40802189312 B (38 GiB); residual 637784981504 B = 64.93%; ceil(20% total) 196448005325 B; planning margin 441336976179 B. Historical capacity PASS for smoke only; not a current reservation or physical measurement. Worker-usable reserve remains measurable only on actual allocated output.
- Existing 104 affected tests, 22 admission/reserve tests and 24 prospective attestation focused tests are carried forward as reported; no reruns. The 23-byte support-pair correction and absent accepted issuer/consume integration remain separate empirical gates, not smoke authorization requirements. No maximum-envelope acceptance.

## Fresh independent host check

SentinelX capabilities call to exact host `host_1681c0106c31b35e` returned `agent_offline`, request `hreq_c70320fc9af7401a`. Independent state request returned `agent_offline`, request `hreq_8e25cb1c9f294564`. Host inventory confirmed 0 connected hosts, rancher-server enrolled/offline, agent 0.23.60, last connected 2026-12-18T19:31:58.170603Z, last disconnected 2026-12-18T20:16:24.227146Z, reason `connection_lost`. These are current connector responses, not a remote command receipt. No host command can be run with this disconnected agent.

## Exact remaining release checkpoint

PLNR restore connectivity, without changing the reviewed runner or starting a guest. ENG then independently checks on the exact host: hostname/machine identity/account/KVM and available host RAM; root filesystem and pool UUID; actual master, independent base, reviewed manifest and all its members, code/runtime/interpreter/platform and dependency identities, canonical paths/permissions and symlink targets; no existing one-use claim, terminal smoke unit, active thesis guest or pending/generated fold media; lock identity and availability, production paths inactive/absent, no changes to unrelated domains; fresh 38-GiB projected host reserve and pinned runner `--preflight-only` as iot (never invoke watchdog or `--run-once` for preflight). Verify only generated namespace and unprotected infrastructure metadata. The wrapper must retain its same-day entry checks at launch. Any mismatch fails closed.

CDX: DO NOT LAUNCH until ENG publishes explicit RELEASE for the exact manifest under the existing owner authorization. No additional owner approval needed for unchanged scope. If release later issues, CDX alone performs one authorized invocation, captures terminal status and journal, physical resource/identity evidence and cleanup, stops on any failure without retry. A successful smoke is generated integration evidence only, not maximum-envelope/empirical acceptance. HOLD01–HOLD04 remain CLOSED. No SHIFT, TEST, production, protected access, PREREG locking, custody release, cap expansion or maximum-envelope campaign.
