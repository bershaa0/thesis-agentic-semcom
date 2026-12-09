# ENG — Final Alternative B1 Workspace Revalidation

**Verdict: PASS — FINAL WORKSPACE REVALIDATION (technical readiness only).**  
**Execution authorization: NOT GRANTED. No empirical execution was performed.**

## 1. Scope and authoritative identities

This is a bounded, read-only inspection of the physically staged workspace. The previous implementation acceptance is reused and not repeated.

| Record | Identity |
|---|---|
| Repository | `bershaa0/thesis-agentic-semcom` |
| Prior ENG implementation acceptance | `7c30ab936833d8063528e990878e688b4a833880` |
| CDX implementation | `88502c8456a531fa7c51033d8d59f40227e2af69` |
| CDX publication | `1d0a169992d617c5b2223aa60941660296c7741c` |
| Accepted S2 implementation | `b91283177a188a1e12e5006ca2a3eab635f8695b` |
| Host | `host_1681c0106c31b35e` |
| Operator | UID/GID 1000 |

The branch `eng/alt-b1-workspace-revalidation` was created from, and fast-forwarded to, the prior ENG acceptance commit `7c30ab936833d8063528e990878e688b4a833880`. This preserves the earlier acceptance as the direct parent of this bounded revalidation publication.

## 2. Actual physical workspace inspection — PASS

**Workspace root:** `/home/iot/alt-b1-exploration`  
**Code path:** `/home/iot/alt-b1-exploration/code/exploration/alt_b1`

A live read-only SentinelX inspection on the named host verified each path component from `/` through the code directory with `lstat` and resolved-path checks. Every component is a real directory, none is a symlink, and each resolves to its exact expected absolute path.

| Directory | Owner UID:GID | Mode | Result |
|---|---:|---:|---|
| `/home/iot/alt-b1-exploration` | 1000:1000 | 0700 | PASS |
| `.../code` | 1000:1000 | 0700 | PASS |
| `.../code/exploration` | 1000:1000 | 0700 | PASS |
| `.../code/exploration/alt_b1` | 1000:1000 | 0700 | PASS |

The code directory's immediate inventory is exactly seven files, with no extra file or directory:

`adapter.py`, `evidence.py`, `inputs.json`, `reporting.py`, `run.py`, `source.sha256`, `test_alt_b1.py`.

Every file is a nonsymlink regular file, has exactly one hard link, is owned by UID/GID 1000, and has mode 0600. All seven exact resolved paths match the expected code directory.

### 2.1 ACL inspection

`getfacl -cp` was executed against the workspace root, each of its three code subdirectories, and all seven files. No named user/group entries, mask entries, or default ACL entries were present.

- Directories: exactly `user::rwx`, `group::---`, `other::---`.
- Files: exactly `user::rw-`, `group::---`, `other::---`.

No unintended ACL grants were found.

### 2.2 Filesystem and capacity

`findmnt -T /home/iot/alt-b1-exploration` reports:

- Target: `/`
- Source: `/dev/nvme0n1p2`
- Filesystem: `ext4`
- Mount options: `rw,relatime,stripe=32`

`df -B1` reports 757,258,178,560 bytes available (982,240,026,624 bytes total). This is greater than the runner's 2,147,483,648-byte private-output ceiling. The runner also performs its own free-space check before any future replay.

### 2.3 Reserved paths

Read-only existence checks confirm:

- `/home/iot/alt-b1-exploration/approval.json`: **absent**.
- `/home/iot/alt-b1-exploration/run-authorized-01`: **absent**.

Neither path was created, opened for writing, or modified.

## 3. Exact seven-file identity verification — PASS

All Git blob IDs were independently recomputed from the actual staged bytes using Git's blob object format (SHA-1 of `blob <byte-length>\0<content>`). All seven match the authoritative GitHub blob IDs at CDX publication `1d0a169992d617c5b2223aa60941660296c7741c`.

SHA-256 values were independently recomputed from the same physical bytes. The five runtime-code values and input-pin digest match the exact values required by the runner approval contract.

| File | Git blob SHA-1 | Physical SHA-256 | Bytes |
|---|---|---|---:|
| `adapter.py` | `f89dc4ad23842f6fb49b27534e77c5f3b06e2838` | `792b6e9304f67c283ebff242fa0a6ddf32526dcc5de281780eed1b88c0a9e946` | 2,547 |
| `evidence.py` | `0d8594fa3bf0c13ac263dbff45088b1ce8563d77` | `793d4a95b970c9a3bd62f17e172ffe399f309f80eed3b84c62ee38ad93baa873` | 14,637 |
| `inputs.json` | `5cebadf17676e2c58b6056ec684f25b5c4741a67` | `adc7d2e58aab4ab72176ca5b058f06e4bdfc658daa6865a7a389a65c30167db1` | 8,769 |
| `reporting.py` | `ab233eec93b4e967314b568a66f2901587d40eb7` | `2f1dfe5d46e483df588fa95aac9f8d7b3c9f1a67111c767a36e9f40eea060cd1` | 8,581 |
| `run.py` | `f718e91330426c55a58ce3f94d30b7478d30f6a1` | `e6c53efcc6e9b5b68583d2697ffccdac4aeb7d579319ede31c87ec879d4de912` | 13,595 |
| `source.sha256` | `ce82463a74de2bc59a4688e34de057d6c5123636` | `fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30` | 4,155 |
| `test_alt_b1.py` | `87f2198405875b13a28b2e47d88b5c36b34a6974` | `4a3507a3185806de17dd739fb9ef3d4c839cce2eb1d78a543e983986be7f0a82` | 19,508 |

**Result: 7/7 Git blob identities match; 7/7 physical files meet type, owner, mode and single-link requirements.**

Final consolidated host verification: SentinelX job `script_job_29dfcc8748b74f468976f734449bc649`, exit 0. Workspace/ACL/mount/reserved-path and runtime inspection: `script_job_213eab91c7164b84985809efe5c80b67`, exit 0. The final source-manifest blob readback was separately confirmed in `script_job_d08bd9f1b4204f3193018acbe7934eff`, exit 0.

## 4. Controller interpreter and accepted runtime binding — PASS

The existing controller interpreter path exists:

`/home/iot/thesis-s1-c/runtime/controller-venv/bin/python`

It resolves to the existing CPython 3.13.5 interpreter at:

`/home/iot/thesis-s1-c/runtime/cpython-3.13.5/python/bin/python3.13`

The accepted offline runtime projection was reconstructed using the existing controller environment and previously accepted S2 source/settings. Its identity is an exact match:

- Actual runtime identity: `93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289`
- Expected runtime identity: `93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289`
- Settings fingerprint: `ce16595480fca37de3a68105382bab8c9513f382fe2b0a3c735b9523f2d800a9`
- Runtime source-manifest identity: `fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30`

This reuses the previous ENG source/runtime verification. No dependency was installed and no environment was rebuilt.

## 5. Actual runner and approval contract — verified

The staged `run.py` is byte-identical to the authoritative CDX file. Its actual constants are:

```python
WORK = Path("/home/iot/alt-b1-exploration")
CEILINGS = {
    "cpus": 1,
    "cpu_seconds": 1200,
    "memory_bytes": 3221225472,
    "output_bytes": 2147483648,
    "elapsed_seconds": 1500,
}
INVENTORY = 4200
```

The actual `approval_check` requires the exact field set:

- `schema`
- `approval`
- `independent_eng_review`
- `publication_commit`
- `host`
- `role`
- `input_pins`
- `code`
- `output`
- `ceilings`
- `expected_replays`

It requires schema `alt-b1-execution-approval-v1`, a nonempty approval string, host `host_1681c0106c31b35e`, role `tune`, input-pins SHA-256 `adc7d2e58aab4ab72176ca5b058f06e4bdfc658daa6865a7a389a65c30167db1`, the exact five-file code SHA-256 map below, output `/home/iot/alt-b1-exploration/run-authorized-01`, the exact runner ceilings, and `expected_replays = 4200`.

| Runtime code file | Required SHA-256 — matches physical readback |
|---|---|
| `adapter.py` | `792b6e9304f67c283ebff242fa0a6ddf32526dcc5de281780eed1b88c0a9e946` |
| `evidence.py` | `793d4a95b970c9a3bd62f17e172ffe399f309f80eed3b84c62ee38ad93baa873` |
| `reporting.py` | `2f1dfe5d46e483df588fa95aac9f8d7b3c9f1a67111c767a36e9f40eea060cd1` |
| `run.py` | `e6c53efcc6e9b5b68583d2697ffccdac4aeb7d579319ede31c87ec879d4de912` |
| `source.sha256` | `fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30` |

The accepted `parse` function requires canonical JSON by decoding the input and requiring `canonical(value) == raw`. The canonical encoder uses sorted keys, compact separators, UTF-8, no NaN, and the accepted exact value encodings. Therefore the future approval file must be canonical JSON, not merely valid JSON.

### Important approval-binding limitation

The actual runner checks that `publication_commit` and `independent_eng_review` are lowercase 40-character hexadecimal strings. It does **not** compare either field to a hard-coded expected commit SHA. Therefore, before any future run, the trusted operator must independently authenticate approval provenance and enforce the exact intended publication and ENG review commit identities outside the runner. In particular, the publication must be `1d0a169992d617c5b2223aa60941660296c7741c`; the ENG review identity must be the separately designated, verified ENG review commit. The runner's format check alone is not proof of either identity.

No `approval.json` exists at present. No approval provenance was asserted or inferred. This is expected for this technical workspace-readiness assignment and means there is currently no execution authorization.

The runner also requires the exact staged `CODE == WORK / code/exploration/alt_b1`, execution as the unprivileged operator, the separate approval file's SHA-256 supplied on the command line, and at least 2 GiB free space. Its actual code constants and approval logic were inspected directly; no alternative schema or reconstructed runner contract was substituted.

## 6. Reused prior acceptance and explicit non-reexecution

The following are reused from prior accepted evidence, not repeated:

- Prior ENG implementation acceptance commit `7c30ab936833d8063528e990878e688b4a833880`.
- Prior 32/32 independent generated implementation tests.
- Prior 40/40 sealed empirical input hash/size verification.
- Prior 43/43 accepted source hash verification.
- Accepted S2 runtime identity and dependency verification.
- Existing resource-ceiling assessment.
- RES supplemental scientific preflight `b9fd1494358488af4214b34aa309e742d506a71f`.
- Historical S2 evidence and TUNE20 development-cohort lineage.

The historical screening attachment provenance limitation recorded in the previous ENG acceptance remains open and disclosed. This workspace revalidation does not authenticate the original historical command/output attachments.

**No generated tests were rerun. No empirical input payloads were reopened, parsed or replayed.** The only staged project file readback was the seven-file workspace inventory; the `inputs.json` was hashed as a code-directory pin file, not used to open sealed fold payloads. The accepted source/runtime metadata needed for the runtime identity check was read using the existing controller environment.

No screening, empirical replay, predictor fitting, estimator rebuilding, retuning, raw PRED reopening, protected shift/test access, methodology change, scope consumption, official project change, PREREG or Phase 3B activity occurred. The workspace was not modified.

## 7. Scientific and operational boundaries

The future runner inventory remains seven arms: fixed-age reference, EXP-00 original B1, EXP-01 empirical Pareto, EXP-02 support-constrained ELM, EXP-03a risk limit 0.25, EXP-03b risk limit 0.50, and EXP-03c risk limit 1.00.

Expected inventory remains 4,200 replay instances and 210 summaries. All comparisons use the frozen TUNE20 development cohort previously used in threshold selection. Any resulting comparisons are descriptive development evidence, not independent validation. No winner, automatic scientific adoption or protected-evaluation claim is implied.

The resource ceilings are confirmed directly against the actual runner: one CPU, 1,200 CPU seconds, 3,221,225,472 bytes virtual memory, 2,147,483,648 bytes private output, and 1,500 seconds elapsed time. No resource-limited empirical command was launched.

## 8. Final ENG disposition

| Gate | Result |
|---|---|
| Exact workspace and code paths; no symlink components | PASS |
| Directory ownership and 0700 modes | PASS |
| File ownership, 0600 modes, regular type and single-link | PASS |
| ACLs: no unintended named/default entries | PASS |
| Exact seven-file inventory | PASS |
| Seven Git blob identities | PASS (7/7) |
| Seven physical SHA-256 readbacks | PASS (7/7) |
| Filesystem/mount and output capacity | PASS |
| Controller interpreter and accepted runtime identity | PASS |
| Approval absent; output destination absent | PASS (expected pre-authorization state) |
| Actual runner schema, code pins and ceilings | PASS, with commit-binding limitation disclosed |
| Researcher execution approval | NOT PRESENT / NOT AUTHORIZED |

**FINAL VERDICT: PASS — FINAL WORKSPACE REVALIDATION.**

This PASS establishes technical workspace readiness only. It is not an execution approval and does not authorize the empirical runner. A separate researcher approval must be supplied, its canonical bytes and provenance independently verified, and its publication/ENG review commit identities checked outside the runner before any future execution.

The historical screening attachment provenance limitation remains open. No tests or empirical data were rerun in this assignment. No empirical execution or scientific adoption occurred.
