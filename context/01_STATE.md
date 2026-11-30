# STATE (keep under ~400 tokens; rewrite, don't append. Updated at every handoff)
Updated: 2026-11-30

**Current phase:** Researcher methodological approvals recorded; ENG consistency verification
**Branch:** res/agent-decision-models-v0.2-reconciliation
**Current specification:** proposal/agent_decision_models_v0.2.3.md
**Historical specifications:** v0.1, v0.2, v0.2.1 and v0.2.2 preserved unchanged

## Completed
- [x] ENG FD001 audit: 100 training engines, 20,631 rows; existing five-fold structure reproduced
- [x] Researcher approved D-005–D-012 and D-015
- [x] D-009 existing approval and decision-log entry preserved
- [x] D-013 explicitly kept dormant and unapproved
- [x] D-014 distinct engine-disjoint D_shift principle approved; allocation deferred
- [x] v0.2.3 specification published
- [x] Decision log appended without changing D-001–D-004 or the existing D-009 entry
- [x] Researcher Decision Brief updated
- [x] PREREG.md aligned as an unlocked working draft
- [x] ENG consistency-verification handoff prepared

## D-014 allocation gate
Per fold preserve 20 D_test and 20 D_tune; allocate the remaining 60 only after deriving n_pred,min from development-only frozen-predictor learning curves and n_shift,min from development-only independent-validation precision analysis accounting for engine clusters and the simultaneous family. No counts/IDs selected. If no admissible integer allocation exists, report infeasibility.

## Open calibration
Loss weights; predictor/validation minima and D_pred/D_shift counts; bins/support/backoff; validation tolerances; bootstrap repetitions/confidence/seeds; packet sizes; G/K; sender/profile settings; tie tolerance. D-009 alarm size remains open. No separate byte-price coefficient.

## Preservation / implementation
D-013 remains dormant; any activation requires separate approval and FROZEN CHOICE AFFECTED assessment. D-001–D-004 and frozen choices unchanged. PREREG.md is NOT LOCKED. No Python implementation, architecture redesign or CDX authorisation. ENG must verify consistency and D-014 evidence methodology before further decisions.
