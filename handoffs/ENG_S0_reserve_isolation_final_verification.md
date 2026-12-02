# [ENG] S0 reserve-isolation final verification
Date: 2026-12-02
Exact reviewed code/test pin: 5fbc74a26fa0115cf00ff5a4d39a5453f460fc5f
Previous reviewed pin: 6fcd1fe6796e4db907c9dae79e4a1a98469bae53
Previous ENG residual handoff: 808cc080024fbd520a32415778fb2836e98390ff.
Normative v0.3.0: 09f81a6b2ad320ec99b3a8c07246a579554eb4c7; contract 8f264c4944f6c8710f947867c9412a67dfae5761; RES traceability cdbe6bd1380092dc5afe4054e8ded68b61b5e549. Existing synthetic-only authorization and portable transfer permission apply.
VERDICT: CONDITIONAL — reserve-isolation residual CLOSED by independent static review; portable archive and independent execution BLOCKED because ZIP bytes were not accessible. No remaining substantive source defect identified within bounded review. B5 recommend conditional acceptance, S0 closure subject to explicit researcher/PLANNER disposition of independent execution limitation. B2 logical PASS within synthetic source-review scope, operational UNVERIFIED. Empirical readiness INCONCLUSIVE.

## T1 Archive integrity — BLOCKED
User supplied /workspace/S0_verification_5fbc74a/S0_verification_5fbc74a.zip. Exact path check returned "ls: cannot access '/workspace/S0_verification_5fbc74a/S0_verification_5fbc74a.zip': No such file or directory". No ZIP was visible in /mnt/data. Conversation file listing filtered to ZIP returned zero; exact filename and shortened title searches across conversation/library returned no results. No file identifier available for materialization. A local path in another workspace is not an attached byte stream. No extraction, ZIP SHA-256, path traversal/member/allowlist validation or archive-to-GitHub comparison was possible. Archive integrity NOT VERIFIED, not a finding of corruption. Directory listing for archive discovery incidentally displayed names/sizes of earlier mounted files; no protected FD001 file was opened, hashed, or individually inspected, and none was copied into a verification workspace. Do not treat source hashes below as ZIP integrity proof.

Independent connector verification: compared previous pin to exact reviewed pin; five source files and one test file changed plus prior report/state documentation. CDX live branch one commit ahead of reviewed pin; only new correction report and state changed. Read CDX_S0_reserve_isolation_correction_report.md (blob e6aad02d7c5e3fb45fab9be060148c3aeeaca51b), actual pinned affected sources and tests. Independently recomputed SHA-256 on exact pinned connector UTF-8 content; all 13 CDX-reported file digests matched, standard abc hash vector checked. This establishes reported file identity, not all archive bytes or runtime provenance.
| Path | SHA-256 |
|---|---|
| configs/s0_synthetic_fixture.json | 1c90698e98990b18c85f679ee3dfb75df666b04710e159de241fb4ba88bf96d7 |
| tests/s0_fixtures.py | 625fce29cb2da258f4f1ef9e8105a120ae0aa242c70c01fc6a2519377cb5f120 |
| tests/test_s0_a1.py | c9ccc62697f80a927da6e83e71c9c53da35a56100fc665ad40206889dd86c87c |
| tests/test_s0_b1_replay.py | 4c99ab32ed89c36b06ba3fd00a20bfb8ddf2e74a61e5ce7e5ca6520a943e7411 |
| tests/test_s0_corrections.py | 54a1ffeaa9811cce3ca4a3f1fa751d70388f0c6ac35a1a6cc3bbb986d25fb4ba |
| tests/test_s0_diagnostics_access.py | 98ca58110e43a63969f94458319c284545dc7a591b1159cadf6ea97694b07868 |
| tools/run_s0_checks.py | f161eb79a5f4bbf9decd7378f006acbeabdad30a5b5e8ac3d1ae63e7d0f5bbd5 |
| handoffs/CDX_phase_2_correction_constraints.txt | 23f8081d312f48a36d69290bfc6ee7174e1b33e4d4c36b42c45af1c912838894 |
| src/thesis_lab/a1.py | ea84add18b716bc34fa3de4bd7e193b4fa16a3b8f543e8066ce6e54dd8ca93bb |
| src/thesis_lab/access.py | 646e98fcd3ca28feb255f394ad5d6ee810677cea1a4b8dc01bdf2fe38c6d442d |
| src/thesis_lab/s0_replay.py | b8fbf8888832f766039bea0bd47c1ceaa3a367e055f71599a60ae4b88c62d816 |
| src/thesis_lab/s0_training.py | abb6bdcb51ba3b73f45fdad98bb19f52652dae4d8c202b21d2f780c2ef5f560e |
| src/thesis_lab/s0_workflow.py | d795225fd7fef6d85af3ade0a6c8b5d19153f0114b119c08e89004dd56f61f4a |

## T2/T3 Environment and independent execution — BLOCKED
Actual environment probe: Python 3.13.5 (GCC 14.2.0), numpy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, scipy 1.17.0, pytest 9.0.2, PyYAML 6.0.3, pip 25.1.1 at /opt/pyvenv/lib/python3.13/site-packages/pip; uv executable /opt/pyvenv/bin/uv. python3.12 not on PATH. CDX reports Python 3.12.14, numpy 2.5.5, pandas 3.1.1, scikit-learn 1.9.1, scipy 1.18.1, pytest 9.2.0, PyYAML 6.0.4 and pip 25.0.1. Not exact-environment equivalent. Package installer available; compatible isolated environment not established or tested because the verified executable source is unavailable. No claim installation impossible.
Recovery probe: GIT_TERMINAL_PROMPT=0 git ls-remote https://github.com/bershaa0/thesis-agentic-semcom.git refs/heads/cdx/s0-synthetic-implementation returned exit 128:
fatal: unable to access 'https://github.com/bershaa0/thesis-agentic-semcom.git/': Could not resolve host: github.com
No full clone or dataset retrieval attempted. No verified export, no extraction, no independent pytest or project-specific pip check, no actual compatibility run. Full execution transcript unavailable because no execution occurred. Prior runner audit remains applicable: runner digest unchanged, ten explicitly allowed test modules, four intentional historical deselections (two parametrized canonical-loader cases, canonical reader, real training-file identity). New changed test entrypoints reviewed; generated fixtures only. Do not execute from raw project mounts or silently substitute unverified files.
CDX transcript at exact pin: 106 collected, 102 passed, 4 intentionally deselected, 0 failed, zero protected access attempts, pip check clean. These are CDX-reported, not ENG execution results. No independent protected-attempt count is available.

## T4 Narrow reserve-isolation review — CLOSED (static)
1. access.py:136–148: separate reserve role and common binding based on outer fold, reserve, exclusions and config, independent of candidate partition. 161–202: exact reserve IDs checked on records and endpoints, digest verified, fitting confined to role IDs.
2. access.py:346–373: validates entire ordered search before any candidate row access. All candidates share outer roles, reserve, config and one reserve fingerprint; inspected IDs must remain predictor-side. Full pred role is rejected by header verification. Search identity persisted before assessment, immutable duplicate ledger key prevents order replacement. s0_training.py:425–449 actual first successful candidate selected and revalidated.
3. a1.py:124–166, 189–217 and s0_training.py:106–132, 272–312: only reserve-authorized direct fit and evaluation IDs; actual direct-fit models replay unseen reserve evaluation engines; prospective branch evidence bound to fit, budget, engine, reference profile and trace digest. No full candidate OOF compilation during prospective search. ReserveBranchEvidence.verify at 260–269 checks exact expected trace scope. Prospective branch evidence is not deployed B1 evidence.
4. s0_workflow.py:148–164 and 216–246: final predictor/tune headers only before fit authorization; actual final fit and tune verification after immutable confirmation and recorded separate approval. s0_training.py:135–158 verifies final pred reserve projection matches precommitted reserve fingerprint before fitting. s0_replay.py:179–210 requires BoundFits and retained inner lineage for full candidate OOF. Full final OOF and B1 matching/ranking preserved.
5. tests/test_s0_corrections.py:554–585 negative regression genuinely uses distinct candidate partitions, reserve strict subset, moved inspected engine and substituted reserve. Instruments records/endpoints to fail if invalid search reads anything, checks no ledger events. 588 onward positive strict-reserve test instruments reads and ledger order, first candidate INCONCLUSIVE, later PASS; only reserve IDs read during prospective stage, no previously excluded engine 7 accessed, full final selected pred including engine 8 accessed only after manifest confirmation and fit authorization. Rejects reordered/expanded search and wrong manifest. This directly closes previous counterexample without imposing reserve=pred.
6. Existing five-fold acceptance test at 334 onward, failed prerequisite, negative Brier/coverage tests and R-02 cases remain in suite; actual source path ShiftResult.passes at s0_workflow.py:295–296 still requires coverage AND strict negative score, separate clearance and ledger result binding preserved. Budget-matched allowance checks and labelled information_reference at line 363 preserved. No directly affected substantive regression identified.
R-01 and R-02 CLOSED at static verification. Test assertions inspected, not independently executed. No new methodology, allocation or empirical settings. Logical fixture-level controls do not establish OS or human operational security.

## T5 Original findings and final recommendation
| Finding | Final static disposition |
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
| M-06 | CLOSED documentary identity/provenance; independent runtime remains blocked |
All ten original findings closed in bounded source review. No further CDX correction or broad review recommended. B5 CONDITIONAL acceptance recommendation because independent execution/ZIP integrity not verified. S0 closure recommended subject to explicit disposition of execution limitation; do not claim unconditional acceptance. B2 logical PASS within synthetic source review, operational UNVERIFIED; separate custody/process/filesystem/network/human noninterference audit remains mandatory before real-data release. Empirical readiness INCONCLUSIVE.
Missing deliverables: actual ZIP integrity verdict beyond NOT VERIFIED, independent runtime results and full runtime transcript. Recovery requires actual ZIP upload/accessible byte reference; no code modification required. Documented limitation per researcher instruction to continue static review and publish. Publication deliverables report and state must be committed and independently reopened at verified branch SHA before completion. No source modifications, real FD001 reads/hash, empirical activation, actual allocation, S1 release, PREREG lock, merges or Phase 3B authorization. PREREG unlocked; D-013 dormant.
Next owner PLANNER. ENG STOP after verified publication.
