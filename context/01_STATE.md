# STATE (keep under ~400 tokens; rewrite, don't append. Updated at every handoff)
Updated: 2026-11-30

**Current phase:** Researcher decision recording and FD001 empirical-feasibility follow-up
**Branch:** res/agent-decision-models-v0.2-reconciliation
**Current specification:** proposal/agent_decision_models_v0.2.2.md
**Historical baseline:** proposal/agent_decision_models_v0.2.1.md (preserved unchanged)

## Completed
- [x] ENG raw-data audit: 100 training engines, 20,631 rows; integrity checks pass
- [x] Existing five-fold split reproduced: 20 test / 20 tune / 60 residual engines per fold
- [x] Researcher approved D-009 communication-accounting boundary
- [x] D-009 appended to context/02_DECISIONS.md
- [x] v0.2.2 records D-009 and defines once-only alarm charging/category reporting
- [x] Researcher Decision Brief updated
- [x] Historical v0.1, v0.2 and v0.2.1 preserved

## D-009 approved scope
Shared system-wide application-byte budget includes edge-monitor messages and alarm delivery to a common logical sink. Charge each successful alarm exactly once; report alarm bytes separately from push/update, request and reply. This is not physical network traffic, latency or energy. Alarm schema/serialized size remain unselected.

## Pending decisions and gates
- [ ] D-005–D-008 and D-010–D-012 researcher decisions
- [ ] D-013 remains conditional/unapproved; FROZEN CHOICE AFFECTED if invoked
- [ ] D-014 independent D_shift principle/allocation and D-015 reference-action inference approval
- [ ] Justify D_pred/D_shift minima, inner OOF folds, support/bin/threshold and validation/bootstrap parameters
- [ ] Generate predictor/OOF/replay evidence; calculate action support, occupancy, backoff/fallback and independent validation
- [ ] Complete and lock PREREG.md only after researcher approval; ENG final confirmation

## Preservation / implementation
No frozen choice changed. PREREG.md and Python implementation unchanged. No numerical packet/budget parameters locked. No architecture redesign or CDX authorisation. CDX remains blocked pending remaining approvals, empirical gates and ENG confirmation.
