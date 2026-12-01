# STATE — live project status

Updated: 2026-12-01

**Current phase:** Phase 2 implementation review — FAIL; CDX corrections required.
**Reviewed CDX branch:** cdx/phase-2-development
**Reviewed commit / branch HEAD:** 93f03a42947b2702f7553c2f4b05a3afb89586b0
**ENG review branch:** eng/phase-2-implementation-review
**Normative research input:** RES f1d529ae8b603e0c5ae5e6d4a5c83d57eeff8e30 (v0.2.4 + v0.2.5 erratum)
**Researcher Phase 2 authorisation:** a6d2a9ec8079de8d5e8203efafec25832bf61dad

## ENG verdict
**FAIL — Phase 2 exit sign-off withheld.**
Report: handoffs/ENG_phase_2_implementation_review.md

### BLOCKERS returned to CDX
- B-01: OOF risk Series is not bound to the supplied OOF lineage; in-sample full-fit predictions can be paired with valid OOF lineage and accepted by development_branch_targets.
- B-02: predictor fitting does not verify complete run-to-failure training provenance; truncated official test trajectories can be used to derive false terminal-cycle labels.

### MAJOR conditions
- M-01: gate REQUEST loss contrasts/eligibility until ENG-003 is resolved.
- M-02: enforce a common wire-schema fingerprint/round-trip across paired policies before experiments.
- M-03: add auditable edge trigger/affordability/delivery events.
- M-04: reconcile default data_path with documented data/train_FD001.txt path.
- M-05: provide independently reproducible pytest and pip-check evidence; no CI run/status evidence was available in this review.

## Accepted within scope
Causal prefix features and first-cycle convention; structural engine-role manifest; active SharedBudgetManager exact accounting; fixed-age replay and first-warning scoring; D-015 original-minus-replicate bootstrap sign. Basic support helper accepted as scaffold only, not full Section 4.7.5/4.8.2 implementation.

## Boundaries
No code, raw data, config, frozen choices, decisions or PREREG changed by ENG. No D_pred/D_shift allocation, predictor fit, D_shift validation, outer-test access/evaluation, parameter selection or Phase 3 authorisation. ENG-003/004/005 remain separate gates. PREREG remains unlocked.
