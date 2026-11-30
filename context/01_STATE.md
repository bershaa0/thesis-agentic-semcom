# STATE — live project status

Updated: 2026-11-30

**Current phase:** Phase 1 — RES corrections completed; limited ENG verification requested  
**RES branch:** res/agent-decision-models-v0.2-reconciliation  
**Current specification:** proposal/agent_decision_models_v0.2.4.md  
**Historical baseline:** proposal/agent_decision_models_v0.2.3.md (preserved unchanged)  
**PR #2:** Open and unmerged  
**ENG PR #8:** Open and unmerged

## Completed
- [x] Phase 0 researcher dispositions recorded; D-009 preserved; D-013 dormant; D-014 principle-only
- [x] ENG-001 corrected in v0.2.4 Section 4.8.3: simultaneous bootstrap maximum now uses replicate minus original estimate; quantile and UCB expressions unchanged
- [x] ENG-002 corrected in v0.2.4 Section 17.6: actual decision statuses and updated-but-unlocked PREREG status recorded
- [x] v0.2.3 preserved unchanged as historical baseline
- [x] Concise RES response and limited ENG verification handoff published

## Immediate next owner: ENG
Verify only:
1. ENG-001: Section 4.8.3 one-sided simultaneous upper-bound sign and unchanged quantile/UCB consistency.
2. ENG-002: Section 17.6 dispositions against the decision log and PREREG.

No broad re-review or further RES revision cycle is requested. Stop after this handoff pending the limited ENG disposition.

## Deferred roadmap findings
- ENG-003: support-aware V0 handling before request-value branch implementation.
- ENG-004: zero-scored-engine C_mass rule before independent-validation lock/run.
- ENG-005: per-fold versus pooled persistent-engine cluster definition before Phase 3 allocation/precision analysis.

## Boundaries
PREREG remains UNLOCKED. All numerical parameters and D_pred/D_shift allocation remain open. D-013 remains dormant/unapproved. D-001–D-004 and frozen choices unchanged. No architecture redesign, Python implementation, CDX authorisation or Phase 2 approval. PR #2 and PR #8 remain open and unmerged.
