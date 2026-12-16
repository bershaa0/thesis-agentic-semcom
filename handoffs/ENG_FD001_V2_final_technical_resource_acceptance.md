# ENG — FD001 V2 final technical and resource acceptance review

**Decision: FINAL TECHNICAL/RESOURCE ACCEPTANCE NOT ISSUED (CONDITIONAL / NOT READY).** This is a separate adoption prerequisite, not a reopening or replacement of HOLD01–HOLD04. All four project HOLDs remain CLOSED / PASS under the owner's non-reopening direction. This report does not request another ENG/RES review of those closed items, another researcher declaration, or repeat any accepted qualification.

Repository: `bershaa0/thesis-agentic-semcom`  
Existing branch: `eng/fd001-v2-resource-adequacy`  
Starting ENG HEAD: `87bd1bd0fca049ab3495fdac0b8ac13dd65f23a7`

## 1. Adoption and PREREG binding — verified

- Researcher adoption commit: `b65f848ad0914d9843106c0a6e10bd593ce82c91`; adoption file blob `ae365fe2e0b0a0df931f017365f5d6a4c9b7fd84`.
- Adopted supplement commit: `a0ec954e41c73cb8e7deab2608fe41eb74881284`; blob `ad99f34b6bb0c145cfa9e1453b571ee91339c08d`; document SHA-256 `bdb69f52a99c3d9ce02d0870ff46754196d80861972eb7c862c27b0fe6e93144`.
- Final unlocked PREREG commit: `b1595de08fbba6db622b941bd2241a4e1f5d2983`; PREREG blob `93f2d754eaa7fd407307bfc2aa78cde95f2c6c03`; exact UTF-8 byte length 45,479; SHA-256 `f1c3667880964db738ce0a4dd232f449211874b3769f2b4538dd75086875db4e`.

Adoption explicitly requires independent final ENG technical/resource acceptance before a later PREREG lock. It does not itself approve the resource tuple, production deployment, lock, custody release, SHIFT or TEST. The PREREG §12.4 correctly retains the candidate-only status and pending empirical deployment bindings.

## 2. Candidate resource tuple — source-level binding PASS; adequacy NOT ACCEPTED

Candidate tuple assessed exactly as requested:

| Parameter | Candidate | ENG result |
|---|---:|---|
| vCPU | 4 | Source validation PASS |
| Guest RAM | 12,288 MiB | Source validation PASS; adequacy unproven |
| Output allocation | 34,359,738,368 B (32 GiB) | Source validation PASS; complete envelope unproven |
| Concurrent guests | 1 | Design/policy target; no empirical launch |
| Per-invocation internal maximum | 1,800 s | Source-level protected deadline PASS |
| Independent outer per-fold watchdog | 2,400 s | Staging qualification PASS; production fold deployment not established |
| Fold sequence | 5 sequential | Required design; no five-fold aggregate upper bound |
| Shared 3,600-s parent | Prohibited | Not established for future upstream production route |
| Retries | 0 | Source/staging Restart=no; all upstream layers not authenticated |
| Automatic resource expansion | Prohibited | Source/policy target; no live empirical descriptor |

The accepted source contract includes:
- S: `9aa6b0761e25342aa264475fe3413e6dbbd3bac4`
- T: `5d8d8a39e2d0658c5204638671801111b379ff3a`
- V2 authority candidate: `1b8a134f15fca6d809aafeec3d7104abf633cbc9`
- Recovery implementation candidate: `d36a5c35781622d1421b987cf993783ea4b1c75e`
- ENG bounded-resource implementation candidate: `b0862abb74f3276a0633d2a9385bfc3443647ca3`
- Q32 generated physical qualification: `115e3f457c9ec5f92ac71a738c9c1febb62e6054`
- CDX source-bound sizing-only branch: `46f01a9dfcd4f147fb71bf45320d47c378fdde80`
- CDX storage-envelope/reserve branch: `e56937318770e52851effaa9173b3b36003237d0`

The Q32 and generated evidence is reused, not repeated. The Q32 physical run was one generated fold with an 8-GiB-class guest; it does not establish a 12-GiB five-fold maximum. Its 4,916,844,824-byte scientific artifact observation and conditional 19,137,697,920-byte envelope remain exact-stimulus evidence, not a general upper bound.

The existing 12-GiB/32-GiB lifecycle job `job_20567451a5ed` is reused: generated PRED fixture only, 4 vCPU, 12 GiB guest, logical 32-GiB output, 78.596892-s measured lifecycle, worker cgroup peak 248,872,960 B, controller RSS HWM 172,134,400 B, QEMU RSS HWM 1,137,377,280 B, host minimum MemAvailable 59,830,263,808 B, and 275,161,088 B allocated output blocks. It demonstrates that the tuple can boot and complete a small generated lifecycle; it does not bound maximum protected worker or controller memory or physically stress a 32-GiB output.

The opaque storage/copy job `job_d3eabcf43939` is also reused: 19,137,697,920-byte generated payload; output disk retained 14,347,235,328 B free (41.756%); extraction and seal-staging copies each 19,137,720,320 B allocated; peak host disk-use delta 38,562,574,336 B; copy process RSS HWM 38,293,143,552 B; host minimum MemAvailable 22,573,543,424 B; byte equality verified. This is a valuable exact opaque-copy workload, but its source payload is not a proven maximum of V2 serialized artifacts or support multiplicity.

CDX's generated serialization/copy fixture is also accepted within its narrow scope: 30,094,286 serialized bytes, total scratch allocated peak 60,256,256 B, serializer child RSS HWM 189,358,080 B, controller RSS HWM 318,750,720 B. It tests a 362-cycle generic trace and 48 dense diagnostic slots, not the authenticated maximum for five protected fold plans.

The sizing-only structural result (source-bound S/T) proves row width W<=23 bytes and support row count R<=T. Its 32-bit endpoint encoding ceiling permits 85,899,345,900 total cycles across 20 engines; this is a syntactic ceiling, not an operational maximum. The partial aggregate remains `PARTIAL_NOT_STAGE0_INPUT`, with only model-size metadata. Missing items are trajectory max/sum by role and fold; support row, width and occurrence maxima; seven residual artifact ceilings; remaining input bytes; complete phase disk/memory/time bounds; and an independently authenticated aggregate issuer/input digest. The historical locator search returned `MISSING_EVIDENCE_LOCATION`; no aggregate was promoted or invented.

**Resource disposition:** candidate code binding PASS; 12-GiB adequacy NOT ACCEPTED; 32-GiB complete storage/phase envelope NOT ACCEPTED; five-fold aggregate/runtime envelope NOT ESTABLISHED. No peak is inferred from idle memory or a smaller fixture.

## 3. Current host read-only admission snapshot

Host `rancher-server`, SentinelX `host_1681c0106c31b35e`, agent 0.23.60, connected at 2026-12-16T14:01:32Z. Read-only calls returned:
- `free -b`: total RAM 66,537,766,912 B; available 60,999,602,176 B; swap 0.
- `df -B1 -P /`: filesystem 982,240,026,624 B; available 685,119,836,160 B.
- `/home/iot` and `/var/lib` resolve to the same root filesystem in this observation.

These are a single idle/current snapshot, not phase-coincident maxima or a reserved host budget. They do not prove capacity for simultaneous 12-GiB guest, QEMU, controller, reconstruction, serialization, cache and other workloads. No current resource allocation or configuration was changed.

## 4. Watchdog — staging PASS; protected production deployment NOT ACCEPTED

### 4.1 Dispatcher source corrections independently accepted

Round32 D32-01 and D32-02 are corrected on the existing candidate branch:
- Candidate branch `plnr/fd001-v2-watchdog-dispatcher-candidate`.
- Source correction commit `56bf3fbaceee547669694ebdf7b9f84061a6088b`.
- Final candidate/report head `70b0470460ea15b26091abb35d7c40b01662c2c6`.
- Report blob `3fd0e40d185ff49a6cec8d0238c175d5c9aea755`.
- Focused CI run `49763923477`, job `153305433734`, success: 14/14 focused tests and Python 3.13 compile check PASS.

The submitter now writes an actual LF and the regression passes its bytes through the real request reader. Canonical `state_bytes()` is shared by durable state writes and cleanup receipt digest calculation; the regression hashes exact persisted bytes. The separate hyphenated runner-guard branch is explicitly excluded; dispatcher guard binds the @-instance unit. ENG accepts these source corrections and focused CI within this generated candidate scope. The 8 earlier local generated tests remain accepted and were not repeated.

### 4.2 Deployed WRK-02 staging scheduler — PASS for exact generated-only lane

Source/deployment commit `c44208ffa573a65ad15319d76eb188c995dae85f`; qualification commit `61d171c35ab09d01be90e03c7d4abb1cd659a672`; machine evidence commit `3921d4001cc4e53f7b5fc4794e70d8893b400a19`; reconnect readback commit `72c13b4b0ceb98513ab3b829676924e55b650dd4`.

Exact deployed staging program SHA-256 `0812644592d03c803cfcf7cd9c02076371dee2bdf465d8c47f23684a355b1574`; systemd unit SHA-256 `2c8d0cd33775e34c175f80e53a8463afe33850ef5f45be8f6cb6566d360b91a7`. Live host readback independently recomputed both hashes; staging unit is `RuntimeMaxSec=2400s`, `Restart=no`, `KillMode=control-group`, `SendSIGKILL=yes`, `TimeoutStopSec=15s`.

Actual generated long job `93ec1add63de41708ede7da101caad7e`, invocation `04967cc10c7442bdb3eaab56c96c733a), reached systemd `Result=timeout`. Cleanup began 2,400.152621 s after active entry, left zero cgroup members and zero survivors, with 0 restarts. The durable timeout receipt hash is `6d7133d4f2f773040261772cdee8b7ddf909b33ab6a24f844873402fed3d0eb7`. Explicit cancellation and overlap rejection were also exercised; post-timeout recovery job `dd1ae1c2edb742c7bb9f96777c2ce79d` succeeded with receipt hash `1af606eb59ca217d2a05fc1d93e852833f77767436d0e08b04eeb099303bab9d`. Both hashes were independently recomputed against the serialized receipt bytes in the observer record. No retry occurred.

**PASS:** deployed generated-only staging lane proves 2,400-second systemd expiry, concurrency one, no restart, cgroup cleanup, durable receipt and recovery for that exact staging configuration.

### 4.3 Production protected fold runner — NOT ACCEPTED

Live read-only host inventory and exact unit lookup found the WRK-02 staging unit and the static qualification unit, but no `fd001-v2-fold@.service` production protected unit and no `/opt/fd001-v2-watchdog/s2_watchdog_dispatch.py` deployed dispatcher. The staging program and unit hashes match the deployed staging source, but this is not promotion evidence for the protected candidate.

The candidate protected unit source (`operational/s2/host-watchdog/fd001-v2-fold@.service`, blob `188ac123b00666bfaa0f39b86d3e26b27d4d4c85`) declares `RuntimeMaxSec=40min`, `Restart=no`, `KillMode=control-group`, `SendSIGKILL=yes` and an `OnFailure` cleanup unit. The cleanup template is blob `49d41f25f62804b94d451bb7c31882e1faf187bf`. Source/candidate settings are not deployed identities. The staging result cannot be relabelled as protected empirical deployment.

Missing production evidence: named authenticated scheduler/deployment administrator; approved protected unit/policy/controller/runtime/source manifest hashes; effective installed config and per-fold parent/dispatch chain; proof all launchers share concurrency-one lock, retries zero, no shared 3,600-s upstream parent; durable timeout receipt and process/cgroup cleanup from the exact production lane. No scheduler owner or production config export is authenticated in current records.

## 5. Runtime, base image, platform, descriptor and media identity

The final unlocked PREREG correctly marks empirical deployment bindings pending. The historical generated lifecycle provides fixture identities only:
- generated fixture SHA-256 `01344c7acf3185efe16a8890578cbdd2abdb475338ac009f838c680f8aff293a`;
- source/code digest `ca39ca3e34135821b777127db7e565f1114dfea226e7b1a2f1482132cd797b94`;
- runtime record digest `a03ea49084b56689134a9c5efa2599ff785a4f750900a52dd4bff8a84a2ab764`;
- platform record digest `db89859d00f2bc7b3c02bad17485725f2c406777fbe98ff47f38591788570e7d`;
- effective generated XML digest `ebd5f9bd51731de63f539e6f29ba286150bfff81d863f59da2ebcd96aedd21a0`.

These are not accepted protected-stage deployment identities. The nonprotected V2 deployment reconciliation found no concrete approved V2 descriptor/domain UUID, no matching domain under the source-defined name pattern, and no guest to inspect. Guest-internal `/run/s1/input`, `/run/s1/output`, `s2-trusted.service` and `/var/lib/s1-worker` therefore remain unverified; host-namespace absence is not evidence that the image lacks them. The V2 base image digest, package/runtime/dependency manifest, actual platform qualification, per-fold descriptor and media attachment identities, effective 4-vCPU/12-GiB/32-GiB allocation and deployment digest are pending. The known V1 `base.qcow2` and Fold0 media are not V2 deployment identities and must not be substituted.

## 6. Residual factual records — read-only reconciliation only

All four project HOLDs remain CLOSED / PASS; no gate is reopened here.

WRK-03 commit `c3ffbe21a78ad14be1b6b91e06fcfa502bd5e739` adds a bounded read-only observation. ENG accepts that it records exactly three immediate Fold0 media entries: `input.iso` 0400, `output.raw` 0600, `overlay.qcow2` 0600; UID/GID 1000; no extended ACL; one hard link per observed inode. Ordinary agent access got EACCES; explicit sudo metadata receipt succeeded. The five bounded catalog jobs and inventory document their scopes; both Cinder default-project backup/snapshot queries returned errors/timeouts, not a usable catalog. The exact UUID was absent at the earlier Round32 query time. No content, image internals, ledger or protected payload was opened or hashed.

The person-to-`iot` identity/appointment register remains based on declaration, Unix account activity and current GitHub repository admin permission; it does not contain independent natural-person enrollment/appointment issuer evidence or bounded effective dates/delegation/revocation. Copy inventory remains partial: provider snapshots, external/off-host replicas, exports/downloads, alternate names/mount namespaces, caches, onward recipients, complete access logs and retention/disposition are not enumerated. The historical temporary guest-journal copy is reported removed but has no independent disposal/onward-copy receipt. These facts are recorded at their evidence scope only. This report does not reopen HOLD03 or HOLD04 and requests no further declaration.

## 7. Exact missing evidence and executable resolution

The minimum sufficient path is not another Q32 run or an arbitrary synthetic workload.

**A. Authenticated non-outcome aggregate (before any maximum-envelope claim):**
1. Recover the already-existing issuer-authenticated role metadata record and its independent verifier digest, or use an already-authorized custodian metadata projection that contains no protected outcomes and does not consume custody.
2. Bind exactly S `9aa6b0761e25342aa264475fe3413e6dbbd3bac4`, T `5d8d8a39e2d0658c5204638671801111b379ff3a`, the adopted supplement, all five opaque fold identities, role/fold membership digests and candidate source inventory.
3. Produce the required schema `fd001-v2-non-outcome-bounds-v1`: trajectory maximum and sum per role/fold; support row count, encoded width and eligible occurrence maxima; seven residual artifact ceilings; input/package/upstream byte ceilings; phase disk coexistence and runtime bounds; issuer/record/subject digests and exact input SHA-256; independent verifier identity and signature/attestation.
4. Validate the aggregate with the pinned sizing-only tool. It must not be labelled Stage0 PASS unless complete and authenticated. If the original issuer record cannot be located, record it as unavailable; do not infer bounds from encoding ceilings or model-size metadata.

**B. One source-bound generated maximum-envelope physical measurement, only after A passes:**
1. Construct one nonprotected generated fixture whose sizes and multiplicities are exactly derived from A, bound to accepted S/T and all five fold commitments; do not invent density/length values or use protected outcomes.
2. Run the exact pinned candidate pipeline with 4 vCPU, 12,288 MiB guest RAM, 32-GiB output, one guest, 1,800-s invocation cap and 2,400-s staging watchdog. Do not execute protected SHIFT/TEST.
3. Capture, on a single monotonic timeline: allocated bytes/free/reserved blocks/filesystem identity at package+upstream/ISO, output, extraction, reconstruction, seal staging and cleanup; worker cgroup peak/OOM counters and guest MemTotal; QEMU RSS/cgroup peak; controller RSS/cgroup peak while both dictionaries/projections are live; host MemAvailable and concurrent workload inventory; effective guest XML/vCPU/memory and disk size; elapsed time and durable receipts.
4. Acceptance criteria: output filesystem usable-free reserve >=20% at every required admission/seal point; all host phase coexistence fits the declared filesystem budgets; measured worker/controller/QEMU/host peaks fit an explicit host reserve above 12-GiB guest allocation with no OOM/limit event; all stages complete within 1,800 seconds; no retry or expansion. Publish exact source/fixture/runtime/platform/base/descriptor/media and measurement hashes.

**C. Production identity and runner export (read-only until separately authorized):**
1. Deployment owner supplies a sanitized nonprotected V2 descriptor identity (study/run/UUID, descriptor digest, exact disk/media references), source manifest, dependency/runtime manifest, base image digest, platform/host qualification and deployment revision.
2. Read-only verify the exact production domain XML, effective memory/currentMemory/vCPU/output bytes and guest-internal mounts/worker service, without starting it or traversing protected payloads.
3. Obtain authenticated scheduler export for the actual protected lane naming administrator, immutable config revision/hash, parent chain and dispatch event; prove independent 2,400-s per-fold timeout, global concurrency one, zero retries, no shared 3,600-s parent, durable terminal receipt and complete process/cgroup reaping. The staging qualification is reusable but does not substitute for this production export.

No additional experiment should run until the authenticated aggregate bounds exist. No Q32 rerun, protected payload inspection, V1 mutation, deployment mutation, registry lock, SHIFT or TEST was performed.

## 8. Final independent decision

| Area | ENG disposition |
|---|---|
| Adoption/supplement/PREREG byte identity | PASS — exact unlocked identities verified |
| V2 resource code tuple | PASS — source validation only |
| 12-GiB guest resource adequacy | NOT ACCEPTED — maximum worker/host envelope absent |
| 32-GiB storage adequacy | NOT ACCEPTED — authenticated five-fold artifact bound absent |
| Existing Q32/lifecycle/opaque/serializer qualifications | ACCEPTED within exact historical scopes; not repeated |
| Staging 2,400-s watchdog | PASS — deployed generated-only lane |
| Dispatcher D32 corrections | PASS — candidate source + 14/14 focused CI |
| Production protected watchdog/deployment | NOT ACCEPTED — no deployed production unit/config/parent chain |
| Runtime/base/platform/descriptor/media identities | PENDING — generated identities cannot substitute |
| Residual factual record | Read-only scope reconciled; owner-closed HOLDs remain closed |
| **Final ENG technical/resource acceptance for PREREG lock** | **NOT ISSUED — exact dependencies above remain** |

This is the minimum evidence gap, not a new project HOLD. The candidate resource tuple remains unapproved for allocation. The V2 PREREG remains unlocked. Scientific freeze and adopted supplement are unchanged.
