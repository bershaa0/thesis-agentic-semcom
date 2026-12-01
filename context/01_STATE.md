# STATE — live project status

Updated: 2026-12-01

**Phase:** Restricted Phase 2 — ENG targeted verification PASS; researcher exit approval pending.
**Reviewed code:** `6a7261ba168e8114d3c5ce92a3225ccca96fac95` on `cdx/phase-2-development`. Verified CDX HEAD `f767a0d95370b9d7761f8ce167873ad1c86815ca` differs only in report/state.
**Normative inputs:** RES `f1d529ae8b603e0c5ae5e6d4a5c83d57eeff8e30`, v0.2.4 + v0.2.5 erratum; ENG contract/authorisation `a6d2a9ec8079de8d5e8203efafec25832bf61dad`.

## Verification
- B-01/B-02 and M-01–M-05: PASS by targeted source and regression-test inspection; canonical training SHA-256 and Git blob independently confirmed.
- CDX reports 46 tests passed and clean pip check with exact constraints and full transcript. ENG independently counted 46 cases but could not reproduce execution (no matching Python/dependencies; GitHub/PyPI DNS unavailable). M-05 passes its evidence requirement, not independent runtime execution.
- ENG report: `handoffs/ENG_phase_2_final_verification.md` at `c7cce846be4883f154582ce60db1970c637f29d3` on `eng/phase-2-final-verification`.
- No remaining actionable code blocker in targeted scope.

## Next owner
Researcher decides Phase 2 exit approval with the execution limitation disclosed. No Phase 3 authorisation, PR merge, independent validation or held-out evaluation. ENG-003/004/005 and Section 4.7.6 remain gated. D-013 dormant; D-014 allocation deferred; numerical PREREG unlocked. No frozen choice, raw data or Python change by ENG.
