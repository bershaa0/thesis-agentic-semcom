# ENG — FD001 V2 Attempt02 final residual acceptance

Decision: **PRE-STAGING ACCEPTANCE ISSUED** for the exact CDX candidate `02534d74bfaf4458bf416ee113c9eac68024ca68` only. A02-B02 residual CLOSED. A02-B01 remains CLOSED. No outstanding pre-staging source-review blocker.

## Commit binding and carry-forward

- CDX residual: `02534d74bfaf4458bf416ee113c9eac68024ca68`.
- PLNR round 50 register: `5d3a49922f8b8829cd201f17d7bfe329148cf988`.
- ENG base pre-staging review: `8e40e11d2eb6adbb843f8eccbd1750f1253228fe`.
- ENG focused two-blocker review: `4160c3d56470b79a0ed5b8ed4a7fab506091e561`.

The earlier independent A02-B01 clearance (durable authenticated 12,991-member runtime) and all previously accepted checks are carried forward without repetition. The PLNR register correctly binds the exact residual candidate and previous ENG finding. Scope is only the initial-cgroup contradiction previously reproduced by ENG.

## Independent source and digest verification

Reviewed the commit diff and complete corrected dispatcher terminal path. The correction observes `absent(CGROUP)` once before reconciliation, stores `initial_cgroup_absent` in the durable terminal receipt, uses it for the bounded stop decision, and requires both initial absence and no `stop` key in `terminal_success`. A successful late cleanup or stop cannot overwrite an initial contradiction or return PASS; a stop with any exit code is disqualifying. The existing default-failure, final observations, and claim persistence remain intact.

Independently recomputed SHA-256 from the exact commit file contents and matched CDX evidence manifest for all four changed source/evidence members:

| File | SHA-256 |
| --- | --- |
| dispatch_fd001_attempt02.py | c684a0f616fb3eebf3543ecc0bfbc585c88d81c855d80b61ce52ac1ef1e4c753 |
| test_attempt02_terminal.py | f01b4f5c28b66909c8f2130026533249f43e31223833174fa812452f59768f7b |
| README.md (blocker evidence) | 7a0ba14b041c54cf51987611d36a36ad78615751dc5847d29866f3867ed32eb4 |
| residual-tests.txt | b485a54424c44792cf623d83062642d7bf73ac1713b81766ce68be7108e98d23 |

CDX recorded exactly three targeted pytest cases passing (3 in 0.18 s). Reviewed their actual fixture assertions. ENG independently reproduced the same three cases with the exact fetched dispatcher and claim module in isolated temporary directories using a separate Python 3.12 standard-library harness. Commands, manifest/lifecycle inputs, lane and host identity were mocked; actual temporary cgroup presence/absence, claim creation, terminal receipt persistence and duplicate-claim admission were exercised. Pytest was not installed in the ENG scratch interpreter, so the independent run is a separate harness, not a claim that ENG reran the CDX pytest suite.

| Case | Initial cgroup absent | Stop exit | Final cgroup absent | Dispatcher / receipt exit | Claim persisted; replay rejected |
| --- | --- | --- | --- | --- | --- |
| Coherent success | true | not invoked | true | 0 / 0 | yes |
| Initial cgroup present; stop succeeds | false | 0 | true | 1 / 1 | yes |
| Initial cgroup present; stop fails | false | 1 | true | 1 / 1 | yes |

All three independent cases PASS their expected behavior. Both negative cases retained otherwise coherent unit records, cleanup PASS, final cgroup absence, no media handles and lifecycle fixture; the initial contradiction remained decisive. Stop was called with the existing 20-second command deadline exactly once in each negative case. All cases persisted their fixture claim bound to the fixture manifest and rejected a second dispatcher admission. No real host claim was touched.

## Boundary and next gate

Source-level pre-staging acceptance is not staging authorization, launch release, physical qualification, or production acceptance. The actual deployment manifest and live resource measurements remain pending. Follow the existing PLNR staging authorization gate; after separately authorized staging, independently verify actual staged identities and execution lane, and obtain the new exact single-invocation launch authorization/release before physical execution. Attempt01's spent claim remains consumed and must not be retried.

No host staging, runtime rebuild, guest launch, physical invocation, protected data access, SHIFT, TEST, production activation, resource expansion or unrelated tests were performed. HOLD01–HOLD04 remain CLOSED.

