# FD001 V2 CDX technical closure

**Protected execution HOLD.** The source-level review, exact-bound intake, conditional sizing arithmetic and one narrow worker safety correction are complete on the continuation of storage HEAD `e56937318770e52851effaa9173b3b36003237d0`. The external inputs required for maximum-envelope sizing and deployed watchdog acceptance remain unavailable. This is CDX evidence for independent ENG/RES and PLNR review.

## Subject and technical correction

Rehashed every one of the 33 listed readiness-manifest objects from `2b474ba7e5f0a8ab75b2055c53799a946abef3ca`, plus its detached baseline transcript. Compared the five ordered opaque fold rows in the active `HISTORICAL_FOLDS` source with the final supplement's five published commitments. The review pins exact Git blob IDs and SHA-256 for 21 production/configuration files from `6053fa57d07795268aaf0fccfb59dd2ec2bd728b` and 26 evidence/authority objects. The source-inventory SHA-256 `10d05a5549fdfc5f1993f7104b4b9480764e1a9c4a0c902852594e522ae0fd0f` hashes the compact sorted-key JSON of the ordered `candidate_sources` array. The reviewed historical heads, production and receipt hashes are in the [source pin register](../operational/s2/preexecution-evidence/source-pins.json).

The exact reviewed worker `tools/run_s2_trusted.py` has the same pre-patch blob `e00a7190ab315d3f7aba7d337df4b26bbcdb9b1b` on the storage base and integrated candidate. It previously wrote all science files and the sidecar before the host's raw-length cap could reject. The isolated patch rejects an empirical V2 science total at or above 32 GiB before writing (the mandatory canonical worker sidecar is nonempty), then rejects an actual combined overage before writing that sidecar. Equal combined size is still accepted by this necessary check. The existing stricter detached ext4 reserve guard and seal validation still determine later acceptance. Successful output bytes, science and role behavior are unchanged. Generated/other modes bypass the new check and the historical V1 branch is unchanged. The check runs after serialization and cannot ensure worker memory or predict ext4 occupancy. It reduces avoidable writes for a result that could never satisfy the existing raw-length guard. Nothing was integrated into the prior candidate or deployed. If accepted and integrated, rebind final candidate/source/runtime identities before using authenticated sizing inputs.

## Sub-gate disposition

| Sub-gate | CDX disposition | Review basis or remaining fact and owner |
| --- | --- | --- |
| Evidence and structural sizing derivation | **PASS** | Verified exact receipts and source objects. Twenty engines per role, 64/32 trace groups and 12/6 decision-monitor groups; at most 8/5 diagnostic populations and 1 reporting population per slot as a field-count ceiling. [Resource worksheet](CDX_FD001_V2_resource_worksheet.md) |
| Worker known raw-overage check | **PASS — generated patch checks** | Three new generated entrypoint tests cover the science ceiling, equality/overage with sidecar and non-empirical compatibility. Independent ENG delta review and future rebind remain required. |
| Existing detached reserve guard | **PASS — prior generated scope** | Retained 13-test result on `fa62f141` and combined 30-test result on `6053fa57` reused. The guard checks worker-usable ext4 free blocks after reserved deduction both before download and at seal. Full resource adequacy is separate. |
| Complete reachable per-fold maximum | **HOLD** | The only numerical trajectory cap in source is the encoding ceiling. Decoder checks canonical support identity/uniqueness and predictor scope, leaving actual support-row counts and encoded widths unexposed. The frozen hashes prove identity only. Need authenticated per-fold role aggregates, support emission ceilings, and file residual byte ceilings from the accountable custodian/ENG for the exact approved candidate. Existing immutable metadata and no arbitrary generated fixture can establish the actual maximum. |
| Physical lifecycle, opaque reserve, Q32, local serialization | **PASS — exact documented sub-scopes** | Separately retained measurements and exact artifact/receipt integrity. The 4-vCPU, 12-GiB, 32-GiB generated lifecycle is not a physical maximum result. Opaque bytes fit their recorded fixture and the Q32/local source-bound fixtures verify their own observed shapes. |
| Full disk, host/guest memory, CPU/time envelope | **HOLD** | Conditional cut-point formulas are available. Needs aggregate input bound, true filesystem/template factors, co-timed peak guest, controller, serializer, QEMU/host memory and physical disk reserve/cleanup evidence under a justified maximum on a qualified nonprotected runner. ENG accepts or rejects. |
| Watchdog local policy, bounded test tree | **PASS — retained local scope** | Eight generated tests at `a7b4ffc7e0168881f076354fa3b0697b906f0360` reused. Fixed policy and gate, competing/repeated local admission, exactly-on-deadline precedence, nonzero timeout, durable local receipt, and all three reaped PIDs with no survivors in its generated scope. |
| Control-plane owner/config/deployed watchdog | **NOT VERIFIABLE from available sources** | Historical `job_20567451a5ed` background metadata reported 3,600 seconds. No authenticated effective deployed config/owner/route, independent cancellation interface, job/parent ancestry, global concurrency/retry history or same-lane deadline receipt. External scheduler owner/administrator supplies these. No host or control-plane operation was used to investigate. |
| RES and researcher gates | **HOLD — external factual and authority records** | Retained RES `6b0b3acf2363a47f2cb5c64e8c36e275e1ce3b1c` preserves custody/admissibility HOLD. Independent factual attestations, scientific concurrence, explicit adoption and separate PREREG/role authorizations remain outside this technical closure. |

## Aggregate evidence intake

[Bounds schema](../operational/s2/preexecution-evidence/bounds.schema.json) accepts all five **ordered** fold attestations for one role. Each attestation includes the issuer, record digest, and SHA-256 of compact sorted-key UTF-8 `{"binding":binding,"role":role,"fold":fold_without_attestation}` with no trailing newline. It binds the exact candidate/source register, runtime/platform/base hashes, per-fold opaque commitments and input inventory digests, role length maximum and total, support widths/array counts, seven residual file-byte ceilings and aggregate packaging/staging/phase bounds from the worksheet. No additional per-engine or protected fields are needed. Separate roles stay independently gated. ENG and the accountable custody authority must authenticate the producer and method and the conservative meaning of each cap. The exact JSON byte digest must come from that independently authenticated handoff. A matching SHA-256 or self-described issuer alone cannot authenticate a person, a scheduler or an operational fact.

Run the offline calculator only on an approved non-outcome metadata export. From the repository root:

```sh
python3 -B operational/s2/preexecution-evidence/validate.py bounds \
  --verified-sha256 "$INDEPENDENTLY_VERIFIED_SHA256" < "$APPROVED_AGGREGATE_JSON"
python3 -B operational/s2/preexecution-evidence/validate.py watchdog \
  --verified-sha256 "$INDEPENDENTLY_VERIFIED_SHA256" < "$APPROVED_SCHEDULER_EXPORT_JSON"
```

The two inputs require their own independently verified byte digests. Both modes reject extra/missing fields, duplicate JSON keys, mismatched source pins and inconsistent records. Bounds recalculates each fold subject and rejects reordered/foreign commitments and reused fold receipt digests. It returns sizes, phase peaks and conditional comparisons even when a threshold fails. It fails closed on malformed or missing inputs. Neither result contains a release decision. No actual bounds export was supplied or read.

## Scheduler evidence request for the verified external operator

The existing local policy pins 2,400 s, concurrency 1, zero retries and no shared parent. Its admission lock is local to the shared state root. Its timing starts just before the adapter gate release. Polling, descendant handling and nonblocking cleanup depend on that adapter. The local accelerated test killed/reaped the closed Linux process tree and waited for empty membership. Those observations cannot establish the real dispatch boundary, a supervisor-independent deadline or resource containment across libvirt-managed scopes. V1/V2 internal controller semantics remain as reviewed at `ed13e362c056c03c0d3edd0bc49af58c89426461`. No second watchdog or local interface change is justified without the actual external adapter contract.

The accountable service owner must provide an authenticated, sanitized export shaped by the [scheduler schema](../operational/s2/preexecution-evidence/watchdog.schema.json):

1. Service and accountable administrator identities and authenticated private contact/ownership record reference. Correlate historical job `job_20567451a5ed` to its root-to-leaf attempt/dispatch/parent chain and identify the layer and start event for the recorded 3,600-s ceiling.
2. Same actual lane's active immutable revision and config SHA-256 plus verifiable effective policy evidence. Establish timer at execution dispatch, per-fold 2,400 s, concurrency globally 1, 0 retries across all layers, no shared or preempting parent deadline.
3. Supported whole-scope cancellation operation ID and permission scope, durable reference and authority independent of the local supervisor. Describe inclusion of subprocesses/cgroups and all managed child scopes, where applicable.
4. A scheduler-issued generated same-lane **deadline-triggered** receipt bound to that config, job/attempt/dispatch and ancestry. Include start/deadline/cancel/reap/empty/durable receipt events on the bound monotonic clock, a nonzero timeout exit, one attempt, peak one concurrent fold and audit coverage for no overlap or successor retry. Include before/after scope inventory, cgroup IDs, process PID/start identities and ancestry, verified reaps and empty/removed cgroups with no survivors or unreaped members. A manual cancel can document propagation. The deadline path must also be evidenced.
5. Supply provenance for all referenced records and verify completeness of the scope and audit window externally. JSON consistency checks correlate these claims. The validator cannot discover omitted members or authenticate records by their internal assertions.

The host-agent unit, Unix identity, unrelated services and local metadata do not identify the administrator. The prior authenticated control-plane route remains unavailable in retained evidence. No operator was contacted or scheduler evidence fabricated.

## Verification

New generated-only checks ran with Python 3.12.14:

```sh
export PYTHONPATH="$PWD/src:$PWD/tools" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s operational/s2/preexecution-evidence -p 'test_*.py' -v
git diff --check
```

18 checks passed (15 validator/calculator tests and three worker entrypoint tests) in 0.166 s. Python AST, JSON parse and diff checks passed. The synthetic worker fixture used a substitute small byte limit, wrote only disposable invented files and did not execute a policy, model or scientific stage. Earlier completed tests and workloads were not rerun. [New test transcript](../evidence/cdx/fd001-v2-technical-closure-tests.txt) · [Publication SHA-256 manifest](../evidence/cdx/fd001-v2-technical-closure.sha256)

No protected inputs or private metadata were opened. No scheduler, host, service, SentinelX, libvirt or VM operations, registry, precommit, custody extraction, SHIFT, TEST, V1 change, deploy or main merge occurred. Request ENG resource and worker-guard review and PLNR reconciliation only against the published commit. Keep all execution gates on HOLD.
