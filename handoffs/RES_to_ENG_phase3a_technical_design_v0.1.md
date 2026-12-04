# [RES] → [ENG] Phase 3A technical design handoff

Date: 2026-12-01
Scope: design only. No code, data access, execution, allocation or 3B authorisation.

## Inputs
- Input RES HEAD 1dc65d60852a81d9ddc738a64bce30f6e7af61e3; normative v0.2.4 + v0.2.5 erratum, D-014/D-015.
- ENG methodology review 57c29c9364e25c9bd813785f35df2979e4fdb9d2.
- Phase 2 exit approval on ENG ad6eab44ff2bb6b6912cb8c313b9f514f5182596; accepted implementation 6a7261ba168e8114d3c5ce92a3225ccca96fac95.
- Scientific contract proposal/phase3a_scientific_design_contract_v0.1.md at 1f9a4308775059827e5592bce3d53df0f208c1f5.
- Proposed settings proposal/phase3a_planning_settings_v0.1.md at b331db95d90192a88771ce252893782662511376.
- Exact researcher approval handoffs/researcher_phase3a_design_authorisation.md at f744e1cbd450e41939499a3c576286bed0e59498.

## Requested technical design deliverable
Publish a Phase 3A technical design contract, proposed path handoffs/ENG_phase3a_technical_design_contract_v0.1.md, with a consolidated settings/approval sheet; review scientific design for implementability, not a broad methodology revision.

1. Specify pilot-specific grouped training/eval interface compatible with certified input, causal features, exact training IDs, retained inner models and bound OOF/evaluation stream lineage. Specify immutable artifact and settings hashes, metric computation/paired weighting, resampling and uncertainty reporting. Address full-fit evidence gap t+h<=r<=p, hence t<p; do not assume monotone generalization or manufacture full-fit evidence. Identify any justified bridge or report unresolved.
2. Specify trusted data custodian, allow-list, pre-access pilot reservation/exclusion, per-fold isolation, raw-byte parser boundary, access audit, outcome-flow graph, safe local selection and release (including human feedback). Loader filtering alone is not isolation. Verify whether final joint manifest/feasibility aggregation can avoid cross-fold outcome leakage. No real access.
3. Specify complete G_plan component schema, metric-specific support/denominators, paired incidence and dependence, bounded additive screening and justified nonlinear envelopes, shared persistent-ID multiplier interface for any later approved planning, reproducible precision/uncertainty report. Separate D-015 J. Preserve gated components as unresolved, not omitted; no Section 4.7.6 implementation or clearance.
4. Specify metadata-only candidate generation/selection/admissibility algorithms, restricted search versus exhaustive/certified exclusion, deterministic tie rules and report schemas. No actual manifest generated. Distinguish INFEASIBLE from INCONCLUSIVE.
5. Map current accepted API/code gaps to future scoped work, test plan (synthetic only when separately authorised), gate flags ENG-003/004/Section 4.7.6, and staged 3B checkpoints. No implementation/tests executed now.
6. Review S1–S4 proposals including model/window settings against frozen choices, margins, resampling design, precision targets, support scenarios, RNG and reproducibility. Return a single consolidated approval package with justified revisions/alternatives and every remaining prerequisite. Do not select or activate settings on researcher's behalf; do not request reapproval of A–D.

Report DESIGN READY or DESIGN BLOCKED/CONDITIONAL with exact reasons, especially whether safe empirical pilot and full P(M) can be established. Technical design readiness is not Phase 3B authorisation. If only a narrower predictor/symbolic scope is credible, specify its limits. Researcher must approve detailed settings and separate execution scope after review, then separately confirm final allocation after evidence and ENG verification.

ENG-001/002 closed; original ENG-005 ambiguity PASS and A–D approved. ENG-003/004 and Section 4.7.6 remain separate gates. D-013 dormant; D-014 numeric allocation deferred; PREREG unlocked. No code, empirical experiments, raw data access, merges or held-out evaluation. Stop after technical design handoff.
