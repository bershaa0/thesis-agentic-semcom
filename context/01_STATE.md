# STATE (keep under ~400 tokens; rewrite, don't append. Updated at every handoff)
Updated: 2026-11-30

**Current phase:** 1 - FD001 loader, engine-level split, first-warning scorer, cycle-count sanity check
**Branch:** main (only branch currently present on GitHub)

## Phase checklist
- [x] Workspace scaffold; scoring.py, messages.py (ledger+bucket), stats.py, splits + tests (8 reported in prior state; not rerun in this documentation update)
- [x] Supervisor clarified Agentic AI means autonomous multi-agent systems; LLM planner not required
- [x] Multi-agent system specification v0.1 committed; numerical parameters remain open
- [ ] Phase 1: load real FD001 (data/raw/train_FD001.txt), verify 100 engines, cycle-count sanity check
- [ ] Phase 2: frozen predictor + full-reporting reference (checkpoint: useful lead time?)
- [ ] Phase 3: periodic / event / edge-alarm baselines with byte accounting
- [ ] Phase 4: monitoring agent + fixed-age comparator + decision trace
- [ ] Phase 5: locked budget comparisons, asymmetry experiment, window sensitivity
- [ ] Phase 6: paired analysis, figures, reproducibility package, writing, defense

## Open questions
- Justify packet sizes, budget grid and burst cap; configs/default.yaml values remain placeholders.
- Preregister loss weights, urgency profiles, sender trigger, sensitivity window and analysis settings.
- Specify and test replay event ordering and request/reply feasibility before final runs.

## Next action
Download FD001 into data/raw/ and run the Phase 1 sanity check (lane: data-eval).
