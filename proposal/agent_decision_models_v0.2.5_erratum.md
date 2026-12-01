# Agent Decision Models v0.2.5 — ENG-001 erratum

Date: 2026-12-01
Base: proposal/agent_decision_models_v0.2.4.md (commit cf7cc256dad13f3447fd096b32e559eb9fc4535d).
Read v0.2.4 together with this normative erratum. All historical specifications remain unchanged.

## Sole substantive replacement — Section 4.8.3

Replace the replicate maximum with

\[
M^{(b)}=\max_{\iota\in\mathcal J}
(\widehat\Delta_\iota-\widehat\Delta_\iota^{*(b)}).
\]

Retain the inverse empirical CDF quantile and
\[
UCB^{sim}_{1-\alpha}(\Delta_\iota)=\widehat\Delta_\iota+q_{1-\alpha}.
\]

The eligibility criterion UCB < 0 is unchanged.

## Independent mathematical justification

Write \(E_\iota=\widehat\Delta_\iota-\Delta_\iota\). Simultaneous coverage is the event
\[
\{\forall\iota:\Delta_\iota\leq\widehat\Delta_\iota+q\}
=\{\max_\iota(-E_\iota)\leq q\}.
\]
Under joint conditional bootstrap consistency, the vector of replicate-minus-original errors approximates the sampling-error vector \(E\). Applying the continuous map \(x\mapsto\max_\iota(-x_\iota)\) gives the required bootstrap analogue above. Thus its upper quantile estimates the critical value for simultaneous upper coverage, not the upper quantile of the unnegated error maximum. This restores v0.2.3's sign. No symmetry assumption is needed. Coverage is nominally asymptotic under the existing conditional inference scope, joint cluster-bootstrap regularity and quantile continuity, with empirical quantile approximation subject to bootstrap Monte Carlo error; no finite-sample guarantee is asserted.

## Status and scope

ENG-002 remains PASS per handoffs/ENG_limited_verification_ENG001_ENG002_v0.2.4.md on the ENG review branch. Section 17.6 is unchanged. Historical v0.2.4 descriptions of its sign correction are superseded by this erratum, not rewritten. No other formula or section is amended. In particular Section 4.7.6 is outside this task; no inference clearance for that separate gate is implied.

ENG-001 awaits one limited ENG verification. ENG-003/004/005 remain at their designated roadmap gates. Decisions, frozen choices, numerical placeholders, architecture and Python remain unchanged. PREREG remains unlocked. CDX remains blocked pending researcher Phase 2 authorisation.
