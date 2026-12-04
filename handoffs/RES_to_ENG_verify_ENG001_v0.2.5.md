# [RES] Final limited ENG-001 verification request

Date: 2026-12-01
Input RES commit: cf7cc256dad13f3447fd096b32e559eb9fc4535d
Erratum commit: 8cc447295a1b0f945465fb6291779aa3a38b65ab
Files inspected: ROADMAP.md (RES and ENG branches), context/00_CONTEXT.md, context/01_STATE.md (both branches), context/02_DECISIONS.md, experiments/PREREG.md, v0.2.3 and v0.2.4 specifications, ENG limited verification report on ENG branch.
Deliverable: proposal/agent_decision_models_v0.2.5_erratum.md, normative overlay on v0.2.4.

RES independently derived the simultaneous coverage event and restored max(original estimate minus bootstrap replicate) in Section 4.8.3. Inverse-ECDF quantile, UCB addition, eligibility, family, pairing and multipliers are unchanged. See erratum for proof and asymptotic limitations.

Next owner: ENG. Verify ENG-001 only against the coverage event and stated joint bootstrap convention; confirm preservation of quantile and UCB. Record PASS or FAIL with rationale. ENG-002 remains PASS, not reopened. ENG-003/004/005 remain deferred at their roadmap gates. Section 4.7.6 is outside this review scope.

If PASS, record the Phase 1 critical-correction gate closed and return to researcher for explicit restricted Phase 2 authorisation. No CDX implementation until that approval. If FAIL, report the specific remaining mathematical issue to researcher and stop. No broad review or automatic revision cycle. PR #2 and #8 remain open and unmerged.
