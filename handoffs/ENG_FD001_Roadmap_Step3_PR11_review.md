# ENG — Roadmap Step 3 review: PR #11 protected-root guard

**Commit-bound disposition: HOLD**  
Repository: `bershaa0/thesis-agentic-semcom`  
PR: #11  
Reviewed head: `852467f205d00c0eefc4448b6c03fef1c40edbbf`  
Base: `cdx/fd001-v2-generated-integration`  
Base SHA: `c8560ed6db06e3dc48cd68feabce23469cf8d025`

## Scope and exact diff

GitHub compare confirms seven commits ahead, zero behind, and four changed files (158 additions, 7 deletions):
- `.github/workflows/plnr-v2-targeted-verification.yml`
- `handoffs/PLNR_FD001_V2_minimum_implementation.md`
- `tests/test_s2_noninterference.py`
- `tools/run_s2_trusted_checks.py`

The implementation delta is confined to the generated-only S2 audit runner's path guard and its test. No production protected workflow, authority, lock, custody, scientific or V1 source is changed by this PR.

## Static implementation assessment

Reviewed exact source blobs at the requested head:
- `tools/run_s2_trusted_checks.py`: `96744dce199253f60a78c71e35d7a39dfe8aa8f0`
- `tests/test_s2_noninterference.py`: `8616d8439be6a18e91247f4162278d4a0e406dd4`
- workflow: `efc560ca268a8b4b3ebfc16d82e7e2979da45a66`

Findings:
1. V1 decision root `/etc/thesis-s2-protected` and V2 decision root `/etc/thesis-s2-protected-v2` are explicitly enumerated.
2. Exact roots use `Path` component ancestry: the root itself and descendants are guarded; similarly prefixed siblings such as `/etc/thesis-s2-protected-v2-shadow` are not accidentally included.
3. Both `os.path.abspath(raw)` (lexical normalized spelling) and `os.path.realpath(raw)` (resolved target) are checked. For open events, this correctly rejects:
   - direct paths in a protected root;
   - a symlink outside the root resolving into the root (real-path branch);
   - a path lexically inside the root whose final component or descendant is a symlink out (lexical branch).
4. The broad prefix `/home/iot/thesis-s2-c-` remains intentionally broad for the S2 control/stage family. It will also exclude names that merely share that prefix; this is an explicit family policy, not an exact component-boundary rule.
5. `_within` does not classify an ancestor directory (for example `/etc`) as protected; it protects the exact root and descendants. That is a reasonable boundary for a path-open guard. The audit hook is specifically attached to `open` events; it is not a general denial of directory metadata operations such as `os.listdir`/stat. If the intended security contract includes preventing directory enumeration/metadata access, that broader contract needs separate event coverage and tests; this PR's implementation/documentation should not imply it blocks every filesystem operation.

No direct path-matching logic defect was identified for the documented open-event scope.

## Material regression gap

The new regression test covers the outside-to-protected symlink direction using an extra synthetic root. It does **not** cover the complementary protected-root-to-outside symlink direction.

This is a material test-coverage gap because the implementation explicitly claims protection in both directions and the two checks are independent:
- resolved real path is what catches outside alias -> protected;
- normalized lexical path is what catches protected path -> outside alias.

A future change that drops the lexical candidate could still pass the existing symlink test.

### Minimum correction

Extend the same generated-only test using its existing synthetic `protected` directory:
1. Create a normal file outside that directory.
2. Create a symlink *inside* the synthetic protected directory pointing to that outside file.
3. Assert `protected_open(protected / "outside-link", extra=(str(protected),))` is true.

No real protected path, filesystem permission, deployment, host or scientific operation is needed. Retain the current outside-to-protected assertion. The correction need not change production code if the implementation remains unchanged.

## Exact CI evidence

GitHub Actions run `49258268312` is tied to the exact requested head `852467f205d00c0eefc4448b6c03fef1c40edbbf`, and the PR association reports the requested base SHA. The job and all steps concluded SUCCESS:
- targeted generated-only regression step: success;
- compileall step: success;
- diff-check step: success.

The handoff records one targeted test passed, compileall passed, and diff check passed. I did not repeat the Step 2 tests; this review makes no claim of an independent test execution.

## Verdict

**HOLD — PR #11 is not yet accepted for Step 3.** The current code's lexical/real-path logic appears correct for open events, but the missing reverse-direction symlink regression is material and cheap to close. Add the single complementary assertion, run only the changed targeted regression plus compileall and diff-check on the new exact head, then request a new commit-bound ENG verdict.

This is a bounded implementation review only. It is not V2 authority/adoption, custody, resource, watchdog, deployment, SHIFT, TEST or merge approval. No protected access or V1 change occurred.
