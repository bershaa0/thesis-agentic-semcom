# STATE — live project status

Updated: 2026-11-30

**Current phase:** Phase 1 — ENG review completed; RES corrections required  
**Review branch:** eng/agent-decision-models-v0.2.3-review  
**RES baseline:** 6eb3521a566ca6f804a257b15b3a44dd95146982  
**Specification:** proposal/agent_decision_models_v0.2.3.md  
**PR #2:** Open and unmerged

## Completed
- [x] FD001 audit: 100 training engines, 20,631 rows; 20/20/60 split structure reproduced
- [x] Phase 0: D-005–D-012 and D-015 approved; D-014 principle approved; D-013 dormant/unapproved
- [x] Existing D-009 entry preserved; v0.2.3, decision log, researcher brief and unlocked PREREG published
- [x] ENG independent review and provisional implementation contract prepared

## ENG findings — Phase 1 not cleared
1. D-015 Section 4.8.3 bootstrap UCB tail/sign is reversed.
2. Section 17.6 contains stale approval statements contradicting v0.2.3 and repository records.
3. (V_0) support/fallback handling is incomplete for partially or wholly unsupported feasible no-request actions.
4. (C_{mass}) is undefined when an engine has zero scored branch forecasts.
5. D-014 (n_{shift,min}) must distinguish per-fold counts from pooled unique persistent-engine clusters across repeated folds.

Review: handoffs/ENG_review_agent_decision_models_v0.2.3.md  
Provisional contract: handoffs/ENG_implementation_contract_v0.1.md

## Open gates
- RES successor specification and ENG re-review.
- D-014 evidence-derived minima, allocation and exact engine IDs.
- All numerical calibration and final preregistration lock.

## Preservation / implementation
D-013 remains dormant. D-001–D-004 and frozen choices remain unchanged. PREREG is NOT LOCKED. No Python implementation is authorised. CDX remains blocked. PR #2 remains open and unmerged.
