# CDX-MAX — TH11x FD001 V2 — GENERATED MAXIMUM-ENVELOPE PHYSICAL SIZING

Repository: `bershaa0/thesis-agentic-semcom`
Branch: `cdx/fd001-v2-max-envelope-physical-measurement`
Role: CDX resource-measurement engineer.
Independent reviewer: ENG. Coordinator: PLNR.

## Mission
Implement and execute the maximum-envelope physical resource measurement using only authorized non-outcome/generated workloads. Produce reproducible, phase-resolved disk, memory, CPU and runtime evidence for the candidate 4-vCPU / 12,288-MiB guest / 32-GiB output / one-guest / 1,800-s internal invocation tuple, with a separate 2,400-s outer watchdog. Do not call a synthetic fixture an empirical five-fold maximum.

## Access and authority
Use existing GitHub and SentinelX integrations and permissions. Inspect authorized host resources and run generated-only sizing scripts. No permission bypass, credential invention, protected path traversal, production deployment mutation, or protected workload execution. If the authorized host lacks capacity or access, record the exact limitation and propose a safe alternative runner.

## Reuse first
Inspect existing source pins, sizing code/tests, CDX storage-envelope closure, generated serializer evidence, opaque-copy evidence, lifecycle evidence, Q32 terminal disposition, ENG final acceptance and Issue #10. Reuse accepted exact-scope measurements; do not rerun Q32 or repeat accepted qualifications.

## Required work
1. Build a measurement plan from the exact production source/serializer/copy code and source-bound constraints. Bind every source file by commit, blob and SHA-256.
2. Coordinate with WRK-AGG. The actual five-fold authenticated aggregate is an input dependency for a true maximum-envelope claim. Until it arrives, proceed with implementation, harness validation and bounded generated stress tests, but label them `SYNTHETIC / CONDITIONAL`, never empirical maxima.
3. Implement a deterministic generated-only maximum-envelope fixture that exercises the real serialization, artifact inventory, controller copy, seal/rebuild and cleanup paths as safely as possible without invoking protected-stage admission, registry, durable consume, or scientific computation.
4. Measure phase-resolved:
   - output filesystem allocated and logical bytes, high-water and free reserve;
   - simultaneous worker, QEMU, controller and host memory peaks, cgroup memory, OOM events and explicit host reserve;
   - CPU count/affinity, wall time and internal timeout behavior;
   - input staging, output extraction, rebuild/seal copy and cleanup peaks;
   - actual guest allocation/descriptor identity only where a generated nonprotected guest is authorized and available.
5. Ensure co-timed measurements are genuinely simultaneous; do not add separate-run peaks and label them simultaneous.
6. Preserve fixture manifests, exact commands, timestamps, environment, tool versions, process/cgroup identities, raw receipts, per-phase metrics and SHA-256 hashes. Independent ENG verifier must be able to reproduce calculations.
7. Test admission failure and safe cleanup when disk, memory or time budgets are exceeded. No automatic expansion, retries or second concurrent guest.
8. Compare measured bounds plus explicit reserve against the 12-GiB/32-GiB candidate. State whether each bound is supported, contradicted or still unmeasured.
9. Commit code, tests, fixtures, raw receipts, analysis and report. Request independent ENG review and update Issue #10.

## Acceptance criteria
- Real source-bound paths exercised; fixture is explicitly generated and non-outcome.
- Exact phase measurements with provenance and hashes.
- Simultaneous peaks correctly measured.
- Resource reserve and failure behavior justified.
- Five-fold aggregate dependency clearly tracked; no synthetic-to-empirical promotion.
- Independent reproduction by ENG.

## Prohibitions
No protected payloads, no scientific outcomes, no SHIFT, no TEST, no V1 salvage, no Q32 rerun, no production deployment change, no custody release, no registry/Stage0/precommit/consume. Do not reopen HOLD01–HOLD04. Do not claim 12-GiB/32-GiB acceptance unless all evidence supports it.

## Deliverables
1. Reproducible sizing harness and tests.
2. Generated fixture manifest and raw measurement receipts.
3. Phase-resolved resource report with exact bounds/reserve.
4. Evidence manifest and verifier.
5. Final disposition: accepted within scope / conditional / not demonstrated, with dependency on WRK-AGG.
6. Commit SHA, branch, report URL, CI/host run IDs and Issue #10 update.

Execute now.