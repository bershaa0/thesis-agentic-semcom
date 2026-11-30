# STATE (keep under ~400 tokens; rewrite, don't append. Updated at every handoff)
Updated: 2026-11-30

**Current phase:** 1 - FD001 loader, engine-level split, first-warning scorer, cycle-count sanity check
**Specification:** proposal/agent_decision_models_v0.2.1.md
**ENG preflight branch:** eng/fd001-empirical-preflight

## Phase checklist
- [x] RES v0.2.1 bounded correction cycle completed
- [x] ENG mathematical review completed: six findings classified; five mathematical areas feasible as written
- [ ] Access actual Codespace files in 03_Data/Raw (not exposed to current review tools)
- [ ] Verify raw FD001 counts/schema and trajectory integrity
- [ ] Researcher approve candidate four-role allocation and D_pred/D_shift split
- [ ] Run action-support, joint-occupancy, backoff/fallback, four-outcome and bootstrap preflight
- [ ] Researcher approve D-005–D-012, D-014/D-015 and lock preregistration; D-013 conditional only
- [ ] ENG confirm empirical gates
- [ ] CDX implementation only after all gates pass

## FD001 preflight status
**NOT READY — SUBSTANTIVE BLOCKER REMAINS.** User reports raw files at Codespace path 03_Data/Raw, but live Codespace filesystem is not accessible through available tools and files are absent from inspected repository refs/local runtime. No raw data were read; no empirical results are claimed. Repository metadata documents 100 engines/20,631 rows only (not verified in this run). Conditional split arithmetic: five folds -> 20 test, 80 development; tune fraction .25 -> 20 tune, 60 remaining for D_pred + D_shift. D_pred/D_shift allocation and all action support, occupancy, backoff, fallback, validation and bootstrap results remain unknown.

## Preservation
No raw data, Python source, frozen choices, DECISIONS.md or PREREG.md changed. No agents implemented. CDX not authorised.
