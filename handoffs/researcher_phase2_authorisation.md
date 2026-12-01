# Researcher authorisation — restricted Phase 2

Date: 2026-12-01
Authorisation: researcher explicitly stated "Authorize it" in response to the ENG Phase 2 authorisation gate.
Verified RES input: f1d529ae8b603e0c5ae5e6d4a5c83d57eeff8e30
Normative specification: proposal/agent_decision_models_v0.2.4.md plus proposal/agent_decision_models_v0.2.5_erratum.md.
Engineering contract: handoffs/ENG_implementation_contract_v0.1.md, subject to the later ENG-001 PASS and this explicit authorisation.

## Authorised scope
CDX may begin the restricted Phase 2 development pipeline in ROADMAP.md: environment and tests, FD001 loader and manifest interfaces, frozen predictor and OOF lineage interfaces, counterfactual branch generation and scorer, common packet serialization and shared budget accounting, deterministic replay and diagnostics, and associated unit/integration/leakage tests. Use synthetic fixtures or explicitly permitted development-only inputs with explicit test configurations. Keep actual D_pred/D_shift allocation unresolved; do not fit a final fold predictor before the relevant role allocation is approved. The corrected Section 4.8.3 formula may be implemented and unit-tested.

## Gates and prohibitions
- ENG-003 must be resolved before request-value/V0 branch implementation.
- ENG-004 must be resolved before independent-validation calibration-mass implementation/lock/run.
- ENG-005 must be resolved before Phase 3 allocation/precision analysis.
- Section 4.7.6 is not cleared by the ENG-001 verification.
- No arbitrary allocations, numerical research parameters, frozen-choice changes, D-013 activation, D_shift inspection/tuning, outer-test selection or final evaluation. PREREG remains unlocked.
- Phase 2 authorisation is not a Phase 2 exit sign-off or approval of later phases.

## Handoff
Next owner: CDX, on a dedicated implementation branch with review PR. Use the normative RES input and ENG contract together with this authorisation, not stale historical status text. Produce handoffs/CDX_development_pipeline_report.md with tests, lineage, unresolved gates and implementation evidence for ENG review. No automatic progression to Phase 3.

PR #2 and #8 remain open and unmerged. This record does not merge them or start a CDX execution session.
