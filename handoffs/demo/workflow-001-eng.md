# WORKFLOW_DEMO_001 — ENG independent verification

**Verdict: PASS — exact implementation commit reviewed and independently tested.**

## Identity and isolation

- Repository: `bershaa0/thesis-agentic-semcom`
- Reviewed CDX implementation: `f26b3a70390fe846b63c215cd860ef2bf55db652`
- CDX handoff: `789b1e21f7a8e3d956f1f67e5649773a56c3d785`
- ENG branch: `demo/workflow-001-eng`
- ENG branch was created directly from the CDX handoff commit above.
- ENG execution was performed in an isolated local temporary workspace using Python 3.13.5. No rancher-server access or execution occurred.
- CDX implementation and test files were not modified.

## Independent source review

The exact implementation and test files were fetched at the pinned implementation commit. The implementation uses only `argparse`, `hashlib`, `hmac` and `json`. The test uses only `subprocess`, `sys`, `unittest` and `pathlib`. An AST import audit compared all imports against `sys.stdlib_module_names`; no non-standard-library imports were found.

The implementation hashes the exact fixed byte string `b"workflow-demo-001:synthetic"`, compares the result with `hmac.compare_digest`, emits sorted JSON, and returns 0 for a match or 1 for a mismatch.

Independent SHA-256 calculation, with no trailing newline:
`f938520e52e7c9d710af7f4f14d4aff6aac692e03624561a607851f365aa6a02`

## Requested test execution

Command:

```sh
python3 -B -m unittest discover -s demo/workflow-001 -v
```

Actual result:

```text
test_incorrect_digest (test_digest_demo.DigestDemoTests.test_incorrect_digest) ... ok
test_pinned_digest (test_digest_demo.DigestDemoTests.test_pinned_digest) ... ok

----------------------------------------------------------------------
Ran 2 tests in 1.678s

OK
```

Exit code: **0**.

## Additional independent CLI verification

| Case | Exit | stderr | Output |
|---|---:|---|---|
| Correct/default digest | 0 | Empty | `verified: true` |
| Repeated correct digest | 0 | Empty | Byte-identical to first positive output |
| Incorrect 64-zero digest | 1 | Empty | `verified: false` |
| Repeated incorrect digest | 1 | Empty | Byte-identical to first negative output |

Both positive invocations returned the exact pinned digest. Both negative invocations returned the same computed digest with `verified=false`. Separate byte comparisons confirmed deterministic stdout for both cases and deterministic empty stderr.

## Evidence

See [ENG execution transcript](../../demo/workflow-001/eng-test-evidence.txt), committed on this branch. It records the exact source identities, Python version, command, full test output, exit codes, stdout/stderr checks, determinism comparisons, independent digest and dependency audit.

## Defects and limitations

No implementation defect was found within the requested scope. The implementation is standard-library-only and the requested unit tests and additional positive/negative CLI checks pass.

This PASS does not attest to PLNR's separate rancher-server execution; that operational receipt remains PLNR-owned and outstanding until PLNR executes it.

## ENG disposition to PLNR

**PASS** for the exact CDX implementation SHA `f26b3a70390fe846b63c215cd860ef2bf55db652`.

PLNR may proceed with its separately assigned server-side demonstration, retaining its own Python version, exact commit, stdout, stderr and exit code. Keep the demo isolated from FD001 and production.

No CDX files were changed by ENG.
