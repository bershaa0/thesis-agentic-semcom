# PLNR — Independent-cohort metadata gate assessment

**Prepared:** 2026-12-09  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Planning branch:** `exploration/alt-b1-closed-loop-plan`  
**Prior PLNR reconciliation:** `d5f9acb5260069130d54dd46a763997f2414b463`  
**Official main observed:** `d2ca864696590882ebb86d5fd4e9ee71f5bf4074`  
**Milestone:** `ALT-B1-INDEP-READINESS-01`  
**Disposition:** **CONDITIONAL / BLOCKED FOR EXECUTION — candidate datasets exist, but no project-authorized independent cohort is established.**

## 1. Purpose and scope

This is a bounded PLNR metadata-only follow-up to the accepted EXP-00–EXP-03c results and the prior independent-cohort readiness assignment.

It does not repeat the ENG technical result reconstruction or RES scientific assessment. It does not access empirical payloads, protected test/RUL material, raw PRED packages or shift/test payloads. It does not stage, copy, hash or parse any dataset payload. It does not fit, load or modify models, thresholds, code or project status.

The metadata review used:
- Read-only structured control evidence under `/home/iot/thesis-s2-c-control`.
- Directory-entry metadata only under `/home/iot/datasets`.
- The repository's tracked dataset description `data/readme.txt`.
- The previously accepted ENG and RES result publications.

## 2. Exact prior review publications

### ENG terminal technical results acceptance
- Branch: `eng/alt-b1-closed-loop-results-acceptance`
- Commit: `8d5f13a2cebbd6d35de526a932bbc2591310e5c4`
- Report blob: `3ee4a2e55e903d3c235143b0ae83301599f27f2b`
- Verdict: PASS for the completed TUNE20 development-only EXP run.
- Report: [ENG result acceptance](https://github.com/bershaa0/thesis-agentic-semcom/blob/eng/alt-b1-closed-loop-results-acceptance/handoffs/ENG_ALT_B1_closed_loop_results_acceptance.md)

### RES scientific results assessment
- Branch: `res/alt-b1-closed-loop-scientific-results-review`
- Commit: `91963e79799c3b751d93b7bffc8687a47f2cb246`
- Report blob: `297eefa1d01e8c37f3294a5287e9b6b90ae233a8`
- Verdict: completed descriptive development-only assessment; no candidate adopted.
- Report: [RES scientific assessment](https://github.com/bershaa0/thesis-agentic-semcom/blob/res/alt-b1-closed-loop-scientific-results-review/handoffs/RES_ALT_B1_closed_loop_scientific_results_review.md)

The current contents of these two branch reports are the terminal results reviews. They are not separate publications for the later joint independent-cohort readiness assignment. No joint readiness report at `handoffs/RES_ENG_ALT_B1_independent_evaluation_readiness.md` was present on the PLNR planning branch when checked. This assessment therefore does not attribute an independent-cohort verdict to ENG or RES.

## 3. Metadata actually verified

### A. TUNE extraction custody record

Path: `/home/iot/thesis-s2-c-control/TUNE_EXTRACTION.json`

- Size: 2,842 bytes; mode `0400`.
- SHA-256: `c0a5043e3f37c24a1349ad02db3832b9fb6097c946154a9b0a523afc5e9b281a`.
- Schema: `s2-c-tune-extraction-evidence-v1`.
- Source recorded: `/home/iot/datasets/train_FD001.txt`.
- Source size recorded: 3,515,356 bytes.
- Source SHA-256 recorded in the custody evidence: `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8`.
- Schema/universe/trajectory validation: true.
- `mixed_source_not_persisted`: true.
- `no_nonrole_export`: true.

This is evidence of the previously authorized FD001 mixed-source TUNE custody operation. It is not evidence of an independently approved evaluation cohort. The mixed source contained multiple data roles; no new role or non-role cohort may be inferred from the fact that the source file was read during that bounded operation.

### B. TUNE preparation and execution metadata

Path: `/home/iot/thesis-s2-c-control/TUNE_PREPARATION.json`

- Size: 17,539 bytes; mode `0400`.
- SHA-256: `0f3a5a31ec91df1720419539cd1381f556cbfba0cce6e1285e7a4042aabaacdf`.
- Study: `empirical-s2-20261207-68d7372`.
- TUNE registry: `2526fbf721dd0f5037c51ad098b898935de319d4f819d7c61031c97a47e2dfe7`.
- TUNE target: `4658c03c5c05eeb930e66a78deb61852a9251fed2424ded4094143e2309dc9ff`.
- Protocol: `e1bda190a3d8ddbf945c904f2d79253be5691f36c5f330af1a13f2374a0baf9f`.
- Five fold-specific TUNE scope records are present.
- The recorded upstream PRED registry is `6390eda3be76072f3e75422b0161e22a323c62ca7174db270baa00f39549eb9d`.

Path: `/home/iot/thesis-s2-c-control/TUNE_EXECUTION_RESULT.json`

- Size: 18,519 bytes; mode `0400`.
- SHA-256: `6aa9b5234b96f96288ed41d89c977c4d7649ffb6d086eae4321cdd8bb3a028d5`.
- Recorded terminal status: `OPERATOR_PASS`.
- Five folds are recorded as `MEASURED_SEALED`.

These records describe the accepted S2 FD001/TUNE execution and its five folds. They do not identify an additional independent cohort.

### C. Existing PRED and scientific-freeze bindings

- PRED registry: `6390eda3be76072f3e75422b0161e22a323c62ca7174db270baa00f39549eb9d`.
- PRED target: `5f1481e1e2feb8b8cbc9e98a6b9075a03e72784ba0f6f90edba04943e0cedb70`.
- PRED protocol: `17687ba39837ec173c3e57698749a2c120847686246b84d36ffced85abe1bd71`.
- Canonical joint PRED acceptance: `6a28ab2cda44d65bc0ae8d393d92e424bf293c390110f774f91cedf8be188eb8`.
- Scientific freeze acceptance metadata SHA-256: `bf3ca9a55976358930c0248ad749199dcf6bda0d7179f004cc61a17591ec4d72`.

These are accepted S2 predictor and freeze records. They are not a new, independently approved validation cohort. The readiness gate must not repurpose PRED training inputs as held-out evaluation evidence or reopen raw PRED packages.

## 4. Dataset inventory evidence — names and metadata only

The host directory `/home/iot/datasets` contains directory entries for:
- `train_FD001.txt` through `train_FD004.txt`;
- `test_FD001.txt` through `test_FD004.txt`;
- `RUL_FD001.txt` through `RUL_FD004.txt`;
- `readme.txt`.

Only directory-entry names, file types and sizes were inspected. No dataset file contents were opened, read, hashed, parsed, copied or staged in this readiness review.

The repository's tracked [`data/readme.txt`](https://github.com/bershaa0/thesis-agentic-semcom/blob/main/data/readme.txt) describes four distinct C-MAPSS subsets:
- FD001: 100 train trajectories, 100 test trajectories, one operating condition, one fault mode.
- FD002: 260 train trajectories, 259 test trajectories, six operating conditions, one fault mode.
- FD003: 100 train trajectories, 100 test trajectories, one operating condition, two fault modes.
- FD004: 248 train trajectories, 249 test trajectories, six operating conditions, two fault modes.

This establishes that FD002, FD003 and FD004 are distinct candidate training subsets in the dataset description. It does **not** establish that the project has assigned them a permitted exploratory role, that they are independent of all previous tuning or candidate selection, or that the accepted FD001 predictor/estimator/reference artifacts are technically compatible with them.

## 5. PLNR determination

### Established
1. The accepted EXP run is TUNE20 development-only evidence, and TUNE20 participated in threshold selection.
2. The authorized S2 custody/extraction evidence is tied to `train_FD001.txt` and explicitly records no persisted mixed source and no non-role export.
3. Existing S2 PRED/TUNE registries and five frozen folds do not, in the reviewed control metadata, bind an independent FD002/FD003/FD004 evaluation cohort.
4. FD002, FD003 and FD004 exist as distinct dataset subsets in the dataset inventory/documentation.

### Not established
1. No project-specific role plan or approved cohort manifest for FD002, FD003 or FD004 was found in the reviewed S2 control metadata.
2. No evidence establishes that any of these cohorts was excluded from every prior threshold, predictor, estimator or candidate-selection activity.
3. No exact compatibility evidence establishes that the frozen FD001 predictor, risk streams, thresholds, reference plans and reporting bindings can be reused on any of FD002/FD003/FD004 unchanged.
4. No researcher authorization was found that assigns any of these datasets to this alternative-methodology evaluation.
5. No future input allowlist, output namespace or execution protocol can yet be bound to an approved independent cohort.

### Disposition

**CONDITIONAL / BLOCKED FOR EXECUTION.**

FD002, FD003 and FD004 are candidate datasets for a future governance and scientific suitability review. None is currently cleared as an independent evaluation cohort. The project must not select one merely because a file exists or because its public dataset label says "train".

## 6. Exact next bounded action

A short, targeted ENG + RES metadata-only determination is now required, limited to FD002/FD003/FD004 and reuse feasibility. It must not repeat the accepted TUNE20 result reviews.

### ENG
1. Locate any existing project-specific manifest, data-role assignment, provenance record or approval for FD002/FD003/FD004 using repository documentation and already-existing metadata only.
2. Establish whether each candidate was used in any predictor training, threshold selection, estimator construction, policy tuning or candidate selection. If this cannot be proved, classify it as not established.
3. Determine whether exact predictor, estimator, reference-plan, threshold and risk-stream identities exist for each candidate without loading models or reading data payloads.
4. Identify the minimum technical delta if FD001 artifacts cannot be reused unchanged. Do not implement it.
5. Do not open, hash, parse, copy, stage or otherwise access any `train_FD00[2-4]`, `test_FD00[1-4]` or `RUL_FD00[1-4]` payload.

### RES
1. Assess whether FD002, FD003 or FD004 could answer a scientifically meaningful independent evaluation question for EXP-03b without changing the already-frozen EXP-03b predicate, thresholds, warning-loss weights or support rules.
2. Consider the documented operating-condition and fault-mode differences; do not treat the subsets as exchangeable replications.
3. State the required independent-cohort estimand and limitations for each plausible subset.
4. Determine whether candidate selection or threshold choice has already been influenced by any candidate subset, using documented provenance only.
5. Do not propose retuning on the candidate evaluation cohort and do not access payloads.

### Joint deliverable
Publish one concise report:
`handoffs/RES_ENG_ALT_B1_FD002_FD004_cohort_suitability.md`

Return one of:
- `READY FOR A SEPARATE RESEARCHER DATA-ROLE APPROVAL`;
- `CONDITIONAL — specific provenance or compatibility evidence missing`;
- `BLOCKED — no defensible independent cohort`.

A READY verdict does not authorize data access or execution. It only permits PLNR to prepare an exact separate researcher approval for the chosen cohort.

## 7. Explicit non-authorizations

No raw FD001/FD002/FD003/FD004 train, test or RUL payload access; no raw PRED reopening; no fitting, training, model loading, estimator construction, threshold retuning or replay; no staging/copying; no data-role changes; no host or implementation changes; no official methodology adoption; no PREREG lock; no Phase 3B.

**PLNR conclusion:** We have narrowed the next possible independent-cohort candidates to FD002, FD003 and FD004, but no candidate is yet authorized or technically qualified. EXP-03b remains the primary research candidate, B1/fixed-age remain controls, and EXP-02/EXP-03c remain secondary trade-off comparators. Official thesis status remains HOLD.
