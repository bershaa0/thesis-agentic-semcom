# ENG — FD001 V2 Round32 independent verification

**Disposition:** current quarantine access-control sub-gate **PASS within exact inspected scope**; HOLD03 overall **HOLD, narrowed**; HOLD01 resource adequacy **HOLD**; local watchdog candidate **PASS only for generated scope**; PLNR dispatcher/cleanup candidate **HOLD pending two implementation corrections**; deployed upstream watchdog **HOLD**. Integrated S/T technical acceptance and scientific freeze remain unchanged.

This is a continuation from ENG HEAD `e46f5a9cdaf9ffe7735aaad88a9bf95b52b415ab`. No new branch, project, workload, accepted-test rerun, protected read, deployment or scheduler mutation.

## 1. Exact Round32 evidence and provenance

PLNR Round32 report commit: `1bde9fe09b94024b8ecc92f8c80a596bfad2853e`; report blob: `8f0a3e5ea78fec1e7b50fcf238f6fdbfe3bfee12`; path `handoffs/PLNR_FD001_V2_round32_current_host_recovery.md`.

Machine evidence commit: `afb431ccf69bb58c2a95af3ae12dadea93e265be`; JSON blob: `dbfd002f18fd09f5b84b29c362983e661b2e7c1b`; path `evidence/plnr/fd001-v1-round32-quarantine-metadata-2026-12-16.json`.

Five read-only job IDs recorded with exit 0:
- `script_job_7aca1acc377848289fc9c7243281aeb5`
- `script_job_091ad721f8fd46b0be4bd51234bd232b`
- `script_job_50ac2610ddd44ebdbd92bd4a392d14d3`
- `script_job_ba6a33ada85d471399fc0930bc6d47cb`
- `script_job_f24b1b78947f43ec81730fa518928fc0`

Existing development fixture readback: `script_job_c0b0d53049fd4411aa95ce37770dcc97`, exit 0. No new host job was launched by ENG. Notifications retrieval for these recorded IDs returned `not_found` (expired or already acknowledged); therefore this independent review accepts the committed structured receipt and its explicit scope, not a fresh inspection of raw job output. This limitation is recorded, not silently treated as raw-log verification.

## 2. HOLD03 — current quarantine access-control sub-gate PASS

The committed Round32 report and JSON agree on the following observations at 2026-12-16 08:57:58–08:59:49 UTC:

| Exact inspected object | Recorded state | ENG disposition |
|---|---|---|
| `/home/iot/thesis-s2-c-protected` control directory | UID/GID 1000, 0700, owner-only ACL | PASS |
| `shift.sqlite` control ledger | UID/GID 1000, 0600, owner-only ACL | PASS |
| `/home/iot/thesis-s2-c-protected-shift` quarantine root | UID/GID 1000, 0700 | PASS |
| Fold0 root | UID/GID 1000, 0700 | PASS |
| 14 immediate Fold0 entries | Metadata enumerated; no symlinks in inspected immediate scope | PASS within scope |
| Known `package` and `upstream` directories | 16 immediate regular files total | PASS within scope |
| 16 nested regular files | UID/GID 1000, 0600; no named ACL entries; group/other denied | PASS |
| `/home/iot/thesis-s2-c-protected-shift-media` | UID/GID 1000, 0700, owner-only ACL | PASS |
| `base.qcow2` | UID/GID 1000, 0400, owner-read-only ACL | PASS |
| Fold0 media directory | UID/GID 1000, 0700, owner-only ACL | PASS |

The exact historical Fold0 domain UUID queried was `6059d7f7-1024-456e-a00e-2d422ef44189`. It matches the UUID in the historical ENG failure report (blob `fe85c1a3de96e82d5d291cc9153cfedda4fe8d55`); the Round32 `virsh dominfo` query returned “failed to get domain” at 2026-12-16 08:59:49.193350Z. **Accepted only as exact domain absence at that query time**, not proof of no other VM, snapshot or copy.

Parent `/home/iot` is 0751 and `/home` 0755. Current `iot` UID/GID 1000 and sudo-group membership are current account metadata only; they do not authenticate a natural person or a historical appointment.

No file content or payload hash was read, no mount/restore/recursive content search occurred, and no ACL, ledger, media, guest or V1 state was changed.

**Accepted sub-gate:** owner-only access controls for the exact known control/quarantine paths, 14 immediate Fold0 entries, the two known nested directories/16 immediate regular files, known media root/base image/Fold0 media directory, and exact historical domain absence at the recorded time.

**Not accepted/inferred:** complete backup/export/snapshot/copy inventory; retention completeness or disposition of every copy; objects outside the exact listed paths/immediate scopes; all privileged or historical access; natural-person identity, exclusive human access or historical custodian appointment. Round32 does not close HOLD03 overall.

### Factual provenance continuation from ENG final report

Continue from `e46f5a9cdaf9ffe7735aaad88a9bf95b52b415ab` and its final report `handoffs/ENG_FD001_V2_final_factual_provenance.md`. No declarations were restarted and no statements requested again.

Round32 advances the current quarantine ACL/access-control sub-gate from uncorroborated/currently unknown to **PASS for the exact inspected scope**. The two indispensable HOLD03 dependencies remain:
1. Independently authenticated natural-person-to-`iot` identity binding and administrator/custodian appointment/authority for a bounded historical period, from an existing approved administrative record.
2. Current quarantine/copy completeness: reconcile copies, exports, backups/snapshots, external media, permitted recipients/access categories, exceptions, retention basis and disposition. Round32 permissions do not prove this.

No new evidence contradicts Amir's declarations. No contamination or misconduct finding is made. HOLD03 overall remains HOLD, narrowed to those two material dependencies. RES's existing substantive decision is not reopened; formal HOLD04 remains dependent on the unresolved material HOLD03 facts.

## 3. Watchdog — separate candidate and deployed decisions

### 3.1 CDX local process-group candidate: PASS within generated scope only

CDX branch `cdx/fd001-v2-external-watchdog-closure` HEAD `ed13e362c056c03c0d3edd0bc49af58c89426461`.

Exact candidate files:
- `operational/s2/watchdog-candidate/fold_watchdog.py`, blob `76343866540b0786c75549ec75969f4df5ecb0b3`.
- `policy.json`, blob `d89fa1994a77b154e0b8acc5324d959aa3af469c`; policy SHA-256 `4fdc918d39309d3a1ba4e4b258488ec83af25d6c227d913f96bbff59f780cdf7`.
- `test_fold_watchdog.py`, blob `e8700b2fe0cb24ad1d154426164b443e9b6c3247`.
- Transcript blob `d2961e33203e8887544af928557cc6e686e1fed1`: 8/8 tests, Python 3.12.14, 0.562 s.
- Structured receipt blob `9cf62447adff3f37808cfbc0b0cfbeee8f8ec9c3`, explicitly `deployed_execution=false`.

Retain PASS for its generated Linux process-group/subreaper behavior: accelerated 300-ms timeout returned 124, three fixture PIDs were SIGKILLed/reaped, no survivors; normal completion, interruption, boundary, no-retry/competing admission, parent-policy refusal and unresolved cleanup barrier were covered. Test cgroup was `0::/`; this is not deployed cgroup containment or upstream scheduler proof. Reuse 8/8 without rerun.

The separate generated full-duration receipt `job_40b031c9e435` (PLNR evidence `evidence/plnr/fd001-v2-full-watchdog-2026-12-15.json`, blob `4802d5a23df7ba33848ee5784e05446318ad9174`) records 2,401.19 seconds and termination under a generated `fd001-qual-full-...` systemd unit. It is generated qualification, not evidence that the actual SentinelX upstream job lane has this policy.

### 3.2 Runner guard candidate: HOLD for integration with the dispatcher candidate

Runner branch `plnr/fd001-v2-watchdog-runner-candidate` exact HEAD `b89e0f08e8690dea59a766b8c45c1c897edda557`, base `5419381b78157fead3ac89a1af786746f690c40b`, controller blob `5f083c3a391609cea6353443bfc550bcc17f5080`.

At line 713 its unit regex expects `fd001-v2-fold-<32hex>.service` (hyphen). The dispatcher implementation instead defines `UNIT_PREFIX="fd001-v2-fold@"` in common blob `3857d8bae18d87bb39021beaa60f79b4c62e8b77` and the actual template is `fd001-v2-fold@.service` (blob `188ac123b00666bfaa0f39b86d3e26b27d4d4c85`). An independent Python regex check confirms the runner pattern does not match the dispatcher unit. Do not combine this standalone runner guard with the @-named dispatcher template as-is.

The dispatcher branch's own controller guard (blob `b0dfdb96241efd4402db7a31eafade18a64f28ef`) correctly matches `fd001-v2-fold@<request-id>.service` and binds request ID, dispatcher parent PID, shared cgroup, invocation, active systemd policy and inherited lane lock. This stronger guard is present in the dispatcher candidate and is the appropriate source to review; the separate runner branch requires explicit reconciliation before integration.

### 3.3 Dispatcher/cleanup candidate: HOLD — two source defects

Dispatcher branch `plnr/fd001-v2-watchdog-dispatcher-candidate` exact HEAD `e6ef80d212bf8c4e700ef10cdccbe8d4b2f716db`, base `6038e25a8968e0d6efca9f07826546d178da6ab3`. Its last commit changes only the test's mocked systemd output newline. Reviewed exact implementation blobs:
- common: `3857d8bae18d87bb39021beaa60f79b4c62e8b77`;
- dispatcher: `b785456c2cb37047d180423896125b8adfd84c87`;
- cleanup: `1186c208a5ebc86c2013b7c499c5be944fb77d20`;
- submitter: `fbef79bb98e076177c45d183a9f43c5b055f9f03`;
- controller: `b0dfdb96241efd4402db7a31eafade18a64f28ef`;
- main unit: `188ac123b00666bfaa0f39b86d3e26b27d4d4c85`;
- cleanup unit: `49d41f25f62804b94d451bb7c31882e1faf187bf`;
- test file: `e8a5c87caf11710f2c46dcafbff3535b6cb2c82f`.

**Defect D32-01 — submitter emits invalid JSON.** In `tools/s2_watchdog_submit.py:21`, the source appends the two-character literal `\\n` (backslash + n) after the JSON object rather than an actual newline. The common `read_request()` then passes these bytes to `json.loads`; Python rejects the trailing characters with `JSONDecodeError: Extra data`. A minimal independent Python 3.13.5 reproduction confirmed the exact byte/parse behavior. This breaks the normal root-only submitter -> dispatcher request path. The current 12-test suite imports submitter for policy loading but does not execute its `main()` request-writing path.

**Defect D32-02 — cleanup receipt digest is wrong.** In `tools/s2_watchdog_cleanup.py:96`, the cleanup code hashes JSON plus literal `\\n`, while common `state_write()` writes JSON plus an actual newline. Therefore the stored `cleanup_receipt_sha256` does not match the actual durable receipt file bytes. This breaks verifiable receipt-to-lease hash linkage. Existing CleanupTests exercise failed-unit policy validation, not full cleanup receipt serialization/hash recomputation.

The candidate evidence JSON records 12 tests passing, `systemd-analyze verify` exit 0, and a generated fake-controller end-to-end SIGKILL/OnFailure cleanup: three PIDs before, no survivors, pending media 1->0, active guest true->false, lease cleaned, lock released. This was an explicit SIGKILL injection, not a 2,400-second timer expiry. The test/receipt evidence is retained; no test was rerun. The documented E2E does not establish that the submitter's `main()` path or the cleanup receipt hash invariant was exercised.

**Required narrow CDX correction:** use an actual newline byte in both places; add a focused submitter test that writes a request and feeds it through `read_request()`; add a cleanup test that recomputes the receipt hash from the exact persisted bytes and compares it with the lease field. Then ENG independently reviews only the corrected diff and its new focused evidence. No broad suite rerun is requested absent further changed dependencies.

The systemd candidate declares 2,400 seconds (`RuntimeMaxSec=40min`), `Restart=no`, `KillMode=control-group`, `SendSIGKILL=yes`, `OnFailure` cleanup and 120-second cleanup unit. The global lock/lease design is fail-closed in the reviewed source. These candidate settings do not prove the real upstream background-job lane uses them.

### 3.4 Actual deployed upstream scheduler: HOLD

Current read-only SentinelX capability response for host `host_1681c0106c31b35e` / `rancher-server`, agent 0.23.60, lists host operations but no upstream job ancestry/configuration export or job-scoped cancellation operation. This confirms only the exposed host-agent interface; it does not prove the upstream service has no internal API. The retained upstream job record still reports a 3,600-second background ceiling, with no authenticated parent chain, active lane revision, administrator identity, global concurrency/retry configuration or same-lane expiry cancellation receipt.

Indispensable dependency: scheduler-issued authenticated export naming the actual service/administrator and verified route; exact job/attempt/dispatch/parent chain; immutable active config revision/digest; effective 2,400-second dispatch-relative deadline, global concurrency 1, retries 0 and no preempting 3,600-second parent; supported cancellation semantics and same-lane terminal receipt proving full process/cgroup reaping, no survivors, no retry/overlap and durable nonzero timeout. No API/contact is invented. No deployment, service restart, scheduler mutation or new timer.

## 4. HOLD01 — resource adequacy remains HOLD

Reuse unchanged:
- 12-GiB / 32-GiB generated lifecycle smoke: result SHA-256 `2b2558fe6a923ba59f501ef44844c2abeced7c025082f1e3cdfd5f642373840f`; 4 vCPU, 12,288 MiB guest RAM, 32-GiB output; 40 engines × 34 cycles and a 2-MiB guest probe. This proves allocation/lifecycle only, not Q32-scale peak.
- Q32 generated qualification `115e3f457c9ec5f92ac71a738c9c1febb62e6054`: 8-GiB guest, 32-GiB output, 4,916,844,824 B output, worker cgroup peak 8,026,198,016 B, zero OOM. Does not prove Q32-scale peak at 12 GiB.
- Opaque-copy and serializer evidence: exact prior scopes only. No rerun.

Round32 existing development fixture:
- job `script_job_c0b0d53049fd4411aa95ce37770dcc97`, exit 0, 2026-12-16T09:00:00Z.
- `development-pred-fixture.json`: 1,354 B, SHA-256 `89a16071078054c765482da3bb798d321f7c34d6459294eed00e826ebc320c16`.
- `runtime.json`: 440 B, SHA-256 `a03ea49084b56689134a9c5efa2599ff785a4f750900a52dd4bff8a84a2ab764`.
- `source.sha256`: 4,358 B, SHA-256 `ca39ca3e34135821b777127db7e565f1114dfea226e7b1a2f1482132cd797b94`.
- Synthetic S2-PRED, 40 engines × 34 cycles, 174,802 output bytes, process `ru_maxrss` 168,550,400 B, fit 0.703 s, rebuild verification 0.038 s, fit/rebuild equal. Config/fixture/plan identities are recorded in the machine JSON.

This is an existing nonprotected development fixture. Its recorded source-manifest digest is not itself proof that the manifest content binds to current S/T, and regardless it does not establish five-fold trajectory/support/occurrence maxima, artifact ceilings, phase coexistence, maximum memory or runtime. It is not a protected-workload upper bound.

PLNR's partial assessment remains `PARTIAL_NOT_STAGE0_INPUT`, bound to S `9aa6b0761e25342aa264475fe3413e6dbbd3bac4` and T `5d8d8a39e2d0658c5204638671801111b379ff3a`; it contains only mandatory model-size metadata. Required trajectory max/sum, support row/width/occurrence ceilings, seven residual artifact ceilings and complete phase disk/memory/time bounds remain absent. Existing sizing validator previously returned `MISSING_AGGREGATE` for both roles. Round32's bounded filename-only search in `/home/iot` and two known work roots found no matching aggregate-style top-level filename; this does not prove absence in other paths/archives. No authenticated aggregate record was located in the reviewed Git/Issue records.

**HOLD01 remains HOLD.** No new experiment is justified by this small development fixture. Do not request Amir to resubmit previously supplied evidence. PLNR must recover the original approved aggregate record/issuer digest through an existing route, or record the precise unavailable issuer/record. No physical maximum-envelope launch until authenticated bounds exist.

## 5. Final matrix and accountable next actions

| Gate | ENG Round32 disposition |
|---|---|
| Round32 current quarantine access control | PASS — exact inspected paths/immediate entries only |
| HOLD03 overall factual provenance | HOLD — identity/appointment and copies/exports/backups/retention remain |
| Historical Fold0 domain absence | PASS — exact UUID at query time only |
| CDX local process-group candidate | PASS — generated-only 8/8 |
| PLNR runner guard standalone integration | HOLD — unit-name mismatch with @ dispatcher |
| PLNR dispatcher/cleanup implementation | HOLD — D32-01 invalid request JSON; D32-02 receipt digest mismatch |
| Dispatcher generated E2E | PASS — explicit SIGKILL cleanup scope only |
| Deployed upstream watchdog | HOLD — scheduler/admin/config/cancellation evidence missing |
| Resource adequacy | HOLD — authenticated five-fold aggregate missing |
| Integrated S/T technical acceptance | PASS — unchanged |
| RES scientific merits / formal concurrence | Existing RES disposition unchanged; formal concurrence remains tied to material HOLD03 |
| Protected execution / SHIFT / TEST | HOLD |

Owners:
- **CDX:** correct D32-01/D32-02 and reconcile runner guard naming if that branch is intended to integrate; provide exact commit and focused regression evidence.
- **PLNR:** retrieve existing authenticated aggregate evidence, scheduler-issued evidence, and existing independent identity/quarantine retention records; no duplicate owner request.
- **ENG:** review only corrected source diffs/new evidence and accept bounded current access-control evidence as above.
- **RES:** no repeated scientific review; revisit only if new ENG-accepted material provenance facts change its existing decision.

No protected payload access, V1 reopening/mutation, deployment, scheduler mutation, main merge, SHIFT, TEST, registry or custody release. Accepted tests and qualifications were not rerun. Scientific freeze and S/T identities remain unchanged.

**ENG ROUND32 INDEPENDENT DISPOSITION — RETURN TO PLNR.**
