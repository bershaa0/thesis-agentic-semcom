# CDX S1 bounded operational implementation

**Date** 2026-12-02

**Branch** `cdx/s1-operational-implementation`

**Exact implementation commit** `9bcb6255f9f4bd579c8f5cd69230a3f54dd15b01`

**Exact base** `5fbc74a26fa0115cf00ff5a4d39a5453f460fc5f`

**Disposition** Bounded E1–E4 software and generated verification package complete. PLANNER routes the software for independent ENG reproduction and review. Physical operational B2 and O01–O16 remain UNVERIFIED. Actual S1 release remains pending separate approval.

## Authority and traceability

Verbatim researcher implementation authorization

> I approve the final ENG S1 operational implementation contract v0.2 at a2ae4bfe779318035faed7ec7b5be7a9956f9aef and accept RES final scientific traceability PASS. I approve the exact PCG64/SeedSequence([42, fold_id]) ordering of sorted persistent residual engine IDs, with pinned NumPy version and canonical serialization. I authorize CDX to implement bounded E1–E4 software, configuration templates, operational scripts and generated-fixture tests on a dedicated branch based on accepted S0 commit 5fbc74a26fa0115cf00ff5a4d39a5453f460fc5f. Preserve all approved scientific settings, adaptations A–E, O01–O16, and normative v0.3.0. No physical deployment, real FD001 inspection, actual allocation, empirical activation, pilot execution, PREREG lock, merges or Phase 3B authorization. Host and custodian appointment, physical setup, independent operational audit and S1 data release remain subject to separate approvals.

The accepted RES traceability decision covers all twelve prospective groups and adaptations A–E under v0.3.0. The setting file keeps empirical activation false. The ENG contract supersedes the Codespaces design and defines the local offline VM scope. Accepted S0 retained B5 PASS and synthetic logical B2 PASS, with independent CP313 compatibility reproduction. Its accepted report records the earlier historical metadata incident separately from the guarded suite. [Normative v0.3.0](https://github.com/bershaa0/thesis-agentic-semcom/blob/09f81a6b2ad320ec99b3a8c07246a579554eb4c7/proposal/agent_decision_models_v0.3.0.md) · [RES settings](https://github.com/bershaa0/thesis-agentic-semcom/blob/5c3c0111bc9f7f826cff660151eba4dcbbce5622/proposal/phase3a_S1_scientific_settings_proposal_v0.1.md) · [RES addendum](https://github.com/bershaa0/thesis-agentic-semcom/blob/5c3c0111bc9f7f826cff660151eba4dcbbce5622/proposal/phase3a_S1_final_scientific_decision_addendum_v0.1.md) · [ENG contract](https://github.com/bershaa0/thesis-agentic-semcom/blob/a2ae4bfe779318035faed7ec7b5be7a9956f9aef/handoffs/ENG_S1_operational_implementation_contract_v0.2.md) · [S0 evidence](https://github.com/bershaa0/thesis-agentic-semcom/blob/9160f583d927238b4d279ad72c4002341c6588e9/handoffs/ENG_S0_reserve_isolation_final_verification.md)

## E1–E4 software disposition

| Scope | Implementation and generated evidence |
|---|---|
| E1 offline VM | Fixed QEMU/KVM libvirt template, code-only offline guest build, distinct precommitted domain/worker identities, private overlay/output, read-only ISO, fixed systemd entry, exact translated QEMU command identity, one active transient domain, shutdown and read-only harvest. Mock tests exercise launch order, domain mutation, unsafe paths and extra output. |
| E2 certified pilot | Inactive approved settings, canonical encodings, distinct trust modes, signed exact reserve package, deterministic ID-only search, deferred protected-key binder for generated fixtures, actual reserve fits, training-only climatology, paired exact Brier, coverage, reference replay, branch accounting and S_plan. Tests cover a successful first candidate, positive loss contrast rejection with valid coverage, and restricted exhaustion. |
| E3 operational control | OpenSSL Ed25519 approvals and certificates, host SQLite event chain with full synchronous durability, separate signed anchor exchange, one-use consume/stage/seal/launch/harvest, restart stop and rollback checks, local sealed manifests, report-only aggregation and mock-only later clearance. Concurrent, replay, tampering, crash and five-fold mock tests passed. |
| E4 generated verification | Unchanged S0 suite plus S1 generated tests, test guard, O01–O16 evidence index, fresh offline environment, pinned ZIP and full evidence transcripts. ENG must independently reproduce and audit on the separately approved physical host. |

The initial release binds the canonical certified payload, its immutable destination and the exact schedule. The consumed receipt can only be issued after the durable consume/anchor step. To include that receipt on the ISO, the controller constructs the ISO after consume, signs and anchors the finished ISO's exact byte hash, then verifies it before libvirt attach. This two-step binding preserves the approved data identity and avoids a circular dependency between the authorization and the receipt-bearing ISO.

## Scientific setting and adaptation traceability

| Group | Frozen setting and implementation |
|---|---|
| S1-01, S1-06 | `s1_scope.compile_schedule` checks the existing outer split and fold IDs 0–4. NumPy 2.5.5 permutes ascending positive uint32 residual IDs with PCG64 and SeedSequence([42, fold_id]). Canonical serialization preserves ordered membership. R=40, H=15 and U=25. Candidate order is p=40,42,44, each with two actual first/last U fits of size p/2. Nested predictor extension and balanced future OOF halves are ID-only. The protected shift complement uses sorted round-robin assignment. |
| S1-02 | `s1_pilot` uses the accepted causal predictor and paired scorer. The exact model configuration fixes 21 current/mean/slope sensor features at window 10, all eligible cycles, F−t≤30, GradientBoostingClassifier and its approved parameters. Unspecified parameters resolve to the pinned scikit-learn 1.9.1 defaults, including its deprecated criterion parameter sentinel. The comparator is the equal-engine training-only target rate. |
| S1-03, S1-04 | Complete trajectories with independent certified endpoints and actual paired keys. Evaluation checks 2m total rows, m rows per class and ceil(m/2) distinct engines per class. Both training classes must be present. Training breadth is reported. The pilot eta is 2/15, the planned shift eta 1/8, and the influence bound is 2/m. Shift coverage remains unassessed. |
| S1-05, S1-R5 | Approved exact risk/reliability, age, signed-change and balance bins. Exact feasibility and reference strata are preserved through the S0 grid and deduplicated parent hierarchy. Prospective branch and reliability support use distinct-engine counts with threshold five. Absent supported comparisons and unavailable forecast-based quantities are recorded explicitly. |
| S1-07 | Actual complete per-fit evidence determines strict negative A1a and complete S_plan in the precommitted order. Restricted exhaustion is inconclusive. The fit models, comparator, paired keys and reference reports are bound to local scientific hashes. |
| S1-R1 | Profiles A and B loss vectors (1,0,2,4) and (1,0,4,8), inclusive warnings at 3/4 and 1/2 and inclusive request age 5. Reference-only execution reuses the accepted fixed continuation. |
| S1-R2 | Delta 1/5 inclusive, silence 10, cycle-one bootstrap, latest pending push, reply reset, same-cycle/terminal request masking and one postreply decision. Tests use exact represented binary64 boundaries. |
| S1-R3, S1-R4 | Common approved big-endian codec with uint32 coordinates, binary64 risk, lengths 16/8/16/8/9 and config traffic disabled. One exact 8/5-byte per observed cycle budget with a full 48-byte bucket. Traces record actual packets, total and rate accounting, four outcomes and matched paid/free REQUEST evidence. |

| Adaptation | Verification |
|---|---|
| A | ProtectedEvalPlan carries immutable membership, assignment and rules without keys or outcome-derived counts. Only the generated mock binder demonstrates future exact complete-key receipts. |
| B | Actual per-class distinct-engine breadth is enforced for the paired evaluation only. Regression rejects adequate aggregate row counts with insufficient breadth. |
| C | Dedicated reference-only pilot classes drive the same exact S0 replay, codec and branch functions without constructing a synthetic ReplayPlan or final policy settings. |
| D | Every actual fit supplies both reference profiles and all H engine traces, full feasible branch outcomes, matched keys, unique-engine support and applicable paid/free REQUEST evidence. Changed, duplicate or incomplete evidence fails validation. |
| E | Signed canonical JSON encodes normalized numerator and denominator. Exact represented probabilities feed strict rational Brier and threshold checks. Tests reject noncanonical ratios and floating-point setting substitutions. Nonfinite log loss uses an explicit availability reason. |

## O01–O16 audit handoff

The [operational audit index](artifacts/S1_operational_audit_manifest.json) records software evidence, actual procedure requirements and empty witness fields. All actual statuses below are **NOT RUN**.

| ID | Generated software evidence and evidence still needed |
|---|---|
| O01 | Exact ZIP digest and inventory, fresh offline CP313 install, guarded suites. Independently validate host/guest/firmware and installed base. |
| O02 | Fixed template, descriptor and mock sequential launch. Witness five actual isolated domains and effective devices/mounts. |
| O03 | Unsafe path and device injection rejection. Witness nonroot and confinement denial probes with generated sentinels. |
| O04 | No guest NIC or shared channel in the template. Witness physical/network isolation and negative DNS/TCP probes. |
| O05 | Paired-world foreign data and status perturbation. Witness actual guest cache, environment, IPC and credential isolation. |
| O06 | Generated certified package, truncation, duplicate, scope and signature negatives. Witness guest admission using exact ISO media. |
| O07 | Generated distinct nested partitions and an immutable strict reserve. Witness actual attachment limited to the authorized inspected reserve. |
| O08 | Role swap denial, protected-key mock, canonical-loader guard. Witness forbidden device/data denials in the physical guest. |
| O09 | Detached approvals and receipt tampering/mode negatives. Verify appointed trust principals and offline operator procedures. |
| O10 | Concurrent one-use consume, signed anchor, staged ISO and launch/harvest ordering. Witness durable order through first readable guest input. |
| O11 | Restart/replacement/rollback/uncertain-anchor cases. Witness actual power-loss and crash checkpoints with quarantine. |
| O12 | Byte-equal scientific output under foreign trajectory/count/status/availability perturbations. Reproduce in independently provisioned guests. |
| O13 | Fixed noninteractive unit and immutable order checks. Witness the operator no-feedback procedure and signed attestations. |
| O14 | Generated negative guards, complete five-fold mock seal and one-use mock test clearance. Independently reproduce later-stage boundaries. |
| O15 | Mock shutdown, read-only harvest, exact result seal and extra-file stop. Witness actual detach, recovery, logs and readback boundary. |
| O16 | Software-only index with no operational acceptance. Requires independent ENG sign-off and separately signed S1 release. |

## Exact changed-file inventory

| Purpose | Paths |
|---|---|
| Scope, pilot and custody | `src/thesis_lab/s1_scope.py`, `src/thesis_lab/s1_pilot.py`, `src/thesis_lab/s1_control.py` |
| Configuration | `configs/s1_prospective_settings.json` |
| Tools | `tools/run_s1_pilot.py`, `tools/s1_controller.py`, `tools/run_s1_operational_checks.py` |
| Operational templates | `operational/s1/README.md`, `operational/s1/domain.xml.template`, `operational/s1/build_guest_base.sh`, `operational/s1/s1-worker.service` |
| Generated tests | `tests/test_s1_scope.py`, `tests/test_s1_pilot.py`, `tests/test_s1_control.py`, `tests/test_s1_noninterference.py` |
| Handoff and state | `handoffs/CDX_S1_operational_implementation_report.md`, `context/01_STATE.md` |
| Portable package | `handoffs/artifacts/S1_source.zip`, `handoffs/artifacts/S1_source.zip.sha256`, `handoffs/artifacts/S1_runtime_manifest.json`, `handoffs/artifacts/S1_execution.txt`, `handoffs/artifacts/S1_environment.txt`, `handoffs/artifacts/S1_operational_audit_manifest.json` |

The runner and all source/test bytes in the accepted S0 ZIP remain unchanged. No shared S0 refactor or new dependency was needed. The documentation commit is the tip containing this handoff. Its exact SHA is reported in the GitHub publication receipt.

## Reproduction and limits

The source archive has 47 files and SHA-256 `996cc796102fe0be2f9270a053a0a0de2eaa969ff699727cab34261500c703a1`. Every file and its inventory were verified against the exact code commit. The approved offline CP313 wheel bundle with SHA-256 `8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105` supplied all dependencies. The [runtime manifest](artifacts/S1_runtime_manifest.json) records each file SHA-256, Git blob identity, dependency version and evidence digest. Follow the [offline runbook](../operational/s1/README.md#reproduce-the-portable-suite). [CP313 wheel bundle](https://github.com/bershaa0/thesis-agentic-semcom/blob/dcd92d3ca98776ab3fbb503028c7f664f81c7133/handoffs/artifacts/S0_verification_5fbc74a_wheels_cp313_linux_x86_64.zip)

| Check | Collected | Selected | Passed | Failed | Deselected | Protected attempts |
|---|---:|---:|---:|---:|---:|---:|
| Original S0 runner | 106 | 102 | 102 | 0 | 4 | 0 |
| S1 generated tests | 53 | 53 | 53 | 0 | 0 | 0 |

The clean CPython 3.13.5 venv installed all dependencies from the approved offline wheelhouse. The shell syntax check, `pip check` and the combined runner exited zero. The [execution transcript](artifacts/S1_execution.txt) lists all tests. The [environment transcript](artifacts/S1_environment.txt) records platform, Python, OpenSSL and package versions and the verified source import path. The historical deselections comprise two canonical-loader variants, a canonical reader test and the real training-file identity test.

The Cloud executor supplied no libvirt, QEMU, xorriso or guestfish binaries. The physical build, guest batch launch, device and mount confinement, platform privileges and power-loss behavior therefore await witnessed validation. The appointed custodian must verify exact host/guest identities and commands, provision independently held checkpoints, and measure generated maximum-schedule storage, memory and runtime on the approved physical host before any empirical permission. Verification used generated fixtures only. D-013 remains dormant and PREREG unlocked. Real custody, allocation, pilot and Phase 3B remain outside this handoff.
