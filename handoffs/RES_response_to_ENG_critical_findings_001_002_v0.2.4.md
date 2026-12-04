# [RES] Response to ENG-001 and ENG-002 — v0.2.4

**Date:** 2026-11-30  
**Reviewed baseline:** \`proposal/agent_decision_models_v0.2.3.md\` (preserved unchanged)  
**Corrected specification:** \`proposal/agent_decision_models_v0.2.4.md\`  
**Scope:** exactly ENG-001 and ENG-002

## ENG-001 — D-015 simultaneous bootstrap upper-bound sign

**Resolved in Section 4.8.3.** The replicate maximum now uses the positive-weight bootstrap replicate-minus-original-estimate direction:

\[
M^{(b)}=\max_{\iota\in\mathcal J}
\left(\widehat\Delta_{\iota}^{*(b)}-\widehat\Delta_{\iota}\right).
\]

The existing inverse-empirical-CDF \(1-\alpha\) quantile and upper-bound expression remain unchanged:

\[
UCB^{sim}_{1-\alpha}(\Delta_{\iota})
=\widehat\Delta_{\iota}+q_{1-\alpha}.
\]

This aligns the D-015 action-value contrast with the upper-tail convention already used for the simultaneous validation gate in Section 4.7.6. The comparison family, shared positive engine multipliers, paired rows, inference scope and all numerical placeholders are unchanged.

## ENG-002 — stale approval/status statements in Section 17.6

**Resolved in Section 17.6.** The stale claims that D-014/D-015 remain proposals, that D-009 is the only approved decision, and that PREREG has not been modified have been replaced with the actual repository status:

- D-005–D-012 and D-015 are researcher-approved; the existing D-009 approval is preserved.
- D-014 is approved in principle only; its numerical allocation remains deferred.
- D-013 remains conditional, dormant and unapproved.
- \`experiments/PREREG.md\` is an updated, unlocked working draft; it is not locked.
- The successor is submitted to ENG for verification of ENG-001 and ENG-002 only.

## Explicitly outside this correction

ENG-003, ENG-004 and ENG-005 are not changed and remain deferred to their designated roadmap stages. No numerical parameter, allocation, frozen choice, architecture, preregistration lock or Python implementation is changed. No implementation is authorised.

**Disposition:** RES considers ENG-001 and ENG-002 corrected in v0.2.4 and requests ENG's limited verification of these two items only.