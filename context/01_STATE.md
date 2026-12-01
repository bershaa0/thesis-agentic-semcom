# STATE — live project status

Updated: 2026-12-01

**Current phase:** Phase 1 — ENG-001 restored by RES; final limited ENG verification pending
**Current specification:** proposal/agent_decision_models_v0.2.4.md plus normative proposal/agent_decision_models_v0.2.5_erratum.md
**Historical specifications:** all preserved unchanged
**PR #2 and ENG PR #8:** open and unmerged

## Critical correction gate
- ENG-001: previous ENG verification FAIL; RES restored the original v0.2.3 sign in v0.2.5 after independent coverage-event derivation. Final ENG verification pending.
- ENG-002: PASS per ENG limited verification report; Section 17.6 unchanged.
- Phase 0 approvals unchanged: D-005–D-012 and D-015 approved; D-014 principle-only; D-013 dormant/unapproved.

## Next owner: ENG
Verify ENG-001 only using handoffs/RES_to_ENG_verify_ENG001_v0.2.5.md. If PASS, close the critical-correction gate and return to researcher for explicit Phase 2 authorisation. If FAIL, report specific issue to researcher and stop. No broad review cycle.

## Deferred roadmap findings
- ENG-003: support-aware V0 before request-value branch implementation.
- ENG-004: zero-scored-engine C_mass before independent-validation lock/run.
- ENG-005: persistent-engine clustering before Phase 3 allocation/precision analysis.

## Boundaries
PREREG remains unlocked and unchanged. No numerical settings, allocations, decisions, frozen choices, architecture or Python changed. CDX remains blocked. No Phase 2 authorisation.
