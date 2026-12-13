# RES — FD001 V2 custody/exposure evidence and supplement binding review

**Branch:** `res/fd001-v2-attestation-reconciliation`  
**Starting commit:** `a132c36a1b25a35b904b23c39c70a5c6b70bed00`  
**Final unlocked supplement commit:** `a0ec954e41c73cb8e7deab2608fe41eb74881284`  
**Supplement Git blob:** `ad99f34b6bb0c145cfa9e1453b571ee91339c08d`  
**ENG integrated handoff:** `3befba3fc72e301143efcd0346bcc7fbfb19b39a`  
**Scientific freeze:** `bf3ca9a55976358930c0248ad749199dcf6bda0d7179f004cc61a17591ec4d72`

FAST MODE. Documentary and non-outcome evidence only. Preserve the final supplement unlocked. No protected payload/result inspection, registry creation, extraction, execution, TEST preparation, V1 change or main merge.

## 1. Reconcile exact supplement bindings

Verify the finalized supplement against the current ENG branch and PLNR V2 authority candidate. Explicitly classify each identity as accepted, candidate, or pending. Verify all five original fold commitments, frozen scientific identities, Q32 generated qualification, V1 failure/STOP disclosure, resource HOLD, and separation of:
- factual custody attestations;
- ENG technical/resource acceptance;
- RES scientific concurrence;
- researcher adoption;
- V2 lock;
- custody release;
- registry clearance;
- SHIFT execution;
- later TEST clearance/execution.

Do not promote candidate identities to accepted deployment identities.

## 2. Obtain actual accountable-person attestations

Identify the natural persons, not merely account names, for each role from existing administrative/custody records:
- researcher (Amir);
- operator/root administrator (the `iot` account is an account identifier, not proof of the human operator);
- named custodian;
- ENG and RES reviewers;
- every recipient or other person who had relevant access to V1 fold0 partial artifacts, logs, manifests, quarantine, operational dashboards or diagnostic metadata.

Issue separate factual attestation requests to each accountable person. Each must state role, identity, access period, evidence basis and signature/date. Do not fabricate, infer or silently consolidate statements.

Each statement must cover:
1. Direct access to V1 fold0 partial artifacts, logs, manifests, ledgers, quarantine and dashboards; all copies, exports, recipients and onward disclosures. Explicitly state whether folds1–4 or TEST were accessed/released.
2. Whether any comparative scientific outcome was viewed, heard, inferred, disclosed or used, including A1c/Brier values, warning outcomes/loss, policy comparisons, per-engine/fold results, support/eligibility or other outcome-bearing data. “No documented inspection” is not equivalent to a personal non-exposure attestation.
3. Indirect operational metadata observed/shared: elapsed time, failure position, exit status, resource use, filesystem capacity/free space, diagnostic sizes, exceptions and progress signals; recipients and whether used to infer scientific outcomes or guide decisions.
4. Whether any predictor, estimator, threshold, policy, fold membership, scientific setting, candidate or execution choice was adapted based on outcomes or indirect metadata; disclose any exception.
5. Current quarantine integrity, non-use/non-salvage of V1 partial artifacts, TEST non-release, retention and access controls.
6. Acknowledgement of irreversible fold0 computational access, cross-fold role overlap, trusted-custody conflict and limits on independence/generalization.

Obtain corroborating administrative access/custody/quarantine records where already available, without opening protected scientific payloads or outcomes. Record missing evidence explicitly.

## 3. Independent RES disposition

Assess actual evidence, not the requested assurances. If any accountable person, relevant recipient, exposure period, copy, or material indirect-metadata use is unidentified or unresolved, retain HOLD. Explicitly assess whether same-cohort prospective replacement remains admissible in light of actual facts. A new V2 registry does not restore independence.

## 4. Researcher adoption text

Verify the unsigned adoption statement in the final supplement against exact final commit and blob identities. Return it ready for Amir to sign only if all required factual/technical prerequisites are resolved. Adoption and V2 lock remain distinct. Do not sign or adopt on the researcher's behalf; do not lock.

## Output

Commit a factual evidence register (status, source, accountable person, date, missing/contradictory items), exact supplement-binding reconciliation, independent RES disposition, per-person attestation requests and smallest remaining closure action. If attestations have not actually been received, say PENDING and keep CONDITIONAL/HOLD.