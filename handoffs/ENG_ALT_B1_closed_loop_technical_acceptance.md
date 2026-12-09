# ENG — Alternative B1 independent implementation and execution readiness acceptance

**Final verdict: HOLD — EMPIRICAL EXECUTION READINESS**  
**Implementation acceptance: PASS, with one test-harness portability note.**  
**Empirical execution: NOT AUTHORIZED and NOT PERFORMED.**

## 1. Scope, identities and changed-file boundaries

Repository: `bershaa0/thesis-agentic-semcom`

Independent ENG branch: `eng/alt-b1-closed-loop-acceptance`, created from CDX publication commit `1d0a169992d617c5b2223aa60941660296c7741c`.

| Record | Exact identity |
|---|---|
| CDX implementation commit | `88502c8456a531fa7c51033d8d59f40227e2af69` |
| CDX publication commit | `1d0a169992d617c5b2223aa60941660296c7741c` |
| CDX planning parent / PLNR reconciliation | `e79e15fc4e6f4b02423d13c55abf5fdb6c7720f8` |
| Accepted S2 implementation | `b91283177a188a1e12e5006ca2a3eab635f8695b` |
| Prior ENG supplemental review | `4491ff8ce94ca5d34b34701ca8e09045e83e4d96` |
| RES supplemental scientific review | `b9fd1494358488af4214b34aa309e742d506a71f` |

The implementation commit's parent is exactly the PLNR reconciliation and its GitHub changed-file inventory contains only these seven added paths (no deletions or edits to accepted S2 files):

| Path | Git blob |
|---|---|
| `exploration/alt_b1/adapter.py` | `f89dc4ad23842f6fb49b27534e77c5f3b06e2838` |
| `exploration/alt_b1/evidence.py` | `0d8594fa3bf0c13ac263dbff45088b1ce8563d77` |
| `exploration/alt_b1/inputs.json` | `5cebadf17676e2c58b6056ec684f25b5c4741a67` |
| `exploration/alt_b1/reporting.py` | `ab233eec93b4e967314b568a66f2901587d40eb7` |
| `exploration/alt_b1/run.py` | `f718e91330426c55a58ce3f94d30b7478d30f6a1` |
| `exploration/alt_b1/source.sha256` | `ce82463a74de2bc59a4688e34de057d6c5123636` |
| `exploration/alt_b1/test_alt_b1.py` | `87f2198405875b13a28b2e47d88b5c36b34a6974` |

The CDX publication commit has the implementation commit as its parent and adds only `handoffs/CDX_ALT_B1_closed_loop_preparation.md` (blob `8453ec3169acba03cfc803011ff4d96dde1f3ca8`). The CDX branch head resolves to the exact publication commit.

Official `main` was independently queried at `d2ca864696590882ebb86d5fd4e9ee71f5bf4074`; its recursive tree contains neither `exploration/alt_b1/` nor the CDX preparation handoff. No merge or official-main modification occurred. GitHub reports the implementation commit as unsigned; the commit and blob identities are verified Git objects, not a cryptographically signed author assertion.

The complete eight requested paths were retrieved and inspected, including all seven implementation files and the exact publication handoff.

## 2. Independent implementation acceptance — PASS

### 2.1 Eligibility-only adapter

The adapter uses exact `Fraction` caps and an explicit five-distinct-engine floor:

| Arm | Predicate implemented |
|---|---|
| EXP-00 | Existing accepted `contrast.eligible` (strict `W < 0`) |
| EXP-01 | `μ < 0` and `W ≤ 0` |
| EXP-02 | `μ < 0` |
| EXP-03a | `μ < 0` and `W ≤ 1/4` |
| EXP-03b | `μ < 0` and `W ≤ 1/2` |
| EXP-03c | `μ < 0` and `W ≤ 1` |

For EXP-01 through EXP-03c, the adapter constructs a new immutable mapping whose values contain the original exact `average` and only the candidate-specific `eligible` Boolean. It does not alter the sealed contrast mapping, mean, worst value, support, forecast, hierarchy or fingerprint. EXP-00 delegates to the original accepted monitor. The fixed-age arm delegates to the accepted fixed-age policy.

### 2.2 Preserved accepted behavior

The alternatives call the same accepted `Family.choose` implementation. Therefore the original code continues to own state classification, hierarchical path/backoff, first qualifying level, feasible-action filtering, equal-engine mean ranking, ranking tolerance, immediate-byte/action-priority tie-break, and reference fallback. The adapter records lookup results locally per replay; it does not force a learned deviation.

The same accepted S2 `policies` and `_replay` path own sender behavior, packet encoding, edge push/request/reply behavior, post-reply decision, event ordering, token bucket, warning termination and byte accounting. The fixed-age reference is the accepted fixed-age policy; EXP-00 is the original accepted B1 policy. No production source, S2 settings, loss vector, selected threshold, or scientific methodology is changed.

**No hidden forced deviation found.** A candidate changes a trajectory only when the accepted lookup finds an eligible deviation at a supported hierarchy level under the existing feasible-action/ranking rules.

## 3. Evidence-loader and custody review

### 3.1 Forty-file input allowlist

The exact `inputs.json` bytes have SHA-256:

`adc7d2e58aab4ab72176ca5b058f06e4bdfc658daa6865a7a389a65c30167db1`

The document declares five folds and eight exact files per fold (40 total): `sealed.json`, `frozen-fold.json`, `policy-config.json`, `reference-plans.json`, `selected-thresholds.json`, `tune-plan.json`, `tune-streams.json`, and `estimator-families.json`. All 40 declared sizes and SHA-256 pins are well-formed. Total pinned bytes: 130,106,108.

An independent hash-only host operation checked every one of the 40 exact files. Result: **40/40 size and SHA-256 matches**, all resolved to their exact nonsymlink path, all regular single-link files. No payload was printed, parsed, copied, replayed or otherwise scientifically interpreted. The actual host files are owned by UID/GID 1000 and mode 0400; the evidence root and each fold/sealed directory are mode 0700. The evidence filesystem is ext4 on `/dev/nvme0n1p2`. The sealed directories contain additional files, but only the 40 named paths are in the runner allowlist; no unlisted path was read.

Host verification job: `script_job_e6ee1d10dd8b4862a542ef7407752daa` (exit 0, 0.15 s). Input pins were embedded from the exact GitHub-published `inputs.json`; their SHA-256 was recomputed on the host and matched the declared digest.

### 3.2 Source and runtime binding

The committed `source.sha256` contains 43 accepted source-file hashes and binds source manifest `fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30`. All 43 exact accepted source files independently matched on the host; every checked file was a regular single-link file at its exact resolved path.

The existing controller interpreter is `/home/iot/thesis-s1-c/runtime/controller-venv/bin/python`, CPython 3.13.5. The live runtime projection was independently reconstructed and accepted by the existing trusted runtime verifier:

- Runtime identity: `93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289` — exact match.
- Dependency inventory and accepted runtime verifier — PASS.
- Runtime package versions: NumPy 2.5.5, pandas 3.1.1, scikit-learn 1.9.1, SciPy 1.18.1.

Host verification job: `script_job_7b2130fef0bc465ea707213668ae080b` (exit 0, 1.16 s). No dependency installation, rebuild, source modification or persistent host change occurred.

### 3.3 TUNE20 membership, endpoint and scope checks

The loader's exact code requires the eight-file inventory to equal the pin, validates the terminal seal role/stage/fold/scope and frozen configuration bindings, reconstructs the selected reference plans, and requires exactly six scopes per fold: two profiles × three matched budgets. It verifies the deployment and diagnostic families separately, policy descriptors, selected thresholds, configuration identity and the pinned deployment-record count.

Threshold binding is exact: profile A is 3/4; profile B is 1/2 in folds 0, 2 and 4, and 5/8 in folds 1 and 3. The loader checks the same-fold TUNE20 roster is 20 positive sorted unique engine IDs, that the stream IDs equal the plan roster, that each endpoint equals the number of risk values, that every ordered key is exactly `[engine, cycle]` for cycles 1 through endpoint, and that risk values are exact rational values in [0,1] representable by the accepted float stream. It creates local read-only `LocalRisks`; it does not load models, open raw PRED, refit or rebuild estimator families.

Compound family keys are inserted with duplicate rejection inside each profile/reference/family. Deployment and diagnostic families are kept separate and round-trip losslessly. Repeated bare keys across different valid configurations are allowed; uniqueness is correctly scoped rather than incorrectly required globally.

This assignment did not parse the 40 empirical payloads. Consequently, the actual TUNE20 engine IDs and cycle endpoints were not re-read from payload content; their exact pins were checked, and the loader's future fail-closed checks were source-reviewed and generated-tested. Reuse the accepted TUNE20 cohort/custody and prior threshold-selection evidence. These are descriptive development results, not independent validation.

### 3.4 Boundary controls

The runner reads only the eight pinned files per fold using exact absolute nonsymlink paths, `O_NOFOLLOW`, regular-file/single-link checks, size and SHA-256. It verifies all 40 pins before decoding and again after all replays. The audit hook allows only the pinned input paths and three named output files plus the pending manifest; it blocks foreign opens, input writes, foreign output writes, subprocess/exec and network socket operations. The no-fit guard denies accepted predictor fitting/prediction and family-construction entrypoints and estimator `fit/partial_fit` methods.

This Python audit hook is a guard for the trusted fixed runner, **not a native OS sandbox**. No protected, mixed-source, raw PRED or non-allowlisted empirical file was opened in this assignment.

## 4. Independent generated verification

The final CDX test source was retrieved by exact commit and executed independently on the live host from a temporary directory, with the accepted S2 source imported read-only. The test process used the existing CPython 3.13.5 scientific venv (pytest 9.2.0) and the same NumPy, pandas, scikit-learn and SciPy versions as the controller runtime. No dependency was installed. Temporary staged test files were removed automatically.

**Actual result: 32 passed in 34.04 seconds.** Job: `script_job_f129b4db4c8d4da3b5eeef84a3bb07c1`, exit 0.

The 32 cases cover:
- Exact strict/inclusive predicate boundaries and nesting.
- Five distinct engines versus repeated rows from one engine.
- Six-fold-scope generated family round-trip, deployment/diagnostic separation and immutability.
- Duplicate scope and compound contrast key rejection; support mismatch rejection.
- Accepted exact/pooled hierarchy behavior, feasible actions, equal-mean ranking, ranking tolerance, cost/priority tie-break and all reference fallback statuses.
- Original B1 and fixed-age trace equivalence on identical generated streams.
- Token-bucket refill/debit conservation and exact serialized packet-byte accounting.
- Warning outcome classification and paired summary reductions, including per-engine deteriorations.
- No-fit/model-use/family-rebuild denial.
- Input hash/size and nonsymlink enforcement, fresh output path and scoped path-audit denial.
- Exact approval field/hash binding.
- A generated case where a learned deviation changes the trajectory without intervention/forced action.
- Full generated inventory: 4,200 replay rows, 4,200 trace rows and 210 summaries; output sizes/hashes and compound row-key uniqueness.

The generated inventory uses repeated synthetic 10-cycle trajectories. It is a deterministic implementation/serialization test, not an empirical replay or a scientific performance result. The test also verifies repeatability on a smaller paired generated replay. Reuse CDX's reported 30 accepted S0/S2 tests (one fit-dependent test deliberately deselected); those unaffected suites were not repeated.

**Test harness note:** The first independent invocation produced 31 passes and one failure because the path-audit subprocess uses Python `-S`, which excludes site-packages, and could not import pandas. The test was rerun with the existing scientific-venv site-packages explicitly added to the child `PYTHONPATH`; the exact unchanged CDX source then passed 32/32. This is a test-environment portability assumption, not an implementation change. The documented rerun instructions should explicitly include the venv site-packages in `PYTHONPATH` for the `-S` subprocess, or adjust that test harness in a future CDX-only correction. No CDX file was modified.

## 5. Historical screening attachment limitation

The original researcher-supplied command and output attachments are not present in this ENG conversation/workspace. Their supplied identities remain:

- Command SHA-256: `4dbab8fd37a7dcad0c5640bd2004461e44a7af0a80bd8dd6a628edc681084ad6`
- Output SHA-256: `3efb7bb7e0513fbba7ad64eb094868556bed18f3b39b94f630d6d2a9d4495dde`
- Canonical JSON SHA-256: `c222e9cd2d75bc02e61d9157e8e8e8fd0784f8f18f19d4a4b90ac6afeb301fdf`

ENG did not independently recompute those attachment hashes or inspect their raw static contents. No historical screening rerun was performed. Retain this provenance limitation exactly; do not claim authentication from the PLNR summary. It does not invalidate the independently verified CDX source, the 40 live file hashes or the generated implementation tests. RES supplemental scientific conclusions are reused, not re-reviewed here.

## 6. Live host and isolated output readiness

Host: `host_1681c0106c31b35e`; operator UID/GID 1000.

Actual host metadata:
- 16 available CPUs; current affinity 0–15.
- Memory: 63,455 MiB total, 57,839 MiB available; no swap.
- `/home/iot` filesystem: ext4 on `/dev/nvme0n1p2`, approximately 706 GB available.
- `timeout`, `prlimit`, `RLIMIT_CPU`, `RLIMIT_AS` and `os.sched_setaffinity` are available.
- Controller interpreter and accepted runtime identity match exactly.

With the future command's thread environment (`OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, `MKL_NUM_THREADS=1`, `NUMEXPR_NUM_THREADS=1`), importing the accepted runtime and relevant thesis modules measured VmPeak/VmSize 353,452 kB, VmHWM/VmRSS 157,756 kB and one thread. The process had the full 16-CPU affinity before the runner applies its one-CPU restriction. Job: `script_job_9229ef9648e84fca8b04bd8f6a361692` (exit 0, 0.75 s).

**Blocking finding:** `/home/iot/alt-b1-exploration` does not currently exist. The exact future command requires that root and `/home/iot/alt-b1-exploration/code/exploration/alt_b1` be staged before launch. Since the root is absent, its owner/mode/ACL, mount and private-output behavior cannot yet be verified. No directory was created and no code staged because this assignment authorizes metadata/hash verification, not host modification. The evidence root is separate and is already private; it is not a substitute output workspace.

Before execution readiness can be PASS, an authorized staging operation must provision the exact `WORK` root owned by iot with mode 0700, verify no inherited ACL grants unintended access and confirm its resolved path/mount, stage the seven exact CDX files under the required `code/exploration/alt_b1` path, and read back all runtime code hashes. The separate approval file must then be supplied and its researcher provenance verified independently. The runner's approval schema hash-binds the record and review/code/input identities but does not itself cryptographically establish the researcher's identity.

## 7. Resource ceilings and exact future command

**Assessment: retain the proposed ceilings.** The limits are technically plausible and conservative relative to available host capacity and generated workload, but not empirically benchmarked. No empirical run was performed.

| Resource | Proposed ceiling | Enforcement and assessment |
|---|---:|---|
| CPU concurrency | 1 CPU | `os.sched_setaffinity` pins the process to one available CPU; thread environment is set to 1. |
| CPU time | 1,200 s | `prlimit --cpu=1200:1200`; RLIMIT_CPU supported. |
| Virtual address space | 3 GiB | `prlimit --as=3221225472:3221225472`; RLIMIT_AS supported. |
| Private output | 2 GiB | `Results.write` enforces a shared total data-file cap of 2 GiB minus 1 MiB, leaving manifest headroom; fresh directory mode 0700 and umask 0077. |
| Elapsed time | 1,500 s | GNU `timeout --signal=KILL 1500s`. |

The exact `timeout`/`prlimit` syntax was exercised with a harmless `/usr/bin/true` no-op under the same limit types (PASS); no empirical command was run. The 3-GiB address-space ceiling is ample relative to the 353,452-kB command-environment import baseline and the host's available memory. The 2-GiB output ceiling is about six times a simple linear scale-up of the generated output: 16,639,700 bytes for 42,000 synthetic cycles versus at most 892,794 observed replay cycles across the five fold rosters, six scopes and seven arms (approximately 337 MiB scaled). A similarly crude linear scale of the 34.04-s generated suite is about 724 s, below the 1,200-s CPU limit. These are sizing indicators only; real execution cost/output may differ. The runner streams output, enforces the byte ceiling, checks free disk space before replay, and checks every input hash/size again before success publication.

Exact future command from the CDX handoff (pending staging and separate researcher approval):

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

The command does not run until the exact separate canonical researcher approval exists at `/home/iot/alt-b1-exploration/approval.json`, the trusted operator has independently verified its provenance and supplies its SHA-256, and the staged code/root are verified. The runner rejects wrong role/host, altered input/code pins, reused/foreign output paths and missing exact approval. It creates output files exclusively, retains partial private output on failure without a success manifest, writes `manifest.json` last by atomic rename, and has no automatic retry. Any nonzero exit, timeout, missing success manifest or integrity mismatch is a stop; preserve the failure output and do not retry without renewed authority. Successful result retrieval is by the output manifest and its exact output hashes.

## 8. Inventory and interpretation

Seven arms: fixed-age reference, original B1/EXP-00, EXP-01, EXP-02, EXP-03a, EXP-03b, EXP-03c.

`7 policies × 5 folds × 2 profiles × 3 budgets × 20 TUNE engines = 4,200` replay instances and `7 × 5 × 2 × 3 = 210` configuration summaries. The input pins contain 20 TUNE engines per fold by accepted TUNE20 lineage; the loader independently validates exact membership/endpoint/key structure when the authorized run loads each fold.

TUNE20 previously participated in threshold selection. All resulting comparisons are descriptive development evidence, not independent validation. No winner, deployment recommendation, scientific adoption or protected-evaluation claim is authorized by this technical acceptance.

## 9. Exact remaining requirements

1. Keep the historical screening attachment provenance limitation disclosed unless the exact original attachments are supplied to ENG for hash and static-content authentication; do not rerun the screening.
2. Through a separately authorized staging operation, provision and verify `/home/iot/alt-b1-exploration` (owner iot, mode 0700, no unintended ACL, exact resolved path/mount and sufficient disk), then stage and read back the seven exact implementation files under `code/exploration/alt_b1`.
3. Verify the separate researcher-issued approval's identity/provenance outside the runner, then verify its exact canonical bytes/hash and bindings to the ENG acceptance commit, CDX publication, host, TUNE role, pins, code hashes, output path, ceilings and inventory.
4. Correct the documented generated-test invocation so its `-S` child receives the required existing venv site-packages path; no production implementation change is presently indicated.
5. Only after these requirements and a separate exact researcher authorization may PLNR request the empirical run. Do not fit, retrain, retune, reopen raw PRED, access protected shift/test data, consume a scope, modify official artifacts, lock PREREG or execute Phase 3B.

## 10. Final ENG disposition

- **Implementation correctness:** PASS for the inspected exact CDX commit and 32 focused generated tests.
- **Input/source/runtime integrity:** PASS (40/40 empirical file hashes; 43/43 accepted source hashes; exact runtime identity).
- **Resource-limit design:** ACCEPTED, with generated-only sizing caveat.
- **Historical screening attachment authentication:** OPEN limitation.
- **Live isolated output workspace:** BLOCKED — required root does not exist and was not created.
- **Separate researcher execution approval:** NOT PRESENT / NOT AUTHORIZED.

**Final verdict: HOLD — EMPIRICAL EXECUTION READINESS.**

This HOLD is solely for the unprovisioned/unverified isolated output workspace and separate approval/provenance steps; no implementation defect was found. No empirical closed-loop execution, screening rerun, predictor fitting, estimator rebuilding, retuning, raw PRED reopening, protected shift/test access, scope consumption, host modification or official project modification occurred. No PREREG or Phase 3B activity occurred.
