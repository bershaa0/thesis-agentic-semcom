# Project Roadmap — Agentic Semantic Communication

> **Workflow governance update (2026-12-09):** The former role table and phase next-action text below are historical roadmap material. The current four-role operating model is governed by `context/WORKFLOW_OPERATING_MODEL.md` and the live milestone/status by `context/01_STATE.md`. Exactly PLNR, RES, ENG and CDX/Codex are active; no EXP/data-eval/writing/comms-agent role is active. Use one consolidated milestone assignment, parallel RES/ENG contributions, exact researcher authorization, Codex implementation/authorized execution, independent ENG/RES acceptance and PLNR closure. This workflow-only update does not change scientific methodology or project HOLD.


**Project:** MSc thesis — Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Roadmap owner:** Researcher  
**Coordination roles:** [RES] Research & Methodology · [ENG] Engineering & Experiments · [CDX] Codex  
**Source of truth:** this repository  
**Last reviewed:** 2026-11-30  
**Current baseline:** `main` at `26f3bfc` (verify HEAD before starting a task)

## 1. Purpose and operating rule

This file is the master roadmap. It defines phase order, ownership, dependencies and completion gates. `context/01_STATE.md` is the short live status; `context/02_DECISIONS.md` is the append-only record of approved research decisions; specifications and handoffs contain the detailed work.

The three roles are separate workers, not automatically connected agents. They do not share chat memory or communicate automatically. **GitHub is their shared source of truth.** Every handoff must identify its input commit, deliverable path, findings, unresolved questions and next owner.

One task per chat/session. Read the current repository state before working; never assume a previous prompt or reported commit is still current.

## 2. Role ownership

| Role | Owns | Must not |
|---|---|---|
| **[RES] Research & Methodology** | Research questions, scientific validity, mathematical models, assumptions, loss/objective design, experimental hypotheses, statistical interpretation, academic claims and thesis content | Approve its own unreviewed engineering implementation; invent evidence or tune on held-out engines |
| **[ENG] Engineering & Experiments** | Independent feasibility review, software architecture, interfaces/contracts, data and leakage validation, test strategy, reproducibility, experiment execution QA and technical diagnostics | Make unapproved scientific choices, choose loss weights or change frozen methods |
| **[CDX] Codex** | Repository implementation, Python changes, tests, debugging, reproducible runs and generated technical artifacts under an approved contract | Redesign methodology, alter frozen choices, choose research parameters or silently modify files outside task scope |
| **Researcher** | Final approval of research decisions, preregistration, scope changes and phase gates | Treat a draft, chat answer or unreviewed commit as approved |

RES proposes scientific decisions; ENG challenges technical feasibility; the researcher approves; CDX implements only the approved specification. ENG verifies the implementation. RES evaluates scientific meaning.

## 3. Phase roadmap

Status labels: **DONE** = evidence exists in the repository; **ACTIVE** = current next task; **PENDING** = not yet accepted. A draft or reported result is not completion evidence unless its artifact is present and reviewed.

| Phase | Goal and required deliverable | Owner(s) | Dependency / acceptance gate | Status |
|---|---|---|---|---|
| 0. Workspace and research foundation | Repository scaffold, compressed context, decision log, initial tests, proposal and two-agent architecture specification | [RES] + [ENG] + researcher | Core files exist; frozen choices and role boundaries are documented | **PARTLY DONE** |
| 1. Decision-model engineering review | Independently review `proposal/agent_decision_models_v0.1.md`; deliver `handoffs/ENG_review_agent_decision_models_v0.1.md` with feasibility classifications, interfaces, event sequence, invariants and test requirements | [ENG] | Inspect actual code and tests; no implementation; return scientific questions to RES | **ACTIVE — NEXT** |
| 2. Scientific reconciliation and approval | Resolve ENG findings; revise the mathematical specification; propose any decision-log changes; obtain researcher approval | [RES] + researcher, with [ENG] consultation | No unresolved critical scientific blockers; approved specification and explicit decision record | **PENDING** |
| 3. FD001 data and scoring validation | Validate the real FD001 loader, 100 complete training engines / 20,631 rows, engine-level splits before windowing, first-warning scorer and cycle-count sanity baseline | [CDX] implements; [ENG] verifies; [RES] reviews protocol | Tests pass; leakage checks documented; no held-out tuning; data remains outside Git | **PENDING** |
| 4. Frozen predictor and reference baseline | Validate the single frozen 30-cycle predictor and full-reporting reference on development folds; document calibration/performance and interface | [CDX] + [ENG]; [RES] approves methodology | Predictor interface and engine folds validated; predictor remains identical across all policies | **PENDING** |
| 5. Communication system and policy implementation | Implement packet handling, shared byte/token ledger, baselines, edge and monitor agents, request/reply flow and decision logic exactly as approved | [CDX]; [ENG] supervises technical contract; [RES] answers research questions | Phase 2 approval; implementation contract accepted; unit/integration tests pass | **PENDING** |
| 6. Engineering validation and fairness audit | Verify budget invariants, message directions, alarm semantics, deterministic replay, event ordering, policy fairness, logs and failure handling | [ENG] + [CDX] | Independent tests and audit report; same predictor, encoding, folds and budget settings across comparisons | **PENDING** |
| 7. Preregistration lock | Finalise loss weights, urgency profiles, sender thresholds, packet sizes, budget grid/burst cap, sensitivity window, seeds and analysis plan | [RES] + [ENG] + researcher | Researcher approval; commit completed `experiments/PREREG.md`; tag `prereg-locked` before final held-out runs | **PENDING** |
| 8. Baselines and controlled experiments | Run the approved policy/budget grid on the specified engine folds; save configs, seeds, commit hashes, logs and results | [CDX] executes; [ENG] validates; [RES] oversees design | Reproducible runs; no tuning on held-out engines; deviations logged | **PENDING** |
| 9. Statistical analysis and interpretation | Paired engine-level comparisons, bootstrap uncertainty, timely/premature/late/missed outcomes, actual bytes and request-effect diagnostics | [RES] leads; [ENG] validates | Analysis matches preregistration; limitations and uncertainty reported | **PENDING** |
| 10. Thesis writing and final audit | Write methods, system design, results, discussion and limitations; verify citations, tables, figures and reproducibility package | [RES] + researcher; [ENG] technical review | Claims trace to verified sources and committed results; supervisor/university requirements checked | **PENDING** |

### Parallel work rule

Phase 3 data validation may be prepared independently of the decision-model review only if it does not depend on unresolved agent decisions and does not alter frozen choices. Do not start Phase 5 agent implementation before Phase 2 approval. Do not run final held-out experiments before Phase 7 is locked.

## 4. Frozen research constraints

The following are protected. Any proposed change must be flagged as **FROZEN CHOICE AFFECTED**, explained, approved by the researcher and recorded in `context/02_DECISIONS.md` before implementation:

1. One frozen gradient-boosted predictor estimating failure within 30 cycles; identical across policies.
2. Primary first-warning outcome window: 5–30 cycles; any sensitivity alternative must be fixed before final evaluation.
3. Split by engine ID before generating windows; no window-before-split leakage.
4. True RUL, lifetime and eventual failure cycle are offline labels only, never agent observations or runtime features.
5. Application-level serialized-byte accounting, charging both communication directions.
6. Same packet encoding for equivalent packet types across policies.
7. FD001 training trajectories are the primary run-to-failure evaluation basis; the truncated official test set is not scored as missed warnings.

Placeholder values in configuration files are not approved research parameters.

## 5. Handoff and Git protocol

Every task follows this loop:

1. **Start:** verify `main` HEAD; read `ROADMAP.md`, `context/00_CONTEXT.md`, `context/01_STATE.md`, `context/02_DECISIONS.md` and only the task-specific files.
2. **Work:** stay within the assigned role and named file scope. [CDX] creates a task branch for code changes.
3. **Handoff:** write a concise handoff under `handoffs/` using `context/templates/handoff.md` (or the task-specific handoff format).
4. **Review:** the receiving role checks the artifact against acceptance criteria and records blockers.
5. **State:** rewrite `context/01_STATE.md` to reflect the actual current status; do not append a diary.
6. **Decisions:** append only researcher-approved decisions to `context/02_DECISIONS.md`.
7. **Commit:** use clear prefixes such as `docs:`, `research:`, `eng:`, `code:`, `test:`, `exp:`, `state:`. Link the commit/PR in the handoff.

A role must never claim another role has received, reviewed or approved a handoff unless there is repository evidence.

## 6. Definition of done

A phase is complete only when:
- Its required artifact exists in GitHub.
- The named owner has completed the work.
- Required reviewer/ researcher acceptance is recorded.
- Tests or validation evidence are present where applicable.
- `context/01_STATE.md` and this roadmap agree.
- The next phase's entry conditions are satisfied.

## 7. Current next action

**[ENG]:** independently review `proposal/agent_decision_models_v0.1.md` using `handoffs/RES_to_ENG_agent_decision_models_v0.1.md`. Deliver `handoffs/ENG_review_agent_decision_models_v0.1.md`. Do not code, select research parameters or change frozen choices.

After ENG's review: **[RES] reconciles → researcher approves → [CDX] implements the approved contract → [ENG] verifies.**
