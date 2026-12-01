# STATE — live project status

Updated: 2026-12-01

**Phase:** Restricted Phase 2 development implemented and tested with synthetic fixtures. ENG technical review and Phase 2 exit sign-off pending.
**Branch:** `cdx/phase-2-development`, based on `main` at `1d570d72ef4ba9dc4ad4a653dde1940949a6473f`.
**Normative research input:** RES `f1d529ae8b603e0c5ae5e6d4a5c83d57eeff8e30`, v0.2.4 plus v0.2.5 erratum. **ENG input:** `a6d2a9ec8079de8d5e8203efafec25832bf61dad`, final verification and restricted researcher authorisation.

## Delivered

- FD001 schema checks, frozen outer partitions, explicit four-role manifests and engine-disjoint OOF lineage.
- Causal gradient-boosted predictor, common packet codec, exact shared budget, deterministic fixed-age replay, and four-outcome branch targets.
- Matched support diagnostics and corrected D-015 inference for offline tests.
- Dataset files at `data/{train,test,RUL}_FD001.txt` readable. Metadata checked and fixtures used for modelling and replay. 26 pytest cases passed.

## Gates and next owner

ENG reviews the implementation and test evidence in `handoffs/CDX_phase_2_development_report.md`. D-014 allocation and numerical preregistration remain open. Keep ENG-003 gated before request-value implementation, ENG-004 before independent-validation acceptance, and ENG-005 before allocation/precision analysis. D-013 remains dormant. Keep `D_shift` and outer-test outcomes sealed. Phase 3 has not started.
