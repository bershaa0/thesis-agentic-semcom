# PLNR milestone plan — isolated alternative-B1 closed-loop evaluation

**Status:** Planning proposal only — not an execution authorization  
**Prepared:** 2026-12-09  
**Base:** `d2ca864696590882ebb86d5fd4e9ee71f5bf4074`  
**Branch:** `exploration/alt-b1-closed-loop-plan`  
**Governing status:** `context/01_STATE.md`  
**Workflow:** `context/WORKFLOW_OPERATING_MODEL.md`

## 1. Purpose

Prepare a bounded, development-only comparison of the original B1 decision rule against the already screened EXP alternatives and the fixed-age reference. The purpose is to determine whether an eligible learned deviation produces a measurable closed-loop warning/communication benefit under the same support, strata, costs and evidence boundaries.

This is exploratory research only. No candidate is selected or adopted. No official project progression is resumed. No protected shift/test data is accessed.

## 2. Existing screening evidence (not re-evaluated here)

The researcher previously reported development-only eligibility screening over **4,498 supported contrasts**:

| Candidate | Reported eligible contrasts | Share |
|---|---:|---:|
| Original B1 | 0 | 0.00% |
| EXP-01 — Empirical Pareto Improvement | 60 | 1.33% |
| EXP-02 — Support-Constrained ELM | 854 | 18.99% |
| EXP-03a — risk limit 0.25 | 78 | 1.73% |
| EXP-03b — risk limit 0.50 | 112 | 2.49% |
| EXP-03c — risk limit 1.00 | 844 | 18.76% |

These counts are prior screening results, not closed-loop performance. They must be tied to their exact source script, estimator-family identities, inputs, output hashes and support definition before being used as execution inputs. The present plan does not claim to have independently reconstructed them.

## 3. Candidate set and scientific invariants

The comparison should include:
- Original B1 as the unchanged control.
- Fixed-age reference as the non-learned comparator.
- EXP-01, EXP-02 and EXP-03a/b/c using the already screened, sealed estimator families.

The candidate rules must be reproduced verbatim from the accepted screening source/specification. In particular, the exact definitions for weak Pareto with strict-mean improvement, mean-only selection and bounded-harm/risk limits must be copied from their authoritative source, not reconstructed from labels or inferred from result counts. Any ambiguity is a stop condition for RES/ENG reconciliation.

Preserve:
- Same predictor and sealed estimator-family artifacts; no retraining, fitting or estimator substitution.
- Same support population, strata, candidate universe and eligibility denominator.
- Same warning-loss definition, costs and communication-byte accounting.
- Same replay/event order, budgets and fixed-age reference.
- Same input trajectories and engine-level grouping for every candidate.
- Development-derived evidence only; no protected shift/test access and no held-out claim.
- Original B1 remains unchanged and reported separately.

No retuning, loosening of a veto, forced deviation, candidate-specific support expansion or post-result parameter selection is permitted in this milestone.

## 4. Proposed closed-loop comparison

Once exact inputs and rules are authenticated and separately approved, replay each eligible policy over the same authorized development-only population.

For each policy, retain per-engine traces sufficient to reproduce:
- First-warning cycle and outcome class: premature (>30 cycles), timely (5–30), late (0–4), or missed (no warning).
- Actual serialized application bytes, charging both directions as already defined.
- WARN/WAIT/REQUEST/RESPOND decisions and the reason for each decision.
- Support status, selected reference/deviation, risk or warning-loss quantities used by the existing rule, and any fallback.
- Budget state before and after each transaction.
- Deterministic replay identity, input/configuration hashes, seed, code commit and output hashes.

Report:
1. Timely-warning count and percentage.
2. Premature, late and missed counts.
3. Actual bytes and timely warnings at matched byte allowances.
4. Paired per-engine differences against original B1 and fixed-age reference.
5. Request-effect diagnostic using the already accepted counterfactual definition, if its exact implementation and applicability are confirmed by ENG.
6. Eligibility and unsupported/fallback counts alongside, but not conflated with, closed-loop outcomes.

Do not declare a winner from raw eligibility counts. A candidate with more eligible deviations may still fail to improve timely warnings, incur excessive bytes, increase premature warnings, or be unsupported on relevant strata.

## 5. Evidence and custody requirements before execution

RES and ENG must jointly resolve and publish the following exact bindings before any empirical sandbox work:

| Required item | Required evidence |
|---|---|
| Screening source | Exact path, commit/blob SHA and script hash that generated the reported counts |
| Candidate definitions | Exact normative equations/thresholds and versioned rule identifiers for EXP-01/02/03a/b/c |
| Estimator families | Exact sealed artifact identities, family/version identifiers and allowed read-only interfaces |
| Development inputs | Exact approved development-only source paths, hashes, engine membership and scope |
| Support definition | Exact supported/unsupported criteria, denominator, strata and fallback handling |
| Comparator | Exact original B1 and fixed-age implementation/configuration identities |
| Replay contract | Event ordering, byte ledger, costs, warning-loss definition, seeds and deterministic behavior |
| Runtime | Existing qualified interpreter/environment and resource/time ceiling |
| Outputs | Exact output directory, required per-engine traces, summary schema, hashes and cleanup rules |
| Verification | ENG independent checks and RES scientific acceptance criteria |

No source extraction, copying or sandbox staging is included in this planning document. If a source contains mixed development/shift/test material, do not inspect, copy or stage it until the custody design explicitly preserves the existing separation and the researcher authorizes that exact operation.

## 6. Role assignment under the four-role model

**PLNR**
- Own this milestone and maintain one consolidated assignment.
- Reconcile the current status and accepted evidence pins.
- Verify actual publications and results, then synchronize central status.

**RES**
- Authenticate the exact candidate rules and scientific definitions.
- Confirm outcome, support, comparator, cost and paired-analysis definitions.
- State what conclusions the proposed development-only replay can and cannot support.

**ENG**
- Authenticate source, estimator, runtime, replay and custody bindings.
- Define read-only access, resource ceilings, deterministic checks and independent acceptance tests.
- Confirm the minimum verification scope without repeating unaffected historical reviews.

**CDX/Codex**
- No implementation or execution is assigned by this document.
- After the researcher approves an exact bounded execution package, implement/run only the approved read-only workflow and return actual results, hashes and logs in the same assignment.

## 7. Stop conditions

Stop without execution if:
- Exact candidate formulas or screening provenance cannot be recovered.
- Any input is not demonstrably development-only and approved for this exploratory purpose.
- The sealed estimator family, comparator, support denominator or cost definition differs between policies.
- A new fit, retune, protected-data access, scope consumption or source extraction would be required.
- Replay determinism, budget accounting or warning-loss equivalence cannot be established.
- Resource ceilings, output paths or cleanup expectations are undefined.
- Results would require changing a frozen scientific choice or silently altering original B1.

## 8. Decision gates

This plan authorizes no empirical operation.

1. **Plan review:** RES and ENG publish one consolidated, evidence-bound execution specification and record unresolved items.
2. **Researcher execution approval:** the researcher explicitly approves the exact development-only inputs, candidate definitions, script/commit, execution host/workspace, permitted actions, resource limits and output paths.
3. **Execution and review:** Codex performs only that bounded work; ENG verifies technical evidence; RES evaluates scientific validity; PLNR closes the milestone.
4. **Method disposition:** only after results are reviewed may the researcher decide whether to retain original B1, formally amend the method, or change the research question. Any adoption/change requires its own explicit decision record and disclosure that selection followed development evidence.

This does not unlock PREREG, authorize protected shift/test evaluation, authorize Phase 3B, or change the official project HOLD.
