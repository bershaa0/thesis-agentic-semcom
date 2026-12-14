# ENG — FD001 Roadmap Step 3 PR #11/#12 technical review

## PR #11 — prior review disposition

PR #11 head `852467f205d00c0eefc4448b6c03fef1c40edbbf`, base `c8560ed6db06e3dc48cd68feabce23469cf8d025`.

The earlier review returned HOLD solely for the missing protected-root-to-outside symlink regression. Static inspection found no direct path-matching defect for the documented `open`-event scope. See the commit-bound review below for PR #12 closure.

## PR #12 — commit-bound technical acceptance

**Disposition: PASS for this bounded generated-only regression delta.**

Repository: `bershaa0/thesis-agentic-semcom`  
PR: #12 — https://github.com/bershaa0/thesis-agentic-semcom/pull/12  
Exact head: `70061bcadc158634a93cac164a799f497bf3994e`  
Exact base: `852467f205d00c0eefc4448b6c03fef1c40edbbf`  
Compare: 2 commits ahead, 0 behind, merge base exactly the requested base.  
PR state at review: open, unmerged, targets `plnr/fd001-v2-minimum-implementation`.

### Complete PR diff

Two files changed:
- `tests/test_s2_noninterference.py`: adds a synthetic regular file outside the temporary protected directory, creates a symlink inside the protected directory pointing to that outside file, and asserts `protected_open(protected / "outside-link", extra=(str(protected),)) is True`.
- `.github/workflows/plnr-v2-targeted-verification.yml`: adds the CDX regression branch to the push trigger and selects the correct diff-check base by branch. CDX pushes compare against `plnr/fd001-v2-minimum-implementation`; PLNR candidate pushes retain `cdx/fd001-v2-generated-integration`.

The first PR commit `8fb29b0f9298dbf6354b57cca8a355ad5d43c81b` is a direct child of the reviewed PR #11 head. It changes only the test file. The follow-up `70061bcadc158634a93cac164a799f497bf3994e` changes only the verification workflow. No production, scientific, authority, protected workflow or V1 source changed.

### Symlink assessment

The complementary assertion now exercises the other direction:
- outside alias resolving into protected root — existing regression retained;
- lexical path inside protected root resolving to an outside target — new regression added.

Together, these assertions test the independent real-path and lexical-path protections. Existing direct V1/V2 roots, component-boundary sibling rejection, broad S2 family prefix and ordinary generated path assertions remain unchanged.

The code's documented guard scope remains Python audit `open` events. It is not a general filesystem sandbox for directory enumeration or metadata operations; this PR does not claim to make it one.

### Exact Actions evidence reused

GitHub Actions run **49264850104**:
https://github.com/bershaa0/thesis-agentic-semcom/actions/runs/49264850104

- Event: push on `cdx/fd001-v2-symlink-regression`.
- Exact tested head: `70061bcadc158634a93cac164a799f497bf3994e`.
- PR association confirms base `852467f205d00c0eefc4448b6c03fef1c40edbbf`.
- Job `151567798316`: completed SUCCESS.
- Exact targeted regression: 1 collected, 1 passed in 2.08 seconds, 0 failed, 0 skipped.
- `python -m compileall -q src/thesis_lab tools tests`: exit 0.
- `git diff --check FETCH_HEAD HEAD`: exit 0; workflow fetched the PLNR base.
- All setup, checkout, dependency, test, compile, diff-check and post steps completed successfully.

This evidence is reused as requested. No tests were rerun.

### Verdict and boundary

**PASS — PR #12 closes the specific Step 3 regression gap at exact head `70061bcadc158634a93cac164a799f497bf3994e`.**

This PASS is limited to the reviewed test/workflow change and the exact generated-only CI evidence. It does not imply protected runtime isolation, V2 authority/adoption, custody acceptance, resource adequacy, deployment identity, external watchdog acceptance, registry approval, execution authorization or permission to merge.

PR #12 remains open and unmerged. PR #11 remains open and unmerged. No protected access, SentinelX, Q32 rerun, deployment, registry, SHIFT, TEST, V1 change or main merge occurred.

## Resource/watchdog work remains separate

The independent resource and watchdog assessment remains HOLD. Reuse the retained Q32 evidence; do not rerun it. The available Codex runner probe is explicitly insufficient for the required Architecture C maximum-envelope run. The actual external scheduler administrator remains unidentified in the nonprotected records. See `ENG_FD001_V2_resource_watchdog_update.md`.
