# FD001 V2 conditional sizing worksheet

Scope is one admitted fold of one role at the integrated source `6053fa57d07795268aaf0fccfb59dd2ec2bd728b`. Calculate all five folds separately. Keep every earlier fold's retained media and evidence in the next admission baseline. Keep the final role embargo independent. The calculator accepts aggregate bounds only, so preparation requires no role payload, roster, estimator contents, probabilities, warning outcomes, or per-engine endpoint list.

## Trajectory and serialization

Let `T = sum(engine trajectory cycles)` for the one 20-engine role. The accepted layout gives the following enforced counts and conservative cycle ceilings.

| Role | Runs per fold | Reporting keys | Trace cycles at most | Decision-aware monitor slots M at most | Raw population fields per slot, diagnostics / reports |
| --- | ---: | ---: | ---: | ---: | ---: |
| Validation | 1,280 | 3,318 | 64T | 12T | 8 / 1 |
| Final | 640 | 660 | 32T | 6T | 5 / 1 |

Endpoint and packet encoding permit values through `2**32-1` per engine. Contiguity plus exactly 20 engines gives an encoding ceiling of 85,899,345,900 role cycles. This is far above an operational bound. The frozen cohorts and upstream contents are finite and fixed by opaque commitments. The commitments expose no bound on reachable lengths or support widths through the reviewed metadata. The 362-cycle Q32/serializer fixture and 7,200 covered Q32 dense slots are observations. Even the 86,880-slot fully dense extrapolation is conditional arithmetic.

For each fold, supply a jointly selected 20-engine envelope for the role trajectory maximum and sum, `max+19 <= T <= 20*max`. This is a form constraint on the supplied pair. Independently loose ceilings can be valid outside that relation. Given authenticated independent ceilings `M0` and `T0`, with `M0 >= 1` and `T0 >= 20`, an issuer can tighten them to `M = min(M0, T0-19)` and `T = min(T0, 20*M)`. Each engine has at least one cycle and at most M, so the normalized pair still bounds the same workload. The issuer must attest that pair. The validator does not silently rewrite signed inputs or treat the ceilings as attained maxima. The loader accepts unique positive support row keys and predictor membership, plus exact strata and row counts. It does not impose a useful operational row count or digit-width limit for frozen `row_keys`. Let `R` be authenticated maximum rows per emitted raw population and `W` the maximum byte length of one canonical compact `[engine,cycle]` within it, including inner brackets. The compact array costs at most `L = 1 + R*(W+1)` bytes for a nonempty population. Use zero occurrences when the authenticated bound establishes no population. Count each emitted copy even when objects or values share an identity:

- Diagnostic request values contain at most two no-request populations, at most two paid/free populations, and at most one V0 or subset-minimum population per slot. The two reductions are mutually exclusive. Validation adds up to three separately selected four-outcome forecasts with `row_keys`. The final role skips those forecasts.
- The V0 reporting metric adds up to one more per decision-aware monitor slot. The other registry metrics do not add another raw population. Forecast per-engine count arrays and report lookup `support_table` entries are separate serialized structures. They remain in the residual budget along with every wrapper and notional delimiter around the excluded arrays.
- For each file `a`, attest `H[a]`, the upper byte count of the complete canonical UTF-8 file excluding only the byte spans of those raw population arrays. This includes field names, commas and colons outside those spans, record/container overhead, packet hex, numbers and exact fractions, state/support table counts, report and paired-state reductions, projection hashes, sidecar values and all other bytes. `H` is per file and already includes every occurrence of those other structures. No averages or double counting of an already-included raw population.
- With authenticated array occurrence ceilings `N[a]`, calculate `B[a] = H[a] + N[a]*L`. Use the source ceilings in the table times `M` if no tighter independent occurrence proof is available. The validator rejects above-ceiling inputs. Set `N=0` for the other five files. Name all seven files: `protected-plan.json`, `probability-streams.json`, `replay-evidence.json`, `diagnostic-evidence.json`, `reporting-results.json`, `protected-result.json` and `worker-telemetry.json`.

A conservative residual proof can count each repeated non-population record by its maximum canonical record length times an upper occurrence count, then add all structural/static bytes, including nested and aggregate fields. A high-water sample by itself is insufficient. Neither the per-fold frozen row/width bounds nor complete residual ceilings are supplied by the existing records. No generated fixture can substitute for the missing authenticated bounds. A generated fixture becomes useful only after those bounds name the workload it must dominate.

## Disk equations

For allocation unit `b`, `alloc_b(A) = sum(ceil(B[a]/b)*b for a in A)`. A documented extra allowance covers filesystem-specific allocation beyond those file rounding terms, including directories, extent blocks, transaction/metadata changes and any separate physical allocation. Do not assume sparse allocation, compression, copy-on-write or inline-data savings. A raw image's host footprint and its guest ext4 occupancy are separate capacity tests.

**Guest:** nominal raw `D=34,359,738,368 B`. For ext4 block size `b`, initial free blocks lower bound `F0`, reserved blocks upper bound `R0` and incremental overhead upper bound `E`, plan `U_lower=(F0-R0)*b - alloc_b(all seven) - E`. Require `5*U_lower >= D`. The nominal payload ceiling before overhead is 27,487,790,694 B, the minimum worker-usable reserve is 6,871,947,674 B, or 6,871,949,312 B at 4-KiB granularity. For actual detached acceptance the source uses `free_bytes - reserved_bytes` from ext4 counters, verifies clean identity and positive raw allocation, and rechecks the reserve at the host receipt. It also checks total logical output length against `D`. The reserve check occurs after worker writes.

**Host:** let media `R = rounded_host(D)` at full host allocation, `O` be overlay allocation cap and `I` be ISO cap including padding, directory and tool overhead. Baseline already includes retained base and fixed inputs, plans, custody receipts, prior folds and existing durable controls. Charge new target allocations at full bounded size without taking credit for sparsity. `A` is evidence-filesystem allocation for the package/upstream staging copy plus the canonical `release.json`, `consumed.json` and `plan.json` copies. Preserve original package/upstream bytes. `X` is one detached extraction copy of seven files. `J` bounds one detached guest journal scratch tree. `Z` is allocation of six staged science files, the host worker and resource sidecars outside staging, and staged `sealed.json` and `completion.json`. It equals `alloc_evidence(all seven)+alloc_evidence(protected-resource, sealed, completion)`. Account for all other concurrent allocations via a separate bounded residual per pool, including host and guest tooling scratch, filesystem metadata, journals, scheduler receipts and failure/restore overhead that can grow disk usage.

| Phase | Media contribution | Evidence contribution |
| --- | --- | --- |
| Prepare | R+O | Baseline plus residual |
| Attach and xorriso | R+O+I | A plus residual |
| Run / detach | R+O+I | Residual |
| Extract | R+O+I | X plus residual |
| Detached journals | R+O+I | J plus residual |
| Rebuild | R+O+I | Residual |
| Seal / retain | R+O+I | Z plus residual |
| Failure/quarantine | R+O+I | max(A,X,J,Z) plus failure-inclusive residual |

Extraction's temporary tree is removed before the journal/rebuild/seal phases. The extracted bytes persist in memory. Journal scratch is removed before rebuild. Staging and final seal refer to the same renamed directory. In the failure case this worksheet assumes one fold, no subsequent prepare until reconciled, and no overlapping temp trees introduced by a cleanup actor. Bound any additional failure artifact in the residual. Cleanup has to verify that premise. Host peak on one shared filesystem is the maximum of the **sum in each phase** including media and evidence residuals. With split filesystems take each pool's maximum independently. Verify controller free-space checks at both pre-attach and pre-launch: 96 GiB on a shared filesystem, or at least 32 GiB media and 64 GiB evidence if split. These are admission floors. A runner also needs enough free bytes for the calculated phase charges against their declared baseline.

## Memory equations

Use exact byte values from the same fold. Let `P` and `U` be total input package and accepted upstream byte caps, `G` the largest canonical staged metadata item, `B` all seven output byte caps, and `S` the six science byte caps. Let `Z_bytes` be the sum of the three named new seal-sidecar byte caps, excluding the existing worker bytes already in `B`. Let `V` be the largest output or seal-sidecar member reread. Known host live-buffer contributions are:

| Phase | Named bytes in the controller |
| --- | --- |
| Prepare | No output buffers (other controller working set separately bounded) |
| Attach | P+U+G |
| Run | U (plus retained parsed inputs in the measured/controller remainder) |
| Extract and journal | U+B |
| Rebuild | 2U+P+B+S |
| Seal/retain | U+B+S+Z_bytes+V |
| Failure | Conservative maximum of the above |

Each phase also needs a bound on controller memory **beyond** the named buffers, including row/DataFrame copies, accepted models and families, retained traces/branch replay state, canonical object graphs, JSON strings, encoding transients, subprocess output, verification/copy temporaries and allocator/process overhead. Per phase track host QEMU charge **including guest backing** and a disjoint other-host charge including libguestfs, ISO tool, extra cache/service/OS charge and failure handling. When QEMU has detached, its workload charge is zero. Libguestfs may still use an appliance during later phases. The host requirement is the maximum of the phase sums over disjoint charges, compared to a separately justified usable host budget. The controller's `MemAvailable >= 12 GiB` at both admission checks is a floor. The guest check is `P+U+B+worker_other+guest_OS_other <= guest_MemTotal_lower <= 12 GiB`. Use a defensible guest MemTotal lower bound for the pinned 12-GiB configuration because addressable guest memory can be smaller than assigned RAM. The worker remainder includes all in-guest parse/replay/serializer transient storage. The guest OS remainder counts disjoint charges within that MemTotal. Both equations are conditional. These reports do not treat configured guest RAM as an additional independent host physical allocation or add process RSS values that double count shared pages. Use a defensible cgroup charge or measured disjoint accounting at aligned cut points.

Two live serialized science copies at the nominal payload limit could alone total 54,975,581,388 B. In the real rebuild there is one worker sidecar and other input/working memory, so the exact expression is `B+S` before remaining buffers. This is arithmetic, not a measured or conservative complete RSS bound.

## Physical receipt reconciliation

| Retained evidence | Measured scope and legitimate closure |
| --- | --- |
| Lifecycle `job_20567451a5ed` | Exit 0 in 81.37 s. Verified effective 4 vCPU, 12 GiB guest and clean 32-GiB logical disk with 275,161,088 B allocated. Worker cgroup 248,872,960 B peak and worker RSS 171,372,544 B. Separately observed controller RSS peak 172,134,400 B, QEMU RSS peak 1,137,377,280 B, minimum host MemAvailable 59,830,263,808 B, and minimum root filesystem available 685,216,243,712 B. Scoped ACL restoration and no surviving job/guest after successful exit are documented. |
| Opaque copy `job_d3eabcf43939` | Exit 0 in 67.65 s. 19,137,697,920 B payload, 14,347,235,328 B reported output free (41.756%), 19,137,720,320 B each extraction and staging allocation, 38,562,574,336 B host disk delta, 38,293,143,552 B RSS, minimum host MemAvailable 22,573,543,424 B. Copy bytes matched. Seal copy reclaimed, image/payload retained. No guest or scientific payload. |
| Q32 `115e3f457c9ec5f92ac71a738c9c1febb62e6054` | One generated 8-GiB-class case. 4,916,844,824 B observed science, 83.19% usable reserve, guest cgroup peak 8,026,198,016 B of recorded MemTotal 8,327,053,312 B, 0 OOM, sampled QEMU RSS peak 8,584,511,488 B. Controller high-water unavailable. |
| 48-slot Cloud fixture `59df5293c2612dd1fed3b1ee5bf6535641a215ca` | Exit 0 in 32.518 s, 30,094,286 B serialized, 60,256,256 B scratch allocation peak, 189,358,080 B serializer RSS, 318,750,720 B controller RSS, 427,642,880 B sampled workspace cgroup peak, exact copy hashes and empty scratch. The ISO and detached media boundaries were represented with local adapters. |

The receipts close their own allocation, byte-integrity, reserve and cleanup subchecks. Peaks across these rows are never summed. Even the per-component lifecycle maxima are from different samples within one run. A 4-vCPU effective configuration does not show maximum elapsed time for an unknown fold. [ENG resource receipts and interpretation](https://github.com/bershaa0/thesis-agentic-semcom/blob/54ac50a8243a00d40b8d7cd74193d09b4e50f24a/handoffs/ENG_FD001_V2_resource_adequacy.md)

## Minimum runner and evidence contract

Only after a verified non-outcome upper envelope exists, use a separately authorized nonprotected Architecture C runner with the approved Linux, interpreter, base, libvirt/QEMU, xorriso, guestfish, ext4 and controller identities. It must provision the effective 4-vCPU, 12-GiB, one-guest scope and 32-GiB detached ext4 image and satisfy both attested dynamic budgets and the actual controller floors. It must support read-only detached inspection, real ISO and extraction/rename path, authenticated host/guest cgroup and process identification and memory/OOM counters, phase-aligned durable disk/RAM/CPU/elapsed/byte-integrity evidence and scoped teardown. Retain guest OS and worker use, disjoint host charges and MemAvailable, allocated bytes per pool, initial/terminal free/reserved/usable counters and identity, artifact/receipt hashes, and verified cleanup. Demonstrate phase peaks at the justified envelope and show the inner 1,800-second and independent outer 2,400-second boundaries under the unchanged role and workload constraints. Scheduler evidence is a separate owner dependency. An undersized workspace or a fixture chosen by analogy cannot provide this record.
