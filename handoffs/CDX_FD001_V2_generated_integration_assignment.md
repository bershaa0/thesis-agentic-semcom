# CDX — FD001 V2 generated-only integration verification

**MANDATORY BRANCH:** `cdx/fd001-v2-generated-integration`  
**Starting commit:** `3befba3fc72e301143efcd0346bcc7fbfb19b39a`  
**ENG fixture/audit-guard work:** `3befba3fc72e301143efcd0346bcc7fbfb19b39a`  
**V2 authority candidate:** `1b8a134f15fca6d809aafeec3d7104abf633cbc9`  
**Q32 qualification (reuse only):** `115e3f457c9ec5f92ac71a738c9c1febb62e6054`

FAST MODE. Minimum workload. All checks must use synthetic metadata, fabricated fixtures, temporary directories and generated-only code.

## Required integration checks

1. Run the exact focused suite:
   `pytest tests/test_s2_empirical_custody.py tests/test_s2_trusted.py tests/test_s2_controller.py tests/test_s2_protected_controller.py`
2. Run:
   `python -m compileall src/thesis_lab tools tests`
3. Verify V1 authority cannot authorize V2 and V2 namespace cannot alias or overlap V1 control/decision-store paths.
4. Verify positive V2 authority admission and fail-closed rejection for missing, stale, modified, wrong-attempt and replayed approval/attestation records.
5. Verify one-time claim/consume controls, interrupted-consumption behavior, and no retry of a consumed scope.
6. Verify TEST-before-SHIFT rejection and no TEST preparation side effects.
7. Verify both protected-open audit guards cover the V2 control path and V2 decision-store path.
8. Verify effective resource validation at boundaries: protected 12,288 MiB/32 GiB accepted, values above rejected; nonprotected 8,192 MiB/4 GiB ceiling remains unchanged.
9. Review all changed tests for false positives, mocked assertions presented as integration, or synthetic attestations that could be mistaken for real factual attestations.

## Candidate corrections

Make only directly necessary corrections on this branch. Do not modify V1, frozen science, accepted PRED/TUNE, original A1+B1 or Q32 evidence. Do not refactor broadly. Do not merge.

## Execution limits

No protected paths, protected payloads, real custody roots, signing keys, real registries, ledger mutation, extraction, deployment, physical guests, SHIFT, TEST or scientific outputs. Do not run any empirical workload. If the runner is unavailable or cannot access the private repository, record NOT RUN with the exact blocker; never report PASS from source inspection.

## Deliverable

Commit the bounded corrections and a handoff on this branch with exact commands, environment/runner identity, actual exit codes, test counts, compileall result, path-guard coverage, resource-boundary results, files changed and remaining blockers. PLNR will retrieve the branch head automatically; do not ask the researcher for a SHA.