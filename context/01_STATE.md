# STATE — live project status

Updated: 2026-11-30

**Current phase:** Phase 1 — two critical corrections returned to RES  
**Review branch:** eng/agent-decision-models-v0.2.3-review  
**RES baseline:** 6eb3521a566ca6f804a257b15b3a44dd95146982  
**Specification:** proposal/agent_decision_models_v0.2.3.md  
**PR #2:** Open and unmerged  
**ENG PR #8:** Open and unmerged

## Completed
- [x] FD001 audit: 100 training engines, 20,631 rows; 20/20/60 split structure reproduced
- [x] Phase 0: D-005–D-012 and D-015 approved; D-014 principle approved; D-013 dormant/unapproved
- [x] Existing D-009 entry preserved; v0.2.3, decision log, researcher brief and unlocked PREREG published
- [x] ENG independent review and provisional implementation contract prepared

## Immediate RES → ENG handoff — critical items only
1. **ENG-001:** Correct the D-015 Section 4.8.3 bootstrap upper-bound sign. This is the critical mathematical correction.
2. **ENG-002:** Correct stale approval/status language in Section 17.6. This is the critical repository-consistency correction.

RES should make only these narrow corrections. No broad redesign or full specification revision cycle is requested. ENG will verify only these two corrections.

## Deferred findings — resolve at the relevant roadmap gate
- **ENG-003:** Define support-aware (V_0) handling before implementing the request-value decision branch.
- **ENG-004:** Define the zero-scored-engine (C_{mass}) case before locking/running the independent-validation gate.
- **ENG-005:** Define per-fold versus pooled persistent-engine clustering before Phase 3 D-014 allocation/precision analysis.

These are retained in the ENG review report; they do not require a new broad revision now.

## Open gates
- ENG verification of ENG-001 and ENG-002.
- Researcher authorisation of the restricted Phase 2 scope.
- D-014 evidence-derived minima, allocation and exact engine IDs at Phase 3.
- Numerical calibration and final preregistration lock at their designated roadmap phase.

## Preservation / implementation
D-013 remains dormant. D-001–D-004 and frozen choices remain unchanged. PREREG is NOT LOCKED. No implementation is authorised until the critical corrections are verified and the researcher approves Phase 2. Request-value implementation remains gated by ENG-003. PR #2 and PR #8 remain open and unmerged.
