# STATE (keep under ~400 tokens; rewrite, don't append. Updated at every handoff)
Updated: 2026-11-30

**Current phase:** 1 - FD001 loader, engine-level split, first-warning scorer, cycle-count sanity check
**Branch:** res/agent-decision-models-v0.2-reconciliation

## Phase checklist
- [x] Supervisor clarified Agentic AI means autonomous multi-agent systems
- [x] Historical multi-agent and Agent Decision Models v0.1 preserved
- [x] RES v0.2 reconciliation and five targeted corrections completed
- [x] ENG final v0.2 readiness review completed
- [x] RES v0.2.1 bounded corrections published; final ENG handoff prepared
- [ ] ENG bounded review of six findings in v0.2.1
- [ ] Obtain raw FD001 data and deterministic four-role engine manifest
- [ ] Complete fold-specific action-support, backoff, fallback and D_shift precision preflight
- [ ] Researcher approval of D-014/D-015 and any other proposed decisions; D-013 remains conditional/unapproved
- [ ] Preregistration approval
- [ ] ENG final confirmation
- [ ] CDX implementation only after all gates pass

## Current specification status
proposal/agent_decision_models_v0.2.1.md is the bounded RES correction proposal. v0.2 and v0.1 remain unchanged historical baselines. Final status: NOT READY — SUBSTANTIVE BLOCKER REMAINS.

## Open blocker
Repository metadata establishes 100 FD001 engines; current five-fold/tune configuration implies per fold 20 test, 80 development, 20 tune, and 60 engines to divide between D_pred and D_shift. The D_pred/D_shift allocation is not selected. Raw train_FD001.txt, four-role manifest and replay outputs are absent, so unique-engine action support, comparison-family size, backoff use and unsupported/fallback rates are unknown. Do not invent counts or relax thresholds/partitions post hoc.

## Approval/preservation
D-013 conditional/unapproved; if invoked, FROZEN CHOICE AFFECTED. D-014 and D-015 proposed/unapproved. context/02_DECISIONS.md and experiments/PREREG.md unchanged. Frozen predictor, warning windows, engine-level split-before-windowing, byte accounting and common packet encoding preserved. No Python or architecture changes; CDX blocked.

## Next action
ENG reviews only the six bounded findings, classifies new issues A (blocking) or B (future improvement), and does not reopen accepted architecture absent a substantive invalidating error.
