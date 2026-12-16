# WRK-AGG — FD001 V2 five-fold aggregate provenance

**Disposition — BLOCKED.** The pinned source inventory and the published five-fold model-size record were verified. No issuer-authenticated role-specific aggregate or independent aggregate digest was recovered. CDX has no authenticated input for either role.

## Verified records

| Record | Commit | Result |
|---|---|---|
| Integrated source S and inventory | `9aa6b0761e25342aa264475fe3413e6dbbd3bac4` | All 21 paths, Git blob IDs and sizes matched the candidate tree. Canonical inventory SHA-256 `cb394666895af82aba748a03240bd312c789923ce72865cda8c96f7cdffea624`. |
| Accepted tooling T | `5d8d8a39e2d0658c5204638671801111b379ff3a` | Verified the bound schema and validator bytes. The validator requires an independently verified file digest and checks ordered fold commitments, subject hashes and the conditional envelope. |
| CDX sizing tool and reconciliation | `46f01a9dfcd4f147fb71bf45320d47c378fdde80` | Verified source-pins, implementation, existing tests and reconciliation bytes. Both no-input role calls exited 2 with `MISSING_AGGREGATE` and `stage0_ready=false`. |
| PLNR partial resource record | `ad01fc81984c106a70ffb891431589ed24463e07` | SHA-256 `2b5bb33661ec9723c528957e937774eaa7e81ad3ea8623d05b5c7d15d88aa36c`. All 15 model byte sizes and the five fold totals agree with the source pins. Record status `PARTIAL_NOT_STAGE0_INPUT`. |
| PLNR Round 13 locator | `892b25de490e939c9adae5baab13b554697317dd` | SHA-256 `c29c2846dae5cf11e2910e95760129cef28bcb16e2ebafef7d94f762a89b06b0`. The bounded host and prior-record searches found no approved locator or independent digest. |
| ENG final technical report | `e9665168f85e4e1d4f10585503082293660d6088` | Confirms the same provenance gap. The source constraints, Q32, generated fixtures and copy receipts retain their original scope. |

[S](https://github.com/bershaa0/thesis-agentic-semcom/commit/9aa6b0761e25342aa264475fe3413e6dbbd3bac4) · [T](https://github.com/bershaa0/thesis-agentic-semcom/commit/5d8d8a39e2d0658c5204638671801111b379ff3a) · [CDX reconciliation](https://github.com/bershaa0/thesis-agentic-semcom/blob/46f01a9dfcd4f147fb71bf45320d47c378fdde80/handoffs/CDX_FD001_V2_sizing_source_bound_reconciliation.md) · [Partial record](https://github.com/bershaa0/thesis-agentic-semcom/blob/ad01fc81984c106a70ffb891431589ed24463e07/evidence/plnr/fd001-v2-partial-resource-assessment-2026-12-15.json) · [Locator report](https://github.com/bershaa0/thesis-agentic-semcom/blob/892b25de490e939c9adae5baab13b554697317dd/handoffs/PLNR_FD001_V2_round13_aggregate_locator_disposition.md) · [ENG final report](https://github.com/bershaa0/thesis-agentic-semcom/blob/e9665168f85e4e1d4f10585503082293660d6088/handoffs/ENG_FD001_V2_final_technical_resource_acceptance.md)

The GitHub search used Issue #10, the prior Issue #13 sizing and locator handoffs, and file inventories of the WRK assignment, CDX sizing and source-bound closure, ENG acceptance, PLNR readiness and roadmap branches. PLNR's earlier locator report documents a bounded metadata-only host search with no matching entry in its scope. The live SentinelX inventory calls and subsequent status checks in this turn found the connector unavailable. The project records established no approved archive endpoint, aggregate object ID or authorized reader for the original record. [Issue #10 assignment](https://github.com/bershaa0/thesis-agentic-semcom/issues/10#issuecomment-7775590118) · [Issue #13 partial recovery](https://github.com/bershaa0/thesis-agentic-semcom/issues/13#issuecomment-7737751860) · [PLNR Phase 3 checkpoint](https://github.com/bershaa0/thesis-agentic-semcom/blob/d6b9d0a5f9b7bf7b04b1a030f28d19c25bf0b5f2/handoffs/PLNR_FD001_V2_round18_phase3_resource_checkpoint.md)

## Outstanding evidence

| Required item | Verified disposition |
|---|---|
| Exact role subject binding for folds 0–4 | Candidate S and source inventory verified. The published fold commitments are pinned. The issuer’s role-specific aggregate has no verified binding to them. |
| Maximum and sum of trajectory cycles | Missing for each role and fold. |
| Support row count, encoded pair width and per-artifact occurrence ceilings | Missing for each role and fold. The 23-byte width and row-count relationship in CDX are source constraints. |
| Seven artifact residual byte ceilings | Missing for each role and fold. |
| Input byte ceilings | The model sizes are verified from source metadata. The complete package, upstream and stage ceilings are missing. |
| Phase disk, memory and time bounds | Missing for the complete envelope. Existing scoped measurements are retained in the ENG record. |
| Issuer, source record, timestamp, canonical bytes and digest | Missing for both roles. There is no aggregate digest or redacted issuer attestation to publish. |
| Independent verification | Source hashes and missing-input behavior were reproduced. Verification of an authentic aggregate requires the aggregate and an independent reviewer receipt. |

PLNR has a recorded custodian coordination route. The remaining dependency is a verified restricted return locator and an authorized issuer or custodian export of the original aggregate records, with independently reproduced digests. The prepared request specifies the two existing formats and the minimum authenticated return. [Custodian request](../evidence/wrk-agg/fd001-v2-fivefold-aggregate/custodian-request.md)

## Reproduction and handoff

The [manifest](../evidence/wrk-agg/fd001-v2-fivefold-aggregate/manifest.json) records nine exact source commit/path/blob/byte/SHA-256 identities, exhaustive missing fields and the observed access boundary. Its SHA-256 is `225479acb5194092c360d361dcf8d1bf2fe92c423665fbf844cda11ac8ce08d2`. The [verification transcript](../evidence/wrk-agg/fd001-v2-fivefold-aggregate/verification-results.txt) records 17 passing tests using the existing CDX fixtures, nine reproduced file hashes and both no-input CLI exits.

Run the following command from the repository root with the pinned commits available locally.

```bash
python3 operational/s2/preexecution-evidence/verify_aggregate_provenance.py \
  audit evidence/wrk-agg/fd001-v2-fivefold-aggregate/manifest.json
```

For a snapshot-only review, add `--snapshot-dir` pointing to byte-exact source files named by basename, recovered at the manifest's commit/path pairs. The verifier hashes both the raw bytes and the Git blob framing. Its future `check` command requires exact SHA-256 values supplied through independently authenticated issuer and reviewer records. It reproduces the digest, canonical serialization, closed CDX shape, role, source and fold bindings. Identity, authority, timestamps and the substantive upper-bound basis are verified through the restricted evidence records before supplying those digests. CDX can then pass the same bytes to the unchanged sizing tool. ENG can verify the full bound record independently using accepted tooling T.

ENG and CDX review is requested through Issue #10. This package addresses aggregate evidence only. HOLD01–HOLD04 remain administratively closed.
