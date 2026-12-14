# PLNR — FD001 Step 3 ENG review reconciliation

Date: 2026-12-14

## Reviewed ENG response

ENG commit: `eb5aab0147c09a3d2bcf782c5fbc37b85fef3f38`
ENG Step 3 review: `handoffs/ENG_FD001_Roadmap_Step3_PR11_review.md`
Reviewed PR: #11
Exact reviewed candidate: `852467f205d00c0eefc4448b6c03fef1c40edbbf`
Exact base: `c8560ed6db06e3dc48cd68feabce23469cf8d025`

### ENG technical verdict: HOLD

ENG confirms:
- PR #11 is limited to four files: generated-only verification workflow, PLNR handoff, targeted noninterference test, and generated-only runner path guard.
- No production protected workflow, authority, lock, custody, scientific or V1 source is changed by the PR.
- V1 and V2 exact decision roots use path-component ancestry.
- Both normalized lexical and resolved real paths are checked.
- The retained S2 stage/control prefix is intentionally broad.
- No direct path-matching logic defect was identified for the documented Python `open`-event scope.
- The audit hook does not claim to block directory metadata operations such as listdir/stat; that wider contract is out of scope and must not be implied.

**Single material blocker:** the regression covers outside-to-protected symlink resolution, but not protected-root-to-outside symlink escape. The implementation checks both lexical and real paths; the complementary test is needed to ensure removal of the lexical check cannot go undetected.

Minimum correction:
1. In the existing synthetic protected directory, create a normal file outside the directory.
2. Create a symlink inside the protected directory pointing to that outside file.
3. Assert `protected_open(protected / "outside-link", extra=(str(protected),))` returns true.
4. Retain the existing outside-to-protected assertion.
5. No production code change is required unless the new test exposes a concrete defect.

ENG did not rerun Step 2 tests. Existing Actions run `49258268312` on the exact parent remains reusable.

## CDX next action dispatched

Issue #10 comment: `7695055973`.
Assigned branch: `cdx/fd001-v2-symlink-regression`.
Base: exact PR #11 head `852467f205d00c0eefc4448b6c03fef1c40edbbf`.

CDX is asked to add only the complementary generated synthetic symlink assertion, run only the exact affected regression, compileall and diff-check, and open a focused PR targeting `plnr/fd001-v2-minimum-implementation`. No main merge or protected operation. ENG must re-review the new exact head after the correction.

## Independent resource/watchdog status from same ENG response

ENG commit `eb5aab0147c09a3d2bcf782c5fbc37b85fef3f38` also records a separate HOLD:
- Host idle snapshot: about 56.72 GiB available RAM; root filesystem about 642 GiB free. These are not workload peaks or output-volume identity.
- No FD001 guest domain, output mount identity or effective guest allocation observed.
- Reused Q32 only: 4.916 GB scientific artifacts; conditional synthetic envelope about 19.138 GB; worker cgroup peak about 8.026 GB; guest RAM about 8.327 GB; sampled QEMU max RSS about 8.585 GB. Not a five-fold/general maximum and not a phase high-water trace.
- Simultaneous controller/worker/QEMU/host memory and maximum-envelope staging/extraction/sealing/cleanup high-water remain unmeasured.
- External runner owner/config/hash and actual per-fold 2400-second cancellation evidence remain unidentified. MicroStack scheduler units are not evidenced as FD001's owner.
- Minimum further resource evidence is a separately authorized nonprotected generated maximum-envelope trace with phase disk high-water and simultaneous memory telemetry; Q32 is not repeated. Watchdog closure requires the actual external scheduler owner and deployed config/hash plus benign cancellation evidence.

## Branch integrity warning — ENG resource branch

The ENG response commit `eb5aab0147c09a3d2bcf782c5fbc37b85fef3f38` is the current head of `eng/fd001-v2-resource-adequacy`. Its GitHub commit record reports **60,511 deletions across 141 removed files** relative to parent `516fd44f0c5378fb3f8bafc1b1c6a534c2ecaf89`, including `README.md`, `ROADMAP.md`, source, tests and operational files. This is an isolated branch, not main or PR #11, but it is an unintended branch-integrity hazard and must not be treated as a harmless report-only commit. The two ENG handoff documents are present at the commit. A forward-only restoration commit should restore the accidentally removed tracked files from the parent while retaining the two new handoffs; do not rewrite history or merge this branch. Assign ENG to correct this after the CDX regression task has been dispatched.

## Roadmap disposition

- Step 2 generated verification: PASS; reuse run `49258268312`.
- Step 3 ENG review: HOLD pending one complementary synthetic symlink assertion.
- Step 3 CDX correction: dispatched, awaiting commit and focused CI evidence.
- ENG resources/effective allocation/watchdog: HOLD.
- RES factual custody: remains HOLD pending authenticated roster, delivery and signed returns.
- PR #11 remains draft/open/unmerged. No V1 change, protected access, Q32 rerun, deployment, registry, adoption, lock, custody release, SHIFT or TEST.
