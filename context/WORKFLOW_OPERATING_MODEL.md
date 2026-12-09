# Approved workflow operating model
Approved by researcher: 2026-12-09. Workflow-only; does not amend scientific methodology, accepted evidence, project HOLD or execution authority.

## Exactly four active project roles
- **PLNR:** milestone coordination, scope/dependencies, consolidated assignments, evidence reuse, central status and researcher decision packages.
- **RES:** scientific questions, methodology, hypotheses, experimental design, analysis, interpretation, limitations and thesis claims.
- **ENG:** technical feasibility, architecture/contracts, custody/leakage controls, test strategy, reproducibility and independent technical acceptance.
- **CDX/Codex:** approved repository implementation, scripts, tests, debugging, reproducible runs and explicitly authorized experiment execution.

The researcher retains final decision authority; the researcher is not a fifth agent role. There is no separate EXP, data-eval, writing or comms-agent role. Their responsibilities are routed through the four roles above. Historical role documents remain references only.

## Milestone workflow
1. PLNR checks live status and exact accepted pins; issues one consolidated assignment with owner, inputs, deliverables, acceptance criteria, dependencies, boundaries and stop conditions.
2. RES and ENG specify scientific and technical requirements in parallel where independent.
3. PLNR consolidates the specification and presents one approval request for the current gate.
4. Codex implements and, only with separate exact authorization, executes; retrieves actual results and commits deliverables in the same assignment.
5. ENG independently verifies technical claims; RES independently assesses scientific validity. Reuse unaffected accepted reviews.
6. PLNR verifies publications/results, synchronizes central status and identifies one next milestone.

## Evidence reuse
Reuse accepted evidence when artifact identity, scope and dependencies are unchanged. Verify at creation, new custody/evaluation boundaries, or when a relevant dependency changes. Do not repeat full historical reconstruction without a concrete reason. A result supports only its actual claim: eligibility is not closed-loop improvement; development results are not held-out validation; generated qualification is not empirical performance.

## Independence and boundaries
ENG does not implement the change it accepts. RES does not approve its own unreviewed technical implementation. Codex does not choose scientific parameters or approve its own work. Codex must not fit, consume scopes, execute workers, access protected data or modify hosts without exact separate authorization. A submitted job is not a successful result.

Bundle questions within one approval gate, but preserve distinct approvals for method adoption, experimental execution, PREREG lock, protected shift access and protected test access. Workflow approval implies none of these.

## Completion
A milestone closes only after actual outputs are retrieved, required committed artifacts are read back, required independent reviews are recorded, limitations are explicit and central status is synchronized. Report actual result, blocker, reused evidence, researcher decision (if any), and one next action.

This operating model does not adopt an alternative to B1, change frozen settings, authorize fitting or execution, unlock PREREG, authorize protected access or Phase 3B.
