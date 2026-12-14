# ENG — V2 integrated verification: bounded changes committed; acceptance HOLD

Repository: `bershaa0/thesis-agentic-semcom`  
Branch: `eng/fd001-v2-integrated-verification`  
Starting commit: `d0c90d5cafcb5d2b589453653a30f9645de00de4`  
V2 implementation: `1b8a134f15fca6d809aafeec3d7104abf633cbc9`

## Disposition

**HOLD — the V2 fixture and audit-guard corrections are committed, but integrated verification is not complete.** The focused pytest suite and compileall could not be executed in this session. No passing test result is claimed. Resource clearance and external watchdog verification remain HOLD.

## Bounded changes committed

1. `tests/test_s2_empirical_custody.py`
   - Replaced the legacy V1 registration fixture with fabricated V2 replacement authority and V2 lock-decision schemas.
   - Added synthetic root-attested prerequisite commitments for V1 disposition, exposure attestations and resource acceptance.
   - Updated the fixture resource tuple to 4 vCPU, 12288 MiB, 32 GiB output, one guest and 1800 seconds.
   - Added positive V2 lock admission and fail-closed cases for missing replacement authority, wrong attempt, stale V1 status/lock/registry/supplement bindings, altered document and reviewer identity, altered prerequisite evidence, V1 prereg schema replay, and replayed lock-decision document.
   - Added V1/V2 namespace separation and TEST-before-SHIFT closure rejection using fabricated temporary paths only.
   - Extended the protected-open audit guard to the V2 decision-store path and explicit V2 control path.

2. `tools/run_s2_trusted_checks.py`
   - Extended the generated-only protected-path guard to explicitly include `/etc/thesis-s2-protected-v2` and the V1 decision-store path. The existing `/home/iot/thesis-s2-c-` guard already covers the V2 control namespace.

3. This handoff.

No production implementation, V1 file, scientific evidence, frozen science, registry, protected data or deployment configuration was changed.

## Test execution — actual result

Requested focused command:

```bash
pytest tests/test_s2_empirical_custody.py tests/test_s2_trusted.py tests/test_s2_controller.py tests/test_s2_protected_controller.py
python -m compileall src/thesis_lab tools tests
```

**NOT RUN.** The local execution environment could not resolve `github.com`, so the repository could not be cloned for local execution. The connected SentinelX host inventory reported the enrolled `rancher-server` host offline (last connected 2026-12-12 17:04 UTC). No GitHub Actions workflow runs were returned for this commit. There is therefore no test or compile result to report. Static readback confirmed the committed fixture uses V2 schema strings, carries the required replacement/evidence records, includes the new test cases, and that both path guards contain the V2 decision-store path; this is not a substitute for execution.

## Authority and namespace assessment

Source review remains consistent with the earlier disposition:
- V2 authority is bound to the fixed V2 control and decision-store namespaces and the exact second replacement attempt.
- The V2 lock binds the replacement-authority digest and distinct researcher/ENG/RES identities.
- The synthetic fixture now exercises V2 schemas and prerequisite commitment integrity rather than constructing the old V1 lock.
- The V1 namespace remains rejected when presented as the V2 empirical control; generated protected mode is not interchangeable with empirical V2 mode.
- TEST custody checks the all-five SHIFT closure/acceptance before TEST can proceed. The new synthetic test supplies only a fabricated TEST release candidate and expects rejection because no SHIFT closure exists.
- These are source/test-fixture claims pending execution; do not treat them as independent integrated acceptance.

## Resource adequacy

**CONDITIONAL/HOLD — 4 vCPU / 12288 MiB / 32 GiB / one guest / 1800 seconds is still a candidate, not an empirically cleared configuration.**

Retained Q32 evidence records 4,916,844,824 scientific bytes, 28,584,865,792 bytes free after execution, 8,026,198,016-byte cgroup peak, 8,327,053,312-byte guest MemTotal and zero OOM events. This supports a storage stress observation and a measured worker envelope for that run. It does not bound peak memory for every development-derived worker, controller reconstruction, serialized artifact copies, extraction temporaries, harvest/sealing or host-side concurrency.

The retained development TUNE peak of 516,169,728 bytes is not representative of the protected recovery path. No admissible development-derived maximum was established for the complete simultaneous worker/controller/artifact/extraction footprint. The controller's existing host headroom check only compares available host RAM with the guest allocation; it does not reserve a demonstrated additional host-side allowance. Keep resource clearance on HOLD. Do not infer adequacy from Q32 alone or rerun Q32.

## External 2400-second per-fold watchdog

**NOT VERIFIED.** The retained resource-correction handoff states sequential jobs with a 2400-second outer watchdog per fold and no shared 3600-second deadline. That is a documented requirement, not evidence that the external runner currently enforces it. The watchdog is not present in the repository tree inspected for this assignment, no GitHub Actions workflow exists at the reviewed commit, and the SentinelX host was offline. Do not claim operational enforcement until the external runner configuration and per-fold timeout behavior are inspected on the online host.

## Restrictions respected

No protected access, extraction, registry creation, experiments, V2 TEST preparation, physical execution, deployment, SentinelX command execution or V1/science modification occurred. Only repository source/handoff readback and Git object/ref updates were performed.

## Required next disposition

1. Run the exact focused pytest suite and compileall on an available nonprotected development runner.
2. Resolve any failures before claiming V2 integrated verification PASS.
3. Verify the external sequential 2400-second per-fold watchdog on the actual runner.
4. Retain resource HOLD until admissible development-derived upper bounds and host/controller headroom are demonstrated.
5. Keep TEST, custody release, deployment and execution unauthorized pending independent ENG/RES and researcher gates.

**Final ENG disposition: preparation-test corrections committed; integrated verification HOLD; resource clearance HOLD; external watchdog NOT VERIFIED.**
