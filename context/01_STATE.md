# STATE (keep under ~400 tokens; rewrite, don't append. Updated at every handoff)
Updated: 2026-11-30

**Current phase:** 1 - FD001 loader, engine-level split, first-warning scorer, cycle-count sanity check
**Branch:** main

## Phase checklist
- [x] Workspace scaffold; scoring.py, messages.py (ledger+bucket), stats.py, splits + tests (8 previously reported; not rerun here)
- [x] Supervisor clarified Agentic AI means autonomous multi-agent systems; LLM planner not required
- [x] Multi-agent system specification v0.1 committed
- [x] [RES] Agent Decision Models v0.1 drafted and handed off to [ENG] for feasibility review
- [x] [ENG] engineering review and implementation contract completed; PR #1 pending review
- [ ] Researcher approval of mathematical model and proposed decisions
- [ ] [CDX] implementation after approval
- [ ] Phase 1: load FD001, verify 100 engines, cycle-count sanity check
- [ ] Phase 2: frozen predictor + full-reporting reference
- [ ] Phases 3-6: baselines, agents, preregistered comparisons, analysis and writing

## Open questions
- Decision-value estimator, loss weights, urgency profiles and sender thresholds.
- Packet sizes, budget grid, burst cap, initial bucket and refill/event ordering.
- Alarm semantics and failure-cycle decision ordering.
- PREREG.md remains unlocked; no final held-out experiments authorised.

## Next action
[ENG] review proposal/agent_decision_models_v0.1.md and return feasibility findings plus implementation contract. No code changes until researcher approval.
