# WRK-AGG — TH11x FD001 V2 — AUTHENTICATED FIVE-FOLD AGGREGATE RECOVERY

Repository: `bershaa0/thesis-agentic-semcom`
Branch: `wrk/fd001-v2-fivefold-aggregate-provenance`
Role: Independent provenance and aggregate-metadata recovery worker.
Coordinator: PLNR. Researcher/project owner: Amir.

## Mission
Recover and authenticate the exact five-fold, non-outcome aggregate metadata required by the existing CDX sizing tool. Do not invent, estimate, synthesize, or infer empirical values. The objective is a verifiable evidence package usable by CDX and ENG, not another planning report.

## Access and authority
Use the connected GitHub and SentinelX integrations with the permissions already granted to this project. Inspect existing project branches, commits, issues, handoffs, manifests, host inventories, authorized nonprotected records and approved metadata locations. Do not claim that this assignment grants new credentials, bypasses connector policy, or expands filesystem permissions. If a required path or external custodian system is inaccessible, record the exact permission/path/system boundary and the minimum external dependency.

## Required work
1. Continue from existing source pins and sizing implementation; inspect:
   - `operational/s2/preexecution-evidence/source-pins.json`
   - `operational/s2/preexecution-evidence/derive_sizing.py`
   - `operational/s2/preexecution-evidence/test_derive_sizing.py`
   - `handoffs/CDX_FD001_V2_sizing_source_bound_reconciliation.md`
   - existing ENG final acceptance and Issue #10.
2. Locate the authoritative issuer/source of aggregate-only metadata for all five folds. Prefer already published, authenticated, non-outcome records. Do not inspect protected role payloads, scientific outcomes, labels, scores, or foreign fold content.
3. Recover only the aggregate fields required by schema `fd001-sizing-aggregate-v2`: per-fold max/sum trajectory cycles, support row count and encoded row width maxima, seven artifact residual byte ceilings, input byte ceilings, phase resource/time bounds where present, and source/candidate binding.
4. Authenticate issuer identity, source record identity, subject/candidate binding, five-fold completeness/order, timestamps, canonical serialization and SHA-256. Obtain an independent verifier/reproduction. A self-authored JSON file is not authenticated evidence.
5. Keep missing values explicitly missing. Do not turn synthetic fixtures, V1 data, Q32 samples, source-derived encoding ceilings or estimates into observed five-fold maxima.
6. If only a custodian or external system can supply an attestation, prepare a precise request identifying exact fields, format, issuer authentication and secure return path. Do not ask Amir for a duplicate declaration; do not contact/infer a person or send private data without an established authorized route.
7. Publish the exact aggregate metadata only if its access classification permits it. Otherwise publish a redacted attestation and content digest, keeping private evidence in its authorized custody location.
8. Commit a report, machine-readable manifest, verifier and test results on this branch. Request ENG/CDX review through Issue #10.

## Acceptance criteria
- All five folds bound to the exact integrated candidate and source inventory.
- Authentic source/issuer and independent digest verification.
- Every required field present with justified upper-bound semantics.
- No payload, outcome, label or unauthorized foreign metadata exposed.
- Missing fields and external dependencies explicit.
- CDX can consume the record without weakening validation.

## Prohibitions
No protected payload access, no scientific outcomes, no SHIFT, no TEST, no custody release, no V1 salvage, no Q32 rerun, no deployment mutation, no scientific changes, no fabricated identities or measurements. Do not reopen HOLD01–HOLD04. Administrative closure does not waive evidence requirements.

## Deliverables
1. `handoffs/WRK_FD001_V2_fivefold_aggregate_provenance_report.md`
2. Authenticated aggregate or appropriately redacted attestation/digest.
3. Evidence manifest and independent verification script/tests.
4. Exact disposition: PASS, PARTIAL or BLOCKED, with source links, commit SHAs, hashes and remaining external dependency.
5. Issue #10 update and handoff to CDX/ENG.

Execute now; reuse prior work and report only verified facts.