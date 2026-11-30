# STATE (keep under ~400 tokens; rewrite, don't append. Updated at every handoff)
Updated: 2026-11-30

**Current phase:** 1 - FD001 loader, engine-level split, first-warning scorer, cycle-count sanity check
**Branch:** res/agent-decision-models-v0.2-reconciliation

## Phase checklist
- [x] Supervisor clarified Agentic AI means autonomous multi-agent systems
- [x] Multi-agent system specification v0.1 committed; historical v0.1 preserved
- [x] [ENG] initial v0.1 review completed
- [x] [RES] Agent Decision Models v0.2 reconciled with initial ENG review
- [x] [RES] five targeted corrections completed
- [x] [ENG] independent review of five corrections completed (3 feasible as written; 2 feasible with clarification; none infeasible)
- [x] [RES] joint state occupancy, independent shift validation, lookup/fallback rates, finite comparison family, row-specific reference pairing and positive-weight simultaneous bootstrap incorporated
- [x] [RES] response to ENG findings and final ENG handoff published
- [ ] [ENG] final implementation-readiness review of consolidated v0.2
- [ ] Researcher approval of v0.2 and proposed D-005–D-015 (D-013 conditional and unapproved)
- [ ] Preregistration approval; no preregistration changes made
- [ ] [CDX] implementation only after researcher approval

## Open questions
- FD001 engine count adequacy for disjoint D_pred, D_tune, D_shift and D_test roles and the finite comparison family.
- Empirical values for bins, n_min, alpha, bootstrap repetitions, shift/calibration/fallback tolerances and warning/request thresholds.
- Positive-weight cluster bootstrap is asymptotic; small-sample adequacy must be assessed.
- D-013 remains conditional; if invoked, FROZEN CHOICE AFFECTED and explicit researcher approval required.
- experiments/PREREG.md and context/02_DECISIONS.md remain unchanged.

## Next action
[ENG] perform final implementation-readiness review of proposal/agent_decision_models_v0.2.md and handoffs/RES_to_ENG_final_agent_decision_models_v0.2.md. [CDX] remains blocked.
