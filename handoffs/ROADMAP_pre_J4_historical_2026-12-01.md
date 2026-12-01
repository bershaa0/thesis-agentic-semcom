# Project Roadmap — Agentic Semantic Communication

**Project:** MSc thesis — Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Roadmap owner:** Researcher  
**Roles:** [RES] Research & Methodology · [ENG] Engineering & Experiments · [CDX] Codex  
**Source of truth:** this repository  
**Current specification:** `proposal/agent_decision_models_v0.2.2.md`  
**Historical specifications:** v0.1, v0.2 and v0.2.1 (preserve unchanged)  
**Current PR:** #2, open and unmerged  
**Last roadmap review:** 2026-11-30

This is the master execution roadmap. It defines what happens next, who owns each stage, what must be delivered and what must be true before work advances. `context/01_STATE.md` remains the short live status; `context/02_DECISIONS.md` remains the append-only record of approved research decisions.

---

## 1. Where the project stands now

### Completed and evidenced
- ENG audited the actual FD001 training files: **100 unique engines and 20,631 rows**; the reported integrity checks passed.
- The existing five-fold, seed-42 split was reproduced.
- Each outer fold has 20 test engines, 20 tuning engines and 60 residual engines available for the proposed (D_{pred}/D_{shift}) division.
- The structural raw-data question is resolved. Policy-dependent support, occupancy, fallback and validation precision are not yet established.
- The mathematical specification has reached v0.2.2.
- **D-009 is the only decision from D-005–D-015 currently recorded as researcher-approved:** warning-alarm delivery is included once in the shared system-wide application-byte budget and alarm bytes are reported separately.

### Still pending
- D-005–D-008 and D-010–D-012: researcher dispositions have been proposed but are not yet recorded in the decision log.
- D-013: conditional, dormant and unapproved. If activated, it affects a frozen choice and requires separate explicit approval.
- D-014: independent (D_{shift}) validation principle and allocation still require formal recording/approval; no numeric allocation is established.
- D-015: reference-action-stratified simultaneous inference still requires formal recording/approval.
- No four-role engine manifest, policy-dependent support report or passing (D_{shift}) validation result exists.
- Numerical parameters in `experiments/PREREG.md` remain unlocked.
- No agent implementation is authorised. **CDX remains blocked.**

Do not treat a recommendation or a prompt drafted in chat as an approved repository decision. Approval is complete only when the researcher disposition is recorded in Git.

---

## 2. Role ownership and handoff rules

| Role | Owns | Must not |
|---|---|---|
| **[RES] Research & Methodology** | Research questions, mathematical specification, scientific assumptions, decision proposals, preregistration, interpretation and thesis claims | Invent results, make engineering feasibility claims without evidence, or approve decisions on the researcher's behalf |
| **[ENG] Engineering & Experiments** | Independent feasibility review, implementation contracts, data/leakage checks, test strategy, reproducibility, validation and experiment audit | Make unapproved scientific choices, choose loss weights, or change frozen methods |
| **[CDX] Codex** | Code, tests, debugging, authorised pipeline execution and technical artifacts | Redesign methodology, choose research parameters, tune on (D_{shift})/test, or change files outside task scope |
| **Researcher** | Final approval of decisions, numerical settings, deviations and stage gates | Treat a draft or unreviewed commit as approved |

RES proposes; the researcher decides; ENG verifies technical feasibility; CDX implements only an approved contract. These roles do not work as automatically connected autonomous agents. **GitHub is their shared source of truth.**

Every handoff must identify its input commit, task, deliverable path, findings, unresolved questions and next owner. Each role must inspect current Git state before acting.

---

## 3. The roadmap

### Phase 0 — Record the researcher's methodological decisions

**Owner:** [RES]  
**Approver:** Researcher  
**Status:** ACTIVE — next action

Record the researcher's intended dispositions for:
- D-005: constrained four-outcome warning-loss objective; no separate byte-price penalty.
- D-006: four-outcome downstream decision-value estimator under the fixed continuation; not a second sensor predictor.
- D-007: mask redundant requests after a current-cycle push.
- D-008: successful reply resets the sender's semantic-delivery reference; compare total interactive-system effects.
- D-009: already approved; preserve the existing entry and do not duplicate it.
- D-010: rate-plus-burst token bucket with exact fractional accrual; not a strict rolling-window cap.
- D-011: coalesce pending pushes and send the latest current risk when affordable.
- D-012: paired urgency profiles and deterministic tie-breaking.
- D-013: keep conditional, dormant and unapproved.
- D-014: approve the independent, engine-disjoint (D_{shift}) principle only; defer numeric allocation.
- D-015: approve reference-action-stratified paired comparisons and simultaneous engine-clustered inference.

**Required actions**
1. Append only decisions explicitly approved by the researcher to `context/02_DECISIONS.md`.
2. Preserve D-009; do not add a duplicate.
3. Publish a successor specification (expected v0.2.3) without overwriting v0.2.2 or earlier versions.
4. Update the researcher decision brief and `context/01_STATE.md`.
5. Leave numerical values and preregistration placeholders open.

**Exit gate:** specification, decision log and researcher brief agree; D-013 remains dormant; no unapproved numeric choice is presented as fixed.

### Phase 1 — ENG consistency review and implementation contract

**Owner:** [ENG]  
**Dependency:** Phase 0  
**Status:** PENDING

Review the updated specification and decision log. Confirm:
- D-005 objective and shared-budget constraint are mathematically consistent.
- D-006 estimator targets, monitor information boundary and post-reply continuation align.
- D-007/D-008/D-011 event order, request mask, reply reset and pending-push state are unambiguous.
- D-009 alarm delivery is charged exactly once and identically across policies.
- D-010 token-bucket accrual, burst cap and affordability are implementable.
- D-012 pairing and tie-breaking are deterministic.
- D-014 role separation is possible without engine overlap.
- D-015 reference-action strata and complete simultaneous comparison family are explicit.

Produce a minimal implementation contract: module interfaces, event order, configuration keys, invariants, data flow and required tests. Return scientific questions to RES; do not silently decide them.

**Exit gate:** ENG finds no unresolved implementation-blocking ambiguity and the researcher approves the restricted development scope.

**Deliverable:** `handoffs/ENG_implementation_contract_v0.1.md`.

### Phase 2 — Restricted development pipeline

**Owner:** [CDX]  
**Technical reviewer:** [ENG]  
**Dependency:** Phase 1 and explicit researcher authorisation  
**Status:** BLOCKED — not yet authorised

This is a development-only build to create the evidence needed for calibration. It is not permission to run the final agent experiment.

**Permitted scope**
- Verify Python environment, dependencies and pytest.
- Implement/verify FD001 loading, engine manifests and split validation.
- Implement the frozen predictor interface and feature pipeline without changing predictor identity or target.
- Generate auditable engine-level OOF predictions.
- Implement packet serialization, shared byte ledger/token bucket and once-only alarm accounting.
- Implement replay/event logging and the four-outcome scorer.
- Implement configurable policy/decision-value interfaces and diagnostic instrumentation.
- Add tests for split-before-windowing, leakage, engine isolation, budget conservation, atomic affordability, event ordering, deterministic replay and exactly-once alarm charging.

**Prohibited**
- No arbitrary (D_{pred}/D_{shift}) allocation.
- No inspection or tuning on (D_{shift}).
- No outer-test use for model or policy selection.
- No invented loss weights, thresholds, packet costs or support cut-offs.
- No final performance claims.
- No D-013 activation.

**Exit gate:** reproducible tests pass; predictor/OOF lineage and replay are auditable; runtime agent features exclude true RUL, future sensor values, lifetime and absolute engine time; ENG signs off.

**Deliverable:** tested development pipeline and `handoffs/CDX_development_pipeline_report.md`.

### Phase 3 — Establish the (D_{pred}/D_{shift}) allocation

**Owners:** [RES] (method) + [ENG] (precision/feasibility) + [CDX] (development evidence)  
**Dependency:** Phase 2  
**Status:** PENDING

Each outer fold retains 20 (D_{test}) engines and 20 (D_{tune}) engines. The residual pool is 60 engines for (D_{pred}) and (D_{shift}) together.

1. Use development-only learning curves and OOF evidence to justify (n_{pred,min}).
2. Use a pre-study precision/power analysis to justify (n_{shift,min}) for engine-clustered independent validation and simultaneous inference.
3. Account for inner OOF training sizes, action support, reference-action strata, comparison-family size and sparse state cells.
4. Consider only allocations satisfying both justified minima.
5. Produce a deterministic per-fold role manifest with no engine overlap.
6. If no allocation satisfies both minima within 60 engines, report the design as infeasible. Do not borrow test engines, merge (D_{shift}) with (D_{tune}), or relax tolerances after seeing validation outcomes.

**Exit gate:** researcher approves the allocation rationale and manifest; ENG verifies it; (D_{shift}) remains sealed.

**Deliverables:** `proposal/fd001_role_allocation_rationale.md` and a versioned engine-role manifest.

### Phase 4 — Development calibration and preregistration lock

**Owners:** [RES] + [ENG]  
**Execution:** [CDX]  
**Dependency:** Phase 3  
**Status:** PENDING

Using permitted development/tuning data only, justify and specify:
- Four-outcome loss weights and profile A/B settings.
- Fixed-age continuation, warning/request thresholds and post-reply rule.
- State variables, bins, boundaries, feasible-action signatures and backoff hierarchy.
- Unique-engine support minimum and maximum permitted backoff/fallback rates.
- Predictor-shift and joint-occupancy metrics and acceptance tolerances.
- Four-outcome Brier/calibration criteria and supported-bin coverage.
- (D_{shift}) minimum, confidence level, bootstrap repetitions, max-statistic family and inconclusive-gate rule.
- Sender parameters, packet schemas and serialized application-byte costs.
- Token refill grid, burst cap, initial balance, accrual and per-engine reset.
- Tie tolerance, action priority, RNG algorithm/version/seed and reproducibility conventions.
- Alternative [10,40] sensitivity-window status.

Do not inspect (D_{shift}) outcomes while selecting bins, thresholds, tolerances or support rules. Do not inspect (D_{test}).

**Exit gate:** all numerical settings have a rationale and researcher approval; `experiments/PREREG.md` is complete and committed; ENG confirms it is executable; a preregistration tag is created before (D_{shift}) is opened.

### Phase 5 — One-time independent (D_{shift}) validation

**Owner:** [ENG]  
**Execution:** [CDX]  
**Scientific oversight:** [RES]  
**Dependency:** Phase 4  
**Status:** PENDING

Evaluate once, using the locked protocol:
- Predictor-output shift and marginal risk differences.
- Joint state-cell occupancy and threshold crossings.
- Exact-cell, pooled, backoff and unsupported-fallback frequencies.
- Four-outcome Brier score against the frozen (D_{pred})-only baseline.
- Classwise calibration, reliability and supported-bin coverage.
- Reference-action-stratified action-value comparisons and the full simultaneous bootstrap family.
- Engine-clustered uncertainty; cycle rows are not independent units.

Report undefined metrics and invalid/inconclusive results explicitly. Never silently discard invalid bootstrap replicates or convert missing evidence to zero.

**Gate outcomes**
- **PASS:** all preregistered gates pass; proceed to final ENG clearance.
- **FAIL:** stop learned deviations and report the failed criteria.
- **INCONCLUSIVE:** stop and report insufficient precision/support.

Neither failure nor inconclusiveness activates D-013 automatically. No post-hoc repartitioning, tolerance relaxation or reuse of (D_{shift}) for tuning is allowed.

**Deliverable:** `handoffs/ENG_D_shift_validation_report.md`.

### Phase 6 — Final engineering clearance and held-out experiment

**Owners:** [ENG] (clearance/QA) + [CDX] (execution)  
**Scientific oversight:** [RES]  
**Dependency:** passing Phase 5  
**Status:** PENDING

Before opening (D_{test}), ENG verifies that:
- Approved decisions, implementation and preregistration match.
- Tests, engine manifests, predictor hashes, packet accounting and replay logs are reproducible.
- No leakage or unapproved methodological change occurred.

Then execute the locked fixed-age and decision-aware policies on the outer-test engines. Evaluate both urgency profiles on paired engines. Report:
- Premature, timely, late and missed outcomes.
- Timely-warning rates and paired engine-level differences.
- Total application bytes per 100 observed cycles.
- Alarm bytes separately from push/update, request and reply bytes.
- Request/push diagnostics and engine-clustered uncertainty.

Do not retune, change bins or selectively rerun based on test results.

**Deliverable:** final experiment report, result tables and reproducibility logs.

### Phase 7 — Thesis analysis and reproducibility package

**Owners:** [RES] (scientific writing) + [ENG] (technical audit) + researcher

- Interpret findings against the research questions and hypotheses.
- Distinguish total interactive-system effects from sender-push/request mediators.
- Discuss FD001 scope, partial state observability, asymptotic bootstrap uncertainty and simulation assumptions.
- Report negative, null, failed and inconclusive findings honestly.
- Archive configurations, environment, commit hashes, seeds, manifests, tests and result tables.
- Draft methodology, system design, results, discussion and limitations.

**Exit gate:** every empirical claim traces to a reproducible result; every literature claim traces to a verified source; no conclusion exceeds the FD001 evidence.

---

## 4. Protected methodological choices

The following remain frozen under the primary design:
1. One gradient-boosted sensor predictor with the failure-within-30-cycles target, identical across policies.
2. Primary first-warning window [5,30] cycles; the alternative [10,40] remains unresolved until preregistered.
3. Engine-level splitting before feature/window generation.
4. Application-level serialized-byte accounting; it is not physical network traffic, latency or energy.
5. Common packet encoding across communication policies.

Any proposed change must be flagged **FROZEN CHOICE AFFECTED**, justified, explicitly approved by the researcher and recorded in `context/02_DECISIONS.md` before implementation. D-013, if invoked, affects a frozen choice.

---

## 5. Git and handoff protocol

1. Start each task by checking the current branch/HEAD and reading this roadmap, `context/00_CONTEXT.md`, `context/01_STATE.md`, `context/02_DECISIONS.md` and the task-specific files.
2. Work only within the assigned role and named file scope.
3. Use task branches and pull requests for substantive code or research changes.
4. Every handoff names the input commit, deliverables, checks performed, unresolved issues and next owner.
5. Update `context/01_STATE.md` at each genuine phase transition.
6. Append only researcher-approved decisions to `context/02_DECISIONS.md`.
7. Never claim that another role received, reviewed or approved work without repository evidence.

Commit prefixes: `research:`, `eng:`, `code:`, `test:`, `exp:`, `docs:`, `state:`.

A phase is complete only when its artifact exists, its owner has finished, required review/approval is recorded, applicable tests/evidence exist and the next phase's entry gate is met.

---

## 6. Immediate next actions

1. **[RES]:** record the researcher's D-005–D-008, D-010–D-012 and D-014/D-015 dispositions; preserve D-009; keep D-013 dormant; leave numeric parameters open.
2. **[ENG]:** review the updated decision/specification consistency and produce the implementation contract.
3. **Researcher:** approve the restricted development-only scope.
4. **[CDX]:** build only the authorised development pipeline and feasibility instrumentation.
5. Continue through Phases 3–7 in order.

**Current phase:** 0 — researcher decision recording.  
**CDX:** blocked; no implementation authorisation yet.  
**PR #2:** keep open and unmerged until review and integration criteria are satisfied.  
**Other open ENG PRs:** review and integrate in dependency order; do not assume their branches are already incorporated.
