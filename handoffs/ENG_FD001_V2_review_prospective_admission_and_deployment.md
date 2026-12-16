# ENG — TH11x FD001 V2 — INDEPENDENT REVIEW OF PROSPECTIVE ADMISSION & DEPLOYMENT

Repository: `bershaa0/thesis-agentic-semcom`
Continue on existing branch: `eng/fd001-v2-resource-adequacy`
Input: CDX prospective resource-admission policy and watchdog deployment bundle.
Coordinator: PLNR. Governance counterpart: RES.

## Mission

Perform independent technical review of CDX's prospective alternative. Do not repeat closed HOLD reviews or relabel historical evidence.

## Review A — resource contract

Verify:
1. Every admitted input dimension has a finite explicit cap and exact source/schema binding.
2. The cap-selection method is derived from declared resource budgets, actual generated measurements and explicit reserves—not invented empirical fold maxima.
3. The admission guard runs before protected stage admission or scientific computation.
4. Over-cap inputs are rejected durably and safely; no truncation, clipping, sampling, pooling, retries or automatic expansion.
5. The generated fixture exercises the exact pinned nonprotected pipeline at every cap, with phase-resolved and simultaneous measurements.
6. Disk reserve >=20% at every required point; host/guest memory reserve and no-OOM conditions; all stages within the declared invocation cap; cleanup and recovery verified.
7. The result is described only as a prospective cap-based guarantee for inputs within bounds. It is not historical five-fold empirical evidence.
8. Decide whether the 12-GiB/32-GiB tuple is accepted, conditionally supported or rejected. Provide exact calculations and evidence references.

## Review B — watchdog deployment bundle

Independently verify the exact candidate commit `70b0470460ea15b26091abb35d7c40b01662c2c6` and CDX's bundle:
- dispatcher/common/cleanup source and dependency closure;
- source manifest, hashes and immutable revision;
- Python runtime and package lock;
- policy hash and owner/mode enforcement;
- systemd fold/cleanup unit properties;
- one global concurrency lock, zero retries, per-fold 2,400-second outer deadline, no shared 3,600-second parent;
- terminal receipt binding, process/cgroup cleanup and recovery;
- installer dry-run, non-startable mode and rollback;
- exact host, storage-pool, base-image and deployment identities.

Do not infer production acceptance from source or staging tests. Verify the actual installed configuration after separately approved installation.

## Review C — exact deployment sequencing

- Before installation: issue source/runtime/policy bundle acceptance and confirm host/storage/image identity is exact.
- After installation in non-startable mode: inspect actual file hashes, owners, modes, systemd effective properties and rollback.
- Generated-only integration: test dispatch, deadline, concurrency, cleanup, durable receipts and recovery without protected controller admission.
- No protected guest, SHIFT or TEST.

## Decision format

Publish PASS / CONDITIONAL / NOT ACCEPTED separately for resource contract, candidate bundle, actual installed non-startable configuration and generated-only integration. Include commit SHAs, blob hashes, raw receipt hashes and remaining dependencies.

Do not issue final ENG technical/resource acceptance for PREREG until all adopted prerequisites are satisfied. Do not reopen HOLD01–HOLD04.