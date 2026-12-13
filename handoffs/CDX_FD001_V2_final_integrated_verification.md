# FD001 V2 final generated integration

**CDX disposition — conditional pass for the verified metadata interfaces. Overall HOLD.** No operational acceptance or authorization. Branch `cdx/fd001-v2-generated-integration`, parent `8bf9aad3c809e48733ccdfd74b78d3e9782a2194`. The commit introducing this handoff is the reviewed delta. Use `git log -1 --format=%H -- handoffs/CDX_FD001_V2_final_integrated_verification.md` at delivery.

## Evidence and minimum delta

Preserved [the baseline transcript](CDX_FD001_V2_generated_integration_results.md) unchanged. Its filtered four-file run collected 111, passed 61, skipped 50 and failed zero. Exit 0 for pytest, compileall and diff check. The unfiltered suite was never run by CDX. No Q32 rerun. No previously unchanged case was selected.

Codex Cloud Linux x86_64, host e986342cf4b4, /workspace/v2, CPython 3.12.14, pytest 9.2.0, pluggy 1.7.0. Explicit node selection without the former collection filter. Actual commands follow.

```bash
export PATH=/tmp/pt/bin:$PATH PYTHONPATH=$PWD/src:/tmp/pt PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 OMP_NUM_THREADS=1
unset PYTEST_PLUGINS PYTEST_ADDOPTS
f=tests/test_s2_empirical_custody.py
pytest -p no:cacheprovider -v "$f"::test_final_review_commitments "$f"::test_final_review_subject "$f"::test_final_alias_audit "$f"::test_final_v2_exact_resources "$f"::test_final_single_guest "$f"::test_v2_namespace_and_test_before_shift_rejection "$f"::test_v2_rebound_attestation
python -m compileall src/thesis_lab tools tests
git diff --check
```

**9 collected, 9 passed, 0 skipped, 0 failed in 4.37 s, pytest exit 0.** Five new tests plus the four changed cases for pre-lock rejection and the three parameterized attestation interfaces. These are not nine additional independent baseline passes. Source changed, so compileall ran once and exited 0. Diff check exited 0. The publish commit uses [skip ci] because the existing push workflow launches the unfiltered four-file suite.

| Selected case | Observed |
|---|---|
| test_final_review_commitments | Valid fabricated lock admitted. Missing, stale, wrong-role, substituted, duplicated, cross-purpose and non-PASS review commitments rejected even with the outer digest rebound. Changed resource assessment rejected. |
| test_final_review_subject | Synthetic terminal subjects rejected after V1 schema, registry digest, lock digest, chain or ordered-result changes. Only the pure review validator ran. |
| test_final_alias_audit | Both callbacks rejected temporary symlink aliases including byte paths with parent traversal. Ordinary sibling accepted. |
| test_final_v2_exact_resources | Exact V2 spec and descriptor accepted. Independent under-allocation denied in spec, descriptor and telemetry admission. |
| test_final_single_guest | Rejected zero, boolean and multiple guests and fifth vCPU. Checked common lock path without opening it and detection of a synthetic active thesis guest. |
| test_v2_namespace_and_test_before_shift_rejection | Both synthetic proposal and prepare gates rejected absent SHIFT closure before lock, filesystem or umask mutation. |
| test_v2_rebound_attestation × 3 | V1 disposition, exposure and resource evidence refused integer attempt 1, float 2.0, wrong document, purpose, reviewer and status despite recomputed commitments. |

## Authority and ordering review

Fixed predecessor FAILED status, V1 registry and lock, supplement, attempt 2, exact document, no adaptation, no third attempt and distinct accountable roles remain mandatory. The prior candidate could accept names without individual acceptance references. Terminal review used literal role labels. The following candidate interface changes require independent ENG and RES review.

- Each of v1_disposition, exposure and resource_acceptance retains ACCEPTED status and now carries a reviews object with exactly eng and res. Each review contains name matching the named decision, status PASS, subject and reference. The reference is a lowercase SHA-256 commitment to independent evidence. Six distinct references are required across the three prerequisite records. Resource evidence additionally binds resource_policy to the canonical resources digest.
- For each role, subject is identity((role, (predecessor, body))). Body excludes reviews. Predecessor is the ordered tuple of previous_lock, previous_registry, previous_status and supplement_candidate. The complete evidence including reviews remains hashed by replacement authority, which the lock and researcher decision bind.
- Terminal schema s2-c-empirical-shift-acceptance-v2 replaces literal ENG/RES with reviews from the lock decision principals. Subject is identity((role, body)) over schema, registry, prereg, freeze, chain and ordered result hashes. Terminal references must differ from each other. The terminal gate still requires the all-five chain, claims, witnesses and passing disposition. Only fabricated digest inputs exercised the review predicate. The adjusted full mocked adapter fixture remained excluded.
- Reused baseline missing/modified approval, V1 replay, wrong stage/registry/evidence/receipt and stale-document checks. Execution approval remains separate from custody. Readable records are not single-use tokens. The role claim is burned by exclusive create before work. The execution marker is persisted before consume append. An interrupted or existing marker prevents reuse and uncertain scopes request quarantine. Prior evidence used temporary markers, a fabricated PRED journal view and intercepted append/quarantine. No new ledger, registry or recovery was exercised. Durable restart and malicious replacement of trusted records are outside this proof.
- Root provenance, reviewer identities, existence and factual content of the referenced documents and signatures require independent verification. Recomputing commitments is not human approval. No decision records were installed.

## Isolation and resources

Reused V1/V2 control and decision-store equality, ancestor, descendant, symlink, simulated mount and direct string/byte audit cases. Both audit callbacks now also check realpath using the uncollapsed spelling to block symlink traversal. No live protected paths were probed. Python audit hooks do not establish kernel isolation or protection from filesystem races.

V2 preparation, descriptor and worker evidence now require exactly 4 vCPU, 12288 MiB and 34359738368 output bytes. The locked tuple also requires one guest. Retained upper-bound, XML and worker peak tests cover the ceilings. Reported guest MemTotal can be below the configured size. Generated fixtures and nonprotected PRED/TUNE ceilings remain unchanged. V2 stages share a control lock and check active thesis domains before consume and launch. The synthetic domain listing is not live concurrency or external runner proof.

## Reconciliation of all 50 exclusions

| Original file | Skips | Reason retained |
|---|---:|---|
| test_s2_empirical_custody.py | 7 | Two extraction/routing cases and five prepared-fixture cases that extract and propose records, including mocked dispatch. |
| test_s2_trusted.py | 23 | Seven stage journal/seal cases including fitting, four E01/E02 historical journal fixtures and twelve E06 prior-release journal variants. |
| test_s2_controller.py | 4 | Two preconsume journal setups, worker harvest and combined controller fitting/dispatch. |
| test_s2_protected_controller.py | 16 | Five stage cases and eleven telemetry methods whose shared setup constructs protected fixture packages. Some bodies also launch simulated batches, write journals or compute science. |

No excluded node was activated. The new metadata tests address narrower predicates only. Full-suite status remains NOT RUN.

## Changed files and independent handoff

- src/thesis_lab/s2_trusted.py
- tools/s2_trusted_controller.py
- tools/prepare_s2_empirical_custody.py
- tools/run_s2_trusted_checks.py
- tests/test_s2_empirical_custody.py
- handoffs/CDX_FD001_V2_final_integrated_verification.md

ENG b07f3da064f114f8b09da0388d09088e7c3a1ced reviewed the prior CDX head. Its conditional source-level pass does not cover this delta. ENG should confirm exact resource-policy and role-reference bindings and assess physical allocation, simultaneous storage and host memory peaks, and independent 2400-second sequential watchdog with no retries. RES e113bf22df28d96309f67bdc59ef7475d8d2ce15 retains factual HOLD. RES should confirm review subjects, purpose separation, predecessor and terminal bindings, and independently reconcile actual exposure and custody evidence. Neither sign-off is inferred. Coordinate through private issue #10.

No protected access, extraction, deployment, registry creation, stage execution, scientific output, V1 change or merge.
