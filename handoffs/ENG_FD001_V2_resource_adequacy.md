# ENG — FD001 V2 resource adequacy and runner verification

**Disposition: CONDITIONAL/HOLD.** The candidate resource tuple is source-bound and its effective guest allocations are verified by code inspection. The retained generated Q32 storage observation is useful but does not establish a universal per-fold or simultaneous-copy maximum. Host/controller memory adequacy, current host headroom and the independent external 2400-second watchdog cannot be verified from available evidence. No acceptance, RES concurrence or researcher adoption is implied.

## Scope and identities

- Repository: `bershaa0/thesis-agentic-semcom`
- Branch: `eng/fd001-v2-resource-adequacy`
- Assessment base: `3befba3fc72e301143efcd0346bcc7fbfb19b39a`
- Branch assignment commit: `953116af50070a2d8d4cfb9408e7f318417450b3`
- Q32 accepted generated qualification: `115e3f457c9ec5f92ac71a738c9c1febb62e6054`
- V2 authority candidate: `1b8a134f15fca6d809aafeec3d7104abf633cbc9`
- Candidate tuple: 4 vCPU, 12,288 MiB guest RAM, 34,359,738,368-byte (32 GiB) output, one guest, 1,800-second maximum invocation, sequential folds.

This is a documentary/development-derived assessment only. No Q32 rerun, protected path or artifact access, extraction, registry creation, deployment, SHIFT, TEST, V1 mutation or main merge occurred.

## Source identities reviewed

All source identities below are Git blob SHAs at assessment base `3befba3fc72e301143efcd0346bcc7fbfb19b39a`, unless a separate Q32 source is stated.

| Evidence | Path | Blob SHA |
|---|---|---|
| Q32 sizing recipe | `handoffs/CDX_FD001_q32.md` at Q32 commit | `36fa7c4dcea4d712322eb9896b0bef2af0e0d81a` |
| Q32 terminal record | `handoffs/ENG_FD001_q32_terminal_acceptance.md` at Q32 commit | `7c3cf6a4d7c0cb85e3f830c7c1f0c44f112c1149` |
| Q32 final technical disposition | `handoffs/ENG_FD001_q32_final_technical_disposition.md` at Q32 commit | `351f6dd4e51ab1ee2031884164bade36fbee0b5c` |
| Q32 execution clearance | `handoffs/ENG_FD001_q32_execution_clearance.md` at Q32 commit | `843abaed16e7e1747b7c4f8706833be9e58adfdb` |
| Resource correction proposal | `handoffs/ENG_FD001_bounded_resource_correction.md` | `28c7568913e74e22269c6dd18fb15aef377ded87` |
| V2 resource authority | `src/thesis_lab/s2_trusted.py` | `1173f2bf902586814fe62966afffcf8728657111` |
| V2 descriptor/launch/harvest controller | `tools/s2_trusted_controller.py` | `816df651d97b6970e8404671680853789be39f3b` |
| Guest worker | `tools/run_s2_trusted.py` | `e00a7190ab315d3f7aba7d337df4b26bbcdb9b1b` |
| Effective domain and media preparation | `tools/s1_trusted_controller.py` | `16c9548bde8e25d43b442fcef47825f8f21a65ff` |
| VM launch/verification | `tools/s1_controller.py` | `aea7b9e00ec3d044f93777689b036522b677bed3` |
| Worker service | `operational/s2/architecture_c/s2-trusted.service` | `10ebade04e345c566847e34d0029623d9ac88b11` |

## 1. Storage assessment

### Retained Q32 observation — one generated fold only

The accepted Q32 final technical disposition reports:

- Six scientific artifacts: **4,916,844,824 bytes**.
- Worker sidecar: **2,616 bytes**.
- Output image logical allocation: **34,359,738,368 bytes**.
- Output image allocated on host: **5,190,086,656 bytes**.
- Guest filesystem free: **28,584,865,792 bytes**, reported as **83.19% usable free**.
- Exact inventory: six science files plus worker sidecar; detached hashes and lengths matched; empty `lost+found`; clean `S1_OUTPUT`.
- Actual artifact categories: replay 334,087,480 bytes; diagnostics 3,414,865,087 bytes; reporting 1,166,233,198 bytes; remaining plan/stream/result members together 1,659,059 bytes.

These are observed sizes for the one generated physical fold, not maxima over five folds or arbitrary supported populations.

### Conditional Q32 planning envelope

The Q32 procedure specified the following artifact ceilings for its exact synthetic stimulus:

| Artifact group | Conditional ceiling (bytes) |
|---|---:|
| Replay | 3,795,845,120 |
| Diagnostics | 6,194,041,440 |
| Reporting | 8,074,069,536 |
| Plan, streams, result and worker combined | 1,073,741,824 |
| **Total** | **19,137,697,920** |

The 20%-reserve threshold for a 32-GiB allocation is 25.6 GiB = **27,487,790,694 bytes** (rounded down). The conditional Q32 ceiling is 8,350,092,774 bytes below that threshold. The Q32 recipe also accounts for 4,462,876,800 bytes in repeated compact support arrays (three diagnostic populations plus one reporting population); those arrays are part of the artifact ceilings, not an additional amount to add again.

**This is not an established general upper bound.** The Q32 recipe explicitly describes the residual per-file allowances as assumptions to be checked against its stimulus. Dense support in every decision slot can exceed the allocation. Q32's physical execution launched only fold 0; folds 1–4 were not launched. No five-fold per-fold maximum is evidenced.

### Copies, staging and peak occupancy

Source flow reviewed:

1. `attach()` copies package and upstream inputs into a temporary staging tree before creating the ISO. Original package/upstream files remain present. Their byte sizes and peak combined occupancy are not retained in the Q32 handoff.
2. `read_outputs()` downloads all guest members to a temporary directory, then reads them into a host `files` dictionary. The temporary directory is removed before `read_outputs()` returns.
3. `seal_rebuilt()` retains that `files` dictionary while calling the authoritative rebuild, which constructs a second complete output dictionary for equality comparison. It then writes the operational sidecars and a separate `.s2-seal-staging` copy, verifies the staged bytes and atomically renames the staging directory to the sealed destination.
4. Cleanup/restoration is performed after guest shutdown; the output image remains until scoped cleanup. The Q32 report verifies final cleanup and sealed hashes, but does not retain phase-by-phase host filesystem high-water measurements.

Thus extraction-temp disk bytes and seal-staging disk bytes are sequential, not simultaneous in this code path; the raw output image/media and package inputs coexist with either phase. In host memory, the original output dictionary and rebuilt dictionary coexist during reconstruction. At the conditional Q32 ceiling this alone could be **38,275,395,840 bytes** across two serialized dictionaries, before DataFrames, upstream inputs, parser/serializer temporaries, controller runtime or logs. At the actual Q32 output size, two copies would be 9,833,689,648 bytes, also before those other objects. These are arithmetic copy footprints, **not measured process RSS bounds**.

The controller's disk admission function requires:
- if media and evidence share a filesystem: free media space at least 3 × output capacity = 96 GiB;
- if separate: media free at least 32 GiB and evidence free at least 64 GiB;
- evidence free at least 2 × output capacity in either case.

It samples this before launch and again at launch. This is useful admission headroom, not a phase-by-phase occupancy measurement or a guarantee against concurrent host disk consumers. The 19.138-GB conditional artifact ceiling does not include measured package/ISO copies, logs or all filesystem overhead.

**Storage decision:** the retained Q32 workload passes its observed storage reserve; the exact-stimulus planning allowance is below 25.6 GiB. A universal per-fold serialized maximum and a measured all-phase peak for the candidate tuple are **not established**. Storage is therefore CONDITIONAL, not an unconditional PASS.

## 2. Worker, controller and host memory

Retained Q32 observations:
- worker cgroup peak: **8,026,198,016 bytes**;
- guest `MemTotal`: **8,327,053,312 bytes**;
- zero OOM events;
- QEMU sampled maximum RSS: **8,584,511,488 bytes**;
- QEMU host cgroup charge: unavailable;
- controller peak RSS/high-water: not retained.

The worker peak was 96.39% of the observed guest MemTotal. This was an 8-GiB-class Q32 guest, not the proposed 12-GiB guest. It is a single generated workload observation and cannot be scaled linearly or promoted to a worst-case bound.

The controller path holds input rows/endpoints and upstream projections, downloaded artifact bytes, and then both original and reconstructed output dictionaries. No complete controller RSS/cgroup high-water or host extraction peak was recorded. The systemd service enables memory accounting but sets no `MemoryMax`; worker telemetry accepts an unlimited `memory.max`. The 12-GiB descriptor controls guest memory, not a hard host-side process/cgroup memory ceiling.

The host admission check tests only `MemAvailable >= descriptor.memory`. It does not reserve a separately evidenced allowance for QEMU overhead, controller reconstruction, package/ISO creation, extraction, filesystem cache and concurrent host workloads. Q32's initial clearance recorded MemAvailable 59,643,824 KiB (about 56.9 GiB), but this is a historical snapshot for that run, not current host headroom or a during-run minimum.

**Memory decision: HOLD.** No defensible maximum simultaneous worker/controller/serialization/extraction footprint, no QEMU host cgroup bound, and no controller high-water measurement are available.

## 3. Host headroom and runner availability

The enrolled SentinelX host `rancher-server` (`host_1681c0106c31b35e`) was checked for this assignment and is **offline**. Its last connection was 2026-12-13 08:56 UTC; it disconnected at 09:05 UTC. No host command was run.

The repository tree at the assessment base contains no `.github/workflows/` files and no external runner/watchdog configuration. GitHub Actions returned no workflow runs for the assignment commit or the assessment base. Therefore there is no current, inspectable source for actual runner concurrency, admission snapshots, independent watchdog configuration or retry behavior.

No protected directory or artifact was inspected. No actual current host memory, disk, process or concurrent workload state can be reported.

## 4. Runtime and independent watchdog

### Internal protected invocation ceiling — source verified

- V2 `official_lock()` requires the exact tuple [4 vCPU, 12,288 MiB, 32 GiB, one guest] and requires `resources.seconds` to be an integer from 1 through 1,800.
- The CLI sets `SCOPE_SECONDS` from the attested receipt; `remaining(start)` clamps it to at most 1,800 seconds.
- Protected execution starts the monotonic deadline before attach/packaging. `BudgetTools.call()` passes remaining time as subprocess timeout; observed launch/shutdown and the rebuild/seal/commit path check the same remaining deadline.
- The protected path uses observed launch and remaining-time shutdown. The 7,200-second shutdown wait visible in `execute_fold()` is in the nonprotected branch, not the protected branch.
- The worker rejects elapsed intervals over 1,800 seconds. The systemd unit has `Restart=no`. The ledger uses one-use consume and launch transitions.

No 3,600-second shared parent deadline or automatic retry was found in the inspected repository-owned protected execution path. This source review does **not** establish external scheduler behavior.

### External 2,400-second watchdog — NOT VERIFIED

The Q32 recipe documents a separate 2,400-second outer watchdog per sequential fold, zero retries and separate preparation/close steps. That is a requirement/procedure, not evidence of actual runner enforcement.

Because the only enrolled runner is offline, and there is no repository runner configuration or associated Actions run, ENG could not inspect the live scheduler, test cancellation at 2,400 seconds, establish one watchdog per fold, or exclude a shared 3,600-second parent timeout or external automatic retry.

## 5. Effective allocation and nonprotected ceilings

Source review confirms the intended V2 binding chain:

1. V2 `official_lock()` checks exact resource values [4, 12,288 MiB, 32 GiB, one guest] and `seconds <= 1800`.
2. `tools/s2_trusted_controller.py` passes protected-stage caps of 12,288 MiB and 32 GiB into spec validation and separately validates the exact protected descriptor ceiling.
3. The descriptor is bound to the registry request and the attested resource tuple; `official_lock`/stage admission compares descriptor `memory`, `vcpus` and `output_bytes` with resources.
4. `prepare_media()` truncates the raw output image to descriptor `output_bytes`; effective libvirt XML is generated from the descriptor.
5. `effective_domain()` checks both `memory` and `currentMemory` against descriptor memory, and static `vcpu` against descriptor vCPU count. The launch path records and checks effective XML/process identity.

This verifies code-level binding. It is not a live 12-GiB guest observation; Q32 used the earlier 8-GiB configuration.

Nonprotected/generated ceilings remain unchanged in source: 8,192 MiB and 4 GiB. The S1 defaults and S2 smoke preparation retain 4 vCPU, 8,192 MiB and 4 GiB. No V1 or scientific source was changed.

## 6. Final ENG disposition and smallest closure actions

**FINAL: CONDITIONAL/HOLD — resource adequacy NOT ACCEPTED; external watchdog NOT VERIFIED.** The effective V2 resource binding is source-verified. Q32 storage passes only for the observed generated workload and its conditional sizing assumptions. The required complete upper bounds and live runner evidence are missing. ENG acceptance remains separate from RES concurrence and researcher adoption.

Smallest additional nonprotected evidence needed:

1. **Storage/copies:** from retained generated-only artifacts or an existing maximum-envelope development fixture, provide per-file sizes and phase-by-phase disk high-water for package/ISO, guest output, extraction temporary, reconstruction, staging/seal and cleanup. Bind each record to source/fixture hashes and show peak occupancy <= 25.6 GiB with at least 20% reserve. Do not rerun Q32.
2. **Memory:** on the same nonprotected maximum-envelope reconstruction, measure worker cgroup peak, QEMU host RSS/cgroup peak, controller peak RSS/cgroup peak and peak simultaneous host memory while both output dictionaries, input projections and extraction/serialization temporaries are live. Record guest and host separately, OOM counters, and a defensible additional host allowance. If retained artifacts are unavailable, use a development-only synthetic envelope; never access protected paths.
3. **Host admission:** when the enrolled host is online, record MemAvailable, disk free on media/evidence filesystems and all concurrent workloads at preparation, immediately before launch and through the guest run. Demonstrate a separately measured host-side reserve beyond the full 12-GiB guest allocation.
4. **Watchdog:** inspect and hash the actual nonprotected runner configuration. Provide independent per-fold job/step timeout=2400 seconds, sequential concurrency=1, retry=0, no shared 3600-second parent deadline, plus a benign runner timeout/cancellation record demonstrating enforcement. Keep this separate from the internal 1800-second invocation.

No production code change, experiment, protected access, registry, TEST, deployment, retry, V1 mutation or main merge is authorized by this handoff.

**ENG: CONDITIONAL/HOLD.**

## Master readiness reconciliation — scoped engineering results

**Generated checks PASS on their stated scopes. Full resource and deployed watchdog adequacy HOLD.** The lifecycle receipt shows an effective 4-vCPU, 12-GiB VM and clean 32-GiB logical output. The one generated smoke measured 248,872,960 B worker cgroup peak, 172,134,400 B controller RSS, 1,137,377,280 B QEMU RSS and 59,830,263,808 B minimum host MemAvailable. Physical output allocation was 275,161,088 B. The separate opaque run retained 14,347,235,328 B output free after 19,137,697,920 B payload, reached 38,562,574,336 B host disk delta and 38,293,143,552 B copy process RSS, with minimum host MemAvailable 22,573,543,424 B. The peaks belong to separate executions. [Lifecycle](../evidence/eng/fd001-v2-generated-lifecycle-2026-12-14.json) · [Opaque and watchdog](../evidence/eng/fd001-v2-storage-watchdog-2026-12-14.json)

CDX measured the 48-slot serializer/controller fixture once and recorded 30,094,286 B serialized, 60,256,256 B peak scratch allocation, 189,358,080 B serializer RSS and 318,750,720 B controller RSS, with exact copy verification and cleanup. The master review independently checked the source and receipt hashes and reused this measurement. Source arithmetic separates trajectory encoding ceilings, role cycle sums and structurally possible support fields from the maximum reachable with the frozen inputs. The 362-cycle fixture, 154,961-byte support array and observed Q32 layouts cannot certify the reachable maxima. [CDX storage source bounds and local evidence](https://github.com/bershaa0/thesis-agentic-semcom/blob/e56937318770e52851effaa9173b3b36003237d0/handoffs/CDX_FD001_V2_storage_envelope_closure.md)

The candidate now rejects detached empirical V2 output with less than 20% worker-usable reserve after deducting reserved-block bytes. It checks before extraction and again before accepting the worker receipt. The nominal successful payload limit before ext4 overhead is 27,487,790,694 B. The guard stops an undersized result; it cannot make serializing it feasible or qualify a maximum fold. Thirteen focused generated checks passed on the storage patch and 30 combined checks passed on the integrated candidate, including two exact allocation and one-guest checks. These are candidate technical results. A final binding of implementation/source/runtime/base/platform/media, contemporary research-host reserve and a bound or physical maximum-envelope record for all phases remain required. No approved operating values or scientific code changed. [Integrated test evidence](https://github.com/bershaa0/thesis-agentic-semcom/blob/3c2ce46086cca876c87644630982cf7a4c38f65b/evidence/cdx/fd001-v2-integrated-generated-tests-2026-12-14.txt)

V1's internal monotonic 1,800-second controller deadline, local quarantine and restoration are reused. Its terminal failure record does not establish an independently deployed deadline or process-tree termination. The separately retained V2 local tests do not resolve the external scheduler's 3,600-second ceiling, dispatch-time deadline, parent ancestry, retry and concurrency, administrator, configuration revision or cancellation evidence. Independent deployed watchdog gate remains HOLD. [V1/V2 compatibility](https://github.com/bershaa0/thesis-agentic-semcom/blob/ed13e362c056c03c0d3edd0bc49af58c89426461/handoffs/CDX_FD001_V2_external_watchdog_closure.md)

No lifecycle, opaque storage or Q32 workload was repeated. No V1 modification, protected access, host access, scheduler or service mutation, deploy, registry, precommit, SHIFT or TEST occurred.


## Round 01 — independent ENG disposition (2026-12-15)

Superseding interpretation of the current open resource gate, not a reset of earlier accepted evidence. Reviewed CDX closure 26a9441cbb4e1293a2d1f19b64ba45fb51401c89 and exact PR12 head 70061bcadc158634a93cac164a799f497bf3994e. See [CDX independent review](ENG_FD001_V2_round01_CDX_review.md), [PR12 review](ENG_FD001_V2_round01_PR12_review.md), and [PLNR execution package](ENG_FD001_V2_round01_PLNR_execution_package.md). Existing ENG branch starting HEAD verified 54ac50a8243a00d40b8d7cd74193d09b4e50f24a. No host access or old qualification rerun.

| Sub-gate | ENG disposition |
|---|---|
| Source group/monitor/array ceilings and conditional byte/phase arithmetic | PASS within the assumptions recorded |
| V2 worker raw-length correction | PASS on source inspection; integration/runtime rebind pending |
| Detached usable reserve guard | Prior scoped generated PASS reused |
| Effective 4-vCPU/12-GiB/32-GiB allocation | PASS for recorded generated lifecycle; exact deployment identity/current readback pending |
| Q32 generated storage and zero-OOM result | PASS for exact observed stimulus; no extrapolation |
| Opaque generated copy/reserve | PASS for exact documented payload/copy scope |
| 48-slot serialization/copy | PASS for exact documented local fixture |
| Bounds intake validator | HOLD on known-minimum consistency defect ENG-R01-01; CDX correction |
| Reachable five-fold artifact maximum and full phase disk | HOLD |
| Worker peak memory and CPU/time for reachable maximum | HOLD |
| Controller/QEMU/host co-timed memory and current headroom | HOLD |
| Overall resource adequacy | HOLD |
| PR #12 exact-head regression/workflow | PASS |
| Deployed watchdog, RES factual/scientific acceptance | Separate HOLDs unchanged |

### Reused receipts, separate observations
- Q32 115e3f457c9ec5f92ac71a738c9c1febb62e6054, final report blob 351f6dd4e51ab1ee2031884164bade36fbee0b5c: 4,916,844,824 B science, 83.19% reported usable reserve, 8,026,198,016 B worker cgroup peak / 8,327,053,312 B guest MemTotal = 96.387%, zero OOM, QEMU sampled RSS 8,584,511,488 B. Controller peak absent. One 362-cycle generated fold.
- job_20567451a5ed lifecycle receipt blob 2c1f88fca4931f4baa901c79d374440b17f3682d: 81.37 s exit0, 4 vCPU, 12 GiB guest with actual MemTotal 12,542,341,120 B, 32 GiB logical clean image, 275,161,088 B allocated, worker peak 248,872,960 B, controller RSS 172,134,400 B, QEMU RSS 1,137,377,280 B, min host MemAvailable 59,830,263,808 B, zero worker OOM and scoped cleanup. Small synthetic PRED lifecycle only.
- job_d3eabcf43939 receipt blob f3c2f7232799c7cb955c24d2a34dc2db97417b79: 67.65 s exit0, 19,137,697,920 B payload, free 14,347,235,328 B (41.756% of logical disk as reported), extraction/staging each 19,137,720,320 B, host disk delta 38,562,574,336 B, copy RSS 38,293,143,552 B, min MemAvailable 22,573,543,424 B. No guest. Copy equality and staging reclamation; image remains. Reported fixture reserve accepted on prior scope, not a new free-minus-reserved readback.
- 48-slot receipt 59df5293c2612dd1fed3b1ee5bf6535641a215ca, evidence blob eaeeef278a26c843e6fe243592aca3c7c1d788fd: 30,094,286 B serialized, 60,256,256 B scratch allocation, serializer RSS 189,358,080 B, controller RSS 318,750,720 B, sampled workspace cgroup 427,642,880 B; 32.518 s, local adapters and not physical media qualification. Retained CDX transcript reviewed, not rerun. None of these peaks is added across jobs.

### Immediate closure dependency
Search performed via Issue #10 coordination comments including 7711853434, 7711948721, 7712593119, Issue #13 and its comment, PLNR current branch 40d337ab082976899af0797a411479053d4b254b, RES current branch 6b0b3acf2363a47f2cb5c64e8c36e275e1ce3b1c and relevant ENG/CDX trees. PLNR explicitly states previously supplied owner resource evidence is retained and will not be requested again. No authenticated five-fold aggregate envelope was located in the reviewed GitHub records; do not infer it does not exist elsewhere. PLNR must resolve the location/receipt of already-submitted evidence, bind and privately authenticate it; no duplicate owner request. In parallel CDX corrects ENG-R01-01. Minimum input per approved role/fold: exact commitments, trajectory max and sum, support row and encoded-width/occurrence upper bounds, seven residual file ceilings, package/upstream/stage inventories and byte ceilings (including mandatory known model sizes), media/ISO/extract/journal/rebuild/seal/failure allocation and disjoint memory ceilings; runtime/platform/base/media identity and current runner headroom. The pinned validator requires the complete aggregate shape and does not authenticate signatures or establish truth. If already submitted evidence fills these inputs, use it before considering any additional measurement.

Only after an accepted envelope exists, reconcile phase coverage against retained runs; run a new generated-only fixture solely for genuinely uncovered maxima. No fixture identity or full physical command can truthfully be supplied yet. Conditional intake commands and measurement/acceptance protocol are in the execution package. Existing known fixtures cannot establish maximum reachable computation or memory from payload size alone. No protected access, V1 change, deployment, registry, precommit, SHIFT/TEST or main merge. No new test execution claimed in this Round 01 report.


## Round 03 — superseding acceptance matrix

CDX corrected commit e8253e776be13bd84861c2a6b6af4849e9266994 independently reviewed; [Round 03 acceptance and evidence](ENG_FD001_V2_round03_acceptance.md).

| Gate | Current disposition |
|---|---|
| ENG-R01-01 mandatory model size consistency | PASS — focused source and extracted-function regression |
| Source-pin and schema digests | PASS — independently computed |
| Joint trajectory envelope semantics | PASS |
| CDX worker raw capacity correction | PASS — source/byte identity, unchanged scope |
| Isolated candidate integration preparation | READY — PLNR may integrate |
| Final integrated source/tooling/runtime/media rebind and tests | HOLD — not assembled yet |
| Reachable five-fold envelope and full physical resources | HOLD — authenticated aggregate evidence not yet reconciled |
| Retained physical and generated qualification subscopes | PASS — unchanged, no reruns |
| PR #12 | PASS — unchanged, not reopened |
| Deployed watchdog and RES factual/scientific acceptance | Separate HOLDs unchanged |
| Overall resource adequacy / protected execution | HOLD |

Corrected table and evidence in linked Round 03 report; prior ENG transcription errors corrected on branch without rewriting history. Local exact checkout blocked by DNS; 90 extracted-function boundary checks passed, both roles, with intake/sizing stubs. CDX nine-test transcript retained as reported, not independently rerun. Require exact full focused tests after integration. PLNR to recover and rebind already-submitted owner evidence without duplicate request. No server/protected access or deployment.


## Round 05 — superseding acceptance matrix

[Integrated acceptance](ENG_FD001_V2_round05_integrated_acceptance.md) and [rebound PLNR execution package](ENG_FD001_V2_round01_PLNR_execution_package.md). S 9aa6b0761e25342aa264475fe3413e6dbbd3bac4; T 5d8d8a39e2d0658c5204638671801111b379ff3a; CI workflow 38358f914aceea704c7da8d35bcded47529d04bf, run 49537548942/job 152517761189.

| Gate | Disposition |
|---|---|
| ENG-R01-01 and worker correction | PASS |
| Integrated source/tooling rebind and focused CI | PASS — 21 pins, 19 tests |
| Prior Q32, lifecycle, opaque-copy, serializer | PASS — exact retained scopes only |
| Authenticated five-fold aggregate envelope | HOLD — PLNR evidence location/authentication |
| Current runtime/platform/base/media and headroom | HOLD — PLNR |
| Uncovered maximum-envelope physical phases | HOLD — determine after aggregate intake |
| Deployed watchdog | Separate HOLD |
| RES factual/scientific acceptance | Separate HOLD |
| Overall resource adequacy / protected execution | HOLD |

No new qualification is yet justified. Execute rebound Stage 0 against authenticated aggregate-only inputs once located; do not request owner evidence again. No protected access, deployment or server execution by ENG. Prior test receipts remain tied to their actual commits.


## Round32 resource evidence addendum — no aggregate closure

PLNR Round32 existing nonprotected development fixture readback (job `script_job_c0b0d53049fd4411aa95ce37770dcc97`) records S2-PRED synthetic 40×34, 174,802 output bytes, process `ru_maxrss` 168,550,400 B, fit 0.703 s and rebuild verification 0.038 s with equality. Exact metadata file sizes/digests and config/fixture/plan identities are recorded in `afb431ccf69bb58c2a95af3ae12dadea93e265be`. ENG independently reviewed the structured record in [Round32 disposition](ENG_FD001_V2_round32_independent_verification.md).

This fixture is not the five-fold aggregate, a protected-workload upper bound or a physical resource acceptance. It does not supply trajectory max/sum, support row/width/occurrence maxima, seven artifact ceilings or complete phase disk/memory/time bounds. The source-manifest file digest is recorded but the manifest content was not available in the machine receipt to independently establish a fresh S/T binding. Existing 12-GiB/32-GiB lifecycle, Q32, opaque-copy and serializer qualifications remain accepted only within their original scopes; none rerun. Resource adequacy remains HOLD; no new experiment is justified by this fixture.
