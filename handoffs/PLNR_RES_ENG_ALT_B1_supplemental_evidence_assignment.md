# PLNR → RES + ENG — Alternative B1 supplemental evidence review

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT — NASA C-MAPSS FD001  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Branch:** `exploration/alt-b1-closed-loop-plan`  
**Planning branch HEAD at assignment creation:** `1aa4ac30b34cc3226376405fe0a28ebf21f5277b`  
**Scope:** Independent, documentary, read-only supplemental review. This does not authorize implementation, model fitting, replay, new screening, protected-data access or methodology adoption.

## 1. New authoritative-for-this-review evidence

Read first:
- `handoffs/PLNR_ALT_B1_supplemental_source_recovery.md`
- `handoffs/PLNR_ALT_B1_source_recovery.md` (its initial “not found” statements are superseded by the supplement).

The researcher supplied the original screening command and its JSON output in this conversation. The supplied script copy SHA256 is:

`4dbab8fd37a7dcad0c5640bd2004461e44a7af0a80bd8dd6a628edc681084ad6`

The supplied result text SHA256 is:

`3efb7bb7e0513fbba7ad64eb094868556bed18f3b39b94f630d6d2a9d4495dde`

The command points to `/home/iot/thesis-s2-c-tune`. PLNR has verified by read-only SHA256 calculation that all five `sealed/sealed.json` hashes and all five `sealed/estimator-families.json` hashes match the command's embedded expectations and output.

Canonical result JSON SHA256:

`c222e9cd2d75bc02e61d9157e8e8e8fd0784f8f18f19d4a4b90ac6afeb301fdf`

The command's exact eligibility predicates are recorded verbatim in the supplemental recovery report. The five-engine minimum support applies to all methods.

## 2. RES — scientific authentication

Authenticate and assess, without reconstructing or changing the predicates:

- EXP-00: (W<0).
- EXP-01: (mu<0) and (W\leq0).
- EXP-02: (mu<0).
- EXP-03a: (mu<0) and (W\leq1/4).
- EXP-03b: (mu<0) and (W\leq1/2).
- EXP-03c: (mu<0) and (W\leq1).

Here (mu) is the exact arithmetic mean of distinct-engine paired differences, (W) is their maximum, and minimum distinct-engine support is five.

Specific tasks:
1. Confirm the scientific meaning of the exact predicates and the nesting relationships.
2. Confirm that EXP-02 is mean-only eligibility with a common five-engine support floor; do not claim an additional ELM objective that is absent from the supplied code.
3. Assess the interpretation of the risk/harm limits in the approved warning-loss scale.
4. Review the supplied historical counts and per-engine harm/tie summaries, emphasizing that eligibility is not closed-loop performance and contrasts are not independent samples.
5. State any remaining scientific ambiguity, especially whether the five-engine floor is the intended definition of support.
6. Return a concise PASS / CONDITIONAL / BLOCKED scientific disposition and a publication-ready exact-method definition table.

Do not rerun screening merely to reproduce already hash-matched inputs. Do not infer an adoption decision from the counts.

## 3. ENG — technical/source identity supplement

Specific tasks:
1. Review the supplied command's static implementation and its stated read-only access boundary.
2. Independently verify the ten input hashes already listed in the PLNR supplement, if this can be done by hash-only operations without opening or exposing sealed payloads. Report exact commands, paths and results.
3. Confirm the command uses only the two expected sealed artifacts per fold for its screening calculation, and identify any technical caveat in that assertion.
4. Distinguish the researcher-supplied script-copy identity from an authenticated historical Git commit/path. Do not claim the former proves the latter.
5. Reconcile the technical preflight report: close only the blockers now resolved by the supplied script and hash matches. Keep unresolved replay interfaces, estimator-family identities/configuration bindings, and common development-only closed-loop inputs explicit.
6. Confirm no script execution, model fitting, replay, retuning, protected shift/test access or official project changes are required for this documentary review.

Return a concise technical disposition and an exact list of any remaining artifacts required before a future closed-loop execution plan could be authorized.

## 4. Shared safeguards

- Preserve the original B1 implementation and fixed-age reference.
- Preserve frozen predictor models, thresholds, estimator families, risk streams and communication accounting.
- No forced learned deviations.
- Report per-engine deterioration and actual application bytes in any future closed-loop evaluation.
- No protected shift/test access.
- No official methodology adoption, PREREG lock, Phase 3B, implementation or execution authorization.

## 5. Required outputs

- RES: a supplemental scientific authentication report on this planning branch.
- ENG: a supplemental technical/source-identity report on this planning branch.
- Both reviewers must cite the supplemental source-recovery report and clearly separate verified facts from unresolved provenance or inference.

**Current central status:** Exact candidate predicates recovered from the supplied command; five fold input seals and five estimator-family hashes verified; historical result artifact supplied; original script's historical Git provenance remains unavailable. Official project status remains HOLD.
