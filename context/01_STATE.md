# STATE — live project status

Updated: 2026-12-01

**Phase:** Restricted Phase 2. CDX targeted corrections implemented. Independent ENG re-verification and Phase 2 exit sign-off pending.
**Branch:** `cdx/phase-2-development`. Reviewed implementation `93f03a42947b2702f7553c2f4b05a3afb89586b0`. Corrected code and tests `6a7261ba168e8114d3c5ce92a3225ccca96fac95`.
**Inputs:** RES `f1d529ae8b603e0c5ae5e6d4a5c83d57eeff8e30`, v0.2.4 plus v0.2.5 erratum. ENG contract and authorisation `a6d2a9ec8079de8d5e8203efafec25832bf61dad`, targeted review `0b329a6499b08fedf5a15a9acc12d08aff3437a1`.

## Correction status

- B-01/B-02: bound OOF streams and verified run-to-failure source for fitting.
- M-01–M-04: REQUEST contrast gate, paired wire-schema checks, edge decision events, and verified configured training path.
- M-05: 46 tests passed and `pip check` passed in a fresh constrained virtual environment. See `handoffs/CDX_phase_2_correction_report.md` for the closure matrix, exact environment and complete output.

## Next owner

ENG re-verifies the seven findings. ENG-003/004/005 and Section 4.7.6 retain their separate gates. D-013 remains dormant. D-014 allocation and numerical preregistration remain open. No real predictor fit, independent validation, outer-test evaluation or Phase 3 work was performed.
