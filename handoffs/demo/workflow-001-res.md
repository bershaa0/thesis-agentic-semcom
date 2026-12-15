# WORKFLOW_DEMO_001 — RES independent validation

**Disposition: PASS (synthetic demo only)**  
**Date:** 2026-12-15  
**Implementation:** `f26b3a70390fe846b63c215cd860ef2bf55db652`  
**CDX handoff/base:** `789b1e21f7a8e3d956f1f67e5649773a56c3d785`  
**RES branch:** `demo/workflow-001-res`

## Identity and scope

Retrieved the exact implementation commit, CDX handoff and three demo files from GitHub. Comparison shows the handoff is one commit ahead, zero behind, adding only handoffs/demo/workflow-001-cdx.md. The following blobs match at both commits:

| File | Git blob |
|---|---|
| demo/workflow-001/digest_demo.py | 884b7bb7d5dbd66a0c45c2909c13661d4b90e3b1 |
| demo/workflow-001/test_digest_demo.py | a81263afbd1b1f087fe5bba69f7e16e4f6eaa6e7 |
| demo/workflow-001/test-evidence.txt | 9ff04718598e6015efdea904e6f92740622ff5aa |

CDX handoff blob: b82bd0c5c5004c120c2df883f08a19ffc03f98bf.

Source inspection: the only hashed input is the invented byte literal `b"workflow-demo-001:synthetic"`. The optional CLI argument is solely the comparison digest. Imports argparse, hashlib, hmac and json are standard-library only. No application-level file reads, network access, dataset loading, protected or scientific inputs, or production dependencies. Tests invoke only the sibling demo script and check exact stdout, stderr and exit code.

## Independent digest

Executed locally, independently of CDX:
```sh
printf %s 'workflow-demo-001:synthetic' | sha256sum
```
Also independently calculated with Python hashlib.sha256 on the literal bytes. Length: 27 bytes; no trailing newline. Both results:
```text
f938520e52e7c9d710af7f4f14d4aff6aac692e03624561a607851f365aa6a02
```
Exact match with the source constant, test expectation and CDX handoff.

## Actual independent local evidence

Decoded the GitHub base64 implementation into a temporary directory, independently recomputed its Git blob SHA-1 (including Git blob header) and asserted equality with 884b7bb7d5dbd66a0c45c2909c13661d4b90e3b1 before execution. Python 3.13.5; isolated local container, temporary working directory, python -I -B digest_demo.py. No repository checkout or server execution required.

Three default invocations each returned exit 0, empty stderr, and exact stdout (one trailing newline):
```json
{"demo_id": "WORKFLOW_DEMO_001", "sha256": "f938520e52e7c9d710af7f4f14d4aff6aac692e03624561a607851f365aa6a02", "verified": true}
```
Three invocations with --expected-sha256 followed by 64 zeros each returned exit 1, empty stderr, and exact stdout (one trailing newline):
```json
{"demo_id": "WORKFLOW_DEMO_001", "sha256": "f938520e52e7c9d710af7f4f14d4aff6aac692e03624561a607851f365aa6a02", "verified": false}
```
All six exact stdout/stderr/exit assertions passed. Within each case the output was byte-identical across repeats. The CDX transcript reports two passing tests under Python 3.12.14; its reported outcomes are consistent with the independently observed behavior. RES did not rerun the CDX unittest suite or independently authenticate the historical runner/timing; ENG owns its parallel review.

## Disposition and PLNR handoff

PASS: synthetic-only input, exact digest, deterministic output, mismatch rejection and evidence consistency. No discrepancies or remaining RES demo defects identified. Local verification does not establish rancher-server behavior. PLNR owns server execution; ENG review is independent and was not awaited. No CDX implementation modification, protected/scientific data access, FD001 action, deployment or main merge. This is a demo-only verdict and changes no existing project HOLD.

RES HANDOFF READY FOR PLNR.
