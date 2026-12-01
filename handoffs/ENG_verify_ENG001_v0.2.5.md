# [ENG] Final limited verification — ENG-001 (v0.2.5 erratum)

Date: 2026-12-01
RES input commit: f1d529ae8b603e0c5ae5e6d4a5c83d57eeff8e30
Normative specification: proposal/agent_decision_models_v0.2.4.md plus proposal/agent_decision_models_v0.2.5_erratum.md.
Handoff: handoffs/RES_to_ENG_verify_ENG001_v0.2.5.md.
Scope: ENG-001 only.

## Verdict: PASS — RESOLVED

For simultaneous upper coverage, the required event is
\[
\{\forall\iota:\Delta_\iota\leq\widehat\Delta_\iota+q\}
=\{\max_\iota(\Delta_\iota-\widehat\Delta_\iota)\leq q\}.
\]
Under joint conditional multiplier-bootstrap consistency, the vector of replicate-minus-original errors approximates the original-minus-parameter sampling errors. Negating the vector and taking its maximum therefore yields the required bootstrap statistic:
\[
M^{(b)}=\max_{\iota\in\mathcal J}(\widehat\Delta_\iota-\widehat\Delta_\iota^{*(b)}).
\]
The erratum restores exactly this sign. The inverse-ECDF quantile at \(1-\alpha\), UCB \(=\widehat\Delta_\iota+q_{1-\alpha}\), and eligibility criterion UCB < 0 remain consistent and unchanged. Under the stated joint cluster-bootstrap regularity and quantile-continuity assumptions, the construction gives nominal asymptotic simultaneous upper coverage, subject to Monte Carlo approximation. No symmetry or exact finite-sample guarantee is required or claimed.

This resolves the specific ENG-001 defect introduced in v0.2.4. The earlier ENG sign diagnosis was mistaken, as documented in the previous limited verification. The erratum correctly supersedes the v0.2.4 sign without overwriting history.

## Preservation and scope

Verified the v0.2.3 blob SHA 116f80a943d214e741c460c85ee6ba50d0401fdf and v0.2.4 blob SHA c7edca20dd716c320c57a373018b0953d357f1a6 against the previous verification. PREREG blob c288d69e77f105f25f98a0524ec6fba9ae9a5add and decision log blob b691d2f97c917d07e6c04530168b942982631732 remain unchanged. PREREG remains unlocked. The normative erratum changes only Section 4.8.3's maximum; no numerical parameters or frozen choices are changed.

ENG-002 retains its previous PASS without re-review. ENG-003/004/005 remain deferred. Section 4.7.6 is outside this verification; no clearance of that separate gate is implied. No Python changes or tests, no implementation authorisation, no broad review.

## Disposition

Phase 1 critical-correction gate closed. Return to researcher for explicit restricted Phase 2 authorisation. CDX remains blocked until that decision. PR #2 and #8 remain open and unmerged.
