# WORKFLOW_DEMO_001 — CDX handoff

Repository `bershaa0/thesis-agentic-semcom`, branch `demo/workflow-001-cdx`, implementation commit `f26b3a70390fe846b63c215cd860ef2bf55db652`.

From the repository root at that commit, run `python3 -B demo/workflow-001/digest_demo.py`.

Expected stdout is the single JSON line below. Expected stderr is empty and exit code is 0.

```json
{"demo_id": "WORKFLOW_DEMO_001", "sha256": "f938520e52e7c9d710af7f4f14d4aff6aac692e03624561a607851f365aa6a02", "verified": true}
```

With `--expected-sha256` set to an incorrect digest, the script returns the same computed digest with `"verified": false` and exits 1.

## Actual local result

Python 3.12.14 passed both tests in 0.068 s. Both cases checked exact stdout, empty stderr and the expected exit code. [Test transcript](../../demo/workflow-001/test-evidence.txt)

## Independent review and execution

- **ENG:** Pin the implementation commit above. Verify standard-library-only imports and run `python3 -B -m unittest discover -s demo/workflow-001 -v`. Return the exact SHA, observed results and verdict.
- **RES:** Confirm the only input is the invented literal `workflow-demo-001:synthetic`. Independently hash those exact bytes with no trailing newline. Check the pinned digest and deterministic output. Return the reviewed SHA, digest and verdict.
- **PLNR:** In an isolated checkout on rancher-server, verify the implementation commit above and run `python3 -B demo/workflow-001/digest_demo.py`. Retain the Python version, stdout, stderr and exit code in a receipt tied to that SHA. CDX ran only local verification.

Keep the demo isolated from FD001 and production.
