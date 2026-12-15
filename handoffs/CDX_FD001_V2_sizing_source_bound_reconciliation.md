# FD001 V2 — source-bound sizing reconciliation
2026-12-15. Candidate branch `cdx/fd001-v2-sizing-only`; implementation HEAD `2630c7241c399c144cebbc51736b75679921c36c`. Accepted source S `9aa6b0761e25342aa264475fe3413e6dbbd3bac4`; accepted tooling T `5d8d8a39e2d0658c5204638671801111b379ff3a`.

## Source-derived structural limits
- `src/thesis_lab/s1_scope.py` validates both positive engine IDs and cycle IDs as strictly less than (2^{32}). Canonical compact JSON row pair `[engine,cycle]` therefore has a maximum width of 23 bytes.
- `src/thesis_lab/s2_protected.py` validates support row keys as unique and sorted and binds their count to the per-engine support counts. Each row key is an engine/cycle member, so support rows per array cannot exceed total trajectory cycles (T).
- The role engine count is 20; the encoding-only maximum is (2^{32}-1) cycles per engine and (20(2^{32}-1)=85,899,345,900) total cycles. This is a structural encoding ceiling, not an operational workload prediction.

The sizing-only tool now enforces (W\leq23), (R\leq T), and the existing minimum support-array rules. Aggregate schema v2 must bind exact integrated candidate S and source inventory digest. CLI hashes the aggregate input and always exits 2 for conditional output; it cannot signal Stage0 acceptance.

## Actual verification
Server job `script_job_1354131ee91f4589aeb7d844e596d3b6`: 10/10 tests passed; three exact Git blobs verified; synthetic conditional aggregate accepted only as conditional (exit 2); width 24 rejected; absent aggregate remains `MISSING_AGGREGATE`. No protected payload, Q32 rerun or workload was accessed.

## Decision
This closes the source-level row-width and row-count relationship sub-gate. It does not establish actual five-fold trajectory maxima, actual support row maxima, seven residual artifact ceilings, input bytes, or phase resource/runtime envelope. The structural ceiling is far too large to certify 12 GiB guest RAM or 32 GiB disk. The historical root-attested `resources.json` is a V1 envelope (4 vCPU, 8 GiB RAM, 4 GiB output), not V2 acceptance. Q32 remains scoped evidence only. HOLD01 remains open. No Stage0, protected access, execution, or deployment.
