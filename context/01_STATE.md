# STATE — live project status

Updated: 2026-12-01

**Current phase:** Phase 1 critical-correction gate closed; researcher Phase 2 authorisation pending.
**Current specification:** proposal/agent_decision_models_v0.2.4.md plus normative proposal/agent_decision_models_v0.2.5_erratum.md.
**Verified RES input:** f1d529ae8b603e0c5ae5e6d4a5c83d57eeff8e30
**Review branch:** eng/agent-decision-models-v0.2.3-review
**PR #2 and #8:** open and unmerged.

## Critical verification
- [x] ENG-001 PASS: v0.2.5 restores max(original estimate minus replicate), consistent with simultaneous upper coverage and unchanged quantile/UCB.
- [x] ENG-002 retains prior PASS; not reopened.
- Report: handoffs/ENG_verify_ENG001_v0.2.5.md

## Next owner: researcher
Explicitly authorise or decline restricted Phase 2 development scope. CDX remains blocked until that decision. No final evaluation authorised.

## Deferred roadmap gates
- ENG-003: support-aware V0 before request-value branch implementation.
- ENG-004: zero-scored-engine C_mass before independent-validation lock/run.
- ENG-005: persistent-engine clustering before Phase 3 allocation/precision analysis.
Section 4.7.6 was outside this verification.

## Preservation
D-005–D-012 and D-015 approved; D-014 principle-only; D-013 dormant/unapproved. Historical specifications, decision log, frozen choices, numerical parameters and Python unchanged. PREREG unchanged and unlocked. No broad review or further revision initiated.
