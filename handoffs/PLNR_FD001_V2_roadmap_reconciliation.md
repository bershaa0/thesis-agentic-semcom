# PLNR — FD001 V2 roadmap reconciliation

**Disposition:** preparation continues; V1 terminal STOP preserved; V2 remains prospective and unlocked. No protected access, deployment, registry, SHIFT, TEST or main merge authorized.

## Exact current identities

| Item | Identity | State |
|---|---|---|
| Historical scientific freeze | `bf3ca9a55976358930c0248ad749199dcf6bda0d7179f004cc61a17591ec4d72` | Immutable |
| Accepted Q32 generated qualification | `115e3f457c9ec5f92ac71a738c9c1febb62e6054` | Reuse; no repeat |
| PLNR V2 authority candidate | `1b8a134f15fca6d809aafeec3d7104abf633cbc9` | Candidate |
| PLNR authority branch/handoff | `263c95906f433dc5251e1382ef4e5acfb992d1fb` | Baseline |
| ENG integrated verification branch head | `3befba3fc72e301143efcd0346bcc7fbfb19b39a` | Fixture/audit corrections committed; tests NOT RUN; HOLD |
| RES final supplement commit | `a0ec954e41c73cb8e7deab2608fe41eb74881284` | Final unlocked supplement |
| RES supplement Git blob | `ad99f34b6bb0c145cfa9e1453b571ee91339c08d` | Exact document identity |
| RES finalization branch head | `a132c36a1b25a35b904b23c39c70a5c6b70bed00` | Supplement/handoff published |

Preserve accepted PRED/TUNE, original A1+B1, five-fold membership and frozen scientific design. No reopening or repetition.

## Branch assignments

- ENG resource adequacy: `eng/fd001-v2-resource-adequacy`, based on ENG integrated head `3befba3fc72e301143efcd0346bcc7fbfb19b39a`.
- CDX generated integration: `cdx/fd001-v2-generated-integration`, based on ENG integrated head `3befba3fc72e301143efcd0346bcc7fbfb19b39a`.
- RES attestation reconciliation: `res/fd001-v2-attestation-reconciliation`, based on RES finalization head `a132c36a1b25a35b904b23c39c70a5c6b70bed00`.
- PLNR coordination: `plnr/fd001-v2-roadmap-reconciliation`, based on PLNR authority handoff `263c95906f433dc5251e1382ef4e5acfb992d1fb`.

Each branch contains its exact bounded assignment under `handoffs/`. Do not merge to main. PLNR will retrieve branch heads directly; researcher is not the SHA courier.

## ENG current findings and resource HOLD

ENG handoff `3befba3fc72e301143efcd0346bcc7fbfb19b39a` reports:
- V2 custody fixtures and both protected-open audit guards updated;
- synthetic positive/negative authority, namespace and TEST-before-SHIFT cases added;
- focused pytest and compileall on the ENG branch NOT RUN in ENG's session;
- resource tuple 4 vCPU / 12,288 MiB / 32 GiB / one guest / 1,800 seconds remains candidate only;
- 2,400-second external per-fold watchdog NOT VERIFIED.

Q32 observations reused (not repeated): 4,916,844,824 scientific bytes; 28,584,865,792 bytes free after execution; 8,026,198,016-byte cgroup peak; 8,327,053,312-byte guest MemTotal; zero OOM events. These do not establish maximum serialized artifact/temp-copy footprint, controller reconstruction memory, host-side headroom or per-fold watchdog enforcement.

Smallest closure action: use retained development/generated manifests and measurements to calculate the maximum simultaneous storage footprint and worker/controller/host memory; verify effective V2 allocations and inspect the actual external runner watchdog. If any bound is unavailable, retain HOLD. Do not rerun Q32 or use protected data to establish a bound.

## Runner status

SentinelX host `host_1681c0106c31b35e` briefly connected on 2026-12-13, then disconnected during a read-only generated-workspace hash audit. The last ping returned `agent_offline`. In its last successful check, the generated workspace `/home/iot/fd001-q32-6506de8a7cf5-work/build/code` compiled with the controller Python 3.13.5. Its controller venv lacks pytest; scientific venv has pytest at `/home/iot/thesis-s1-c/runtime/scientific-venv/bin/pytest`. The workspace is not a Git checkout and differs from the exact ENG branch in several authority/controller files; it is not an acceptable substitute for testing the ENG commit. GitHub Actions reported no workflow runs/status checks for ENG or RES commits. Do not claim ENG tests passed.

## RES and factual attestation gate

Final RES supplement remains CONDITIONAL PASS / NOT LOCK-READY. It documents fold0 computational access and quarantine, no documented comparative outcome inspection (not proof of non-exposure), indirect operational metadata exposure, cross-fold role overlap, and missing authenticated non-exposure attestations. The exact final supplement adoption statement is unsigned. RES branch task identifies natural persons for researcher, operator/root admin, custodian, reviewers and recipients, requests separate factual attestations, and keeps HOLD for any unresolved exposure.

## Next decision sequence

1. CDX: run focused synthetic integration suite and compileall on its isolated branch; commit only bounded fixes and actual evidence.
2. ENG: establish development-derived resource/storage/memory/host/runtime bounds and effective V2 allocations; retain HOLD if insufficient.
3. RES: obtain and reconcile factual custody/non-exposure attestations and supplement bindings; retain HOLD if evidence missing.
4. PLNR: retrieve all branch heads, inspect diffs, reconcile checks, and produce one decision package.
5. Researcher: separate explicit adoption of exact final supplement identity.
6. Only after independent ENG/RES acceptance and researcher adoption may a separate V2 lock decision be considered. Custody release, registry and SHIFT execution remain separate later gates. TEST remains inaccessible pending successful accepted all-five SHIFT.

No protected payload inspection, outcome access, deployment, registry creation, execution, TEST preparation, V1 mutation or main merge.