# STATE — live project status

Updated: 2026-11-30

**Current phase:** Phase 1 — limited ENG verification completed; ENG-001 unresolved  
**Review branch:** eng/agent-decision-models-v0.2.3-review  
**RES branch:** res/agent-decision-models-v0.2-reconciliation  
**Historical specification:** proposal/agent_decision_models_v0.2.3.md (unchanged)  
**Corrected successor reviewed:** proposal/agent_decision_models_v0.2.4.md  
**PR #2:** Open and unmerged  
**ENG PR #8:** Open and unmerged

## Limited verification outcome
- [ ] ENG-001 PASS — **FAIL**. Section 4.8.3 uses the wrong tail for the stated one-sided simultaneous UCB. The multiplier-bootstrap analogue required by the stated estimator and UCB is max(Delta_hat - Delta_hat*), not max(Delta_hat* - Delta_hat). The earlier ENG sign diagnosis was mistaken; see the limited verification report.
- [x] ENG-002 PASS. Section 17.6 agrees with the decision log and unlocked PREREG: D-005–D-012 and D-015 approved; D-014 principle-only; D-013 dormant/unapproved; PREREG updated but not locked.

## Evidence and preservation
- Report: handoffs/ENG_limited_verification_ENG001_ENG002_v0.2.4.md
- v0.2.3 blob SHA unchanged on RES and ENG branches: 116f80a943d214e741c460c85ee6ba50d0401fdf
- PREREG blob SHA unchanged on RES and ENG branches: c288d69e77f105f25f98a0524ec6fba9ae9a5add; remains UNLOCKED.
- No frozen choices, numerical parameters, allocations, Python files, architecture or PREREG content changed by ENG.

## Gate status
Phase 1 is **NOT CLEARED** because ENG-001 fails. No Phase 2 authorisation or CDX implementation is granted. Return the specific ENG-001 mathematical issue for researcher/RES disposition; ENG stops after this limited verification.

ENG-003, ENG-004 and ENG-005 were not reopened. No broad review or revision cycle was initiated. PR #2 and PR #8 remain open and unmerged.
