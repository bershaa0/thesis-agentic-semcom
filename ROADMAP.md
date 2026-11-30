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

### Current ENG verdict and scope control
**Only two immediate critical corrections return to RES:**
1. **ENG-001 — Critical mathematical correction:** reverse the bootstrap error sign in the D-015 simultaneous upper confidence bound in Section 4.8.3. The current sign can invalidate the learned-deviation eligibility rule.
2. **ENG-002 — Critical record correction:** remove the stale Section 17.6 statements that contradict the approved decision statuses and the current unlocked PREREG.

The remaining review observations are retained, but they are **phase-specific follow-ups, not reasons for another broad specification revision now**:
- **ENG-003 (`V_0` support handling):** resolve before implementing the request-value comparison/decision branch.
- **ENG-004 (`C_{mass}` zero-score case):** resolve before locking or running the independent-validation acceptance gate.
- **ENG-005 (`n_{shift,min}` cluster definition):** resolve before the Phase 3 D-014 allocation/precision analysis.

No new research-design cycle is requested. RES should make the smallest possible erratum or successor correction for ENG-001 and ENG-002 only; preserve v0.2.3 unchanged. ENG then verifies only those two critical corrections. Other findings remain visible in the review report and are addressed at their roadmap gates.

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

### Phase 1 — Critical ENG corrections

**Status: TWO CRITICAL CORRECTIONS RETURNED TO RES**

**RES action — limited to:**
1. Correct the D-015 bootstrap upper-bound sign (ENG-001).
2. Correct the stale approval/status statements in Section 17.6 (ENG-002).

Do not reopen the research design, introduce new methodological revisions, or select numerical settings. Preserve v0.2.3 as the historical baseline. A minimal erratum or narrowly scoped successor is sufficient.

**ENG action:** verify only ENG-001 and ENG-002 after RES publishes the correction. No repeated full review is required unless the correction introduces a new material inconsistency.

**Phase 1 exit gate:** the D-015 upper confidence bound is mathematically correct; approval records are consistent; the researcher authorises the restricted development scope.

ENG-003, ENG-004 and ENG-005 remain recorded as phase-specific implementation/validation/allocation gates. They must be resolved only before the affected component is implemented or the relevant later phase begins; they do not trigger another broad revision now.

### Phase 2 — Restricted development pipeline

**Status: READY AFTER ENG-001/ENG-002 VERIFICATION AND RESEARCHER AUTHORISATION**

Permitted after approval:
- Verify environment, dependencies and tests.
- Implement four-role manifest support without selecting the D-014 allocation.
- Implement the frozen predictor interface and engine-level OOF lineage.
- Implement counterfactual branch generation and four-outcome scorer.
- Implement central SharedBudgetManager, exact token accrual, packet ledger and atomic request/reply.
- Implement deterministic replay, event traces and support/fallback instrumentation.
- Keep the request-value decision branch gated until ENG-003 is resolved; do not invent unsupported-action values.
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

**Immediate next action:** RES makes only the two critical corrections (ENG-001 and ENG-002); ENG verifies those corrections; the researcher then authorises the restricted Phase 2 scope. Address ENG-003/004/005 only at their named roadmap gates. Do not start unauthorised implementation.
