# Consolidated RES + ENG assignment — alternative-B1 exploratory preflight

**Milestone:** ALT-B1-PREFLIGHT-01  
**Prepared by:** PLNR  
**Status:** Read-only documentary/source review only; no empirical execution authority  
**Input main commit:** `d2ca864696590882ebb86d5fd4e9ee71f5bf4074`  
**Planning branch:** `exploration/alt-b1-closed-loop-plan`  
**Plan:** `handoffs/PLNR_alt_B1_closed_loop_exploration_plan.md`

## Shared objective

Prepare one evidence-bound, executable-on-paper specification for the proposed development-only closed-loop comparison of original B1, fixed-age reference and EXP-01/02/03a/b/c. This assignment is to authenticate the existing screening source, exact candidate definitions and permitted evidence boundary. It does not authorize data staging, copying, payload access, execution, fitting, model loading, scope consumption or protected access.

RES and ENG work independently in parallel, then reconcile into one joint report. Do not produce separate serial handoffs for each small question.

## RES — scientific source authentication

1. Recover the authoritative definitions of EXP-01 (Empirical Pareto Improvement), EXP-02 (Support-Constrained ELM), and EXP-03a/b/c (risk limits 0.25/0.50/1.00) from existing approved specifications or the exact script/report that generated the screening results.
2. Identify exact equations, inequalities, tie handling, support conditions, fallback behavior, candidate universe, denominator and loss/cost terms. Do not infer formulas from labels or counts.
3. Confirm the unchanged original B1 rule and fixed-age reference definitions.
4. Confirm the proposed development-only estimands and outcome reporting: timely 5–30 cycles, premature >30, late 0–4, missed; paired per-engine comparisons and actual communication bytes.
5. State which conclusions a development-only closed-loop replay can support and which it cannot. No held-out or independent validation claim.
6. Flag any proposed change to frozen methodology. Do not propose retuning, veto relaxation or forced deviations as part of this preflight.

**RES output:** exact source citations/paths and a scientific rule matrix; unresolved items explicitly marked.

## ENG — technical source and feasibility authentication

1. Locate the exact screening script/report and identify its repository path/commit/blob or, if not in Git, report the precise known host path without opening data payloads.
2. Identify the sealed estimator-family names/versions and exact artifact identities referenced by the screening source. Verify the proposed read-only interface from code/specification only.
3. Identify the exact original B1 and fixed-age implementation/configuration identities.
4. Specify replay determinism requirements, event ordering, byte ledger, seed/configuration binding, output schema, trace fields and regression checks.
5. Define the minimum technical verification scope, runtime/resource ceiling and cleanup expectations for a future approved run. Do not run it.
6. Check whether the proposed development-only source boundary can be established without mixed shift/test extraction or access. If not, state the blocker and stop.

**ENG output:** exact technical binding matrix, source provenance, verification plan and blockers.

## Joint deliverable

Publish one consolidated report:
`handoffs/RES_ENG_ALT_B1_preflight.md`

It must contain:
- Exact source and version for every candidate rule.
- Exact screening source identity and provenance for the reported 4,498 supported contrasts.
- Candidate matrix including all EXP arms and original B1/fixed-age controls.
- Exact support population, strata, denominator and warning-loss/cost definitions.
- Exact permitted development-only input identities and exclusions.
- Exact sealed estimator/comparator identities and allowed interfaces.
- Proposed deterministic replay contract, output schema and resource/cleanup limits.
- Technical and scientific acceptance criteria.
- Unresolved questions and explicit stop conditions.
- Clear statement that no empirical execution, fitting, protected access or method adoption occurred.

## Evidence reuse

Reuse already accepted evidence only where its exact identity, scope and dependency coverage remain valid. Cite the existing artifact and the specific claim it supports. Do not repeat broad historical S1/S2 reconstruction. Do not treat prior eligibility counts as closed-loop outcomes.

## Hard boundaries

- No data payload reads, copies, source extraction or sandbox staging.
- No script execution, model loading, fitting, training, tuning or candidate evaluation.
- No protected shift/test data or scope consumption.
- No modification of original B1, frozen settings, official project files or PREREG.
- No claim that the alternatives are superior or adopted.
- If exact candidate definitions or source provenance cannot be recovered from existing approved documentary/code sources, report the missing item; do not guess.

## Completion and next gate

PLNR verifies the joint report and exact Git publication. Only then is a separate researcher approval request prepared for a bounded development-only execution package. This assignment itself is not that approval.
