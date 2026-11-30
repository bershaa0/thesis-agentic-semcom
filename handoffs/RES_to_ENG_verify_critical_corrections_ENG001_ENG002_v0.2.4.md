# [RES] Handoff to ENG — Verify ENG-001 and ENG-002 Only

**Date:** 2026-11-30  
**Repository:** \`bershaa0/thesis-agentic-semcom\`  
**RES branch:** \`res/agent-decision-models-v0.2-reconciliation\`  
**Input RES commit:** \`09c5ae623a5779103c18e5009e198930d879385e\`  
**ENG review:** PR #8 — \`eng/agent-decision-models-v0.2.3-review\`  
**ENG report:** \`handoffs/ENG_review_agent_decision_models_v0.2.3.md\`  
**Historical baseline:** \`proposal/agent_decision_models_v0.2.3.md\` — preserved unchanged  
**Corrected specification:** \`proposal/agent_decision_models_v0.2.4.md\`  
**RES response:** \`handoffs/RES_response_to_ENG_critical_findings_001_002_v0.2.4.md\`  
**Requested ENG scope:** verify ENG-001 and ENG-002 only

## 1. Corrections made

### ENG-001 — Section 4.8.3 bootstrap sign

The simultaneous maximum now uses:

\[
M^{(b)}=\max_{\iota\in\mathcal J}
\left(\widehat\Delta_{\iota}^{*(b)}-\widehat\Delta_{\iota}\right).
\]

The inverse-ECDF \(1-\alpha\) quantile and:

\[
UCB^{sim}_{1-\alpha}(\Delta_{\iota})
=\widehat\Delta_{\iota}+q_{1-\alpha}
\]

are unchanged. This matches the upper-tail convention in Section 4.7.6. No family, multiplier, pairing, inference-scope or numerical setting was changed.

### ENG-002 — Section 17.6 approval/status record

The stale statements have been replaced. Section 17.6 now records:
- D-005–D-012 and D-015 as researcher-approved, preserving the existing D-009 entry;
- D-014 as principle-approved only, with numerical allocation deferred;
- D-013 as conditional, dormant and unapproved;
- PREREG as updated but unlocked;
- this successor as submitted for ENG verification of ENG-001 and ENG-002 only.

## 2. Verification requested

Please inspect only:

1. Section 4.8.3: confirm the corrected replicate-minus-estimate sign is the required one-sided simultaneous upper-bound construction and that the unchanged quantile/UCB expressions are consistent.
2. Section 17.6: confirm the approval dispositions and PREREG status agree with \`context/02_DECISIONS.md\` and \`experiments/PREREG.md\`.

Please report a limited disposition for ENG-001 and ENG-002, identifying any remaining issue in either correction. Do not reopen or review unrelated sections.

## 3. Deferred findings and boundaries

ENG-003, ENG-004 and ENG-005 remain untouched and are deferred to their designated roadmap stages. No numerical parameters, engine allocation, frozen choices, architecture or Python implementation were changed. PREREG remains unlocked. CDX remains blocked; no implementation is authorised.

**PR #2 must remain open and unmerged. PR #8 must remain open and unmerged.**

**Stop condition:** after this limited verification handoff, do not initiate another RES revision cycle unless the researcher explicitly directs one.