# FD001 V2 watchdog candidate — Round33 correction and focused CI receipt

**Disposition:** D32-01 and D32-02 source corrections committed; focused candidate suite and compile check PASS. Independent ENG review is pending. This is generated candidate qualification only, not deployed scheduler acceptance.

## Existing candidate branch

`plnr/fd001-v2-watchdog-dispatcher-candidate`

Final commit: `56bf3fbaceee547669694ebdf7b9f84061a6088b`.

## Corrections

1. **D32-01 — request JSON newline:** `tools/s2_watchdog_submit.py` now appends an actual LF byte. New test invokes `submit.main()`, captures the created request, and feeds the emitted bytes through the real `s2_watchdog_common.read_request()`.
2. **D32-02 — cleanup receipt digest:** `tools/s2_watchdog_common.py` now provides canonical `state_bytes()`; `state_write()` persists those exact bytes. `tools/s2_watchdog_cleanup.py` hashes `digest(state_bytes(receipt))`. New test writes the receipt using `state_write()`, recomputes SHA-256 from the exact persisted file bytes and compares it with the lease digest.
3. **Runner guard identity:** the separate hyphenated runner-guard branch `plnr/fd001-v2-watchdog-runner-candidate` remains excluded from integration. The selected dispatcher candidate's own controller guard binds the actual `fd001-v2-fold@<request-id>.service` identity. No mismatched runner branch is merged.

## Focused CI

Workflow: `.github/workflows/fd001-v2-watchdog-candidate.yml`

Successful run: `49763923477`  
Commit: `56bf3fbaceee547669694ebdf7b9f84061a6088b`  
Job: `153305433734`  
Result: **success**  
- 14/14 focused watchdog candidate tests passed (12 retained candidate tests + 2 new Round33 regressions).
- Python 3.13 compile check passed for common, submitter, dispatcher, cleanup and focused test files.

Earlier failed workflow attempts were runner-harness issues only:
- `49763625145`: non-root test invocation failed an existing root-owned lock fixture; both new D32 tests passed.
- `49763709595`: 14 tests passed after running as root; compile step then hit root-owned `__pycache__` permissions. Final workflow runs both test and compile steps under sudo and passed.

No protected payload, V1 operation, host/scheduler mutation, deployment, SHIFT or TEST. No broad V2 integration suite or previous accepted qualification was rerun.

## Next acceptance

ENG must independently review the exact final source diff and successful run `49763923477`, then publish a narrow disposition on `eng/fd001-v2-resource-adequacy`. The two source defects are not declared accepted until that independent review is recorded. Deployed upstream watchdog HOLD remains separate.
