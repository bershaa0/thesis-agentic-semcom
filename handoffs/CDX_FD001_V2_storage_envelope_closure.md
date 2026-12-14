# FD001 V2 storage envelope closure

**Disposition: generated serialization and controller copy checks PASS for the measured fixture. Overall V2 storage adequacy remains HOLD.** The previous 19,137,697,920-byte opaque job establishes disk and copy capacity for that exact payload. Its tuple is conditional on the published Q32 shape assumptions. The new generated check verifies the actual serialization and the copy paths at a smaller scale and reproduces the byte cost of the repeated support arrays. It cannot establish a maximum number of dense slots, a maximum complete artifact size, or co-timed production runner memory.

## Reused physical evidence

| Evidence | Results carried forward |
| --- | --- |
| Storage `job_d3eabcf43939` | On the 32-GiB output image, the 19,137,697,920-byte opaque payload left 14,347,235,328 B free (41.756% of logical capacity). Extraction and seal staging each used 19,137,720,320 B allocated. Peak host disk use delta was 38,562,574,336 B, copy process RSS high-water was 38,293,143,552 B, and minimum host MemAvailable was 22,573,543,424 B. Bytes compared equal. The temporary staging allocation was reclaimed. The final corrected evidence retains the output image and payload. |
| Lifecycle `job_20567451a5ed` | Effective configuration was 4 vCPU, 12 GiB guest RAM, and a clean 32-GiB logical output disk. Only 275,161,088 B were physically allocated. Worker cgroup peak was 248,872,960 B, controller RSS high-water was 172,134,400 B, and QEMU RSS high-water was 1,137,377,280 B. Co-timed minima were 59,830,263,808 B MemAvailable and 685,216,243,712 B root bytes available. ACL restoration, no active target guest, and no pending grants were verified. |
| Q32 `115e3f457c9ec5f92ac71a738c9c1febb62e6054` | Six serialized science artifacts totalled 4,916,844,824 B, plus a 2,616 B sidecar. Retained guest reserve was 83.19%. The physical execution covered one generated fold in an 8-GiB guest. The full dense-population arrays appeared in 7,200 slots, with three copies in diagnostics and one in reporting. |

Sources: [corrected storage manifest](../evidence/eng/fd001-v2-storage-watchdog-2026-12-14.json), [lifecycle receipt](../evidence/eng/fd001-v2-generated-lifecycle-2026-12-14.json), [Q32 terminal disposition](https://github.com/bershaa0/thesis-agentic-semcom/blob/115e3f457c9ec5f92ac71a738c9c1febb62e6054/handoffs/ENG_FD001_q32_final_technical_disposition.md). These are separate runs and their peaks remain separate.

## Generated verification

The harness checks the production source blobs against `0cca5934453f5afdd38e5303e66386128f349e77`. It uses the real `canonical` serializer, `Forecast`, `SupportedValue`, request-value and report reducers, and one 362-cycle generic fixed-age trace over constant invented risk. It constructs six schema-shaped JSON documents with 48 dense diagnostic slots and a local measurement sidecar. It issues no protected-stage dispatch. The scratch-only stage label and injected control and telemetry boundaries prevent any registry, precommit, durable consume, physical evidence, protected commit or published seal.

The controller ran the real `attach` input-copy path up to the ISO tool call and verified temporary input staging removal. Input validation was stubbed and no ISO was created. It ran the real `read_outputs` inventory validation, temp directory and full-file buffering with a local directory as the detached download transport. It ran `StageLedger.seal_rebuilt` through the rebuild equality, seal staging, fsync and staged-byte readback. A deliberate stop intercepted the commit before any journal or completion witness was written. It verified that mismatched rebuilds fail before staging and that symlink, hardlink and missing inventory fail on extraction. All fixtures and scratch paths were removed. The committed receipt contains per-file hashes and sizes, process RSS high-water, and disk and memory snapshots at each copy phase. [Measurement receipt](../evidence/cdx/fd001-v2-serialized-storage-2026-12-14.json)

Run from the repository root in the same Linux Cloud workspace, using four allowed CPU indices.

```sh
export PYTHONPATH=src:tools OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
timeout 180s taskset -c 0-3 python -B \
  operational/s2/architecture_c/measure_fd001_v2_serialized_storage.py > /tmp/fd001-v2-serialized-storage.json
```

The measured filesystem is Cloud scratch space. It has no V2 guest filesystem or pinned physical media tooling. The local sample minimum is reported separately from the retained research-host measurements. The Cloud filesystem falls below the controller's 96-GiB free-space admission when media and evidence share a filesystem, so this run exercised the copy functions directly without physical execution admission.

### Measured sizes and peaks

| Generated artifact | Serialized bytes |
| --- | ---: |
| protected-plan.json | 906 |
| probability-streams.json | 5,758 |
| replay-evidence.json | 250,473 |
| diagnostic-evidence.json | 22,390,258 |
| reporting-results.json | 7,444,891 |
| protected-result.json | 1,205 |
| worker-telemetry.json, local sidecar | 795 |
| **Total** | **30,094,286** |

| Phase | Copy logical B | Copy allocated B | Total scratch allocated B |
| --- | ---: | ---: | ---: |
| Input staging, before the ISO boundary | 155,437 | 192,512 | 376,832 |
| Serialized output retained | 30,094,286 | 30,121,984 | 30,130,176 |
| Detached extraction plus retained output | 30,094,286 | 30,117,888 | 60,248,064 |
| Rebuild after extraction temp removal | 0 | 0 | 30,130,176 |
| Seal staging plus retained output | 30,094,865 | 30,117,888 | **60,256,256** |

The run exited zero in 32.518 s. Serializer child RSS high-water was 189,358,080 B and controller RSS high-water was 318,750,720 B. Across 831 synchronous and sampled observations, Cloud disk available was at least 62,144,937,984 B and `/proc/meminfo` MemAvailable at least 34,487,033,856 B. Cloud workspace cgroup charge peaked at 427,642,880 B in the samples against a 34,359,738,368 B cgroup maximum. The disk free-space delta peaked at 60,243,968 B and available space after cleanup was 62,205,194,240 B versus 62,205,181,952 B at entry. All seven artifact byte counts and hashes matched between original and extracted copies and the originals matched again after staging cleanup. Allocated directory and file bytes and sampled filesystem free space are distinct measurements.

## Envelope decision

A 32-GiB logical disk requires at least 6,871,947,674 B of usable free space for the 20% reserve. The nominal pre-filesystem payload ceiling is 27,487,790,694 B. An actual detached check must account for ext4 overhead and reserved blocks. The opaque rehearsal and Q32 satisfy the reserve for their measured workloads.

The pinned serializer produced 154,961 B for the 14,480-row support array. The diagnostics contained three arrays per dense slot and reporting contained one. The 7,200-slot Q32 contribution is therefore exactly 4,462,876,800 B, already included in the conditional tuple. The first-to-second slot added 466,456 B in diagnostics and 155,093 B in reporting, including surrounding record fields. If all 86,880 monitor slots held those four arrays, the arrays alone would occupy 53,852,046,720 B. That calculation assumes fully dense support. The future per-fold bound must independently constrain support multiplicity and the rest of the serialization.

Remaining HOLDs are the complete per-fold artifact bound and corresponding worker-usable ext4 reserve, pinned physical ISO and package staging at the relevant size, simultaneous worker/controller/QEMU and host headroom at that size, and the independent external per-fold watchdog. The 4-vCPU, 12-GiB, 32-GiB and 20% requirements are unchanged. The test added evidence without altering production paths or the accepted operating envelope. No previous job or Q32 execution was repeated, and no protected data, SHIFT, TEST, V1 change, deployment or main merge occurred.

## Master readiness review — source bounds and V2 reserve correction

**PASS for the generated reserve guard. Overall resource adequacy remains HOLD.** The pinned controller at `59df5293c2612dd1fed3b1ee5bf6535641a215ca` accepted any positive detached free-block count. Its downstream physical receipt check did the same. A generated counter record one 4-KiB block below the approved reserve reproduced the gap without any physical fold or payload. Candidate `fa62f141e340fb7653b10b38d980e43a5784a47d` requires one unambiguous ext4 reserved-block counter and computes `usable_free_bytes = free_bytes - reserved_bytes` in the V2 empirical path before output download. The seal path rechecks the relationship and `5 * usable_free_bytes >= logical_bytes`. Historical/generated record shapes and frozen science are preserved. The bound is on admission to harvest and successful sealing. Serialization and the worker's media writes have already happened at that point.

| Bound or quantity | Source-derived result |
| --- | --- |
| Trajectory length | `s1_scope.validate_rows` requires exact endpoint equality with actual contiguous rows and caps an endpoint at `2**32 - 1`. Packet cycle fields are unsigned 32-bit. This is an encoding ceiling. The reachable maximum for each unchanged FD001 role is unavailable in the permitted metadata. The 362-cycle generated trace is a fixture dimension. |
| Role and monitor cardinalities | `ProtectedPlan.verify` and the reporting contract produce 20 engines, 64 groups for two-stream validation and 32 for the final role. Decision-aware groups number 12 and 6 (one per stream/profile/constrained-rate). For total protected-role cycles `T`, trace-cycle counts are at most `64T` and `32T` and decision-aware monitor slots at most `12T` and `6T`. A warning can shorten a trace. The syntactic `T` ceiling is 85,899,345,900, far outside operational sizing. |
| Support multiplicity | `decode_family` validates distinct row keys and up to 40 predictor IDs, with one matched support stratum per action set from `Family.common_forecasts`. The reachable max row count/encoded width per stratum needs the authenticated non-outcome metadata from the five accepted estimator families. A validation monitor slot can emit up to nine repeated support arrays by structure (two no-request forecasts, two paid/free, one V0 or subset minimum, three four-outcome action forecasts, one reporting V0). This is a conservative count of fields, not simultaneous reachability for frozen families. The exact retained Q32 pattern uses four at its covered slots. |
| Artifact ceiling | The nominal successful output budget before filesystem costs is 27,487,790,694 B. Required usable reserve is 6,871,947,674 B, which rounds up to 6,871,949,312 B with 4-KiB blocks. Actual ext4 overhead, journaling, directory allocation and reserved blocks reduce payload capacity. A complete source/data-derived serialized maximum remains unknown. |
| Temporary disk | At attach, retained inputs/media coexist with input staging plus ISO. Stage input staging is removed before launch. At harvest, output raw/overlay/ISO coexist with one extraction temporary. Extraction is removed before reconstruction, detached journal scratch and then seal staging. Seal staging coexists with the output image and operational sidecars. It is renamed atomically at publication. Peak host allocated bytes require the maximum of those actual phases plus retained assets. Admission requires 96 GiB free on shared media/evidence storage, or 32 GiB media plus 64 GiB evidence on separate filesystems. This checks free space, not every allocation or competing writer. |
| Memory and CPU | Stage reconstruction can hold both serialized dictionaries, duplicated source projections and rows, reconstructed object graphs and full JSON temporaries. Two equal dictionaries at the nominal output budget alone total 54,975,581,388 B. The retained opaque-copy rehearsal measured 38,293,143,552 B RSS at its lower size. Guest phases use the 4-vCPU/12-GiB allocation demonstrated by the generated lifecycle job. QEMU is detached before harvest reconstruction. Phase-specific maxima must include live QEMU and worker charges during guest execution and retained controller/QEMU-appliance/cache overhead during host phases. The 12-GiB guest RAM does not limit host reconstruction. |

A generated maximum-envelope qualification cannot be constructed from the existing records. It requires a non-identifying, authenticated upper bound on actual role trajectories and on frozen support row counts/encoded widths and eligible emission multiplicity, tied to the exact configuration and all five opaque fold identities. A generated fixture driven by arbitrary length or dense support would not establish that bound. No mixed FD001 data, protected endpoints, or empirical estimator records were opened to obtain it. No truncation, retuning, membership change or new scientific limit was introduced. If those bounds fit nominal capacity, a remaining physical check must verify usable ext4 reserve, combined packaging/copy high-water, peak worker/controller/QEMU/host headroom and elapsed time together on code bound to the final candidate. Reuse the existing Q32, opaque and lifecycle physical receipts and the 48-slot serializer result.

Thirteen generated tests passed in 1.68 s on the reserve patch. The synthetic counters cover exact reserve, one-block-below, reserved-block deductions, missing/duplicate/negative counters, legacy shape, rejection before download and receipt rejection. A sparse file only supplied the expected logical size and a real allocated block. Compileall and diff checks passed. The same patch was integrated with the final supplement bindings at `6053fa57d07795268aaf0fccfb59dd2ec2bd728b`. Its combined generated run passed 30 selected checks. No repository dependencies, physical media workloads or prior executions were added or repeated. [Storage test transcript](../evidence/cdx/fd001-v2-output-reserve-tests-2026-12-14.txt)
