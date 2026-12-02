# STATE — live project status

Updated: 2026-12-02

**Phase:** CDX completed the synthetic R-01 reserve-isolation correction. PLANNER routes the package for narrow independent ENG verification. S0 acceptance and B5 sign-off remain pending.
**Branch:** `cdx/s0-synthetic-implementation`.
**Exact corrected code and tests:** `5fbc74a26fa0115cf00ff5a4d39a5453f460fc5f`.
**Review:** ENG residual verification `808cc080024fbd520a32415778fb2836e98390ff` against `6fcd1fe6796e4db907c9dae79e4a1a98469bae53`. The existing RES v0.3.0 pin, ENG contract, RES traceability result and S0 authorisation govern.

## Handoff

- The ledger precommits one certified inspected reserve and candidate order before prospective data access. Every inspected engine stays on the predictor side of every candidate. Direct-size fits and prospective branch checks stay inside that reserve. The workflow reads the full selected predictor cohort and compiles final OOF only after immutable confirmation and separate fit authorisation.
- The complete authorised synthetic export collected 106 tests, passed 102, failed zero and intentionally deselected four. The guard recorded zero protected-access attempts. `pip check` found no broken requirements. The five-fold positive integration and R-02 baseline fairness tests passed. See [the correction report](../handoffs/CDX_S0_reserve_isolation_correction_report.md).
- Operational B2 remains subject to a separate audit. Real data, actual allocation, pilot, S1 and Phase 3B remain outside the authorisation. PREREG remains unlocked and D-013 dormant.
