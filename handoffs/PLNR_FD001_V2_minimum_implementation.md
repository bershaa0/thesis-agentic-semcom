# PLNR — FD001 V2 minimum implementation correction

Base: `cdx/fd001-v2-generated-integration` at `c8560ed6db06e3dc48cd68feabce23469cf8d025`.
Working branch: `plnr/fd001-v2-minimum-implementation`.
Scope: isolated generated-only guard correction. No protected operations.

## Implemented

### 1. Close V2 authority-store omission in generated-only path guard

The CDX integrated candidate's `tools/run_s2_trusted_checks.py` protected path list included the V1 decision store `/etc/thesis-s2-protected` but omitted the V2 decision store `/etc/thesis-s2-protected-v2`. This meant the generated-only audit guard did not explicitly reject direct opens of the new V2 decision store.

Updated the guard to:
- include both V1 and V2 decision-store roots;
- retain the empirical source root and broad S2 control/stage prefix;
- check path-component boundaries for exact roots;
- check both the normalized lexical path and resolved real path, covering symlink aliases in either direction;
- accept bytes and path-like values consistently;
- retain an optional extra-root argument for isolated symlink tests.

### 2. Added a targeted regression test

Added `test_generated_runner_guard_blocks_v2_authority_and_symlink_aliases` to `tests/test_s2_noninterference.py`. It checks:
- V2 decision-store rejection;
- V2 stage-control rejection;
- V1 empirical source rejection;
- non-protected sibling path acceptance;
- ordinary generated path acceptance;
- symlink resolution into an extra protected root.

## Exact changes

- `tools/run_s2_trusted_checks.py`
- `tests/test_s2_noninterference.py`

Commits:
- `acf29b4869cfe6f92df2353af7827d4f69523b30` — guard correction.
- `eba8693af248b4c9b34316f1193164c807f44941` — regression test.
- `243859daa7984aaa335bcf5224ada8061f988cdb` — formatting cleanup.
- `e648022e982ea169b69211e37e27731cc50f4aad` — isolated verification workflow.
- `c9eb9b805b0aded7499ca22fc8fcd866efcfec7e` — corrected diff-check invocation.

## Verification status

**Actual generated-only CI result: PASS.**

Workflow: `PLNR V2 targeted generated verification`
Run: `49258037603`
Commit tested: `c9eb9b805b0aded7499ca22fc8fcd866efcfec7e`
Run URL: https://github.com/bershaa0/thesis-agentic-semcom/actions/runs/49258037603

Observed runner results:
- Dependency installation: PASS.
- Exact regression `tests/test_s2_noninterference.py::test_generated_runner_guard_blocks_v2_authority_and_symlink_aliases`: **1 passed in 1.48s**.
- `python -m compileall -q src/thesis_lab tools tests`: PASS (exit 0).
- `git diff --check FETCH_HEAD HEAD`: PASS (exit 0).
- Overall workflow/job/check-run conclusion: SUCCESS.

An initial run (`49257820344`) passed the targeted test and compileall but failed at the diff-check step. The workflow's comparison was corrected to compare the fetched base tree directly with HEAD. The subsequent complete run `49258037603` passed all steps. Both attempts remain in Actions history.

The workflow is isolated to this PLNR candidate branch, read-only (`contents: read`), Python 3.13, and runs no scientific or protected operations.

Disposition for this bounded code delta: **GENERATED REGRESSION PASS / COMPILEALL PASS / DIFF CHECK PASS**. This is not whole-project ENG/CDX acceptance, resource adequacy acceptance, RES custody acceptance, V2 adoption/lock, custody release, registry approval or execution authorization.
## Preserved boundaries

No production scientific algorithm, frozen configuration, resource tuple, Q32 evidence, V1 artifact, custody record or PREREG was changed. No protected paths were read by the implementation. No server, SentinelX, VM, service, registry, SHIFT or TEST operation occurred. No main-branch merge.

## Next bounded step

Open a draft review against `cdx/fd001-v2-generated-integration` for ENG/CDX review. The only required verification for this delta is the new targeted regression test plus compileall and diff check in the existing generated-only environment. Do not repeat Q32 or the full historical suite.
