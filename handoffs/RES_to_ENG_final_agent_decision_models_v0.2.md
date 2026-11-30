# [RES] Final Handoff to ENG — Consolidated Agent Decision Models v0.2

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Specification:** proposal/agent_decision_models_v0.2.md  
**Response to ENG:** handoffs/RES_response_to_ENG_five_v0.2_corrections.md  
**ENG review basis:** eng/v0.2-five-corrections-review, commit b2d4e5dc46e01d963272af799abf9cfc7cb96a3f  
**RES branch:** res/agent-decision-models-v0.2-reconciliation  
**Status:** Submitted for final ENG implementation-readiness review. No implementation authority.

---

## 1. What changed

The consolidated v0.2 incorporates the two bounded clarifications ENG requested:

1. Predictor-output validation now compares the complete joint monitor-state occupancy under paired cross-fitted and full-predictor streams, reports decision-value lookup/fallback status rates, and separates \(D_{tune}\) from one-time independent \(D_{shift}\) validation.
2. The uncertainty rule now defines the complete finite comparison family, pairs candidate actions against the actual row-specific reference action, and uses a positive-weight engine-cluster bootstrap with one shared max-statistic UCB. Originally supported cells cannot become empty in a replicate; invalid numerical replicates fail the bootstrap rather than being dropped.

The three ENG findings accepted as written remain unchanged:
- fixed REQUEST post-reply rule across training and deployment;
- monitor-observable state and engine-time boundary;
- signed policy-conditional budget-debit effect and qualified optimal-value theorem.

## 2. Required final ENG review

Please independently classify the following as FEASIBLE AS WRITTEN, FEASIBLE WITH CLARIFICATION, NOT FEASIBLE or RESEARCH DECISION REQUIRED.

### A. Predictor-output and state-shift validation
1. Is the four-way engine partition \(D_{pred},D_{tune},D_{shift},D_{test}\) unambiguous and compatible with the existing outer engine-level split?
2. Does the paired \(p^{cf}\)-versus-\(p^{full}\) probe on the same \(D_{shift}\) rows isolate predictor-fit-size effects?
3. Are the joint state grid, equal-engine occupancy, total-variation and maximum-cell distances implementable as written?
4. Are the reference and decision-aware paired replays sufficient to reveal policy-state occupancy changes?
5. Are the five lookup statuses mutually exclusive and correctly distinguish unsupported fallback from reference-no-improvement?
6. Is the one-time independent validation gate and stop/no-retuning rule clear?
7. Is the conditional D-013 boundary preserved?

### B. Simultaneous paired bootstrap
8. Does the row-specific matched set evaluate the reference rule on the exact unbinned monitor state and correctly handle a reference action that varies within a binned cell?
9. Does the positive-weight engine-cluster bootstrap ensure every originally supported comparison remains defined in every replicate?
10. Does using the same engine multipliers across the entire family preserve the relevant paired and cross-comparison dependence?
11. Is the finite family complete: outer folds, profiles, exact cells, every generated parent, feasible candidate actions and canonical deduplication of shared parent sets?
12. Is family membership fixed independently of loss differences and bootstrap results?
13. Is the max-statistic UCB and its asymptotic—not finite-sample exact—coverage statement correct?
14. Are the original-sample support threshold and bootstrap-replicate treatment clearly separated?
15. Is the deterministic unsupported-state fallback and required trace sufficient?

### C. Implementation readiness and boundaries
16. Can the proposed state occupancy and fallback diagnostics be implemented without using held-out outcomes?
17. Are all numerical parameters left for preregistration/researcher approval?
18. Are the five frozen methodological choices preserved under the primary procedure?
19. Are D-014 and D-015 correctly marked proposed/unapproved?
20. Is D-013 correctly marked conditional, with FROZEN CHOICE AFFECTED if invoked?

For each clarification or blocker, identify the smallest compatible resolution. Do not select numerical values or change preregistration.

## 3. Assumptions ENG should explicitly check

- FD001 may not support four engine-disjoint partitions and a useful finite comparison family.
- The state abstraction is not guaranteed Markov-sufficient.
- The positive-weight cluster bootstrap is asymptotic; small-sample adequacy requires empirical assessment.
- Same-cycle reply is zero-latency and reliable only within the replay simulation.
- Communication is assumed not to alter physical degradation.

## 4. Approval and implementation boundary

- No Python implementation or tests were written.
- No source code or architecture was changed.
- Historical v0.1 is preserved.
- context/02_DECISIONS.md is unchanged.
- experiments/PREREG.md is unchanged and remains subject to researcher approval.
- D-005 through D-015 are proposals, not approved decisions.
- D-013 is conditional and unapproved; if invoked, FROZEN CHOICE AFFECTED.
- [CDX] remains blocked.

**Requested next action:** [ENG] completes the final implementation-readiness review of the consolidated v0.2. After ENG review, the researcher approves or rejects the proposed decisions and preregistration. Only then can [CDX] receive implementation authority.
