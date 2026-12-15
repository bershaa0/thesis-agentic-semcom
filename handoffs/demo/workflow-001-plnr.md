# WORKFLOW_DEMO_001 — PLNR server execution handoff

**Verdict: PASS — exact pinned CDX source executed on rancher-server.**

- Repository: `bershaa0/thesis-agentic-semcom`
- PLNR branch: `demo/workflow-001-plnr`
- Source implementation commit: `f26b3a70390fe846b63c215cd860ef2bf55db652`
- CDX handoff commit: `789b1e21f7a8e3d956f1f67e5649773a56c3d785`
- Host: `rancher-server`
- Python: `3.12.3`

## Execution and provenance

PLNR retrieved the exact implementation and test files from the authenticated GitHub integration at the pinned CDX implementation commit. On the host, PLNR independently recomputed and matched both Git blob IDs before execution:

- `digest_demo.py`: `884b7bb7d5dbd66a0c45c2909c13661d4b90e3b1`
- `test_digest_demo.py`: `a81263afbd1b1f087fe5bba69f7e16e4f6eaa6e7`

The files were executed from an isolated temporary directory, automatically removed after completion. A direct unauthenticated Git fetch was unavailable because the repository requires authentication; no credentials were requested or stored. The authenticated GitHub retrieval plus host-side Git blob verification preserves exact source identity.

## Actual results

- Unit tests: **2/2 passed**, exit 0.
- Positive CLI: exact expected JSON, empty stderr, exit 0.
- Negative CLI: `verified=false`, empty stderr, exit 1.
- Temporary workspace cleanup: automatic.
- No FD001/protected/production data, service changes, deployments or persistent host changes.

Full transcript: [`plnr-server-evidence.txt`](../../demo/workflow-001/plnr-server-evidence.txt).

## PLNR disposition

**PASS** for server execution of the exact CDX demo source. This completes PLNR's assigned execution stage for WORKFLOW_DEMO_001. It does not claim that RES has completed its independent review.

Next: retrieve and reconcile RES's independent validation. Once RES passes, PLNR can close the demo loop and report all four role handoffs together.
