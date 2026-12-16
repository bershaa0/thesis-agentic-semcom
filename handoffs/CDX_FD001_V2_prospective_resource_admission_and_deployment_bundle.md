# CDX — TH11x FD001 V2 — PROSPECTIVE RESOURCE ADMISSION & DEPLOYMENT BUNDLE

Repository: `bershaa0/thesis-agentic-semcom`
Continue on existing branch: `cdx/fd001-v2-technical-closure`
Coordinator: PLNR. Independent reviewer: ENG. Governance reviewer: RES.

## Direction

The separate WRK-AGG, CDX-MAX and CDX2-WD workstreams are discontinued by owner direction. Do not continue their archive-recovery loops or create replacement workers.

Proceed with the existing CDX role. Treat the absence of an original five-fold aggregate and an installed production fold/cleanup service as a prospective engineering design problem, not as evidence that those historical artifacts existed.

Do not state that historical records existed or did not exist unless the available evidence establishes that. Do not fabricate historical aggregates, deployment identities or receipts.

## Workstream A — prospective bounded resource admission

Design a new candidate resource-admission contract that does not depend on a missing historical aggregate.

1. Reuse the accepted source/tooling pins, source-bound width/count relationships, existing serializer/copy/lifecycle/Q32 evidence and the existing sizing-only validator.
2. Define a finite, explicit admission envelope across every resource-relevant input dimension: trajectory cycles, support rows/encoded widths/occurrences, artifact residuals, package/upstream/stage inputs, per-phase disk coexistence, memory and elapsed time.
3. Derive internally consistent limits by reverse-budgeting the declared 4-vCPU / 12,288-MiB guest / 32-GiB output candidate with explicit host and filesystem reserve. Do not choose arbitrary caps merely to make tests pass. Document every formula, source binding and reserve.
4. Implement fail-closed admission before any protected stage or scientific computation. If any input exceeds a cap, reject before execution with a durable non-success receipt. Never truncate, sample, clip, pool across folds, or silently change the scientific inputs.
5. The envelope is a prospective engineering guarantee for inputs within its declared caps. It is NOT a historical five-fold measurement, empirical maximum, or proof that the original five folds fit. Label it accordingly.
6. Build a deterministic generated-only fixture exactly at every cap and exercise the real nonprotected serialization, inventory, copy, seal/rebuild and cleanup paths. Capture phase-resolved allocated/logical/free bytes, simultaneous memory peaks, CPU, elapsed time, process/cgroup identities and receipts on a single monotonic timeline.
7. Test just-over-cap rejection, disk/memory/time failure, cleanup, no retry, no automatic expansion and subsequent recovery. Do not access protected payloads or outcomes.
8. Keep the 12-GiB/32-GiB tuple unaccepted unless measured bounds plus reserve satisfy ENG's stated criteria. If not, propose a defensible revised tuple and repeat only generated-only tests.
9. Publish a machine-readable policy, schema, verifier, tests, generated fixture, raw receipts, source manifest and report.

## Workstream B — candidate production watchdog deployment bundle

Reuse the existing reviewed candidate source; do not create a new watchdog implementation unless a defect is demonstrated.

Candidate base: `plnr/fd001-v2-watchdog-dispatcher-candidate` commit `70b0470460ea15b26091abb35d7c40b01662c2c6`.

Prepare a reproducible, rollback-capable deployment bundle for the intended host `rancher-server`, including:
- pinned dispatcher, common helper, cleanup helper and controller/source bundle;
- immutable source manifest with Git blob and SHA-256 identities;
- approved Python/runtime/dependency manifest and virtual-environment creation/verification;
- hash-bound policy file;
- root-owned source and state directory layout with restrictive ownership/modes;
- systemd fold and cleanup templates and effective-property validator;
- storage-pool/base-image prerequisites, explicitly marked unresolved until PLNR/ENG approve exact identities;
- installer in dry-run mode, non-startable installation mode, rollback script and post-install verification.

Do not invent the Python environment, controller manifest, storage pool, image path, base image digest or policy hash. The current host preflight reports no FD001 bundle, no libvirt storage pool and no approved image/storage path. Record each unresolved binding.

The existing 2,400-second generated-only WRK-02 staging qualification is reusable only for staging scope. It does not establish protected production acceptance.

## Sequencing and boundaries

- CDX may implement and test the prospective policy and deployment bundle in GitHub/CI and generated-only environments now.
- Do not install or activate production services until ENG has independently accepted the exact source/runtime/policy bundle and PLNR has approved the exact host/storage/image identities.
- If an installation is later authorized, initially install non-startable/disabled units only; validate systemd parsing, effective properties, ownership, rollback and a generated-only integration fixture.
- No protected guest, protected controller admission, SHIFT or TEST. No registry, custody release, protected payload, scientific outcome or V1 reuse.
- Do not reopen HOLD01–HOLD04.

## Deliverables

1. Prospective bounded resource-admission policy and schema.
2. Deterministic generated maximum-at-cap fixture and raw phase receipts.
3. Fail-closed admission and over-cap/cleanup tests.
4. Sizing report with exact resource/reserve calculation and honest conditional/accepted scope.
5. Reproducible watchdog deployment bundle, source/runtime manifest, dry-run installer, non-startable install path and rollback.
6. Exact unresolved host/storage/image/runtime dependencies.
7. Commit SHA, CI run IDs, evidence hashes and Issue #10 handoff.

Execute on this existing CDX branch. Do not create MAX-CDX or AGG-WORK replacements.