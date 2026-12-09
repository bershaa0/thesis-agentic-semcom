# ENG — Alternative B1 Independent-Cohort Technical Readiness

**Verdict: BLOCKED — no admissible independent cohort is established.**  
**Scope:** bounded, read-only repository and authorized metadata/provenance inspection.  
**No empirical payload access, experiment, fitting, model loading, implementation change or official project change was performed.**

## 1. Authority, scope and accepted evidence

Repository: `bershaa0/thesis-agentic-semcom`

| Evidence | Exact identity |
|---|---|
| Planning branch | `exploration/alt-b1-closed-loop-plan` |
| Planning branch HEAD inspected | `c51436511c4ac2ab3c0b103c0dc2736e2944023f` |
| PLNR readiness reconciliation | `d5f9acb5260069130d54dd46a763997f2414b463` |
| CDX implementation | `88502c8456a531fa7c51033d8d59f40227e2af69` |
| CDX publication | `1d0a169992d617c5b2223aa60941660296c7741c` |
| Accepted S2 implementation | `b91283177a188a1e12e5006ca2a3eab635f8695b` |
| ENG terminal results acceptance | `8d5f13a2cebbd6d35de526a932bbc2591310e5c4` |
| RES scientific results assessment | `91963e79799c3b751d93b7bffc8687a47f2cb246` |
| Host | `host_1681c0106c31b35e` |

The accepted TUNE20 technical and scientific reviews are reused. Their results are not repeated here. The previous PLNR metadata gate is also reused as documentary evidence; this ENG review independently rechecked the relevant authorized control metadata and role-plan bindings on the host.

### Read-only investigation performed

1. Inspected the planning-branch Git tree and the existing cohort-readiness, ENG, RES and PLNR records.
2. Read the existing PRED/TUNE registry, target, protocol, approval, preparation, extraction, execution-result and scientific-freeze metadata.
3. Read only the existing TUNE fold role plans and selected-threshold metadata needed to identify the already-authorized TUNE20 cohort. Their live hashes were compared with the accepted CDX input pins.
4. Inspected PRED fold descriptors and role-plan metadata, not raw PRED packages.
5. Inspected dataset directory-entry names, types and sizes only, plus the tracked dataset README.
6. Statically inspected the accepted S2 predictor verification contract and CDX adapter/runner source.

No dataset payload was opened, read, hashed, parsed, copied or staged. No raw PRED package, test/RUL payload, shift/test payload, model, estimator-family payload or risk-stream payload was opened. The historical FD001 source hash quoted below is a value already recorded in accepted custody metadata; it was not recomputed during this assignment.

## 2. Candidate dataset inventory — existence is not cohort approval

The tracked `data/readme.txt` describes these C-MAPSS training subsets:

| Candidate | Host directory entry | Directory-entry size | Documented train trajectories | Operating conditions | Fault modes |
|---|---|---:|---:|---:|---:|
| FD002 | `/home/iot/datasets/train_FD002.txt` | 9,082,480 bytes | 260 | 6 | 1 |
| FD003 | `/home/iot/datasets/train_FD003.txt` | 4,213,862 bytes | 100 | 1 | 2 |
| FD004 | `/home/iot/datasets/train_FD004.txt` | 10,350,705 bytes | 248 | 6 | 2 |

The README describes the common text layout as 26 columns: unit, cycle, three operating settings and 21 sensor measurements. This is documentary format information only; no candidate file content was inspected.

The host directory also contains `test_FD001.txt` through `test_FD004.txt` and `RUL_FD001.txt` through `RUL_FD004.txt`. These entries were observed by name/type/size only. No test or RUL content was accessed.

**What these facts establish:** three distinct candidate training-subset files exist, with the documented dataset-level trajectory counts and domain characteristics.

**What they do not establish:** a project study ID, project fold plan, engine membership list, data-role identifier, permitted exploratory purpose, non-protected classification, independence from previous model/threshold/candidate selection, or researcher authorization. The word `train` in a benchmark filename is not a project data-role approval.

No candidate FD002/FD003/FD004 cohort manifest, registry entry, fold membership plan, source-provenance record or researcher approval was found in the inspected repository planning tree and authorized S2 control metadata. No exact candidate source SHA-256 was calculated; doing so would violate this assignment's no-payload-hashing boundary.

## 3. Exact existing S2 cohort and role provenance

The control metadata identifies one accepted S2 empirical-development study, with two existing roles. Neither is an independent evaluation cohort for this next stage.

### 3.1 TUNE role — exact TUNE20 membership

The accepted TUNE custody metadata is:

| Record | Value |
|---|---|
| Extraction record | `/home/iot/thesis-s2-c-control/TUNE_EXTRACTION.json` |
| Extraction record size / mode | 2,842 bytes / 0400 |
| Extraction record SHA-256 | `c0a5043e3f37c24a1349ad02db3832b9fb6097c946154a9b0a523afc5e9b281a` |
| Recorded source | `/home/iot/datasets/train_FD001.txt` |
| Recorded source size | 3,515,356 bytes |
| Source SHA-256 recorded by the prior authorized extraction | `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8` |
| Extraction controls | `single_authenticated_read=true`, `single_full_parse=true`, `mixed_source_not_persisted=true`, `no_nonrole_export=true` |
| Study | `empirical-s2-20261207-68d7372` |
| TUNE registry | `2526fbf721dd0f5037c51ad098b898935de319d4f819d7c61031c97a47e2dfe7` |
| TUNE target | `4658c03c5c05eeb930e66a78deb61852a9251fed2424ded4094143e2309dc9ff` |
| TUNE protocol | `e1bda190a3d8ddbf945c904f2d79253be5691f36c5f330af1a13f2374a0baf9f` |
| Preparation record SHA-256 | `0f3a5a31ec91df1720419539cd1381f556cbfba0cce6e1285e7a4042aabaacdf` |
| Execution result record SHA-256 | `6aa9b5234b96f96288ed41d89c977c4d7649ffb6d086eae4321cdd8bb3a028d5` |
| Recorded execution status | `OPERATOR_PASS` |

The TUNE registry contains five fold requests with role `tune` and purpose `tune-freeze`. The TUNE role plans and accepted CDX pins agree on the following fold-scoped membership and scope identities:

| Fold | TUNE scope | Parent PRED scope | 20 TUNE engine IDs |
|---:|---|---|---|
| 0 | `c0bc33644d2a9a7fabe875bc702d3c01ee63012d71cffc1da83f8faa25f1dfa3` | `f41d8fcbe5cbfcdd4cd0950472b23b2ea69fca39cf3f916e4e05aeeecc7c8f8d` | 2, 4, 6, 10, 14, 27, 30, 32, 36, 45, 48, 63, 68, 69, 79, 80, 83, 84, 88, 94 |
| 1 | `f0515e06e6c0c0ff317655b26ce5083b2c17fe64c5b9e297cbb6bfa197b3f564` | `b0cd281d8bb3885f5d4d00483f981811e7b0e059ef91940283b1c30c5e0d6d18` | 3, 5, 10, 15, 25, 31, 33, 34, 43, 49, 52, 60, 63, 68, 69, 88, 90, 91, 98, 100 |
| 2 | `c1086ee005f588a366e948c9ece17287b2b47cb3c2a6b2932bfb4c84fcbd780b` | `6d0068e6f176b91bb19cea6d11beff3803e4965b1e702c0a8de37128a892cc76` | 10, 28, 30, 31, 35, 37, 46, 48, 53, 54, 58, 59, 60, 67, 73, 77, 80, 83, 86, 99 |
| 3 | `358a9aea2c43011bdd9c757bef21ffc9a5ddabcc69641c38783ac01191f5960c` | `7a011bfde1c8f498c935cf5737c0c96b6cd9aaedefa70bb96ba5d374212a13ab` | 1, 6, 8, 24, 25, 33, 34, 37, 39, 50, 52, 58, 64, 67, 84, 85, 90, 92, 95, 98 |
| 4 | `08ac8b72f7cfda31c70720d63609c85e455c90cb98c6c7c64e235ca089e28465` | `350bc523a2ec792f82cdc29b13d074a1ec3fc5803fa08a936a1ffc37b8aca04b` | 2, 18, 25, 26, 28, 31, 32, 33, 41, 45, 53, 72, 73, 75, 81, 90, 92, 96, 97, 100 |

For all five folds, the live `tune-plan.json` hash and `selected-thresholds.json` hash matched the corresponding accepted CDX input-pin entries. Each role plan contains exactly 20 engine IDs. The five fold-specific TUNE thresholds are already selected artifacts: profile A is 3/4 in every fold; profile B is 1/2 in folds 0, 2 and 4, and 5/8 in folds 1 and 3.

This is the exact TUNE20 cohort used by the completed EXP replay and threshold-selection workflow. It is not admissible for the proposed independent evaluation.

### 3.2 PRED role — predictor-fitting/OOF source, not an evaluation substitute

| Record | Value |
|---|---|
| PRED registry | `6390eda3be76072f3e75422b0161e22a323c62ca7174db270baa00f39549eb9d` |
| PRED target | `5f1481e1e2feb8b8cbc9e98a6b9075a03e72784ba0f6f90edba04943e0cedb70` |
| PRED protocol | `17687ba39837ec173c3e57698749a2c120847686246b84d36ffced85abe1bd71` |
| PRED preparation metadata SHA-256 | `bddb25914a9f7104c81d1c08a90cfa7055c7974be0c3f2645e9f4c2e5f3f747c` |
| PRED execution metadata SHA-256 | `f734131828694d3acdc4352b7307cd211b888da4b09ad14ae6098566183ca37a` |
| PRED purpose / role | `final-fit-oof-build` / `pred` |

The PRED registry contains five fold requests. Its role plans allocate 40 predictor engines per fold, with two 20-engine inner partitions. The accepted PRED implementation fits the full and inner predictors and produces derived OOF streams. This is predictor-training/OOF provenance, not an independent cohort on which to evaluate that same predictor.

The existing PRED and TUNE registries both belong to study `empirical-s2-20261207-68d7372`; the accepted metadata ties the empirical S2 preparation and TUNE extraction to FD001. Neither registry contains a project role for FD002, FD003 or FD004.

## 4. Candidate-by-candidate provenance and admissibility

| Candidate | Project study / fold / membership / role ID | Independence from all prior selection | Non-protected / exploratory approval | ENG disposition |
|---|---|---|---|---|
| FD002 train | **NOT ESTABLISHED**; only dataset path and benchmark-level trajectory count are known | **NOT ESTABLISHED**; no history/role provenance proving non-use | **NOT ESTABLISHED**; no project role approval or explicit non-protected classification | **BLOCKED** |
| FD003 train | **NOT ESTABLISHED**; only dataset path and benchmark-level trajectory count are known | **NOT ESTABLISHED**; no history/role provenance proving non-use | **NOT ESTABLISHED**; no project role approval or explicit non-protected classification | **BLOCKED** |
| FD004 train | **NOT ESTABLISHED**; only dataset path and benchmark-level trajectory count are known | **NOT ESTABLISHED**; no history/role provenance proving non-use | **NOT ESTABLISHED**; no project role approval or explicit non-protected classification | **BLOCKED** |

The metadata review did not find evidence that these three subsets were used in the accepted S2 PRED/TUNE roles. That is not proof they were never used in any earlier, external, temporary or uninspected predictor/threshold/candidate-selection activity. No such negative-history claim is made.

Their documented scientific domains differ:
- FD002: six operating conditions, one fault mode — a cross-operating-condition question.
- FD003: one operating condition, two fault modes — an additional-fault-mode question.
- FD004: six operating conditions, two fault modes — combined condition and fault-mode shift.

These could motivate different robustness questions, but they are not exchangeable replicates of FD001. Scientific plausibility does not resolve technical compatibility or project authorization.

## 5. Frozen artifact compatibility

### 5.1 Predictor

The accepted S2 predictor source binds each model to its fold, model role, A1B manifest, configuration, source-data identity, training IDs, evaluation IDs and feature specification. The accepted `verify_models` path checks these values against the request and fold plan; it does not accept an arbitrary dataset substitution.

The existing predictor artifacts are from the S2-PRED/FD001 workflow. The README's common 26-column layout establishes a possible syntactic input resemblance only. It does not establish equivalent feature distributions, operating-condition calibration, fault-mode coverage, or an approved cross-domain transfer contract.

**Finding:** no exact FD002/FD003/FD004 predictor identity or approved transfer binding exists. The FD001 predictor cannot be declared compatible with any candidate unchanged on current evidence.

### 5.2 Estimator families, reference plans and thresholds

The existing estimator-family and reference-plan artifacts are sealed per fold and bound to the TUNE20 family hierarchy, support membership, profile, reference identities, selected configuration and fold manifest. Their engine contrasts are keyed to the existing TUNE role membership.

The selected thresholds are the fold-specific TUNE artifacts listed in §3.1. No candidate-specific threshold artifact or approved transfer mapping exists.

**Finding:** no compatible FD002/FD003/FD004 estimator-family or reference-plan identity was found. Reusing the existing TUNE20 families would retain TUNE20 engine membership and would not establish a family for new candidate engines. Reconstructing or selecting families/thresholds using the proposed evaluation cohort would be a new data-dependent selection step and cannot be silently treated as independent evaluation. No such construction or retuning is authorized.

### 5.3 Risk streams

The accepted `tune-streams.json` artifacts contain exact ordered risk trajectories for the 20 TUNE engines in each fold, tied to the TUNE plan, model identity, endpoint and `[engine, cycle]` keys. The CDX input pins bind these files to the five TUNE folds.

No FD002/FD003/FD004 risk-stream identity, endpoint manifest or frozen predictor-output provenance was found. The TUNE20 risk streams cannot be relabelled or reused as streams for different engines or domains.

**Finding:** no compatible candidate risk streams exist in the inspected authorized metadata.

## 6. CDX adapter reuse and minimum technical delta

The accepted CDX implementation separates reusable policy logic from its TUNE-specific evidence loader:

- `exploration/alt_b1/adapter.py::replay_adapters` applies the alternative eligibility views to an already constructed compatible `Scope`/family. This decision/replay logic is a potential unchanged reuse point.
- `exploration/alt_b1/evidence.py::load_fold` is explicitly TUNE-specific. It requires the exact eight-file sealed TUNE inventory, trusted-researcher seal with stage `S2-TUNE`, role `tune`, five folds, a 20-engine TUNE plan, same-fold selected thresholds, reference plans, estimator families and complete TUNE risk streams.
- `exploration/alt_b1/run.py` binds the TUNE role and host, existing evidence root, five-fold input schema, 4,200 replay instances and 210 summary rows. The input pins identify study `empirical-s2-20261207-68d7372`, role `tune`, and `/home/iot/thesis-s2-c-tune`.
- The accepted S2 role contract defines only `S2-PRED -> pred/final-fit-oof-build` and `S2-TUNE -> tune/tune-freeze`; it does not define an independent-evaluation role.

**Conclusion:** the existing end-to-end CDX adapter cannot be reused unchanged for FD002, FD003 or FD004. The core policy logic may be reusable only after a separate approved role package provides compatible inputs. The minimum technical delta would include:

1. A new explicit cohort/data-role manifest and fold/membership schema, with source, study, cohort, purpose, protection classification and provenance bindings.
2. A cohort-aware input pin/loader contract; it must not masquerade as S2-TUNE or silently reuse TUNE20 membership.
3. An exact frozen predictor-to-cohort inference/risk-stream contract, including feature mapping, model identity, endpoints and per-engine cycle keys. No such contract currently exists.
4. Independently justified estimator-family and reference-plan artifacts for the approved cohort, with thresholds and EXP-03b predicate frozen before the evaluation data are used for outcome assessment.
5. Updated run inventory, output row counts, integrity manifest and resource budget derived from the approved cohort and its actual fold/trajectory structure.

Items 1–5 are requirements for a separately reviewed future design, not implementation instructions or authorization. If creating the needed estimator families requires selecting/tuning them on the same cohort whose outcomes are then reported, the resulting data would not be an independent evaluation. A separate predeclared development/calibration versus evaluation separation or another scientifically approved construction is required; ENG cannot resolve that scientific design question by inventing a split.

## 7. Minimum future execution contract — not currently bindable

### Input allowlist

No exact future allowlist can be published because no candidate has an approved project role, cohort membership, source provenance, or candidate-specific artifact identities.

After a separate governance decision and researcher approval, the minimum allowlist would need to bind:
- exactly one approved non-protected training-subset source (FD002, FD003 or FD004) by path, size and SHA-256, obtained only under that future approval;
- its immutable role/fold/membership manifest and provenance/independence record;
- exact frozen predictor artifact identities and an approved inference contract, without reopening raw PRED packages;
- exact candidate risk-stream, estimator-family, reference-plan and selected-threshold identities;
- accepted source/runtime/configuration identities and the new reviewed adapter commit.

No `test_FD00x`, `RUL_FD00x`, protected shift/test, raw PRED package, mixed-source export or TUNE20 payload is part of the proposed allowlist. No file is staged or copied by this report.

### Runtime and resource envelope

The accepted baseline is source commit `b91283177a188a1e12e5006ca2a3eab635f8695b`, source manifest `fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30`, and runtime identity `93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289` (the accepted CPython 3.13.5 environment). These are reference pins, not a verified new-cohort runtime acceptance. Any loader or adapter change needs a new source/code hash and independent review.

The prior run used ceilings of one CPU, 1,200 CPU seconds, 3 GiB address space, 2 GiB output and 1,500 seconds elapsed. Those limits were bound to the old 4,200-instance TUNE20 workload. They are not proven sufficient for FD002/FD003/FD004 and must not be copied as an accepted new budget without a cohort-specific estimate.

### Future deterministic outputs

The existing four-artifact contract is a reasonable starting point:
- `manifest.json` — authority, cohort/role/fold identities, exact input/code/runtime pins, ceilings, row counts and output hashes;
- `engines.jsonl` — per-engine/configuration/arm outcomes, losses, bytes and action/lookup diagnostics;
- `traces.jsonl` — deterministic replay decisions, risk/lookup provenance and serialized application-byte accounting;
- `summaries.jsonl` — fold/profile/rate/arm aggregates and paired per-engine harm distributions.

The proposed hierarchy contains five arms: EXP-03b, EXP-00, fixed-age, EXP-02 and EXP-03c. If the previous two-profile/three-rate grid is retained, the conditional engine/trace inventory is `5 × N × 6`, where N is the approved trajectory count: 7,800 for FD002, 3,000 for FD003, or 7,440 for FD004. This is only inventory arithmetic from documented trajectory counts, not an execution forecast. The number of folds, engine membership per fold, cycle totals and exact summary row count remain unassigned; summary rows would be `5 × F × 2 × 3` for F approved folds. Trace volume and resource sufficiency cannot be established without authorized cohort metadata and later approved measurements.

## 8. Exact blockers

1. **No candidate project cohort identity:** FD002/FD003/FD004 have no study ID, fold plan, engine membership, project scope/registry ID or role assignment.
2. **No independence proof:** no documentary record proves that any candidate was excluded from all prior predictor fitting, threshold selection, estimator construction, policy/candidate tuning or candidate selection.
3. **No data-role/protection approval:** no researcher approval assigns a candidate to this exploratory purpose, and no project metadata explicitly classifies it as an admissible non-protected evaluation role.
4. **No compatible frozen artifacts:** no candidate-bound predictor transfer record, risk streams, estimator families, reference plans or selected-threshold bindings exist in the inspected metadata.
5. **No unchanged end-to-end adapter:** the accepted loader and runner are hard-bound to S2-TUNE/TUNE20. A new cohort role and reviewed technical interface are required.
6. **No exact future execution contract:** cohort allowlist, fold inventory, output counts and resource ceiling cannot be frozen before blockers 1–5 are resolved.

If independence or protection status cannot be established from already-approved documentary metadata, the next step is a separate researcher/governance decision. Do not open protected payloads to try to establish provenance. Do not substitute test/RUL data or repurpose PRED training inputs.

## 9. Boundary attestation and final verdict

- No FD001/FD002/FD003/FD004 raw train, test or RUL payload was opened, read, hashed, parsed, copied or staged in this assignment.
- No raw PRED package or protected shift/test payload was reopened.
- No predictor/model/estimator was loaded or constructed.
- No fitting, threshold retuning, screening, replay, experiment or worker execution occurred.
- No new data allocation or role assignment was created.
- No implementation, official methodology, PREREG state, Phase 3B state or official project status was changed.
- Only existing metadata/role plans, accepted source/publication identities and directory-entry metadata were inspected.

**FINAL ENG VERDICT: BLOCKED — NO ADMISSIBLE INDEPENDENT COHORT IS ESTABLISHED.**

FD002, FD003 and FD004 remain candidate dataset subsets only. None is presently proven independent of all prior selection, assigned an approved non-protected project role, or supplied with compatible frozen predictor/estimator/reference/threshold/risk-stream identities. The accepted CDX policy logic may be reusable, but its end-to-end TUNE20 loader/runner cannot be reused unchanged. No experiment execution approval should be prepared until the exact provenance, governance, scientific separation and technical compatibility gates are resolved.

This is a readiness finding only. It does not select a dataset, candidate, or methodology and does not authorize further data access or execution.
