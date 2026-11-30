# STATE (keep under ~400 tokens; rewrite, don't append. Updated at every handoff)
Updated: 2026-11-30

**Current phase:** 1 - FD001 loader, engine-level split, first-warning scorer, cycle-count sanity check
**Branch:** phase/1-data-scorer

## Phase checklist
- [x] Workspace scaffold; scoring.py, messages.py (ledger+bucket), stats.py, splits + tests (8 passing)
- [ ] Phase 1: load real FD001 (data/raw/train_FD001.txt), verify 100 engines, cycle-count sanity check
- [ ] Phase 2: frozen predictor + full-reporting reference  (CHECKPOINT: useful lead time? else fix before agents)
- [ ] Phase 3: periodic / event / edge-alarm baselines with byte accounting
- [ ] Phase 4: monitoring agent + fixed-age comparator + decision trace
- [ ] Phase 5: locked budget comparisons, asymmetry experiment, window sensitivity
- [ ] Phase 6: paired analysis, figures, repro package, writing, defense

## Open questions
- Supervisor: is rule-based "agentic" acceptable? (before title registration)
- Byte sizes in configs/default.yaml are placeholders - justify in thesis.

## Next action
Download FD001 into data/raw/ and run the sanity check (lane: data-eval).
