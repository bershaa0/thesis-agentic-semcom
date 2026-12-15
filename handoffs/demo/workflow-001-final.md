# WORKFLOW_DEMO_001 — Final PLNR reconciliation

**Disposition: PASS — four-role synthetic workflow closed.**
Date: 2026-12-15

All four handoffs were retrieved from GitHub and reconciled against the same implementation commit `f26b3a70390fe846b63c215cd860ef2bf55db652`.

| Role | Handoff commit | Accepted result |
|---|---|---|
| CDX | 789b1e21f7a8e3d956f1f67e5649773a56c3d785 | Implementation and 2/2 developer tests |
| ENG | c6670af1c0a4a430862776c11204cbf872c5ee7e | Independent technical review and 2/2 tests |
| RES | fa9b48182057b2b99f1d13226261b25cd5b0f0d6 | Synthetic-only input, independent digest and six exact CLI checks |
| PLNR | 201d5a3702a95329fd39532f3150dd1849cef8a0 | Actual rancher-server execution, 2/2 tests and both CLI cases |

Shared source blob IDs: implementation 884b7bb7d5dbd66a0c45c2909c13661d4b90e3b1; tests a81263afbd1b1f087fe5bba69f7e16e4f6eaa6e7.
Shared SHA-256: f938520e52e7c9d710af7f4f14d4aff6aac692e03624561a607851f365aa6a02.

## Operational lessons

- GitHub is the durable handoff channel. PLNR retrieves commit-bound results instead of relying on chat completion claims.
- ENG and RES can review independently in parallel. In this demo PLNR executed the harmless synthetic test after ENG PASS while RES was outstanding; final closure waited for RES PASS. This is not authorization to bypass a protected execution gate.
- Direct server Git fetch failed for lack of repository credentials. PLNR instead transferred only the two pinned synthetic source files from authenticated GitHub retrieval and verified their Git blob IDs on the host. An initial wrapper blob-check attempt failed closed; corrected wrapper then passed. No server credentials or persistent checkout were installed.
- PLNR owns server execution and evidence publication. Agents do not need to duplicate that responsibility.
- User relayed prompts and completion notices; automatic inter-agent messaging or autonomous dispatch was not demonstrated.

No further demo tests needed. No main merge, protected execution, FD001 gate change, deployment or production change authorized by this disposition.

Next workflow: PLNR retrieves current FD001 state, assigns only missing work to the appropriate role(s), executes authorized server tasks itself, reconciles commit-bound results, and routes concrete defects back to the responsible role. Existing FD001 HOLDs require their own evidence and acceptance.
