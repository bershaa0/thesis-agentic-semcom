# ENG S1 correction 1 — independent static assessment
Reviewed implementation f7ead82ebe254944482f88f7ef5fd88d1eba0e51; original review c7c8f22689c6669c1ef0b2d8a20493cde6cba2c2; contract a2ae4bfe779318035faed7ec7b5be7a9956f9aef.
Static closure of original findings (not execution acceptance):
- C01 CLOSED: s1_pilot.py:88–104 passes bytes_per_100, not rate per cycle; unchanged manager divides by 100. test_s1_pilot.py:102 checks both profiles, refill, push/pull and cap.
- C02 CLOSED for original reported paths: s1_control.py:350–455 process-local authorization, guarded stage abort and quarantine; tools/s1_controller.py:171–255 guards staging/launch and requires exact anchored stopped launch for cleanup. test_s1_control.py:76 and test_s1_noninterference.py:216,254,267,375 target preflight, restart, cleanup and uncertainty.
- M01 CLOSED for original reported paths: s1_pilot.py:347 validates rebuilt report; s1_control.py:510 terminal seal binds validated result and durable pair; tools/s1_controller.py:257–290 validates actual harvest before seal. test_s1_pilot.py:139 and test_s1_noninterference.py:138,284,391 target fabricated payload and durability.
- M02 CLOSED for original reported paths: s1_control.py:552–707 enforces original schedule/candidate binding, six ordered separately signed stages including PREREG, one-use shift receipt and signed completion, five-fold seal and separate ENG/researcher final signatures; s1_scope.py:280 original plan binder. test_s1_control.py:215,240,258 exercise mock authorization and substitution.
- M03 CLOSED statically: test_s1_noninterference.py:326 earlier sealed fold-0 outcomes vary while target fold-1 scientific output is compared; aggregate STOP denial included.
Independent runtime acceptance pending; no previous 42 tests credited. Physical O01–O16 NOT_RUN, operational B2 UNVERIFIED. No real data or deployment authorized.


---

## Final independent software acceptance — 2026-12-03

**VERDICT: PASS — bounded generated-software acceptance of implementation `f7ead82ebe254944482f88f7ef5fd88d1eba0e51`.** The previous pending-runtime status above is superseded. This verdict relies on the PLANNER-accepted checkpoint `c1e2b955ca25896c45d61d164b818f088f92ccd1` for 117 previously completed nodes and 58 newly executed independent S1 tests. The earlier 117 were not rerun by explicit instruction; their published PASSED lines were retrieved and reconciled, not newly executed in this session.

### Environment recovery and integrity

The temporary execution workspace was absent at recovery. Both original attachments were revalidated before extraction: source ZIP SHA256 `72a2decf0f1592994e793770d2a3752d5cea5b526a24e06664f8ef1ff92fd537`; approved wheel ZIP SHA256 `8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105`. All 47 source member SHA256 and Git blob identities matched the runtime manifest. The earlier authoritative GitHub identity comparison (47/47, ten committed batches) was retained rather than repeated. All 26 wheels were extracted under their existing wheels/ prefix. A new offline venv under CPython 3.13.5 was installed using --no-index, followed by project installation with --no-build-isolation --no-deps. pip check returned No broken requirements found. All 27 installed distributions matched the manifest exactly, including pytest 9.2.0 and pluggy 1.7.0; no missing, mismatched or unexpected distributions. After execution all 47 original source members still matched their recorded SHA256.

The batch wrapper loaded the original unmodified SyntheticOnly from tools/run_s0_checks.py with runpy, installed its audit hook via sys.addaudithook, then invoked pytest.main(["-p","no:cacheprovider","-vv", *explicit_nodes], plugins=[guard]). Guarded S1 collection produced 73 exact nodes, with zero protected access attempts. The first 15 were excluded as already accepted. The 58 outstanding nodes were partitioned deterministically. Interactive persistent session mode was unavailable (StreamingExecNotEnabledContainerError); detached subprocesses with file-backed output/exit status and bounded polling succeeded in the same execution turn. Module-scoped mock-study tests stayed together to preserve the shared fixture and avoid repeated setup. No source, test or scientific setting was changed.

### Execution reconciliation

| Scope | Authorized | Passed | Failed | Outstanding |
|---|---:|---:|---:|---:|
| Accepted S0 checkpoint | 102 | 102 | 0 | 0 |
| Accepted S1 checkpoint | 15 | 15 | 0 | 0 |
| Newly independently executed S1 | 58 | 58 | 0 | 0 |
| Total | 175 | 175 | 0 | 0 |

All nine newly executed batches returned exit 0 and zero protected access attempts. The original interrupted S1 batch is retained for audit only and contributes no credited nodes. The four historical deselections remain excluded. Local reconciliation checked that 58 distinct PASSED lines matched the exact outstanding S1 node set; the separate GitHub reconciliation confirmed 175 unique published PASSED node IDs, including 102 S0 and 73 S1 nodes. See [cumulative exact test ledger](artifacts/ENG_S1_correction_1_cumulative_test_ledger.md), published at `eeff1401b1e4a636d5b85367151d0f03845a4fda`.

| Batch | Passes | Runtime seconds | Published evidence |
|---|---:|---:|---|
| 02 recovered | 11 | 30.76 | [transcript](artifacts/ENG_S1_execution_s1_02_recovered.txt) |
| 03 | 12 | 12.70 | [transcript](artifacts/ENG_S1_execution_s1_03.txt) |
| isolated M01 | 1 | 34.82 | [transcript](artifacts/ENG_S1_execution_s1_M01.txt) |
| 04 | 12 | 86.28 | [transcript](artifacts/ENG_S1_execution_s1_04.txt) |
| 05a | 1 | 23.13 | [transcript](artifacts/ENG_S1_execution_s1_05a.txt) |
| 05b | 1 | 16.33 | [transcript](artifacts/ENG_S1_execution_s1_05b.txt) |
| 06 | 16 | 15.53 | [transcript](artifacts/ENG_S1_execution_s1_06.txt) |
| 07 | 3 | 40.28 | [transcript](artifacts/ENG_S1_execution_s1_07.txt) |
| 08 | 1 | 68.50 | [transcript](artifacts/ENG_S1_execution_s1_08.txt) |

The committed batch records preserve exact node results, runtime, guard summaries and completed exit status (isolated M01 exit 0 separately confirmed). The following SHA256 values identify the original local pytest log bytes; the published batch records are documentary transcripts, not byte-identical copies of these raw log files:
- batch02: 29f37c501a05cb511a1db2b2910c6ca30edd049ed115c8941dec3286edaa2600
- batch03: f38e83e77a52557396b3758c84badad2240b93b7c5b2ab38c19c77e756dcabd9
- m01: fc96c9e09cbe7cfd567888e8c0ab80fe1467830cdf5c1dee798db1d6f1339bc4
- batch04: 6effded3e7db569169b5892102b7da9df92d46c9c24541341e85ae3db48d5587
- batch05a: 4b648034e5bd40fbbc3c99f557f5a6ce045acf1e884ff6dfc72d6411802972be
- batch05b: 3af69b0b342e62db7a39c090919cf98b4f6a8157c1be071332f1183bdcf96d5c
- batch06: 9126b44293ddd20e88da4d40f3aae8e15904704565811087ba0639614b042fc0
- batch07: a95d10152b6728b505aee215e23187051c8b4cb153667f94aa5463eec36f95ab
- batch08: 5111296921988845052370f09bb2699015a3f83ee1aef62bccf3d08bf736e356

### Final five-finding closure matrix

| Finding | Static closure | Targeted independent execution | Final disposition |
|---|---|---|---|
| C01 | CLOSED | Both profiles actual refill, affordability and cap | CLOSED / PASS |
| C02 | CLOSED | All seven preflight failures, restart boundaries, failed creation cleanup, input failure, external anchor quarantine | CLOSED / PASS |
| M01 | CLOSED | Complete scientific validation with fabricated self-consistent hashes; valid harvest; result/manifest substitution; three crash checkpoints | CLOSED / PASS |
| M02 | CLOSED | Original plan/stale fit rejection, separate mock approvals, missing/invalid authorization and complete one-use clearance chain | CLOSED / PASS |
| M03 | CLOSED | Foreign-world and earlier-fold sealed result noninterference; aggregate STOP denial | CLOSED / PASS |

### Boundaries

Generated-software acceptance only. Physical O01–O16 remain NOT_RUN; operational B2 remains UNVERIFIED. No physical deployment, real FD001 inspection, actual allocation, empirical activation, real pilot, PREREG lock, merge, or Phase 3B authorization occurred. S0 remains formally closed; approved settings and adaptations A–E preserved. D-013 dormant; PREREG unlocked; operational audit, host and custodian appointment and reserve release require separate researcher authorization. Empirical readiness remains INCONCLUSIVE. No claim is made that generated tests establish actual hypervisor isolation, physical durability or custodian behavior.

Final execution evidence HEAD: `8eb716cbfd981c27af508a87605ebe9f2cda328c`. Final ledger commit: `eeff1401b1e4a636d5b85367151d0f03845a4fda`. The verification report and STATE are published on the existing ENG branch only.
