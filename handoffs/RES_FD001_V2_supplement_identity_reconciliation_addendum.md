# RES addendum — final supplement identity reconciliation

**Date:** 2026-12-13  
**Branch:** `res/fd001-v2-attestation-reconciliation`  
**Starting branch head:** `6629a24e8417244e8221b1df17b9343eb6cde71b`  
**Disposition:** Factual custody/exposure HOLD remains in force. CDX identity correction is NOT YET REVIEWED OR APPROVED.

## 1. Independent identity finding

The three identities below are distinct and must all be preserved:

| Field | Exact value | Meaning |
|---|---|---|
| Historical registration candidate | `7d7f5427f9aa8bedc0e2adbedb8b426be1694fa` | Historical candidate identity already required by the V2 replacement contract; retain unchanged. |
| Final supplement Git commit | `a0ec954e41c73cb8e7deab2608fe41eb74881284` | Exact published Git revision of the final unlocked supplement. |
| Final supplement Git blob | `ad99f34b6bb0c145cfa9e1453b571ee91339c08d` | Exact Git blob/content identity of the supplement file at that revision. |

The finalized supplement §6.2 requires the final supplement commit and document/blob identity to be bound before V2 lock. §8 requires researcher adoption of those exact identities. The current CDX candidate `replacement_authority()` accepts only `supplement_candidate` and `document` for this part of the authority record. It hardcodes the historical candidate and compares `document` to the lock approval, but does not explicitly require the final supplement Git commit and blob. This leaves the final adoption identity under-bound.

## 2. Minimum authority fields and normative meaning

The correction should be bounded to the existing V2 authority schema. Preserve the existing `supplement_candidate` field and exact historical value; do not rename it, overwrite it with the final commit, or reinterpret it as a blob.

Add two mandatory exact fields to the root-attested V2 replacement authority record and the matching exact lock-decision/adoption binding:

- `supplement_commit`: full 40-character lowercase Git commit SHA of the final supplement; expected value at this review is `a0ec954e41c73cb8e7deab2608fe41eb74881284`.
- `supplement_blob`: full 40-character lowercase Git blob SHA of the exact final supplement file; expected value at this review is `ad99f34b6bb0c145cfa9e1453b571ee91339c08d`.

Normative constraints:

1. `supplement_candidate` remains exactly `7d7f5427f9aa8bedc0e2adbedb8b426be1694fa` and continues to mean the historical registration candidate only.
2. `supplement_commit` and `supplement_blob` must both be mandatory, valid full Git SHA-1 object identifiers, exact-value checked against the final supplement being adopted. No candidate/placeholder/abbreviated SHA is acceptable.
3. The root-attested `replacement.json` must bind all three identities. The exact researcher adoption/lock decision must repeat and match the final supplement commit and blob, in addition to retaining the historical candidate in the replacement authority.
4. The resulting replacement-authority digest must transitively bind these fields; the lock decision must bind the replacement-authority digest. A later change to either supplement identity must invalidate the authority and require a new explicit decision; it must not be silently repaired or inferred.
5. The Git commit/blob pair is a documentary identity binding. It does not itself prove the human signer, signature authenticity, factual custody, scientific admissibility, implementation deployment, or PREREG content digest.

### Keep the PREREG document digest separate

Retain `document` as the SHA-256 digest of the exact `PREREG.md` bytes read by the lock gate and checked by `sha(attested("PREREG.md"))`. It must continue to match the existing lock-decision `document` field.

Do not replace `document` with `supplement_blob`, do not compare a Git blob SHA to a SHA-256 content digest, and do not infer the PREREG digest from the supplement commit. These are separate objects and separate integrity checks:

- `supplement_commit` + `supplement_blob`: which finalized governance/adoption supplement revision was adopted.
- `document`: which exact PREREG scientific document bytes are being locked.
- `supplement_candidate`: which historical registration candidate the prospective replacement preserves.

The supplement file's Git blob SHA and the PREREG.md content SHA are not expected to be equal.

## 3. Exact independent RES checklist for the forthcoming CDX correction

RES will not approve the correction until the actual generated commit, complete diff and actual tests are available. Review only the bounded source/tests/documentation delta; do not access protected paths, payloads, scientific outcomes, host or server.

### A. Schema and exact identity binding

- [ ] Existing `supplement_candidate` field remains present, unchanged and exact.
- [ ] New `supplement_commit` and `supplement_blob` are mandatory exact fields in the root-attested replacement authority schema.
- [ ] The expected final commit and blob values above are bound exactly; no abbreviation, placeholder, optional fallback or alias.
- [ ] The exact lock-decision/adoption record also binds both final supplement identities.
- [ ] `document` remains the PREREG.md SHA-256 digest and retains its current independent validation.
- [ ] The exact-field allowlists reject missing and unexpected fields consistently.
- [ ] Replacement-authority digest, lock-decision digest and downstream lock binding transitively cover all three supplement identities plus the PREREG document digest.
- [ ] Any changed commit, blob, historical candidate or PREREG digest fails closed.

### B. Negative synthetic tests

- [ ] Missing `supplement_commit` rejected.
- [ ] Missing `supplement_blob` rejected.
- [ ] Wrong, abbreviated, malformed or uppercase commit/blob values rejected.
- [ ] Correct historical candidate with wrong final commit rejected.
- [ ] Correct historical candidate with wrong final blob rejected.
- [ ] Replacing historical candidate with final commit/blob rejected.
- [ ] Correct commit/blob paired with wrong historical candidate rejected.
- [ ] Lock decision with a different commit or blob rejected even when outer commitments are recomputed.
- [ ] PREREG document digest substituted with the supplement blob rejected.
- [ ] PREREG bytes changed while supplement identities remain correct rejected.
- [ ] Supplement commit/blob changed while PREREG bytes remain correct rejected.
- [ ] Stale/replayed replacement authority and lock records rejected after any identity change.
- [ ] No test passes merely because a fabricated outer digest was rebound while the exact identity comparison is bypassed.

### C. Positive synthetic test

- [ ] A fabricated, isolated fixture with all three correct supplement identities and a separately correct PREREG document digest is accepted by the pure authority predicate.
- [ ] The test does not read or create real authority files, install decisions, open protected paths, create a registry, mutate a ledger or run an empirical stage.

### D. Scope and quality

- [ ] Diff is limited to the exact authority schema/check, matching lock/adoption binding, focused tests and concise handoff.
- [ ] No V1 code, scientific freeze, five-fold membership, estimands, accepted PRED/TUNE/Q32 evidence or historical records changed.
- [ ] No custody facts or reviewer identities are invented or treated as established by synthetic tests.
- [ ] Actual targeted test command, runner identity, collected/passed/skipped/failed counts and exit status are recorded. Compileall and diff-check results are separately recorded if run.
- [ ] Full focused suite status is accurately stated; selected synthetic tests are not described as full integration.
- [ ] No deployment, protected access, adoption, lock, custody release, registry, SHIFT, TEST or merge is performed.

**RES decision rule:** Any failed/missing identity check, missing negative test, unbounded diff, or unsupported test claim means RES does not accept the correction. A clean candidate correction only resolves this documentary binding issue; it does not close the independent factual custody/exposure HOLD.

## 4. Factual custody/exposure HOLD and private evidence status

The prior consolidated RES HOLD is unchanged. No verified private delivery route or new private evidence was available in the Git-only review. Existing six individual forms and the send pack remain the sole request set; no duplicate forms were created.

Current tracking remains:
- DRAFTED: existing prompts and individual forms.
- DELIVERED: none evidenced.
- RETURNED: none evidenced.
- Signed factual responses newly received: none evidenced.

Do not put personal identities, session mappings, signed statements or access logs in public GitHub issues. Continue private collection only when an already-verified approved private route exists. No delivery or receipt is inferred from this addendum.

## 5. Prohibitions preserved

No supplement adoption, V2 lock, custody release, registry approval, protected access, SHIFT, TEST, V1 change, main merge or operational deployment. The final supplement remains unlocked and unchanged. Factual custody/exposure disposition remains **HOLD**.
