# PLNR — Alternative B1 independent-cohort readiness reconciliation

**Prepared:** 2026-12-09  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Planning branch:** `exploration/alt-b1-closed-loop-plan`  
**Previous PLNR readiness plan:** `d5f9acb5260069130d54dd46a763997f2414b463`  
**Current planning-branch base:** `c51436511c4ac2ab3c0b103c0dc2736e2944023f`  
**Official main verified:** `d2ca864696590882ebb86d5fd4e9ee71f5bf4074`  
**Disposition:** BLOCKED — no admissible independent evaluation cohort is established.  
**Authority:** Documentary reconciliation only. No empirical execution, payload access, fitting, implementation change or official methodology adoption.

## 1. Executive decision

Both assigned specialist readiness reviews are complete and independently return **BLOCKED**.

- ENG: no admissible independent cohort is technically established.
- RES: no admissible independent cohort is scientifically established.

The proposed EXP-03b evaluation direction remains scientifically coherent. EXP-03b remains the proposed primary candidate, original B1 the primary comparator, fixed-age the reference, and EXP-02/EXP-03c secondary comparators. However, a coherent protocol cannot proceed without an independently sourced, non-protected cohort with approved project role, provenance and compatible frozen inputs.

**PLNR decision: do not prepare an execution approval and do not launch another replay.** The next gate is a separate researcher/governance decision identifying a candidate cohort and supplying already-approved documentary provenance and use authority. No protected-data access is implied or authorized.

## 2. Exact specialist publications

### ENG — technical readiness

- Branch: `eng/alt-b1-independent-cohort-readiness`
- Publication commit: `65ef4814271055b32d6a7ea1ed95cf4653d88d21`
- Report: [ENG independent-cohort technical readiness](https://github.com/bershaa0/thesis-agentic-semcom/blob/eng/alt-b1-independent-cohort-readiness/handoffs/ENG_ALT_B1_independent_cohort_readiness.md)
- Report blob SHA: `a1397722bb2b47acade6799dba5c9558a797f922`
- Verdict: **BLOCKED — no admissible independent cohort is established.**

ENG used authorized repository/control metadata and existing role-plan bindings only. It did not open, read, hash, parse, copy or stage dataset payloads; it did not reopen raw PRED or protected shift/test packages; and it did not load models or estimators.

ENG found FD002, FD003 and FD004 benchmark training subsets as possible dataset candidates, but no project study ID, fold plan, membership list, project role, source-provenance record, non-protected classification or researcher authorization exists in the inspected approved metadata. No candidate payload hash was calculated.

ENG also found no candidate-compatible frozen predictor transfer, risk-stream, estimator-family, reference-plan or threshold bindings. Existing TUNE20 estimator/reference/risk artifacts are bound to TUNE20 membership and cannot be relabelled for other engines/domains. The accepted CDX policy/replay logic may be reusable, but the end-to-end loader/runner is hard-bound to S2-TUNE/TUNE20 and cannot be reused unchanged.

### RES — scientific readiness

- Branch: `res/alt-b1-independent-cohort-readiness`
- Publication commit: `d74848fbdac3b8ce453ee0bae95071bde435eef6`
- Report: [RES independent-cohort scientific readiness](https://github.com/bershaa0/thesis-agentic-semcom/blob/res/alt-b1-independent-cohort-readiness/handoffs/RES_ALT_B1_independent_cohort_readiness.md)
- Report blob SHA: `2ca50a5b83efda268da7b73d3d1f68644a385a8a`
- Verdict: **BLOCKED — independent cohort and scientific admissibility have not been established.**

RES confirms the proposed EXP-03b comparison is scientifically coherent, but the approved S2 role metadata identifies:
- TUNE: 20 engines per fold, threshold selection.
- PRED: 40 engines per fold, final predictor fitting and OOF construction.
- SHIFT: 20 engines per fold, protected.
- TEST: 20 engines per fold, protected.

TUNE is selection-conditioned. PRED is predictor-development data; its OOF construction does not make the complete PRED cohort an untouched evaluation cohort for the final fitted pipeline. SHIFT and TEST cannot be repurposed under the current authority. No additional non-TUNE, non-PRED, non-protected cohort is identified in the approved metadata reviewed by RES.

RES expressly does not claim that no other dataset could exist anywhere. Its conclusion is that the currently approved metadata/provenance does not establish an admissible independent cohort.

## 3. Reconciled role and candidate disposition

| Candidate/role | Current evidence | PLNR disposition |
|---|---|---|
| TUNE20 | Used for threshold selection and completed Alternative B1 replay | Not independent; do not replay as validation |
| PRED | Predictor fitting and OOF construction | Not an untouched evaluation cohort for the final pipeline; do not relabel |
| SHIFT | Protected role | Unavailable under current authority |
| TEST | Protected role | Unavailable under current authority |
| FD002 train | Benchmark subset exists; no project cohort/role/provenance/approval or compatible frozen artifacts | Candidate only; BLOCKED |
| FD003 train | Benchmark subset exists; no project cohort/role/provenance/approval or compatible frozen artifacts | Candidate only; BLOCKED |
| FD004 train | Benchmark subset exists; no project cohort/role/provenance/approval or compatible frozen artifacts | Candidate only; BLOCKED |

The existence of a benchmark training subset does not establish independence from prior selection, suitability for this predictor/pipeline, or permission for this project purpose.

## 4. Scientific direction preserved, not adopted

The prior RES scientific results review remains accepted within its descriptive TUNE20 scope:

- Primary proposed candidate: EXP-03b (risk cap 0.50).
- Primary comparator: EXP-00/original B1.
- Reference: fixed-age.
- Secondary trade-off comparators: EXP-02 and EXP-03c.

No predicates, risk caps, thresholds, estimators, warning-loss weights, support rules, fallback behavior or communication accounting are changed.

This is not an official methodology decision. No candidate has been selected for deployment or adopted into the thesis methodology.

## 5. Exact blockers before any future execution approval

All of the following must be resolved through approved documentary evidence and separate authority:

1. **Cohort identity:** exact candidate dataset, study/cohort ID, fold plan, engine membership and data-role identifier.
2. **Provenance and independence:** evidence that the cohort was not used for predictor fitting, estimator/reference construction, threshold selection, candidate selection or retrospective tuning of the evaluated pipeline.
3. **Governance and protection:** explicit non-protected classification and existing or separately granted authority for this exploratory purpose.
4. **Frozen-input compatibility:** exact predictor transfer/inference contract, feature mapping, endpoint/cycle-key compatibility, candidate-specific risk-stream identity, estimator-family/reference-plan artifacts and frozen threshold bindings.
5. **Scientific separation:** if predictor/estimator construction is necessary, a separately declared development/calibration cohort and untouched evaluation cohort must be specified before outcomes are examined. The evaluation cohort must not be used to construct or tune the pipeline being evaluated.
6. **Technical implementation:** a reviewed cohort-aware role/loader/runner contract; existing TUNE20 end-to-end input handling is not unchanged-compatible.
7. **Execution contract:** exact allowlist, code/runtime hashes, output inventory, cohort-derived row counts, resource ceilings, one-use approval and independent verification plan.

The previous TUNE20 run's resource ceilings and output counts must not be copied as validated limits for a different cohort. No exact future input allowlist or execution budget can be frozen yet.

## 6. Required researcher/governance decision

The next decision is **not** approval to execute EXP-03b.

The researcher/governance owner must first identify whether an already-approved, non-protected independent cohort exists and provide or authorize inspection of its existing documentary records: exact cohort identity, membership, role, provenance, prior-use history, protection classification and approved exploratory purpose.

If FD002, FD003 or FD004 is proposed, its benchmark existence alone is insufficient. It requires explicit project-level role/provenance/governance establishment and a separate technical/scientific assessment of compatible predictor and frozen evaluation inputs. This record does not authorize reading, hashing, copying or staging any such dataset payload.

If no admissible non-protected cohort exists, the correct disposition is to stop this independent-evaluation path and seek a separate governance decision about future data design. Do not substitute PRED, SHIFT or TEST; do not open protected payloads to establish provenance.

## 7. Explicit non-authorizations

This reconciliation authorizes no:
- empirical replay, screening or worker execution;
- fitting, model loading, predictor/estimator construction or threshold retuning;
- raw dataset or PRED payload access, hashing, copying or staging;
- SHIFT/TEST payload access or protected-data use;
- new allocation, data-role reassignment or cohort creation;
- implementation, source, runtime, host or configuration modification;
- official methodology adoption, PREREG lock or Phase 3B.

All previous accepted Alternative B1 results and historical S2 evidence remain preserved. Official project status remains HOLD.

## 8. Final PLNR disposition

**BLOCKED — no admissible independent cohort is currently established.**

ENG and RES agree on the blocker. The EXP-03b scientific direction is retained as a proposal, but the next lawful action is a separate researcher/governance decision on a candidate cohort and its approved provenance—not an execution approval.

No further ENG/RES rerun is needed unless new approved cohort evidence is supplied. Once such evidence exists, PLNR may request one consolidated delta review limited to the new cohort/provenance and frozen-input compatibility, reusing all accepted prior evidence.
