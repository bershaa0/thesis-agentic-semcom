# [ENG] Independent portable S0 execution and reserve-isolation final verification

Date: 2026-12-02
Exact reviewed code/test pin: 5fbc74a26fa0115cf00ff5a4d39a5453f460fc5f
Archive publication pin: 146e1b3ce977eea24087fbd0a29126b5aa0bc047
Previous reviewed pin: 6fcd1fe6796e4db907c9dae79e4a1a98469bae53
Previous ENG residual handoff: 808cc080024fbd520a32415778fb2836e98390ff.
Normative v0.3.0: 09f81a6b2ad320ec99b3a8c07246a579554eb4c7; contract 8f264c4944f6c8710f947867c9412a67dfae5761; RES traceability PASS cdbe6bd1380092dc5afe4054e8ded68b61b5e549. Existing synthetic-only authorization and explicit researcher portable-archive transfer permission apply.
VERDICT: PASS — independent synthetic compatibility reproduction successful. Archive integrity PASS, exact source/test identity PASS (32/32), all ten original findings CLOSED, R-01/M-01 reserve isolation and R-02 fairness CLOSED. B5 PASS recommendation; B2 synthetic logical PASS, operational UNVERIFIED. S0 closure RECOMMENDED pending explicit researcher approval. Empirical readiness INCONCLUSIVE. No empirical authorization. Python 3.13.5 with pinned dependencies reproduces the suite; identical Python 3.12.14 environment reproduction not performed.

## T1 Archive integrity — PASS

Archive source: handoffs/artifacts/S0_verification_5fbc74a.zip at 146e1b3ce977eea24087fbd0a29126b5aa0bc047. Git blob 628eaa1a5844d3b50f58ed941dce566a53720c1d. Archive publication commit is two commits ahead of exact code/test pin; comparison shows only correction report, state, ZIP and checksum added/changed. No source/test changes after the pin.
Direct URL transfer failed but authenticated GitHub fetch_file with base64 encoding returned the actual archive bytes. This supersedes the earlier ENG handoff's archive-unavailable finding on this same branch.
Independently decoded bytes: 90,807. Independently computed SHA-256: 0048dfba1a29c66d1273124c64aad5953a9cee016f7d514073feaf6b5a55391b; matches separate committed checksum. SHA-256 implementation self-tested against standard abc vector.
Before decompression, inspected complete central-directory entry list: 32 unique explicitly allowlisted regular files, Unix mode 100644, flags zero, DEFLATE method 8. No absolute/traversal paths, symlinks, directory escapes, duplicate paths, encrypted entries, unexpected file types or dataset files. Verified EOCD, central directory bounds, corresponding local header names, method, flags, declared sizes, CRC fields, nonoverlapping contiguous member offsets, no unaccounted local data or trailing archive bytes. Independently decompressed every member in memory with declared-size bounds and checked CRC32 of all 32; total uncompressed bytes 305,325. No disk extraction was performed in this connector runtime.
Independently fetched all corresponding pinned GitHub files as base64 byte content, decoded and compared byte-for-byte, not merely against CDX manifest. All 32/32 exact matches. Independently listed pinned src and tests directories: complete 17 source files and 11 test/fixture files included, plus pyproject, one synthetic configuration, audited runner and constraints. No default empirical config or data directory present. All 13 reported SHA-256 values match, plus canonical synthetic configuration digest independently recomputed in Python from the verified mapping: 143f0fb6fba0be43bf54a8d67f99ee17994b369e57367b3b8c8760298e60edbb. Initial connector batch exceeded tool-call limit after 16 comparisons; recovered with second batch against same archive SHA and verified all remaining 16. No unresolved integrity issue.

### Full independent archive member SHA-256 inventory

All rows exact byte matches to pinned GitHub files.
| Path | SHA-256 |
|---|---|
| configs/s0_synthetic_fixture.json | 1c90698e98990b18c85f679ee3dfb75df666b04710e159de241fb4ba88bf96d7 |
| handoffs/CDX_phase_2_correction_constraints.txt | 23f8081d312f48a36d69290bfc6ee7174e1b33e4d4c36b42c45af1c912838894 |
| pyproject.toml | d2ec77f850eb04ca4ee69fb0e9e6e41d0d33f485135f3ff851ac0e87cfd65ee2 |
| src/thesis_lab/__init__.py | 5f1440049fc7d76b84ce8385a431a36efd1eeaf2205d8dddff0a18327ec880c5 |
| src/thesis_lab/a1.py | ea84add18b716bc34fa3de4bd7e193b4fa16a3b8f543e8066ce6e54dd8ca93bb |
| src/thesis_lab/access.py | 646e98fcd3ca28feb255f394ad5d6ee810677cea1a4b8dc01bdf2fe38c6d442d |
| src/thesis_lab/agent.py | dd5e90ae5d64267537f4fd4830b370200ec84b1d415932fcc72bb841ae3b30de |
| src/thesis_lab/b1.py | a26c79450f1b8a958e90d1d473bb30dbe54365ee05d3931b669ef2f057c7ad8d |
| src/thesis_lab/data.py | 64c9f083e8696c53f4706521115162a1184206fbd4b13a0db2a27596625cda9f |
| src/thesis_lab/diagnostics.py | 8265e6c1b36bfeca567e2e38fa63654ce052e97ae9bfd7a2feaffe3478c46bb5 |
| src/thesis_lab/messages.py | 041232ab32d3e03d5751a60e454100c6990c034bfcd1d043d86afa93f37792a3 |
| src/thesis_lab/policies.py | 7799e56591af7d2b7638060d506fab1189530e39d12782b4ac928315aa2754b3 |
| src/thesis_lab/predictor.py | 5642e18507b2a207914dc8494bdc35c4757e02fce3b33a7539311d0f186cc87f |
| src/thesis_lab/replay.py | 597cc858b31a3fa520a51f833f597fdfc747703eae3d8b70890f183f1483f74c |
| src/thesis_lab/s0_diagnostics.py | bb3e799f61f8c8563ad140b34f5b7439de61a35249924f206a3713500873f385 |
| src/thesis_lab/s0_replay.py | b8fbf8888832f766039bea0bd47c1ceaa3a367e055f71599a60ae4b88c62d816 |
| src/thesis_lab/s0_training.py | abb6bdcb51ba3b73f45fdad98bb19f52652dae4d8c202b21d2f780c2ef5f560e |
| src/thesis_lab/s0_workflow.py | d795225fd7fef6d85af3ade0a6c8b5d19153f0114b119c08e89004dd56f61f4a |
| src/thesis_lab/scoring.py | ce6dafa40b41b9a3554b4d90a7617aeae1916aacaa7e8eee5806f3 |
| src/thesis_lab/stats.py | 89f577d19ed169669d48f5cc1a857cfa12ca2e023008e6246eecb158738de456 |
| tests/s0_fixtures.py | 625fce29cb2da258f4f1ef9e8105a120ae0aa242c70c01fc6a2519377cb5f120 |
| tests/test_budget.py | f213335120371f92a77757bb64d692c60012902ee3663345f5649e4f5568116e |
| tests/test_phase2_data.py | a2af2819d7e5da2b720c650e06e2d9a72c679ddabfa357e77475203dfb1e15c5 |
| tests/test_phase2_diagnostics.py | 0ba07baa38f6f0f0bfe6cab90de872cfe656ffbc27be313e3bcd13765a73ad1c |
| tests/test_phase2_replay.py | e875eb0905046bdb37e0fcee2a39d94268b8a9635434c8b7f5ba6f719bc7dd93 |
| tests/test_s0_a1.py | c9ccc62697f80a927da6e83e71c9c53da35a56100fc665ad40206889dd86c87c |
| tests/test_s0_b1_replay.py | 4c99ab32ed89c36b06ba3fd00a20bfb8ddf2e74a61e5ce7e5ca6520a943e7411 |
| tests/test_s0_corrections.py | 54a1ffeaa9811cce3ca4a3f1fa751d70388f0c6ac35a1a6cc3bbb986d25fb4ba |
| tests/test_s0_diagnostics_access.py | 98ca58110e43a63969f94458319c284545dc7a591b1159cadf6ea97694b07868 |
| tests/test_scoring.py | cf096cee79a74d03ac1cf44290c90b52420d1e81fb46b88f122c5829a0f1dc75 |
| tests/test_splits.py | e20aff568f352b52df2688093e5d5f21fbeff90e6a80cea83487544917ce38f5 |
| tools/run_s0_checks.py | f161eb79a5f4bbf9decd7378f006acbeabdad30a5b5e8ac3d1ae63e7d0f5bbd5 |

## T2 Historical environment and transfer blockers — resolved for compatibility reproduction
Historical runtime probe transcript (environment-only, not project execution; no project source loaded):
```text
Python 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]
pip 25.1.1 from /opt/pyvenv/lib/python3.13/site-packages/pip (python 3.13)
numpy==2.3.5
pandas==2.2.3
scikit-learn==1.8.0
pytest==9.0.2
PyYAML==6.0.3
matplotlib==3.10.8
scipy==1.17.0
joblib==1.5.3
setuptools==82.0.1
pip==25.1.1
threadpoolctl==3.6.0
cloudpickle==3.1.2
```
CDX reports Python 3.12.14, pip 25.0.1, numpy 2.5.5, pandas 3.1.1, scikit-learn 1.9.1, pytest 9.2.0, PyYAML 6.0.4, matplotlib 3.11.2, scipy 1.18.1, joblib 1.6.0, threadpoolctl 3.8.0, cloudpickle 3.1.3. Exact versions differ. CDX full transcript and constraints are at archive publication pin, CDX_S0_reserve_isolation_correction_report.md.

Transfer/recovery probes:
```text
curl -IL --max-time 10 [exact raw.githubusercontent.com archive URL]
curl: (6) Could not resolve host: raw.githubusercontent.com
Direct container download of same exact URL:
ERROR: download failed
Conversation file listing, ZIP filter, exact filename: no matching file reference.
Authenticated connector fetch_file(base64): actual 90,807 ZIP bytes accessible within connector execution; no transferable runtime file handle provided.
uv python list --only-installed --offline
cpython-3.13.5-linux-x86_64-gnu /usr/bin/python3.13
cpython-3.13.5-linux-x86_64-gnu /usr/bin/python3 -> python3.13
cpython-3.13.5-linux-x86_64-gnu /usr/bin/python -> python3
uv python find 3.12.14 --offline
error: No interpreter found for Python 3.12.14 in virtual environments, managed installations, or search path
python -m pip cache info
WARNING: The directory '/home/oai/.cache/pip' or its parent directory is not owned or is not writable by the current user. The cache has been disabled.
ERROR: pip cache commands can not function since cache is disabled.
Fresh isolated Python 3.13.5 venv:
python -m pip --disable-pip-version-check install --no-index numpy==2.5.5 pandas==3.1.1 scikit-learn==1.9.1 pytest==9.2.0 PyYAML==6.0.4 matplotlib==3.11.2
ERROR: Could not find a version that satisfies the requirement numpy==2.5.5 (from versions: none)
ERROR: No matching distribution found for numpy==2.5.5
offline install status=1
```
Fresh temporary environment removed after probe. No source or tests modified. At that earlier stage no pinned environment had been established and no compatibility run had occurred. The later uploaded CP313 bundle resolved the compatibility execution blocker as recorded in T3; exact CP312 reproduction remains unperformed. No claim all installation routes impossible. No new dependency decisions.

Actual environment-only dependency check:
```text
$ python -m pip check
WARNING: The directory '/home/oai/.cache/pip' or its parent directory is not owned or is not writable by the current user. The cache has been disabled.
moviepy 2.2.1 has requirement pillow<12.0,>=9.2.0, but you have pillow 12.3.0.
exit status 1
```
This existing unrelated global environment conflict is not thesis dependency failure; the isolated project-specific check was not executed at that earlier stage; the later isolated check is clean.

Boundary incident: initial general attachment-discovery command ls -la /mnt/data incidentally displayed filenames/sizes/timestamps of pre-existing FD001 files. This was an avoidable metadata exposure in conflict with the restriction; no individual protected file metadata command, contents, hashing, copying or use followed. Subsequent execution-environment probes were confined to /tmp. No project suite ran against that mount. This historical metadata incident is separate from the later successful isolated execution, which recorded zero protected access attempts during the audited suite. That guard result is not operational OS-level B2 certification.

## T3 Independent execution — PASS (compatibility reproduction)
The researcher supplied the actual previously verified source ZIP and CP313 wheel ZIP as direct attachments after the earlier Git DNS and LFS binary-transfer failures. During the completed independent execution, source archive SHA-256 matched 0048dfba1a29c66d1273124c64aad5953a9cee016f7d514073feaf6b5a55391b and CP313 wheel archive SHA-256 matched the Git LFS object 8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105 at dcd92d3ca98776ab3fbb503028c7f664f81c7133. A fresh isolated virtual environment installed the supplied pinned dependencies offline. The original audited tools/run_s0_checks.py executed without source/test/settings changes. Ten explicitly allowed test modules; four intentional historical deselections (two parametrizations of canonical-loader truncated-trajectory test, canonical reader, real training-file identity). Named-file open audit and canonical loader block retained; not OS security boundary.

Full original execution and environment transcripts published verbatim:
- [ENG_S0_cp313_execution.txt](artifacts/ENG_S0_cp313_execution.txt), SHA-256 58cfc148c46fe43bf950de767d8dcae34b27e34b960a09df75f71435b2877277, Git blob 76aa8bf9b38b460a18856bcb9d210b58dc8a4b3c.
- [ENG_S0_cp313_environment.txt](artifacts/ENG_S0_cp313_environment.txt), SHA-256 3b44cac7e019789d9c71a16a2e6afacba184a779e608775c2c0ab2957e094d20, Git blob a35376c9e1f8380f0ac73a59dc89808581715af8.
Both local transcript files were reopened for this publication-only assignment; Git blob identities computed directly from the saved originals match the committed evidence.

| Measure | CDX report | ENG independent |
|---|---:|---:|
| Collected | 106 | 106 |
| Passed | 102 | 102 |
| Deselected | 4 | 4 |
| Failed | 0 | 0 |
| Protected attempts | 0 | 0 |
| Project pip check | clean | clean |
| Runner exit status | successful | 0 |

Actual recorded result:
```text
$ python -m pip check
No broken requirements found.
collected 106 items / 4 deselected / 102 selected
S0 guard: 0 protected access attempts
====================== 102 passed, 4 deselected in 32.14s ======================
Runner exit status: 0
Post-execution verification: 32/32 original files unchanged.
```
Environment: Linux 6.18.64 x86_64, glibc 2.41, Python 3.13.5 (GCC 14.2.0), pip 25.0.1, numpy 2.5.5, pandas 3.1.1, scikit-learn 1.9.1, pytest 9.2.0, scipy 1.18.1, matplotlib 3.11.2, PyYAML 6.0.4. Full installed package inventory in the environment transcript. Pinned dependencies matched; interpreter differs from CDX Python 3.12.14. Successful independent compatibility reproduction, NOT identical-environment reproduction. Source import path and post-run 32/32 unchanged verification recorded in environment transcript.
The two distinct-partition reserve-isolation regressions, five-fold acceptance integration, failed prerequisite/coverage regressions and all R-02 fairness regressions passed. The earlier transfer and dependency blockers are resolved for this synthetic compatibility execution. No new test, source review or environment investigation was repeated during this publication assignment.

## T4 Narrow reserve-isolation review — CLOSED (static)
Compared prior pin 6fcd1fe6 to exact pin 5fbc74a: five source files and one test file modified, prior report/state documentation also changed. Read prior ENG residual report, CDX correction report and normative §4.9 lines 637–638, contract lines 45–46 and recorded authorization. No unrelated closed finding reopened.
1. access.py:136–148: separate reserve role and common binding based on outer fold, reserve, exclusions and config, independent of candidate partition. 151–202: exact reserve IDs checked on records and endpoints, digest verified, fitting confined to role IDs.
2. access.py:344–373: validates entire ordered search before any candidate row access. All candidates share outer roles, reserve, config and one reserve fingerprint; inspected IDs must remain predictor-side. Full pred role is rejected by header verification. Search identity persisted before assessment, immutable duplicate ledger key prevents order replacement. s0_training.py:425–449 actual first successful candidate selected and revalidated.
3. a1.py:124–166, 189–217 and s0_training.py:112–137, 272–312: only reserve-authorized direct fit and evaluation IDs; actual direct-fit models replay unseen reserve evaluation engines; prospective branch evidence bound to fit, budget, engine, reference profile and trace digest. No full candidate OOF compilation during prospective search. ReserveBranchEvidence.verify at 260–269 checks exact expected trace scope. Prospective branch evidence is not deployed B1 evidence.
4. s0_workflow.py:148–164 and 218–246: final predictor/tune headers only before fit authorization; actual final fit and tune verification after immutable confirmation and recorded separate approval. s0_training.py:140–158 verifies final pred reserve projection matches precommitted reserve fingerprint before fitting. s0_replay.py:180–210 requires BoundFits and retained inner lineage for full candidate OOF. Full final OOF and B1 matching/ranking preserved.
5. tests/test_s0_corrections.py:554–585 negative regression genuinely uses distinct candidate partitions, reserve strict subset, moved inspected engine and substituted reserve. Instruments records/endpoints to fail if invalid search reads anything, checks no ledger events. 588 onward positive strict-reserve test instruments reads and ledger order, first candidate INCONCLUSIVE, later PASS; only reserve IDs read during prospective stage, no previously excluded engine 7 accessed, full final selected pred including engine 8 accessed only after manifest confirmation and fit authorization. Rejects reordered/expanded search and wrong manifest. Directly closes previous counterexample without imposing reserve=pred.
6. Existing five-fold acceptance test at 334 onward, failed prerequisite, negative Brier/coverage tests and R-02 cases remain in suite; actual source path ShiftResult.passes still requires coverage AND strict negative score, separate clearance and ledger result binding preserved. Budget-matched allowance checks and labelled information_reference preserved. No directly affected substantive regression identified.
R-01 and R-02 were CLOSED at the prior static verification; the subsequent independent compatibility suite recorded PASS for the corresponding regressions. No new methodology, allocation or empirical settings. Logical fixture-level controls do not establish OS or human operational security.

## T5 Original findings and final acceptance recommendation
| Finding | Final disposition |
|---|---|
| C-01 | CLOSED |
| C-02 | CLOSED |
| C-03 | CLOSED |
| C-04 | CLOSED |
| M-01 | CLOSED — reserve confinement corrected |
| M-02 | CLOSED |
| M-03 | CLOSED |
| M-04 | CLOSED |
| M-05 | CLOSED — synthetic logical scope only |
| M-06 | CLOSED — documentary/archive identity and independent compatibility execution verified |
All ten original findings CLOSED with prior bounded static review and completed independent synthetic compatibility reproduction. Archive integrity PASS; 32/32 exact member identities and 32/32 original files unchanged after execution. B5 PASS recommendation. B2 synthetic logical PASS; operational UNVERIFIED. Separate custody/process/filesystem/network/human noninterference audit remains mandatory before real-data release. S0 closure RECOMMENDED pending researcher approval; this handoff is not approval itself. Empirical readiness INCONCLUSIVE. No further CDX correction or broad review recommended.
Historical blockers and attachment-discovery metadata incident remain documented in T2. Successful isolated suite guard count is zero, distinct from the earlier incident; no protected contents, hashes, copying or use followed that incident. Identical Python 3.12.14 environment reproduction remains unperformed. No missing independent compatibility transcript deliverable remains. Earlier branch-creation conflict (HTTP 422 Reference already exists) was resolved by updating existing documentation; this publication continues on the designated branch.
Publication-only assignment: full saved evidence and updated report/state committed and independently verified; no repeated tests, static review, environment investigation, source modifications, methodology changes, real FD001 access, empirical activation, actual allocation, S1 release, PREREG lock, merges or Phase 3B authorization. PREREG unlocked; D-013 dormant.
Permanent ENG completion protocol: commit required documentation/evidence, verify exact branch SHA and committed files, disclose limitations, return PLANNER. ENG STOP after verified publication.
