# CDX — Alternative B1 closed-loop preparation

**Disposition at this handoff: HOLD for execution.** The isolated implementation and generated verification are complete. The future run requires independent ENG acceptance, verification on `host_1681c0106c31b35e`, and exact separate researcher execution approval. This assignment ran generated tests only. It did not reopen empirical streams, run a screening or replay empirical engines, fit predictors, rebuild sealed families, alter official artifacts or consume a scope.

## Implementation and evidence

- Branch `cdx/alt-b1-closed-loop-exploration` starts at planning commit `e79e15fc4e6f4b02423d13c55abf5fdb6c7720f8`. Implementation commit `88502c8456a531fa7c51033d8d59f40227e2af69` adds only the seven files under `exploration/alt_b1/`. The publication commit adds this handoff.
- The code imports the separate accepted S2 source at `b91283177a188a1e12e5006ca2a3eab635f8695b`. The planning tree does not contain the accepted S2 implementation. The exploration branch adds no copied production modules.
- The fixed-age control runs the accepted S2 fixed-age policy. EXP-00 uses the accepted B1 family and lookup. Each alternative passes an immutable view of the same contrast mapping to the same `Family.choose` method. The view replaces only the eligibility decision and returns the original exact mean. The accepted replay owns event ordering, sender behavior, post-reply behavior, feasibility and termination. Lookup recording is local to each replay.
- The loader constructs immutable accepted `Family` instances from the serialization, checks round-trip bytes for both deployment and diagnostic families, and preserves fingerprint strings. Fingerprints are authenticated by the terminal seal and separately pinned raw family file. Regenerating original family fingerprints independently would require construction stream identities excluded from this read boundary. The loader checks exact support and comparison arithmetic, canonical keys, forecast and support membership, reconstructed reference identities, and selected policy descriptors without reopening construction evidence. Deployment and diagnostics are checked separately. Compound uniqueness is scoped to a fold, reference and family. A repeated bare key across valid configurations is permitted.
- Accepted source and contracts used include the [ENG S2 implementation contract](https://github.com/bershaa0/thesis-agentic-semcom/blob/6a94c14faf39d731a12d379a7716c4c6d571f78f/handoffs/ENG_S2_final_implementation_contract.md), [RES S2 scientific contract](https://github.com/bershaa0/thesis-agentic-semcom/blob/93d557feee7030af8004ab01f3ede606e14b0e82/handoffs/RES_S2_scientific_execution_contract.md), and [RES tuning addendum](https://github.com/bershaa0/thesis-agentic-semcom/blob/d96a3e26e7ad6638e3933ecff6f291201901fef1/handoffs/RES_S2_final_tuning_addendum.md). Reused planning evidence includes the [PLNR reconciliation](https://github.com/bershaa0/thesis-agentic-semcom/blob/e79e15fc4e6f4b02423d13c55abf5fdb6c7720f8/handoffs/PLNR_ALT_B1_supplemental_reconciliation.md), [ENG supplementary review](https://github.com/bershaa0/thesis-agentic-semcom/blob/4491ff8ce94ca5d34b34701ca8e09045e83e4d96/handoffs/ENG_ALT_B1_supplemental_technical_review.md) and [RES supplementary review](https://github.com/bershaa0/thesis-agentic-semcom/blob/b9fd1494358488af4214b34aa309e742d506a71f/handoffs/RES_ALT_B1_supplemental_scientific_review.md). The historical screening command and output attachments were unavailable in this workspace. Historical execution provenance remains open. PLNR should supply the exact attachment bytes directly to ENG for its already requested review.
- `source.sha256` reproduces the accepted 43-file source manifest `fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30` from Git blobs. The future runner verifies those host files and reconstructs the accepted runtime projection `93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289` from the existing interpreter and dependency inventory. The historical projection fields for worker OS, UID/GID and mount policy identify the accepted record. This runner uses the unprivileged host operator directly.

## Input specification

[inputs.json](../exploration/alt_b1/inputs.json) has SHA-256 `adc7d2e58aab4ab72176ca5b058f06e4bdfc658daa6865a7a389a65c30167db1`. It specifies the 40 exact data paths with expected SHA-256 and byte size. Each is relative to `/home/iot/thesis-s2-c-tune/foldN/sealed/` for the stated fold.

| Files per fold | Binding verified by the runner |
|---|---|
| `sealed.json`, `frozen-fold.json` | Terminal stage S2-TUNE, fold, scope and accepted artifact index. Frozen selection, policy, runtime, source and local release hashes. |
| `tune-plan.json`, `tune-streams.json` | Pinned same-fold TUNE20 membership. `tune-plan.json` lists the exact engines and local-plan digest. `tune-streams.json` embeds endpoint, complete ordered `[engine, cycle]` keys and exact represented risks. No separate endpoint payload is needed. |
| `selected-thresholds.json`, `policy-config.json` | Prior selection and accepted policy configuration, including sender, codec, token cap and post-reply rule. |
| `reference-plans.json`, `estimator-families.json` | Exact grid and hierarchy, six reference identities per fold, deployment and diagnostic families. |

The allowlist pins come from the [independent ENG terminal inventory](https://github.com/bershaa0/thesis-agentic-semcom/blob/7c75bb32bae59b1dbbc3f523f9df979885661e95/handoffs/ENG_S2_empirical_tune_terminal_acceptance.md). All ten seal and family hashes also matched the committed PLNR recovery table. The 40 pins are documentary. This cloud machine cannot access the evidence host or its qualified interpreter, so CDX did not obtain a fresh host readback. Before execution approval, ENG can hash and stat those exact paths without printing payloads, then verify that the existing interpreter and accepted source reproduce the pinned runtime. The future runner rechecks all 40 byte hashes and sizes before decoding their fold and after replay. No raw TUNE package, raw PRED package, model payload, mixed source, protected role or ledger needs to be read by the runner.

The plan and stream hashes bind the exact TUNE IDs and endpoints. The runner checks a sorted unique 20-engine roster per fold, compares it with stream engine IDs, and records the canonical roster digest without publishing the roster in this handoff. The accepted TUNE20 cohort previously selected thresholds. The proposed result is descriptive development evidence. The 4,498 supported deployment records span 30 configurations and can share underlying engine evidence. The prepared inventory is 4,200 paired engine-policy replay instances across seven arms, five folds, two profiles, three budgets and 20 TUNE engines per fold.

## Generated verification

- Focused exploration tests on the final implementation: **32 passed** in **81.57 s**. Earlier development runs exposed a positional-argument error in a generated observation fixture. The final fixture uses named fields. The accepted code was untouched.
- Reused accepted tests in `test_s0_b1_replay.py`, `test_s2_policy.py`, and `test_phase2_replay.py`: **30 passed, 1 deselected** in **60.23 s**. The deselected case fits an OOF predictor and was excluded deliberately.
- The complete short-stream generated run emitted 4,200 replay rows, 4,200 trace rows and 210 summaries. The last two generated inventory outputs were byte-identical.

| Generated file | Bytes | SHA-256 |
|---|---:|---|
| `engines.jsonl` | 2,592,000 | `45193286a78358cd7a1b6b4a03fb47df7ba0765bdc6554af65587dbef2126fa9` |
| `traces.jsonl` | 13,273,400 | `d8b5c7058fc74d3ca73da46e9c6c358b96f434e40d0f8eb39849f3c8bfab194d` |
| `summaries.jsonl` | 774,300 | `bc9f37384b6006a0bc2ec2997abc5473cc1cd593c142d5a114182b5c6f1067c1` |

Testing used the accepted Git source exported to a separate scratch directory and the cloud development runtime (CPython 3.12.14). The documented empirical host interpreter is CPython 3.13.5. No live runtime or resource measurements are inferred from the cloud tests. The 4,200-instance test uses repeated generated 10-cycle cohorts solely to validate inventory, emitted files, byte hashes and uniqueness. Generated B1 equivalence uses the accepted decision-aware policy, and fixed-age equivalence uses the accepted fixed-age policy on identical streams.

To rerun locally from a scratch export of `b912831` containing `src`, `tests`, and `configs`, with its test dependencies available, set `PYTHONPATH` so the accepted `src` precedes the exploration checkout and any editable mapping to main. From that export run:

```bash
python -B -m pytest -q -p no:cacheprovider /absolute/exploration-checkout/exploration/alt_b1/test_alt_b1.py
python -B -m pytest -q -p no:cacheprovider tests/test_s0_b1_replay.py tests/test_s2_policy.py tests/test_phase2_replay.py -k 'not oof_lineage_connects_to_development_branch_targets'
```

## Future command, pending separate approval

Stage the seven implementation files from the verified publication in the isolated `/home/iot/alt-b1-exploration/code/exploration/alt_b1/` directory. Use the existing controller interpreter. The researcher approval is a separate canonical JSON record at `/home/iot/alt-b1-exploration/approval.json`. It must name the exact researcher approval, independent ENG review commit, publication commit, host, role, input-pins hash, hashes for the four runtime Python modules and `source.sha256`, fresh output path, expected inventory, and proposed ceilings. The exact fields and schema are in `approval_check`. The trusted operator supplies the verified researcher-issued SHA-256 through `ALT_B1_APPROVAL_SHA256`. The code checks hash and field bindings. Researcher identity and approval provenance must be verified independently before launch.

Run the following as the unprivileged authorized operator on the evidence host, after ENG acceptance and the separate exact approval:

```bash
(
  set -eu
  cd /home/iot/alt-b1-exploration/code
  export PYTHONPATH=/home/iot/thesis-s2-c-reconcile-b912831/source/src:$PWD
  export PYTHONNOUSERSITE=1 PYTHONHASHSEED=0 LC_ALL=C.UTF-8 TZ=UTC
  export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
  exec timeout --signal=KILL 1500s prlimit --cpu=1200:1200 --as=3221225472:3221225472 -- \
    /home/iot/thesis-s1-c/runtime/controller-venv/bin/python -B -s -m exploration.alt_b1.run \
    --approval-sha256 "${ALT_B1_APPROVAL_SHA256:?verified separate researcher approval required}" \
    --output /home/iot/alt-b1-exploration/run-authorized-01
)
```

Proposed ceilings are one CPU by affinity, 1,200 CPU seconds, 3 GiB virtual address space, 2 GiB total private output, and 1,500 seconds elapsed. These are proposed limits. The accepted TUNE inventory lists 21,257 source cycles across the five local rosters. At most 892,794 observed cycles are possible across the seven arms and six configurations, since the replay stops when it warns or exhausts the stream. The runner loads one fold and groups one engine’s seven traces at a time. It streams results to disk and uses a canonical parent identifier in lookup rows. Short generated trajectories establish the workflow. They do not establish a real-host upper bound or throughput.

The runner rejects a reused or foreign output path, permits only the exact fold inputs after preflight, and blocks known fitting, model-use, threshold-selection and family-construction entrypoints. Its Python audit hook limits opens and output mutations for the replay section. This is a scoped guard for trusted code, not a native-process sandbox. It creates private output files exclusively, writes the success marker last via rename, and leaves partial output private on failure. Treat any nonzero exit, failed integrity check, missing success manifest, or mismatched inventory as a stop. Retain the failure evidence and do not retry or widen access without renewed authority.

## Output specification and independent verification

| Output | Content |
|---|---|
| `engines.jsonl` | Keyed per-engine warning timing/classification/loss, observed and trajectory cycles, application bytes, type/direction totals, bytes per 100 observed cycles, action counts, lookup statuses and phase-aligned action-difference counts. |
| `traces.jsonl` | Causal edge and monitor events, pending/request/reply behavior, exact or pooled lookup level and canonical parent SHA-256, serialized packet bytes in hex, refill and debit sequences, precise cycle/stage differences against both controls. A missing side after termination has JSON null. |
| `summaries.jsonl` | 210 fold/profile/rate/arm summaries, including all four outcome rates, exact means and medians, support and fallback rates, both paired control comparisons and all individual signed loss and byte deltas. Loss delta is candidate minus control. Positive values indicate deterioration. |
| `manifest.json` | Completion marker, input and runtime/source identities, approval and code identities, scope and family bindings, member digests, output row counts/sizes/SHA-256, guard results and preservation check. |

The output is canonical UTF-8 JSON Lines (or one JSON record for the manifest), with exact fractions encoded as normalized `numerator` and `denominator` objects. No ranking or winner is produced.

Before authorizing the run, ENG should verify the branch and source hashes, confirm the 40 paths and approval/role chain, inspect the full historical command and result attachments supplied by PLNR, and reproduce the generated tests. Check immutable family decoding, compound uniqueness and adapter equivalence against the accepted source, including a generated learned deviation where the control falls back. Review the resource and trusted-host boundaries as part of exact run approval. After an authorized run, verify the success marker and output hashes, independently reconstruct the 4,200 compound keys and 210 summary keys, rescore first warnings and exact losses, recompute debits from hex packet lengths and ordered refills, and independently reduce paired signed differences from per-engine rows. Preserve all fold/profile/rate rows including individual deteriorations. Reuse RES’s conditional scientific review unless a new scientific discrepancy emerges. The exploratory caps express empirical tolerances in branch-loss units. Operational safety and generalization remain unestablished.
