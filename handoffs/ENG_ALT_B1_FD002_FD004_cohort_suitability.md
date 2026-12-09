# [ENG ONLY] — FD002/FD003/FD004 independent-cohort technical suitability

**Role:** ENG  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Planning branch:** `exploration/alt-b1-closed-loop-plan`  
**PLNR metadata gate:** `9b9c433cc02902007a1401d8bb801e92398e0757`  
**Milestone:** `ALT-B1-INDEP-READINESS-01`  
**Status:** Metadata-only technical investigation. No data access or execution authority.

## 1. Objective

Determine whether any of FD002, FD003 or FD004 can be technically and procedurally qualified as an independent, non-protected cohort for a future EXP-03b evaluation.

This is a narrow follow-up to the accepted ENG EXP-00–EXP-03c terminal review. Do not repeat that review, rerun TUNE20, or recreate existing evidence.

## 2. Accepted evidence to reuse

- CDX implementation: `88502c8456a531fa7c51033d8d59f40227e2af69`
- CDX publication: `1d0a169992d617c5b2223aa60941660296c7741c`
- ENG results acceptance: `8d5f13a2cebbd6d35de526a932bbc2591310e5c4`
- RES scientific results assessment: `91963e79799c3b751d93b7bffc8687a47f2cb246`
- Accepted S2 implementation: `b91283177a188a1e12e5006ca2a3eab635f8695b`
- Study: `empirical-s2-20261207-68d7372`
- Existing PRED registry: `6390eda3be76072f3e75422b0161e22a323c62ca7174db270baa00f39549eb9d`
- Existing TUNE registry: `2526fbf721dd0f5037c51ad098b898935de319d4f819d7c61031c97a47e2dfe7`
- TUNE extraction evidence SHA-256: `c0a5043e3f37c24a1349ad02db3832b9fb6097c946154a9b0a523afc5e9b281a`
- TUNE preparation evidence SHA-256: `0f3a5a31ec91df1720419539cd1381f556cbfba0cce6e1285e7a4042aabaacdf`

The prior TUNE extraction records only the authorized `train_FD001.txt` source, explicitly records `mixed_source_not_persisted=true` and `no_nonrole_export=true`, and does not establish any other cohort.

## 3. Candidate metadata context

The host dataset directory inventory showed entries named:
- `/home/iot/datasets/train_FD002.txt`
- `/home/iot/datasets/train_FD003.txt`
- `/home/iot/datasets/train_FD004.txt`

Only names, file types and sizes were inspected. No payload was opened, hashed, parsed, copied or staged.

The repository's `data/readme.txt` documents:
- FD002: 260 training trajectories, six operating conditions, one fault mode.
- FD003: 100 training trajectories, one operating condition, two fault modes.
- FD004: 248 training trajectories, six operating conditions, two fault modes.

These public dataset descriptions do not establish project-specific data-role approval, independence from previous training/tuning, or compatibility with the frozen FD001 artifacts.

## 4. Required technical determinations

For each of FD002, FD003 and FD004, using only repository documentation and already-existing metadata:

1. Locate any project-specific manifest, split/role plan, provenance record or researcher approval assigning the subset to an exploratory development or evaluation role.
2. Establish whether the subset has previously been used for predictor fitting, estimator construction, threshold selection, candidate tuning, policy selection or other model-selection activity. If provenance is absent, report **NOT ESTABLISHED**; do not infer independence from the dataset name or the word "train".
3. Determine whether exact compatible predictor, estimator-family, reference-plan, threshold, risk-stream and reporting-registry identities already exist for the subset.
4. Determine whether the accepted FD001 EXP-03b implementation can operate on the subset unchanged based on static interface/schema metadata only. Do not load models or data.
5. Identify the minimum technical changes required if compatibility is absent. Describe only; do not implement.
6. State whether each candidate is non-protected and already authorized for this exploratory purpose under the governing role plan. A dataset being called a training subset does not itself grant project authorization.
7. Identify whether an exact future allowlist and deterministic output contract can be specified from existing metadata.

## 5. Strict restrictions

Do not:
- open, read, hash, parse, sample, copy, stage or export any FD002/FD003/FD004 data payload;
- access any `test_FD00[1-4]` or `RUL_FD00[1-4]` payload;
- reopen raw PRED packages or protected shift/test payloads;
- load predictors, estimators or frozen-fold artifacts;
- fit, train, retune, replay, execute workers or run experiments;
- change data roles, approvals, host configuration, implementation or official project status.

Metadata file hashes are permitted only for already-authorized metadata records; never hash a dataset payload.

## 6. Required verdict

For each candidate, classify:
- `READY FOR SEPARATE RESEARCHER DATA-ROLE APPROVAL`;
- `CONDITIONAL — exact provenance or compatibility evidence missing`;
- `BLOCKED — no defensible technical/role basis`.

A READY verdict does not authorize data access, staging, fitting or execution.

## 7. Publication

Branch: `eng/alt-b1-fd002-fd004-cohort-suitability`

Publish:
`handoffs/ENG_ALT_B1_FD002_FD004_cohort_suitability.md`

Include exact evidence pins, candidate-by-candidate provenance findings, compatibility findings, minimum deltas, data-boundary status, limitations and final verdict. Commit and independently read back the publication.

**ENG deliverable:** A technical/data-boundary determination for FD002/FD003/FD004, with no empirical payload access or execution.
