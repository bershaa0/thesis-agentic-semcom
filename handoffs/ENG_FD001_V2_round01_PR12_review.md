# ENG PR #12 exact-head review — Round 01

**PASS — bounded generated-only regression and workflow delta.** Base 852467f205d00c0eefc4448b6c03fef1c40edbbf; head 70061bcadc158634a93cac164a799f497bf3994e. PR open/unmerged. GitHub PR files API shows precisely tests/test_s2_noninterference.py (blob 257e7bb0cf3b83a0984d7417183b1155a085157a, five added lines) and .github/workflows/plnr-v2-targeted-verification.yml (blob 7566aa0a1d34a71b30eca93c295662aad58f83f9, six additions/one deletion).

Read exact test and tools/run_s2_trusted_checks.py protected_open. Both normalized absolute lexical path and resolved realpath are compared to guarded roots with component boundaries. Existing outside-to-inside alias assertion stays; added inside-to-outside link remains blocked by lexical spelling. Ordinary generated path and shadow sibling remain allowed. No real protected paths opened. The workflow adds isolated CDX branch push trigger, read-only contents permission, exact github.sha checkout, branch-selected diff base. This does not change production code or prove kernel-level isolation. Branch-named diff base is mutable; exact reviewed PR delta independently obtained from API, so no assertion that the CI fetched base SHA was immutable.

Actual GitHub Actions run 49264850104 (completed/success, exact head 70061bc...), job 151567798316 (success, exact head). Retrieved underlying job log, not PR description:
- 2026-12-14T10:26:07.3004868Z: 70061bcadc158634a93cac164a799f497bf3994e
- 10:26:36.8653978Z: python -m pytest -o addopts= -p no:cacheprovider -vv tests/test_s2_noninterference.py::test_generated_runner_guard_blocks_v2_authority_and_symlink_aliases
- 10:26:39.3352983Z: collected 1 item
- 10:26:39.4521243Z: test PASSED [100%]
- 10:26:39.4522684Z: 1 passed in 2.08s
- 10:26:39.6612457Z: python -m compileall -q src/thesis_lab tools tests; step success.
- 10:26:39.9738823Z: git diff --check FETCH_HEAD HEAD; fetched plnr/fd001-v2-minimum-implementation; step success.
No failure/skip reported in targeted test. The 1.54s test in PR description belongs to earlier 8fb29b0f9298dbf6354b57cca8a355ad5d43c81b, not current HEAD. No rerun.

No outstanding defect in reviewed two-file delta. PLNR may reconcile this narrow acceptance; no merge or protected runtime acceptance implied. No CDX implementation change by ENG.
