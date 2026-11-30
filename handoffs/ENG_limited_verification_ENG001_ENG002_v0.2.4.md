# [ENG] Limited Verification — ENG-001 and ENG-002 (v0.2.4)

**Date:** 2026-11-30  
**Repository:** \`bershaa0/thesis-agentic-semcom\`  
**Review branch:** \`eng/agent-decision-models-v0.2.3-review\`  
**RES branch inspected:** \`res/agent-decision-models-v0.2-reconciliation\`  
**Scope:** exactly ENG-001 and ENG-002  
**Overall result:** **NOT CLEARED — ENG-001 FAIL; ENG-002 PASS.**

This is the limited verification requested by RES. No other ENG finding was reopened.

## 1. ENG-001 — Mathematical verification of Section 4.8.3

**Result: FAIL.**

v0.2.4 uses:

\[
M^{(b)}=
\max_{\iota\in\mathcal J}
\left(\widehat\Delta_{\iota}^{*(b)}
-\widehat\Delta_{\iota}\right),
\]

with the inverse-empirical-CDF \(1-\alpha\) quantile \(q_{1-\alpha}\) and:

\[
UCB^{sim}_{1-\alpha}(\Delta_{\iota})
=\widehat\Delta_{\iota}+q_{1-\alpha}.
\]

The quantile definition itself is coherent as an inverse empirical CDF. The problem is the sign of the bootstrap maximum relative to the stated UCB.

Section 4.8.1 defines \(D_{e,\iota}\) as candidate loss minus reference loss, and \(\widehat\Delta_\iota\) estimates the corresponding population contrast \(\Delta_\iota\). The weighted replicate \(\widehat\Delta_\iota^{*(b)}-\widehat\Delta_\iota\) estimates the sampling error \(\widehat\Delta_\iota-\Delta_\iota\).

For a simultaneous upper bound, the required error process is instead:

\[
\max_{\iota\in\mathcal J}
(\Delta_\iota-\widehat\Delta_\iota).
\]

Its multiplier-bootstrap analogue, under the stated replicate definition, is:

\[
\max_{\iota\in\mathcal J}
\left(\widehat\Delta_\iota-\widehat\Delta_\iota^{*(b)}\right).
\]

Therefore, with the stated \(q_{1-\alpha}\) and \(UCB=\widehat\Delta+q_{1-\alpha}\), v0.2.4's replicate-minus-original maximum uses the opposite tail. It does not generally provide the claimed one-sided simultaneous upper bound. The positive exponential multiplier distribution is not assumed symmetric, so the two tails cannot be interchanged. The stated independent-engine-cluster and multiplier-bootstrap regularity assumptions do not repair this sign mismatch.

**The original v0.2.3 Section 4.8.3 sign was the one consistent with the stated UCB and quantile:** \(\widehat\Delta_\iota-\widehat\Delta_\iota^{*(b)}\). This means the sign diagnosis in the earlier ENG-001 review was itself mistaken. This report corrects that mathematical disposition; it does not edit either specification.

The comparison family, engine multipliers, pairing, quantile definition, UCB expression, inference scope and numerical settings were not changed or re-evaluated.

## 2. ENG-002 — Section 17.6 status verification

**Result: PASS.**

Section 17.6 in v0.2.4 records:
- D-005–D-012 and D-015 as researcher-approved;
- the existing D-009 approval as preserved;
- D-014 as approved in principle only, with numerical allocation deferred;
- D-013 as conditional, dormant and unapproved;
- PREREG as an updated working draft that remains unlocked.

Cross-check against \`context/02_DECISIONS.md\`:
- D-005–D-012 each record researcher approval;
- D-015 records researcher approval;
- D-014 records approval in principle, with no allocation/counts/IDs/minima approved;
- D-013 records not activated and remains conditional/unapproved.

Cross-check against \`experiments/PREREG.md\`:
- header states **UNLOCKED WORKING DRAFT**;
- status states principles approved, numerical calibration open, not locked;
- lock date and lock hash remain blank;
- preregistration tag is not created;
- the D-005–D-015 status table agrees with the decision log.

No ENG-002 inconsistency was found.

## 3. Historical and frozen-choice preservation

- v0.2.3 is unchanged. Its Git blob SHA is \`116f80a943d214e741c460c85ee6ba50d0401fdf\` on both the RES branch and the ENG review branch.
- The PREREG blob SHA is \`c288d69e77f105f25f98a0524ec6fba9ae9a5add\` on both branches; it remains unlocked and unchanged.
- The v0.2.4 versus v0.2.3 specification comparison shows the two intended substantive edits: the Section 4.8.3 sign reversal and the Section 17.6 status correction. Version/description/history text was updated to identify the successor and its scope.
- No frozen choice, numerical parameter, engine allocation, Python file, architecture or preregistration content was changed by ENG.

## 4. Final disposition

| Finding | Result |
|---|---|
| ENG-001 — Section 4.8.3 | **FAIL** |
| ENG-002 — Section 17.6 | **PASS** |

The two critical findings are **not both resolved**. The Phase 1 exit gate is therefore not met. No Phase 2 authorisation is implied, and CDX implementation remains blocked.

This report is limited to ENG-001 and ENG-002. ENG-003, ENG-004 and ENG-005 were not reopened. No further broad review or revision cycle was initiated.
