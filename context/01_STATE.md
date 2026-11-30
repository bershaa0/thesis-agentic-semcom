# STATE (keep under ~400 tokens; rewrite, don't append. Updated at every handoff)
Updated: 2026-11-30

**Current phase:** 1 - FD001 loader, engine-level split, first-warning scorer, cycle-count sanity check
**Branch:** res/agent-decision-models-v0.2-reconciliation

## Phase checklist
- [x] Supervisor clarified Agentic AI means autonomous multi-agent systems
- [x] Multi-agent system specification v0.1 committed
- [x] Agent Decision Models v0.1 preserved as historical draft
- [x] [ENG] independent v0.1 review completed (commit 9d62e94)
- [x] [RES] ten ENG research questions reconciled in draft Agent Decision Models v0.2
- [x] [RES] detailed ENG response and second-review handoff prepared
- [x] [RES] five targeted v0.2 corrections: post-reply target alignment, predictor-output shift validation, state/time definition, paired-bootstrap backoff, opportunity-cost theorem
- [ ] [ENG] independent review of corrected v0.2, including five targeted RES clarifications
- [ ] Researcher approval of v0.2 and proposed D-005–D-013 (D-013 conditional and unapproved)
- [ ] [CDX] implementation only after approval
- [ ] Phase 1 FD001 validation; Phase 2 frozen predictor/reference; Phases 3-6 experiments and analysis

## Open questions
- Predictor OOF-versus-final output shift must pass preregistered tune-engine diagnostics; otherwise return for an approved disjoint fit arrangement (**FROZEN CHOICE AFFECTED** if invoked; proposed D-013 is unapproved).
- Numerical loss profiles, fixed-age continuation, state bins, n_min/alpha/bootstrap settings, smoothing and sender thresholds.
- Packet sizes, token rate/burst, full initial balance and bootstrap packet.
- Alarm sink boundary, reply-reset treatment interpretation and final preregistration.
- experiments/PREREG.md remains unlocked; no held-out final experiments authorised.

## Next action
[ENG] independently review proposal/agent_decision_models_v0.2.md and return a classified feasibility report. No CDX implementation until researcher approval. D-013 is conditional only and remains unapproved.
