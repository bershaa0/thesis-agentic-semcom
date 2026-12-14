# PLNR — FD001 V2 minimum implementation update

Candidate branch: `plnr/fd001-v2-minimum-implementation`
Current candidate head: `852467f205d00c0eefc4448b6c03fef1c40edbbf`
Draft PR: [#11](https://github.com/bershaa0/thesis-agentic-semcom/pull/11), targeting `cdx/fd001-v2-generated-integration` at base `c8560ed6db06e3dc48cd68feabce23469cf8d025`.

## Bounded implementation

The generated-only audit runner now explicitly lists the V1 decision store `/etc/thesis-s2-protected` and V2 decision store `/etc/thesis-s2-protected-v2` as separate roots, applies path-component-aware containment to exact roots, and checks both normalized lexical and resolved real paths. The intentionally broad S2 stage/control family prefix is retained.

**Historical behavior qualification:** the CDX base used `startswith("/etc/thesis-s2-protected")`, which incidentally also matched the V2 path. The earlier guard therefore did not demonstrate a V2 read bypass. The candidate improvement is explicit V2 identity plus precise component boundaries, avoiding accidental overblocking of similarly prefixed shadow siblings.

Regression test: `tests/test_s2_noninterference.py::test_generated_runner_guard_blocks_v2_authority_and_symlink_aliases`. It covers V1/V2 path rejection, a safe shadow sibling, an ordinary generated path and an outside-to-protected symlink alias.

## Actual Step 2 verification

Latest successful GitHub Actions run: [49258268312](https://github.com/bershaa0/thesis-agentic-semcom/actions/runs/49258268312), exact tested head `852467f205d00c0eefc4448b6c03fef1c40edbbf`.

- Targeted regression: 1 passed in 2.22 seconds.
- `python -m compileall -q src/thesis_lab tools tests`: PASS, exit 0.
- `git diff --check FETCH_HEAD HEAD`: PASS, exit 0.
- Overall workflow/job/check-run: SUCCESS.

## Step 3 review state

PLNR completed a bounded static review and submitted COMMENT review ID `6328195082`, not an approval. Separate commit-bound ENG and CDX PASS/HOLD verdicts are requested in Issue #10 comment `7694550164`. No ENG/CDX review was present when PLNR inspected PR #11.

The implementation does not change `s2_trusted.py`, replacement authority, lock-decision fields, evidence digests, adoption or runtime authorization. The targeted test checks outside-to-protected symlink aliasing; ENG/CDX are asked to decide whether a complementary protected-root-to-outside symlink test is required.

Disposition: **Step 2 generated-only verification PASS; Step 3 ENG/CDX acceptance PENDING.** PR remains draft/open/unmerged.

No V1/science change, Q32 rerun, protected access, server access, deployment, registry, SHIFT, TEST, V2 adoption/lock, custody release or main merge. ENG resource/watchdog and RES factual custody remain independent HOLD gates.
