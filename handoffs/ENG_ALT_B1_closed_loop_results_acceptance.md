# ENG — Alternative B1 EXP-00–EXP-03c Independent Terminal Technical Acceptance

**Final verdict: PASS — INDEPENDENT TERMINAL TECHNICAL ACCEPTANCE.**  
**Scope: actual retained development-only closed-loop results; no rerun, refit, or methodology adoption.**

## 1. Scope and authoritative identities

This review independently verifies the completed seven-arm Alternative B1 run, retained output files, immutable input bindings, execution authorization record, operational boundaries, and numerical summaries.

| Record | Exact identity |
|---|---|
| Repository | `bershaa0/thesis-agentic-semcom` |
| CDX implementation | `88502c8456a531fa7c51033d8d59f40227e2af69` |
| CDX publication | `1d0a169992d617c5b2223aa60941660296c7741c` |
| Final ENG workspace revalidation | `dd113a25bbaeda6e16add46c5d2b679c6fc93d1d` |
| Accepted S2 implementation | `b91283177a188a1e12e5006ca2a3eab635f8695b` |
| Host | `host_1681c0106c31b35e` |
| Study | `empirical-s2-20261207-68d7372` |
| Execution job | `job_11e33f6aeb76` |
| Output directory | `/home/iot/alt-b1-exploration/run-exp-00-through-exp-03c-01` |

No implementation, official methodology, or production source was changed in this assignment. The previous ENG implementation and workspace acceptance, CDX generated tests, RES scientific preflight and historical S2 qualification are reused.

## 2. Actual execution and authorization — PASS

### 2.1 SentinelX execution record

The host's retained SentinelX audit record for the exact job ID was independently retrieved from `/var/lib/sentinelx/audit.jsonl`.

| Field | Actual retained result |
|---|---|
| Job | `job_11e33f6aeb76` |
| Audit operation | `script_run` |
| Start timestamp | `2026-12-09T17:58:56+00:00` |
| Duration | **53,867 ms (53.87 s)** |
| Return code | **0** |
| Result OK | true |
| Audit OK / error | true / null |
| Background | true |
| Runner timeout | 3,600 s |
| Script | `alt_b1_single_authorized_execution.sh` |
| Script SHA-256 | `04e53f110eb162b531e467588ac19b5ee2c72c341f22962d03da586019190902` |

The retained launch record binds the actual work root, output path, controller interpreter, exact approval SHA-256, and the `timeout`/`prlimit` command. The execution was invoked once. A search of the audit records for this exact authorized execution script found **one launch only**; no retry or second empirical runner launch was found.

The actual wrapper used the existing controller interpreter:

`/home/iot/thesis-s1-c/runtime/controller-venv/bin/python`

and enforced:

- One CPU via the runner's CPU affinity restriction and single-thread environment.
- 1,200 CPU seconds via `prlimit --cpu=1200:1200`.
- 3,221,225,472 bytes virtual address space via `prlimit --as=3221225472:3221225472`.
- 1,500 seconds elapsed via `timeout --signal=KILL 1500s`.
- 2,147,483,648 bytes private-output ceiling in the runner's output writer.

The runner also applies its in-process CPU and address-space limits. The audit record establishes elapsed time and exit status; it does not provide an independent peak CPU or RSS measurement, so no peak resource consumption is claimed.

### 2.2 Canonical approval

The actual `/home/iot/alt-b1-exploration/approval.json` was read and independently checked.

- SHA-256: `754eae8617061ce68b8f2fe1408fe20b292318d41e33dd1d537cb042edd79635`
- Exact canonical JSON byte check: PASS.
- Exact 11-field schema: PASS.
- Schema: `alt-b1-execution-approval-v1`.
- One-use declaration: explicitly authorizes exactly one replay and prohibits retry.
- Owner/mode: UID/GID 1000, mode 0600.

The record binds:

| Approval field | Verified value |
|---|---|
| `independent_eng_review` | `dd113a25bbaeda6e16add46c5d2b679c6fc93d1d` |
| `publication_commit` | `1d0a169992d617c5b2223aa60941660296c7741c` |
| `host` / `role` | `host_1681c0106c31b35e` / `tune` |
| `input_pins` | `adc7d2e58aab4ab72176ca5b058f06e4bdfc658daa6865a7a389a65c30167db1` |
| `output` | `/home/iot/alt-b1-exploration/run-exp-00-through-exp-03c-01` |
| `expected_replays` | 4,200 |
| `ceilings` | Exact values listed in §2.1 |
| `code` | Exact five runtime SHA-256 values listed below |

The code map matches the actual staged code readback:

- `adapter.py`: `792b6e9304f67c283ebff242fa0a6ddf32526dcc5de281780eed1b88c0a9e946`
- `evidence.py`: `793d4a95b970c9a3bd62f17e172ffe399f309f80eed3b84c62ee38ad93baa873`
- `reporting.py`: `2f1dfe5d46e483df588fa95aac9f8d7b3c9f1a67111c767a36e9f40eea060cd1`
- `run.py`: `e6c53efcc6e9b5b68583d2697ffccdac4aeb7d579319ede31c87ec879d4de912`
- `source.sha256`: `fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30`

The runner's schema has no detached signature or signer-identity field. ENG verifies the canonical approval bytes, one-use declaration and exact commit/input/code/output bindings; the human researcher's identity/provenance is represented by the trusted approval handoff, not a cryptographic signature embedded in this JSON. This limitation does not alter the exact content/hash or execution audit result. The runner itself validates the two commit-reference fields as lowercase 40-character hexadecimal strings; it does not hard-code the expected CDX or ENG commit values. ENG therefore performed the external exact-value comparison against the authoritative identities in §1, and both matched.

### 2.3 Manifest bindings

The retained manifest reports:

- Schema `alt-b1-results-v1`, status `PASS`.
- Five folds, in exact order 0–4.
- 4,200 instances.
- `fit_attempts = 0`.
- `path_violations = 0`.
- Input preservation: SHA-256 and size matched before and after.
- `candidate_selected = false`.
- Exact host, TUNE role, study, source, runtime, approval, publication and ceiling identities.

The manifest's output index was independently compared with the actual three JSONL files' current sizes and SHA-256 values.

## 3. Retained output integrity — PASS

All four files in the output directory are exact nonsymlink regular files with one hard link, owned by UID/GID 1000 and mode 0600. The output directory is owned by UID/GID 1000, mode 0700, and has only owner ACL access. The exact four-file inventory contains no partial or unexpected output.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `manifest.json` | 18,810 | `d14576722b525de3e14c194eed74b32778900fccfb1e23e3d8c0f0afbbdda8b0` |
| `engines.jsonl` | 3,003,448 | `70f0b41eb14728c94419c360e6deb599f7d227a98a371a83021b192b2a01bd0f` |
| `traces.jsonl` | 663,121,894 | `6ecb77dea2807af08b65e9247ef61b54f4a357b47f66eb9bfd013bb7bd1b61ed` |
| `summaries.jsonl` | 778,751 | `ebd197d77cb747e83d7997416e64984b1d9328a3692a1c51279f6514aa401578` |

**Result: 4/4 exact output SHA-256 matches.** The manifest's recorded sizes, hashes and row counts also match the actual retained files.

## 4. Input and evidence preservation — PASS

The physical `inputs.json` is exactly pinned by SHA-256:

`adc7d2e58aab4ab72176ca5b058f06e4bdfc658daa6865a7a389a65c30167db1`

The runner's manifest binds the five folds and all 40 exact input file sizes and SHA-256 values. ENG independently re-hashed and stat-checked all 40 current files after execution, using hash-only reads; no sealed payload was decoded or printed.

The eight allowlisted files per fold are:

1. `sealed.json`
2. `frozen-fold.json`
3. `policy-config.json`
4. `reference-plans.json`
5. `selected-thresholds.json`
6. `tune-plan.json`
7. `tune-streams.json`
8. `estimator-families.json`

**Result: 40/40 files match their original pinned size and SHA-256.** This includes all five frozen-fold records and all five serialized estimator-family inputs. The output manifest independently records successful pre/post preservation.

The run is bound to accepted source manifest `fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30` and accepted runtime identity `93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289`.

The exact 40-file allowlist is TUNE20 development evidence. It does not include raw PRED packages or protected shift/test payloads. The runner's path audit hook allows only the pinned input paths and the designated output files during replay; the manifest records zero path violations. Its no-fit guard covers accepted predictor fitting/model-use and estimator-family construction entrypoints; the manifest records zero fitting attempts. No estimator rebuild or retuning is indicated by the retained execution evidence.

No official repository/main path is an output destination. The runner writes only to the isolated exploration output directory. No official project modification, protected shift/test access, raw PRED reopening, predictor fitting, estimator rebuilding, retuning, PREREG activity or Phase 3B activity occurred in this ENG verification.

**Boundary limitation:** the runner's Python audit hook and no-fit monkey patches are trusted-process guards, not a native OS sandbox. The exact code/allowlist, zero violation/attempt counters and isolated output path are verified; this is not represented as kernel-level confinement.

## 5. Independent numerical reconstruction — PASS

ENG independently reconstructed the output using only:

- The retained `engines.jsonl`, `traces.jsonl` and `summaries.jsonl`.
- The accepted S2 scoring/settings source and its timely-window/loss definitions.
- The exact public run pins for input identity and fold bindings.

No empirical run, model fit, predictor execution, estimator reconstruction, raw PRED access or protected-data access was performed.

### 5.1 Complete inventory

| Measure | Independently verified |
|---|---:|
| Arms | 7 |
| Folds | 5 |
| Profiles | 2 |
| Budgets | 3 |
| Configuration summaries per arm | 30 |
| Engine records per arm | 600 |
| Engine records per summary | 20 |
| Total engine records | 4,200 |
| Total trace records | 4,200 |
| Total summaries | 210 |

The seven arms are fixed-age reference, EXP-00 original B1, EXP-01, EXP-02, EXP-03a, EXP-03b and EXP-03c. All 4,200 compound engine keys are unique and have exactly one corresponding trace. Each configuration/arm group contains the same 20-engine membership across all seven arms.

The 600 records per arm are 30 configuration-specific replay records over the TUNE20 cohort; they are not 600 independent engines. The same TUNE20 development cohort was previously used in threshold selection.

### 5.2 Warning outcomes and warning loss

ENG independently derived first warning from the decision traces, then applied the accepted warning classification using the configured timely window [5, 30] and the profile-specific loss vectors (A: [1, 0, 2, 4]; B: [1, 0, 4, 8], in premature/timely/late/missed order).

| Arm | Premature | Timely | Late | Missed | Mean warning loss |
|---|---:|---:|---:|---:|---:|
| Fixed-age | 58 | 435 | 35 | 72 | 271/300 = 0.9033 |
| EXP-00 | 58 | 435 | 35 | 72 | 271/300 = 0.9033 |
| EXP-01 | 58 | 429 | 37 | 76 | 143/150 = 0.9533 |
| EXP-02 | 275 | 310 | 9 | 6 | 107/200 = 0.5350 |
| EXP-03a | 61 | 432 | 36 | 71 | 547/600 = 0.9117 |
| EXP-03b | 72 | 433 | 34 | 61 | 62/75 = 0.8267 |
| EXP-03c | 275 | 312 | 8 | 5 | 21/40 = 0.5250 |

Each arm has exactly 600 records; all four outcomes are represented in the overall per-arm totals. The outcome and loss reconstruction matched all 4,200 engine records.

### 5.3 Application-level communication bytes

For every trace, ENG decoded each serialized packet's hex representation and independently summed its actual byte length by packet kind and direction. These values match the engine rows. ENG also reconstructed every token-bucket refill and packet debit using the configured rate, exact rational balances and serialized packet lengths.

| Arm | Mean application bytes per replay | Total application bytes |
|---|---:|---:|
| Fixed-age | 407.68 | 244,608 |
| EXP-00 | 407.68 | 244,608 |
| EXP-01 | 403.84 | 242,304 |
| EXP-02 | 334.68 | 200,808 |
| EXP-03a | 400.12 | 240,072 |
| EXP-03b | 399.2933 | 239,576 |
| EXP-03c | 335.16 | 201,096 |

All 4,200 traces passed serialized-byte totals, packet-kind/direction accounting, refill coverage, exact refill arithmetic, nonnegative packet debit, debit-to-encoded-byte equality and final balance reconstruction. Sparse direction maps omit zero-valued directions; ENG treated an absent sparse entry as zero when comparing it with the independently counted events.

### 5.4 Paired loss and byte comparisons

For each candidate and each of the two controls, ENG reconstructed all 20 per-engine deltas in every one of the 30 summaries, then recomputed improved/unchanged/worsened counts, means, medians, totals and worst deterioration.

The following table aggregates the 600 paired records per arm against either control. EXP-00 and fixed-age produce identical action/outcome/byte trajectories in these results, so the paired aggregate values are identical against both controls.

| Candidate | Improved | Unchanged | Worsened | Mean loss delta | Mean byte delta | Worst deterioration |
|---|---:|---:|---:|---:|---:|---:|
| EXP-01 | 1 | 592 | 7 | +1/20 | -3.84 | 8 |
| EXP-02 | 99 | 363 | 138 | -221/600 | -73.00 | 4 |
| EXP-03a | 4 | 589 | 7 | +1/120 | -7.56 | 8 |
| EXP-03b | 16 | 566 | 18 | -23/300 | -8.3867 | 8 |
| EXP-03c | 99 | 365 | 136 | -227/600 | -72.52 | 4 |

Total byte deltas against either control are respectively -2,304, -43,800, -4,536, -5,032 and -43,512 bytes. Positive loss deltas indicate deterioration; positive worst deterioration is retained even where the mean delta is negative. These paired counts are descriptive and do not establish a preferred arm.

### 5.5 Action and lookup differences

ENG independently reconstructed action-difference lists directly from the per-cycle/per-stage decision maps in the traces, rather than relying only on the output's recorded difference counts. All 8,400 candidate/control comparisons (two controls for each of 4,200 trace records) matched exactly.

| Arm | Changed cycle/stage actions vs EXP-00 | Changed cycle/stage actions vs fixed-age |
|---|---:|---:|
| Fixed-age | 0 | 0 |
| EXP-00 | 0 | 0 |
| EXP-01 | 1,003 | 1,003 |
| EXP-02 | 47,911 | 47,911 |
| EXP-03a | 1,512 | 1,512 |
| EXP-03b | 2,158 | 2,158 |
| EXP-03c | 46,175 | 46,175 |

The original B1 and fixed-age action traces are identical for all paired engines. EXP-00 nevertheless has B1 lookup telemetry; fixed-age has no B1 lookups. This explains why the controls' action/outcome/byte trajectories match while their lookup-status records differ.

Aggregated lookup event counts independently reconstructed from the 600 engine rows:

| Arm | Exact deviation | Pooled deviation | Reference/no improvement | Unsupported fallback | No feasible deviation |
|---|---:|---:|---:|---:|---:|
| EXP-00 | 0 | 0 | 72,630 | 6 | 45,571 |
| EXP-01 | 61 | 1,405 | 71,073 | 1,039 | 44,800 |
| EXP-02 | 614 | 2,433 | 47,146 | 2,174 | 24,301 |
| EXP-03a | 57 | 2,520 | 69,609 | 1,978 | 44,055 |
| EXP-03b | 85 | 2,527 | 69,255 | 1,978 | 43,763 |
| EXP-03c | 522 | 2,441 | 47,286 | 2,095 | 24,319 |

Fixed-age has no B1 lookup events. The trace-to-engine lookup-status counts, monitor action counts and edge action counts all match exactly.

### 5.6 Exact 210-summary reconstruction and zero-count handling

ENG rebuilt every summary from its 20 engine records. The reconstruction explicitly initialized all four warning outcomes and all five lookup statuses to zero before accumulating observations. It independently recomputed:

- Outcome counts/rates, mean/median warning loss.
- Mean application bytes and mean bytes per 100 observed cycles.
- Lookup counts/rates and feasible/supported lookup totals.
- Both control comparisons, all 20 engine deltas per control, improved/unchanged/worsened counts, means, medians, worst signed loss, worst deterioration and total bytes delta.

**Result: all 210/210 complete summary JSON objects match exactly**, including rational numerator/denominator encodings and every paired engine-delta record.

All 210 summaries contain all four `outcome_counts` keys. There are 307 zero-count outcome cells across the 210 × 4 cells, and zero missing category keys. There are also 577 zero-count lookup-status cells, with the five lookup-status keys retained. The previously disclosed first aggregation assertion was caused by an independent aggregation attempt omitting zero-count categories; it was not an output-file defect. The corrected independent ENG reconstruction confirms the published output contract is complete and correct.

## 6. Operational restrictions and scientific interpretation

- The execution manifest records zero fitting attempts and zero path violations.
- The exact 40 pinned TUNE20 inputs still match size and SHA-256 after the run.
- The runner's no-fit guard covers predictor fitting/model use and estimator-family construction.
- The runner's exact path allowlist excludes raw PRED packages and protected shift/test payloads.
- The output is confined to the private exploration output directory; no official project or `main` path is a write destination.
- The SentinelX audit contains one launch of the exact authorized execution script, with no retry or second empirical runner launch.
- The manifest explicitly records `candidate_selected = false`.

The results are development-only and descriptive. TUNE20 was already used in threshold selection, so the 600 replay records per arm are configuration-specific paired records, not independent validation observations. No candidate is selected by this technical report. No official methodology adoption, deployment recommendation, protected-evaluation claim or Phase 3B authorization follows from this acceptance. RES retains independent responsibility for scientific interpretation.

### Limitations retained

1. The approval schema contains a plain-text one-use declaration and exact commit/input/code/output bindings, but no detached signer signature. Human researcher provenance remains a trusted approval-handoff attestation.
2. The run's host audit record provides exact launch, exit code and elapsed duration; independent peak CPU/RSS measurements are not available in that record.
3. The path/no-fit enforcement is implemented through trusted Python process guards and exact allowlists, not a kernel-native sandbox.
4. The historical screening attachment provenance limitation recorded in the earlier ENG acceptance remains unchanged and was not revisited in this terminal results review.
5. These are development-cohort results only. The threshold-selection reuse means no independent validation or generalization conclusion is supported.

## 7. Final ENG verdict

| Acceptance item | Result |
|---|---|
| Actual one-use execution job, exit 0, 53.87 s | PASS |
| Exact canonical approval SHA and commit bindings | PASS; signer attestation limitation disclosed |
| Four output hashes and manifest output index | PASS (4/4) |
| All 40 pinned inputs preserved | PASS (40/40) |
| Five folds and complete seven-arm inventory | PASS |
| 4,200 engine records and 4,200 traces | PASS |
| Warning classification and loss reconstruction | PASS (4,200/4,200) |
| Serialized communication bytes and token budget | PASS (4,200/4,200) |
| Paired action-difference reconstruction | PASS (8,400/8,400) |
| Complete numerical summary reconstruction | PASS (210/210) |
| Explicit zero-count outcome categories | PASS (210/210) |
| No fitting/path violation/candidate selection | PASS |
| No retry or additional empirical execution | PASS (one launch) |

**FINAL VERDICT: PASS — INDEPENDENT TERMINAL TECHNICAL ACCEPTANCE.**

This verdict accepts the technical integrity, reproducibility and output consistency of the actual retained EXP-00 through EXP-03c development-only run. It is not scientific adoption, a winner declaration, independent validation, or permission for further execution.
