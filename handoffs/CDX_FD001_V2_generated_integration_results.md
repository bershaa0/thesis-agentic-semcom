# FD001 V2 generated integration verification

**Partial verification. Full focused suite NOT RUN. Operational HOLD.** No release, resource clearance or factual attestation.

Branch `cdx/fd001-v2-generated-integration` started at ENG `3befba3fc72e301143efcd0346bcc7fbfb19b39a`, including authority candidate `1b8a134f15fca6d809aafeec3d7104abf633cbc9`. Preserved the two subsequent assignment/workflow commits by fast-forward to `6d9d94b8f70a4cfe35666df1ee11082dbbf23de6`. Q32 `115e3f457c9ec5f92ac71a738c9c1febb62e6054` reused by reference only.

## Runner and results

Codex Cloud Linux x86_64, hostname `e986342cf4b4`, private repository worktree `/workspace/v2`, CPython 3.12.14, pytest 9.2.0, pluggy 1.7.0, NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0. Local development runner only. No host or physical qualification.

| Command | Exit | Observed |
|---|---:|---|
| Four-file pytest below, interim | 0 | 107 collected, 57 passed, 50 skipped |
| Same restricted pytest, final | 0 | 111 collected, 61 passed, 50 skipped, 0 failures, 9.93 s |
| compileall below | 0 | Completed all three trees |
| git diff --check | 0 | Clean |

Final passed/skipped by file in command order were 48/7, 8/23, 3/4 and 2/16. The exact command line was used with a temporary collection filter. The unfiltered run conflicts with the execution limits. Existing cases construct protected fixture packages, write SQLite journals, extract rows, fit models or generate scientific outputs, including through shared setup. The temporary filter excluded those cases before setup. No permanent skip markers or workflow edits. The publish commit uses [skip ci] because the push workflow launches the unfiltered suite.

## Exact reproduction for this revision

The existing runner supplied pytest under /tmp/pt. Temporary plugin SHA-256 `e001431ba5924f70120b42ae5b8447718446cc014f5a19a5bfc80563057e46a9`. From the isolated worktree use the following profile only on this reviewed revision.

```bash
cat >/tmp/v2_limits.py <<'PY'
import pytest
def pytest_collection_modifyitems(items):
    for item in items:
        name=item.name.split('[')[0]
        if name.startswith(('test_v2_', 'test_E03_', 'test_E04_', 'test_E05_')) or name in {
            'test_s2_guest_unit_retains_fixed_worker_and_output_rule','test_s2_runtime_refuses_partial_source_manifest',
            'test_F02_prepare_rejects_aliases_and_mode_before_lock','test_one_burn_even_interrupted',
            'test_changed_lock','test_namespace_and_early_test','test_no_pooled_rescue','test_deadline_tightening_only',
            'test_source_links_and_interrupted_claim'}:
            continue
        item.add_marker(pytest.mark.skip(reason='metadata only: journal, extraction, payload or scientific fixture'))
PY
export PATH=/tmp/pt/bin:$PATH PYTHONPATH=$PWD/src:/tmp/pt:/tmp PYTEST_PLUGINS=v2_limits PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
export PYTEST_ADDOPTS="-p no:cacheprovider" OMP_NUM_THREADS=1
pytest tests/test_s2_empirical_custody.py tests/test_s2_trusted.py tests/test_s2_controller.py tests/test_s2_protected_controller.py
python -m compileall src/thesis_lab tools tests
git diff --check
```

## Evidence and corrections

- **Authority.** Exercised official_lock with a synthetic in-memory decision provider and temporary source/runtime metadata. Positive V2 and negative missing, modified, stale predecessor, wrong attempt, V1 lock/schema and stale approval cases ran. The three ENG evidence fixtures previously had identical bytes. V2 now requires distinct purpose values (v1_disposition, exposure, resource_acceptance), integer attempt 2 and the same approved document digest in each committed record. Recomputed evidence commitments still reject wrong context and cross-purpose replay. Rebound V1 decisions are rejected even with a matching approval digest. Separate execution-decision validation rejects absent, foreign registry, stage, receipt or approval bindings. Re-reading immutable approvals remains possible. One-use enforcement is separate.
- **Evidence limits.** The fabricated references explicitly say SYNTHETIC ONLY. The provider replaces root-store I/O. Missing entries raise fixture KeyError. No root provenance, signatures, factual exposure, resource adequacy or independent human decisions were established. ENG and RES must review the added binding fields before adoption. No placeholder records installed. The historical lookup stub confers no approval. The existing physical adapter test mocks launch, telemetry and reconstruction and was excluded.
- **Separation.** Exercised temporary V1/V2 control and decision-store equality, ancestor, descendant and symlink rejection. Generated mode reserves decision stores as well as control namespaces. Added rejection of Linux mount targets at or below V2 roots. Mount substitution cases use injected metadata only. Both audit callbacks reject simulated string and byte open events for V1/V2 roots, descendants and normalized paths, while allowing temporary paths. No protected files were opened. Live mount layout and kernel enforcement remain unverified.
- **One use.** Real temporary exclusive custody markers reject repeated completion, interrupted callbacks and torn claims. The scope test uses the shared StageLedger consume and recovery logic with a synthetic PRED release, real temporary exclusive marker, fabricated journal view and intercepted append/quarantine. It checks interruption after marker creation, rejected retry, and requested quarantine. It does not demonstrate SQLite crash recovery or a protected stage execution.
- **TEST sequencing.** The earlier broad exception check allowed an absent test-custody key to pass. Supplied a fabricated release and required the specific missing SHIFT closure failure at both proposal and descriptor preparation gates. Both now check before opening the admission lock and retain checks inside the lock. Temporary file trees and bytes were identical before and after each rejection.
- **Resources.** Exercised actual preparation spec and descriptor metadata validation for generated SHIFT/TEST at 4 vCPU, 12288 MiB and 34359738368 bytes, and PRED/TUNE at 4 vCPU, 8192 MiB and 4294967296 bytes. Each accepted the limit and independently rejected one extra MiB, one extra byte and a fifth vCPU. Rebound descriptor digests prevent spurious rejection on identity alone. Checked rendered memory/currentMemory and vCPU XML, V2 lock tuple and synthetic worker MemTotal/peak at 12288 MiB and one byte over. No media or guest allocation was performed.

## Changed files

- src/thesis_lab/s2_trusted.py
- tools/prepare_s2_empirical_custody.py
- tools/s2_trusted_controller.py
- tools/run_s2_trusted_checks.py
- tests/test_s2_empirical_custody.py
- tests/test_s2_protected_controller.py
- handoffs/CDX_FD001_V2_generated_integration_results.md

Full-suite coverage, live custody provenance, durable journal recovery, physical resource sizing and external watchdog enforcement remain open. No V1, historical evidence, Q32, frozen science, PRED/TUNE artifacts, deployment, actual registry, data, ledger or main changes.
