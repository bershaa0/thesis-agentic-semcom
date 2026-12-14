# PLNR — FD001 V2 workflow control and exact task routing

Date: 2026-12-14
Coordinator role: PLNR
Scope: Git/issue/PR reconciliation and authorized coordinator actions. No protected access, V1 mutation, deployment, registry, SHIFT, TEST or main merge.

## Why this control record exists

A GitHub issue or handoff file does not itself execute a role's work. Completion is recognized only when the named role publishes a commit-bound result on its assigned branch and the required independent reviewer records a verdict. The recent comments mixed a resource review, an external-watchdog HOLD and two separate code-review tracks. This record separates them and defines the next owner for each.

## Live branch and PR identities

| Workstream | Exact live ref | Latest commit | Parent / relationship | State |
|---|---|---|---|---|
| CDX source-bound technical closure | `cdx/fd001-v2-technical-closure` | `26a9441cbb4e1293a2d1f19b64ba45fb51401c89` | `e56937318770e52851effaa9173b3b36003237d0` | Deliverable published; independent ENG review pending |
| CDX symlink regression PR | `cdx/fd001-v2-symlink-regression` | `70061bcadc158634a93cac164a799f497bf3994e` | PR #12 targets PLNR branch at PR #11 head `852467f205d00c0eefc4448b6c03fef1c40edbbf` | Correction published; ENG review pending |
| PLNR minimum implementation PR | `plnr/fd001-v2-minimum-implementation` | `852467f205d00c0eefc4448b6c03fef1c40edbbf` | PR #11 base is CDX generated integration `c8560ed6db06e3dc48cd68feabce23469cf8d025` | PR #11 draft/open; prior Actions run `49258268312` succeeded on exact head |
| ENG resource adequacy | `eng/fd001-v2-resource-adequacy` | `54ac50a8243a00d40b8d7cd74193d09b4e50f24a` | Parent `0cca5934453f5afdd38e5303e66386128f349e77` | Conditional/HOLD; newest CDX review assignment not yet answered |
| PLNR roadmap | `plnr/fd001-v2-roadmap-reconciliation` | `07a6ecdea5889850d0e0ac1936b7d0f85aef6a15` | Parent `2b474ba7e5f0a8ab75b2055c53799a946abef3ca` | This control update advances it |
| RES custody reconciliation | `res/fd001-v2-attestation-reconciliation` | `6b0b3acf2363a47f2cb5c64e8c36e275e1ce3b1c` | Separate factual evidence lane | HOLD; not a CDX/ENG substitute |

PR #11 remains draft/open/unmerged. PR #12 is open, not merged, and has no submitted review. PR #12's head and the CDX technical-closure commit have no GitHub Actions workflow runs in the current repository records.

The branch `cdx/fd001-v2-source-bound-closure` is a redundant pointer at the old storage base `e56937318770e52851effaa9173b3b36003237d0`; it contains no closure commit. Do not use it as the CDX deliverable. The authoritative closure is `cdx/fd001-v2-technical-closure` at `26a9441cbb4e1293a2d1f19b64ba45fb51401c89`.

## Role task register

### CDX

**Task A — Issue #13, source-bound technical closure: delivered.**

- Exact result: `26a9441cbb4e1293a2d1f19b64ba45fb51401c89`.
- Parent: `e56937318770e52851effaa9173b3b36003237d0`.
- Eleven changed files; source pins, bounds schema/validator, watchdog schema, resource worksheet and technical report.
- The committed transcript records 18 generated-only checks passing. This is local evidence; no Actions run/check exists for the closure commit.
- CDX disposition: source-derived structural sizing and the bounded worker raw-overage check pass in their stated scopes. Reachable five-fold maxima, complete physical resource envelope and deployed watchdog remain HOLD/NOT VERIFIABLE. No authenticated bounds export or scheduler export was supplied.
- Next owner: ENG independently reviews the source-derived multiplicities, equations, worker correction and resource worksheet. PLNR reconciles after that review. Keep Issue #13 open pending review; do not promote the overall gate.

**Task B — PR #12, complementary symlink regression: code delivered; review pending.**

- Exact head: `70061bcadc158634a93cac164a799f497bf3994e`.
- PR #12 base: PR #11 candidate `852467f205d00c0eefc4448b6c03fef1c40edbbf`.
- The PR description records one targeted test passed in 1.54 s, compileall exit 0 and diff-check exit 0 on the preceding code commit `8fb29b0f9298dbf6354b57cca8a355ad5d43c81b`. The current PR head `70061bcadc158634a93cac164a799f497bf3994e` adds a workflow change after that test; it has no Actions run, so exact-head CI is not established.
- No PR #12 reviews/threads are recorded.
- Next owner: ENG reviews the exact PR #12 head and records PASS/HOLD. No merge until that independent verdict and PLNR reconciliation. Reuse PR #11's successful Actions run `49258268312` only for PR #11's exact head; do not imply it verifies PR #12.

### ENG

**Task A — independent review of CDX Issue #13 closure.**

- Assigned by Issue #10 comment `7711718578` at 19:45 UTC.
- Review exact CDX commit `26a9441cbb4e1293a2d1f19b64ba45fb51401c89`, parent `e56937318770e52851effaa9173b3b36003237d0`, including the report, resource worksheet, bounds schema/validator and `tools/run_s2_trusted.py`.
- Required result: source-proven versus externally attested bounds; multiplicity/phase/memory review; exact status of the worker correction; minimum authenticated five-fold aggregate metadata; qualified-runner measurement protocol; commit-bound PASS/HOLD.
- The current ENG branch head `54ac50a8243a00d40b8d7cd74193d09b4e50f24a` was committed at 17:06 UTC, before CDX's 19:12 UTC closure commit and before the 19:45 UTC assignment. It therefore cannot be treated as the response to this review request.
- Next owner: ENG must commit the review to its existing branch, forward-only, without resetting history.

**Task B — resource adequacy remains independently HOLD.**

The current ENG report `handoffs/ENG_FD001_V2_resource_adequacy.md` records source-level binding for 4 vCPU, 12,288 MiB guest RAM, 32 GiB output, one guest and an internal 1,800-second ceiling. It does not establish a universal five-fold storage maximum, co-timed worker/controller/QEMU/host memory maximum, current host reserve under workload or the external 2,400-second watchdog. Reuse Q32, lifecycle, opaque-copy and serializer evidence exactly within their recorded scopes. Do not rerun them or add peaks from separate jobs.

### PLNR

PLNR owns automatic branch-head retrieval, diff/evidence review, task routing, dependency tracking and the consolidated disposition. PLNR does not replace ENG's technical acceptance or RES's factual/scientific acceptance.

The latest PLNR commit `07a6ecdea5889850d0e0ac1936b7d0f85aef6a15` records the external watchdog investigation. Its deployed disposition is HOLD. The prior wording “moved to the next gate” must not be interpreted as resource-gate completion: watchdog is a separate unresolved evidence lane, not a reason to promote or skip HOLD 01.

A read-only host capability/state/notification check in this PLNR session found `rancher-server` online, no running notifications/jobs, no declared local API, no writable file-operations paths and no upstream scheduler inspect/cancel action among the exposed host-agent operations. This is only an access-boundary check; it does not prove that no upstream API exists. No host command, scheduler mutation, service operation, cancellation or workload was run. Do not repeat previous host scans. The actual scheduler owner/configuration and deadline-triggered cancellation receipt still require authenticated evidence from the external lane owner.

## Enforced workflow from this point

1. **ENG review queue:** review CDX technical closure commit `26a9441...` and PR #12 head `70061bc...` as two distinct subjects. Publish separate, commit-bound verdicts on the ENG branch. Do not rerun prior fixtures or Q32.
2. **ENG resource queue:** continue the resource-adequacy disposition using the already-retained evidence and the CDX worksheet. Keep HOLD if the authenticated maximum or co-timed physical evidence is absent.
3. **PLNR reconciliation:** after ENG publishes, fetch the branch head directly, verify the exact parent/diff/evidence, and update Issue #10, Issue #13, PR #12 and the roadmap. Never infer completion from an assignment comment.
4. **External watchdog lane:** remains HOLD until the actual scheduler owner provides authenticated lane identity, immutable effective config, dispatch-time 2,400-second enforcement, concurrency 1, retries 0, no preempting parent deadline, scope-cancel authority and same-lane deadline-triggered full-reaping evidence. No local timer or SentinelX agent property substitutes.
5. **RES lane:** factual custody/exposure attestations and scientific concurrence remain independently HOLD. Researcher adoption and V2 lock are separate later gates.
6. No merge to main, V1 change, protected access, deployment, registry, custody release, SHIFT or TEST.

## Current decision

**Overall FD001 V2: HOLD.** CDX has delivered the source-bound technical package. ENG's new independent review is the immediate next repository action. PR #12 separately awaits ENG review. Resource adequacy, deployed watchdog, RES factual/scientific clearance and later adoption/lock remain distinct gates. No status is promoted by this coordination record.
