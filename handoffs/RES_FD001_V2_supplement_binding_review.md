# RES ONLY — independent V2 final-supplement binding review

**Review date:** 2026-12-14  
**Branch:** `res/fd001-v2-attestation-reconciliation`  
**Starting RES HEAD:** `0169965c28315587b5a9fc6cc2f8339df9caef5a`  
**CDX implementation commit:** `c8560ed6db06e3dc48cd68feabce23469cf8d025`  
**Reviewed candidate:** `852467f205d00c0eefc4448b6c03fef1c40edbbf`  
**Normative RES checklist:** `baa01f500cad8379cffce8fd73cb85f440712547`  
**Commit-bound disposition: HOLD — implementation review passes; generated execution evidence is not independently established.**

## 1. Scope and exact diff

Compared CDX commit `c8560ed6db06e3dc48cd68feabce23469cf8d025` with its parent `1743894820d296299bb3e22d584c06327cde622a`: exactly three files changed:

- `handoffs/CDX_FD001_V2_final_supplement_binding.md`
- `src/thesis_lab/s2_trusted.py`
- `tests/test_s2_empirical_custody.py`

The reviewed candidate `852467f205d00c0eefc4448b6c03fef1c40edbbf` is seven commits ahead, zero behind, with CDX commit as merge base. The source and test blob identities at the candidate are exactly the same as at the CDX commit. The candidate's four later changed paths do not alter either reviewed source/test file.

## 2. Three documentary identities — PASS

| Field | Exact required identity | Code result |
|---|---|---|
| Historical `supplement_candidate` | `7d7f5427f9aa8bedc0ce2adbedb8b426be1694fa` | Retained and exact-value checked |
| Final `supplement_commit` | `a0ec954e41c73cb8e7deab2608fe41eb74881284` | Mandatory and exact-value checked |
| Final `supplement_blob` | `ad99f34b6bb0c145cfa9e1453b571ee91339c08d` | Mandatory and exact-value checked |

**Checklist transcription issue:** the RES checklist commit `baa01f500cad8379cffce8fd73cb85f440712547` spells the historical candidate as `7d7f5427f9aa8bedc0e2adbedb8b426be1694fa`, which is only 39 characters and does not resolve. The original source at parent `1743894820d296299bb3e22d584c06327cde622a` and corrected source both retain the same valid 40-character pin `7d7f5427f9aa8bedc0ce2adbedb8b426be1694fa`. CDX's handoff documented this discrepancy. RES treats the unchanged, resolvable source pin as the historical identity; the malformed checklist transcription is not a valid Git object.

The CDX handoff records the final supplement commit/blob pair. RES independently resolved the historical candidate commit `7d7f5427f9aa8bedc0ce2adbedb8b426be1694fa` and final supplement commit `a0ec954e41c73cb8e7deab2608fe41eb74881284`; GitHub comparison confirms the historical candidate is an ancestor (3 commits ahead, 0 behind, merge base equal to the historical candidate). Fetching `handoffs/RES_FD001_prospective_V2_registration_supplement.md` at the final supplement commit returns blob `ad99f34b6bb0c145cfa9e1453b571ee91339c08d`. The source preserves the valid historical candidate as a distinct field; it does not relabel or overwrite it with either final supplement identity.

## 3. Authority, adoption and digest chain — PASS by source inspection

At the reviewed source:

- `replacement_authority()` exact-field allowlisting requires `supplement_candidate`, `supplement_commit` and `supplement_blob`; the three values are pinned to the exact expected identities.
- The root-attested replacement record's `document` must equal the lock-decision `document`.
- The predecessor tuple includes previous lock, previous registry, previous status and all three supplement identities. The V1-disposition, exposure and resource-acceptance review-reference subjects are checked against this predecessor tuple and each evidence body; role-specific ENG/RES acceptance references must be exact, distinct and non-reused. Candidate-only review subjects therefore do not satisfy the updated tuple.
- `official_lock()` exact-field allowlisting requires both new supplement fields in `lock-decision.json`; `replacement_authority()` requires the decision's two values to equal the pinned replacement values.
- The lock's `replacement_authority` is the identity digest of the complete replacement record; the draft digest is included in the decision; the final lock must equal the draft plus `researcher_approval=identity(approval)`. This transitively binds the replacement identities into researcher adoption and the final lock.

## 4. Separate PREREG digest — PASS by source inspection

`document` remains a separate SHA-256 integrity check over the exact attested `PREREG.md` bytes: `sha(attested("PREREG.md")) == require_hash(approval["document"])`. The replacement record must repeat that same document digest. No comparison substitutes the Git blob SHA for the PREREG byte digest.

## 5. Synthetic tests — source coverage PASS; execution evidence HOLD

The focused selection comprises 15 test cases by the inspected test definitions:

- 1 positive digest-chain/lock test;
- 10 parameterized exact-identity negative cases (wrong, missing, stale, candidate/blob substitution, relabelled and swapped identities);
- 1 candidate-only review rejection;
- 2 adoption-field tests covering missing, unexpected, abbreviated, malformed, uppercase and wrong values;
- 1 separate-document test covering changed PREREG bytes and substitution of the supplement blob as the document digest.

The positive fixture uses synthetic in-memory attestation data, not factual approvals. No full suite or Q32 rerun is requested or claimed.

### Independently available execution evidence

- The CDX commit message is marked `[skip ci]`; GitHub reports no push or pull-request Actions run for exact CDX commit `c8560ed...`.
- Candidate Actions run [49258268312](https://github.com/bershaa0/thesis-agentic-semcom/actions/runs/49258268312) is bound to exact candidate head `852467f...`. Its actual job log proves **one unrelated symlink-guard regression passed in 2.22s**, compileall succeeded, and the workflow diff-check succeeded. Because the source/test blobs are identical at candidate and CDX commit, this independently supports compileall for the reviewed source/test content.
- That Actions run did **not** execute the five supplement-specific pytest selections. Its diff-check compares the candidate push against the workflow's fetched base and does not establish a diff-check of the CDX commit's three-file change from parent `1743894820...`.
- CDX's handoff reports a Cloud Linux runner `e986342cf4b4`, Python 3.12.14, pytest 9.2.0, 15 collected/passed, zero skipped/failed, exit 0, plus compileall and diff checks. No underlying runner log, artifact, Actions run or other commit-bound execution record for those five tests was available in the reviewed repository/issue evidence.

Accordingly, **15/15 supplement-test execution and the CDX-commit diff-check are CDX-reported, not independently verified by RES**. They are not promoted to PASS. The independently verified candidate Actions compileall result is recorded narrowly and is not substituted for the missing targeted test run.

## 6. RES disposition and minimum closure

**HOLD — exact source implementation satisfies the identity-binding checklist on inspection, but the mandatory generated verification evidence is incomplete.** No concrete source-code defect was identified in the bounded review. The hold is solely the missing independently verifiable execution record for the five supplement-specific test selections and the CDX three-file diff-check.

Minimum closure: provide one generated-only run/log or retained artifact pinned to exact source/test blobs at `c8560ed6db06e3dc48cd68feabce23469cf8d025` (or candidate `852467f...`, whose source/test blobs are identical) showing the exact five-test pytest selection with 15 collected/passed, zero skipped/failed, exit 0; compileall may be reused from Actions run `49258268312`; and a diff-check explicitly covering the CDX commit against parent `1743894820d296299bb3e22d584c06327cde622a`. No full suite or Q32 rerun is needed.

This HOLD concerns only the supplement-binding code review evidence. Factual custody/exposure, same-cohort scientific admissibility, Architecture C resource adequacy and external watchdog remain separate HOLDs. No adoption, V2 lock, custody release, registry, protected access, deployment, SHIFT, TEST, V1 change or main merge was performed or authorized.
