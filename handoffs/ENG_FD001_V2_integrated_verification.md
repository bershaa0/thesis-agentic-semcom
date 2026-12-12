# ENG — V2 integrated verification and resource disposition

## Verdict: HOLD — not integrated-test accepted or resource-cleared

Reviewed baseline 263c95906f433dc5251e1382ef4e5acfb992d1fb, V2 authority implementation 1b8a134f15fca6d809aafeec3d7104abf633cbc9, resource candidate b0862abb74f3276a0633d2a9385bfc3443647ca3, Q32 acceptance 115e3f457c9ec5f92ac71a738c9c1febb62e6054.

### Authority findings

- V2 uses fixed control namespace `/home/iot/thesis-s2-c-protected-v2`; empirical namespace admission rejects any other control/root and checks paired stage/media paths for resolved-path aliases.
- Root decision store is separately fixed at `/etc/thesis-s2-protected-v2`. `attested()` requires root-owned, non-group/other-writable directory and regular single-link files, rejects symlinks and refuses execution as UID 0.
- Replacement authority requires schema `s2-c-replacement-authority-v2`, APPROVED, attempt exactly 2, prior V1 status FAILED, exact historical V1 lock and registry, exact supplement candidate, exact PREREG document and distinct researcher/ENG/RES names; V3 and adaptation flags must be false. It binds three separately attested accepted prerequisite records by hash and identity.
- V2 lock has distinct schema `s2-c-empirical-prereg-v2`, binds replacement authority identity, freeze, source/runtime/settings, historical PRED/TUNE closure, role commitments, resource policy and technical/scientific contracts. Lock decision has v2 schema and exact draft/document bindings.
- TEST custody is chained through `accepted_empirical_shift()`; it requires a complete all-five SHIFT closure and exact independent ENG/RES acceptance before TEST custody release. The controller also keeps empirical protected stages physical-only.
- Generated namespace admission reserves both V1 and V2 empirical roots. V1 control/decision stores are not directly written by the V2 functions inspected.

### Material unresolved authority/test gaps

1. The existing fabricated custody fixture is still V1-shaped: `tests/test_s2_empirical_custody.py` constructs `s2-c-empirical-prereg-v1`, `s2-c-lock-decision-v1`, 8192 MiB/4 GiB resources, and monkeypatches a legacy decision-store map. It does not exercise the new replacement authority, V2 decision records, V2 resource tuple or V2 lock digest chain.
2. The same test's protected-open audit guard covers `/etc/thesis-s2-protected/` but not the new `/etc/thesis-s2-protected-v2/`. Extend the guard to both exact prefixes and the V2 control path. This is a test-guard gap, not evidence of an actual protected open.
3. `tools/run_s2_trusted_checks.py` also has a path guard that lists `/home/iot/thesis-s2-c-` and S1 empirical paths, but does not explicitly include `/etc/thesis-s2-protected-v2/`; the unit-test audit guard is the direct omission. Add V2 decision-store protection to both test guards.
4. Root ownership and mode semantics of the live decision store cannot be established by the current synthetic fixture. Unit tests should inject a temporary store and mock only OS ownership observations; a separate source-level predicate suite must cover symlink, wrong owner, writable mode, multi-link file, stale and modified record rejection. No live store access is authorized.
5. The reviewed implementation commit changes only `src/thesis_lab/s2_trusted.py`; its preparation note explicitly states no tests, compile, or complete call-site audit were performed. This assignment has not run tests or compilation either.

### Minimum test correction

Update only `tests/test_s2_empirical_custody.py` fixture and focused cases to use V2 schemas and synthetic commitments for `replacement.json`, `v1-disposition.json`, `exposure-attestations.json`, `resource-acceptance.json`, `prereg.json`, `lock-decision.json`, `PREREG.md`, and 12288 MiB / 32 GiB resources. Preserve fake-only inputs and monkeypatch historical closure. Add positive exact-V2 admission plus negative cases for missing, modified, stale, V1-schema, wrong-attempt, wrong-prior-registry/lock, duplicate reviewer identities, bad prerequisite hashes, and replayed scope claims. Extend both audit guards to V2 control and decision-store prefixes. Add explicit TEST-before-SHIFT rejection and generated-namespace overlap cases. Do not create registry, media, custody receipt, or live decision records.

### Resource disposition

The candidate enforces 4 vCPU, 12288 MiB guest RAM, 32 GiB output, one guest and <=1800 seconds in the V2 lock. Controller descriptor creation and checking use a 12288 MiB protected-stage ceiling; nonprotected stages retain 8192 MiB. The sequential 2400-second per-fold outer watchdog is an orchestration requirement and is not enforced by the inspected guest controller code; verify it in the external runner before clearance.

Q32 is valid storage evidence only: 32 GiB output, 4.916 GB scientific bytes, 28.585 GB free after execution, worker RSS 7.995 GB, cgroup peak 8.026 GB, zero OOM, 574.43 seconds. It does not establish a full empirical upper bound for worker memory, simultaneous controller reconstruction, artifact serialization, extraction temporaries or host memory. The current host headroom check only requires available host RAM >= guest allocation; it does not reserve additional memory for QEMU/controller/harvest overhead. Thus 12 GiB is a plausible candidate, not demonstrated sufficient capacity. Keep resource clearance HOLD pending admissible development-derived upper bounds and a host headroom rule covering guest plus controller/host overhead. Do not claim empirical adequacy from Q32.

### Exact next bounded work

- Modify only the two audit guards and the V2 fixture/test cases listed above.
- Run focused `pytest tests/test_s2_empirical_custody.py tests/test_s2_trusted.py tests/test_s2_controller.py tests/test_s2_protected_controller.py` and `python -m compileall src/thesis_lab tools tests` in an authorized nonprotected development environment. No protected paths, data, registry or host.
- Verify source callsites for V2 lock, custody and TEST prerequisite; test V1 fail-closed and unchanged V1 control/decision-store bytes using synthetic fixtures only.
- Separately document resource bound and enforce outer watchdog per fold before any researcher execution approval.

### Work actually performed

Read-only GitHub source review only. No files modified, tests run, compile, server/SentinelX access, protected access, extraction, registry creation, deployment, physical execution, or TEST preparation. No empirical resource sufficiency or integrated acceptance is claimed.
