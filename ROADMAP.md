# Project Roadmap — Agentic Semantic Communication

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Roles:** [RES] Research & Methodology · [ENG] Engineering & Experiments · [CDX] Codex  
**Current specification baseline:** `proposal/agent_decision_models_v0.2.3.md`  
**RES baseline commit:** `6eb3521a566ca6f804a257b15b3a44dd95146982`  
**Current review branch:** `eng/agent-decision-models-v0.2.3-review`  
**PR #2:** Open and unmerged; preserve it.

This file is the master execution order. `context/01_STATE.md` is the live status; `context/02_DECISIONS.md` is the append-only record of researcher-approved decisions.

---

## 1. Current position

### Completed
- FD001 raw-data audit: 100 training engines, 20,631 rows; integrity checks passed.
- Existing five-fold, seed-42 split reproduced: per fold 20 outer-test, 20 tune and 60 residual engines.
- Phase 0 completed: D-005–D-012 and D-015 approved; D-014 principle approved only; D-013 dormant/unapproved; existing D-009 entry preserved.
- v0.2.3 specification, decision log, researcher brief and unlocked PREREG draft published.
- ENG independently inspected the specification, decision log, brief, preregistration, state, roadmap, configuration and existing code scaffold.
- ENG review report and provisional implementation contract prepared.

### Current ENG verdict
**Phase 1 is NOT CLEARED.** The review found:
1. D-015 simultaneous upper-confidence-bound bootstrap tail has the wrong sign in Section 4.8.3.
2. Section 17.6 contains stale statements contradicting the approved D-005–D-015 dispositions and current PREREG status.
3. (V_0) support handling is incomplete when feasible no-request action estimates are unsupported.
4. (C_{mass}) has an undefined denominator case when an engine has zero scored branch forecasts.
5. D-014's (n_{shift,min}) needs a per-fold versus pooled persistent-engine-cluster definition before allocation.

Review: `handoffs/ENG_review_agent_decision_models_v0.2.3.md`  
Provisional contract: `handoffs/ENG_implementation_contract_v0.1.md`

### Boundaries still in force
- PREREG is unlocked; no numerical calibration is approved.
- No (D_{pred}/D_{shift}) counts or engine IDs are approved.
- D-013 remains dormant and unapproved.
- No Python implementation or architecture change is authorised.
- CDX remains blocked.
- PR #2 remains open and unmerged.

---

## 2. Role boundaries

| Role | Owns | Must not |
|---|---|---|
| **[RES]** | Scientific specification, decision proposals, resolution of methodological questions, preregistration and interpretation | Claim technical clearance or invent empirical results |
| **[ENG]** | Independent feasibility review, interface contract, tests, validation design and reproducibility audit | Choose research parameters or approve researcher decisions |
| **[CDX]** | Implement approved contracts, tests and authorised pipeline runs | Redesign methodology, tune on sealed data, or implement before approval |
| **Researcher** | Final decisions, numerical settings, deviations and phase transitions | Treat a draft as an approval |

RES proposes; the researcher approves; ENG verifies; CDX implements only the authorised scope. GitHub is the shared source of truth.

---

## 3. Execution phases

### Phase 0 — Researcher decisions

**Status: COMPLETE**

- D-005–D-012 and D-015 approved and recorded.
- D-009 existing approval preserved without duplication.
- D-013 dormant/unapproved.
- D-014 independent engine-disjoint validation principle approved; allocation deferred.
- v0.2.3 and unlocked PREREG published.

### Phase 1 — ENG consistency review and implementation contract

**Status: REVIEW COMPLETED — BLOCKED PENDING RES CORRECTIONS**

**RES must:**
1. Correct the D-015 UCB bootstrap tail/sign.
2. Remove stale Section 17.6 approval/status language in a successor specification; preserve v0.2.3 unchanged.
3. Define support-aware (V_0) and request-value fallback semantics.
4. Define the zero-scored-engine treatment for (C_{mass}) and the validation gate.
5. Clarify (n_{shift,min}) as per-fold and/or pooled unique persistent-engine count, with precision analysis matching the repeated-fold clustering.

**ENG then:** re-review the successor and update the contract. Do not select numerical values or allocations.

**Phase 1 exit gate:** no unresolved implementation-blocking ambiguity; specification, decision log, brief and unlocked PREREG agree; researcher explicitly approves the restricted development-only scope.

### Phase 2 — Restricted development pipeline

**Status: BLOCKED — requires Phase 1 clearance and researcher authorisation**

Permitted after approval:
- Verify environment, dependencies and tests.
- Implement four-role manifest support without selecting the D-014 allocation.
- Implement the frozen predictor interface and engine-level OOF lineage.
- Implement counterfactual branch generation and four-outcome scorer.
- Implement central SharedBudgetManager, exact token accrual, packet ledger and atomic request/reply.
- Implement deterministic replay, event traces and support/fallback instrumentation.
- Add leakage, engine-isolation, accounting, event-order and deterministic-replay tests.

Prohibited: (D_{shift}) inspection/tuning, outer-test selection, invented parameters, final performance claims, or D-013 activation.

**Exit gate:** tests pass; lineage and replay are auditable; runtime inputs respect the monitor/edge information boundaries; ENG signs off.

### Phase 3 — D-014 allocation feasibility

**Status: PENDING Phase 2**

- Derive (n_{pred,min}) from development-only engine-grouped learning curves for the unchanged predictor.
- Derive (n_{shift,min}) from a design-stage independent-validation precision analysis accounting for persistent engine clusters, repeated-fold overlap and the simultaneous metric family.
- Preserve 20 (D_{test}) and 20 (D_{tune}) engines per fold; allocate only the residual 60 between (D_{pred}) and (D_{shift}).
- Evaluate candidate role manifests jointly across folds.
- Return counts and exact IDs for researcher confirmation; report infeasibility if no admissible integer allocation exists.

No borrowing test/tune engines, post-hoc repartitioning or automatic D-013 fallback.

### Phase 4 — Calibration and preregistration lock

**Status: PENDING Phase 3**

Use permitted development/tuning data only to justify all loss weights, profiles, thresholds, bins, support/backoff rules, validation tolerances, packet sizes, token rate/burst cap, bootstrap settings, seeds, tie tolerance and sensitivity-window treatment. Lock PREREG only after researcher approval. Do not inspect (D_{shift}) while selecting criteria or (D_{test}) at all.

### Phase 5 — One-time independent (D_{shift}) validation

**Status: PENDING Phase 4**

Run the preregistered predictor-shift, occupancy, Brier/calibration, support/backoff/fallback and simultaneous engine-clustered gates once. PASS proceeds; FAIL or INCONCLUSIVE stops learned deviations and returns to RES/researcher. No post-hoc tuning or tolerance relaxation.

### Phase 6 — Final clearance and held-out experiment

**Status: PENDING Phase 5 PASS**

ENG verifies protocol, artifacts, tests and lineage. CDX runs locked fixed-age and decision-aware policies on sealed outer-test engines, paired across both urgency profiles. Report all four outcomes and actual application bytes, with alarm bytes separate. No retuning.

### Phase 7 — Thesis analysis and reproducibility

**Status: PENDING Phase 6**

RES interprets the results, states limitations and prepares thesis chapters. Every empirical claim must trace to reproducible outputs; no claim may exceed the FD001 evidence.

---

## 4. Protected choices

Unless the researcher explicitly approves a logged change:
1. One gradient-boosted sensor predictor with failure-within-30-cycles target.
2. Primary warning window [5,30]; [10,40] remains a sensitivity placeholder until preregistered.
3. Engine-level split before feature/window generation.
4. Application-level serialized-byte accounting, not physical network traffic, latency or energy.
5. Common packet encoding across communication policies.
6. D-009 alarm delivery charged once in the shared budget and reported separately.
7. D-013 dormant and unapproved.

Values currently present in `configs/default.yaml` for packet costs, budget grid and burst cap are placeholders, not approved numerical settings. The locked PREREG and run configuration must agree before experiments.

---

## 5. Handoff and Git protocol

- Every task begins by checking branch/HEAD and reading this roadmap, context files, decision log and task-specific files.
- Substantive changes are made on task branches and reviewed through pull requests.
- Every handoff names the input commit, files inspected, deliverables, checks, unresolved findings and next owner.
- Update `context/01_STATE.md` at genuine phase transitions.
- Append only researcher-approved decisions to `context/02_DECISIONS.md`.
- Never claim another role has approved or received work without repository evidence.

**Immediate next action:** RES publishes a successor specification resolving ENG-001–ENG-005; ENG then performs the Phase 1 re-review. CDX must not start implementation.
