# [RES ONLY] — FD002/FD003/FD004 scientific suitability for independent EXP-03b evaluation

**Role:** RES  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Planning branch:** `exploration/alt-b1-closed-loop-plan`  
**PLNR metadata gate:** `9b9c433cc02902007a1401d8bb801e92398e0757`  
**Milestone:** `ALT-B1-INDEP-READINESS-01`  
**Status:** Scientific suitability assessment using documentation and existing metadata only. No data access or execution authority.

## 1. Objective

Determine whether FD002, FD003 or FD004 could support a scientifically defensible independent evaluation of EXP-03b, with original B1 and fixed-age as controls and EXP-02/EXP-03c retained as secondary trade-off comparators.

This is not a new candidate-design exercise, retuning assignment, or request to repeat the accepted TUNE20 assessment.

## 2. Accepted scientific context

- CDX implementation: `88502c8456a531fa7c51033d8d59f40227e2af69`
- CDX publication: `1d0a169992d617c5b2223aa60941660296c7741c`
- ENG terminal results acceptance: `8d5f13a2cebbd6d35de526a932bbc2591310e5c4`
- RES TUNE20 scientific assessment: `91963e79799c3b751d93b7bffc8687a47f2cb246`
- Accepted S2 implementation: `b91283177a188a1e12e5006ca2a3eab635f8695b`
- Study: `empirical-s2-20261207-68d7372`
- TUNE extraction metadata SHA-256: `c0a5043e3f37c24a1349ad02db3832b9fb6097c946154a9b0a523afc5e9b281a`

The completed EXP run used TUNE20, which participated in threshold selection. It is selection-conditioned development evidence, not independent validation.

The scientific priority remains EXP-03b. Original B1 (EXP-00) is the primary comparator, fixed-age is the reference, and EXP-02/EXP-03c are secondary comparators for high-premature-warning trade-offs. No candidate is adopted.

## 3. Candidate dataset descriptions

The repository's tracked `data/readme.txt` describes:
- FD002: 260 training trajectories, six operating conditions, one fault mode.
- FD003: 100 training trajectories, one operating condition, two fault modes.
- FD004: 248 training trajectories, six operating conditions, two fault modes.

The host directory inventory confirms that filenames for the three training subsets exist. Only names, types and sizes were inspected. No data payload was opened, hashed, parsed, copied or staged.

These subsets are not interchangeable:
- FD002 introduces multiple operating conditions relative to FD001.
- FD003 introduces a second fault mode under one operating condition.
- FD004 combines multiple operating conditions and two fault modes.

Do not assume that any subset is independent of prior predictor or candidate selection merely because it has a different FD identifier.

## 4. Required scientific assessment

For each candidate subset, using documented provenance and existing metadata only:

1. Determine whether it is demonstrably independent of all threshold selection, estimator construction, predictor fitting and candidate selection relevant to EXP-03b.
2. Assess whether applying the frozen FD001 EXP-03b policy to the subset would answer a coherent external-domain or robustness question, rather than silently changing the target population or operating regime.
3. Distinguish cross-condition generalization (FD002/FD004) from additional-fault-mode generalization (FD003/FD004).
4. State whether the existing frozen FD001 predictor and TUNE risk/threshold artifacts could validly be carried across each domain. Do not assume transferability without exact documented support.
5. If valid application would require new predictor fitting, estimator construction, threshold selection or policy retuning, state that this is a different experimental protocol requiring separate scientific design and approval. Do not perform or authorize it here.
6. Define the estimand and reporting hierarchy that would be appropriate if a candidate is approved: paired engine-level outcomes, four warning categories, accepted warning-loss weights, application bytes, per-engine deterioration, and stratification by fold/profile/rate or operating condition where applicable.
7. Explain how the candidate's different conditions/fault modes affect interpretation and limits of generalization.
8. State whether the candidate can be evaluated without protected test/RUL access and without changing any frozen rule or threshold.

## 5. Scientific invariants

Do not change:
- EXP-03b's exact existing eligibility predicate;
- selected thresholds;
- warning-loss weights;
- support/fallback rules;
- estimator families or predictor;
- fixed-age and B1 comparator definitions;
- byte accounting.

Do not call any result confirmatory or held-out unless provenance and the governing protocol justify that description. Do not treat multiple profiles/rates on one engine as independent engines. Do not infer statistical significance from descriptive fold summaries.

## 6. Strict restrictions

No raw FD002/FD003/FD004 train payload access; no test or RUL payload access; no raw PRED reopening; no protected shift/test access; no fitting, training, threshold selection, retuning, replay, worker execution, candidate construction or official methodology adoption.

No new experiment is authorized.

## 7. Required verdict

For each subset, classify:
- `SCIENTIFICALLY SUITABLE — subject to separate researcher data-role approval`;
- `CONDITIONAL — independence or transfer-validity not established`;
- `NOT SUITABLE — would require changing the frozen protocol or lacks a defensible estimand`.

A scientific suitability verdict is not data-access or execution authorization.

## 8. Publication

Branch: `res/alt-b1-fd002-fd004-cohort-suitability`

Publish:
`handoffs/RES_ALT_B1_FD002_FD004_cohort_suitability.md`

Include candidate-by-candidate scientific rationale, provenance limitations, transfer-validity assessment, estimand, reporting plan, risks and final verdict. Commit and independently read back the publication.

**RES deliverable:** A scientific suitability assessment of FD002/FD003/FD004 for a future independent EXP-03b evaluation, with no empirical payload access or execution.
