# STATE (keep under ~400 tokens; rewrite, don't append. Updated at every handoff)
Updated: 2026-11-30

**Current phase:** 1 - FD001 empirical preflight (raw-data audit complete; policy-dependent gates pending)
**Specification:** proposal/agent_decision_models_v0.2.1.md
**ENG preflight branch:** eng/fd001-empirical-preflight

## Phase checklist
- [x] RES v0.2.1 bounded correction cycle completed
- [x] ENG mathematical review completed
- [x] Four original FD001 files received and inspected read-only
- [x] Verify train file: 100 unique engines, 20,631 rows, 26 numeric columns; no missing/nonfinite/duplicate/gapped cycles
- [x] Verify test file: 100 engines, 13,096 rows; RUL vector: 100 values
- [x] Reproduce current seed-42 five-fold split: per fold 20 test / 20 tune / 60 residual pool
- [ ] Researcher approve D_pred/D_shift allocation and deterministic inner OOF folds
- [ ] Lock predictor, state/action bins, thresholds, n_min, validation tolerances, bootstrap settings and fallback limits in preregistration
- [ ] Generate predictor/OOF streams and replay traces; calculate action support, joint occupancy, backoff/fallback
- [ ] Run independent four-outcome D_shift validation and engine-cluster bootstrap gate
- [ ] ENG confirm empirical gates
- [ ] CDX implementation only after all gates and researcher approval

## FD001 preflight
**PARTIALLY FEASIBLE; NOT YET DEMONSTRATED.** Actual raw files are valid. Four-role arithmetic is 20 outer test + 20 tune + 60 residual engines per fold. D_pred and D_shift remain unallocated. Action support, J-family size, state occupancy, backoff/fallback, four-outcome validation and bootstrap inference cannot yet be calculated: predictor/replay/agent code remains placeholder and essential bins, policy thresholds, n_min, tolerances and bootstrap settings are not locked. Positive-weight cluster bootstrap is computationally feasible in principle; inferential adequacy is unknown with at most 60 residual engines per fold.

## Preservation
No raw data, source code, frozen choices, context/02_DECISIONS.md or experiments/PREREG.md changed. No agents implemented. CDX remains blocked.
