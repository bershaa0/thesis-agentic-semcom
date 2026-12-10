# CDX — FD001 R3 protected-stage preparation

**Disposition: generated software verification complete. Physical qualification and empirical release are on hold.** The researcher approved the exact R3 package `bb1c979ee8456fd6dfa3966e26363f9e65b0ebf9` for repository implementation, local generated tests without fitting, and publication. Package blob `cd276f80209fcf2c535f9ac7099fc10f39b089a5` was verified before the branch was created. No research host, SentinelX, empirical data, real protected membership or physical guest was accessed. The official PREREG remains unlocked.

## Publication and allowlist

Branch `cdx/fd001-protected-stage-implementation` descends directly from production `b91283177a188a1e12e5006ca2a3eab635f8695b`. Implementation commit `8dea817c7ee3da22f5388b23f82902f8e00490bc` contains the 13 approved software and operational files below. The publication commit adds only this handoff. The accepted predictor, policy, estimator construction, replay, scoring, message, settings, and diagnostic math files were reused byte-for-byte.

| Change | Paths |
|---|---|
| Existing scope, authority and controller | `src/thesis_lab/s2_scope.py`, `src/thesis_lab/s2_trusted.py`, `tools/run_s2_trusted.py`, `tools/s2_trusted_controller.py`, `tools/run_s2_trusted_checks.py` |
| Existing operational files | `operational/s2/architecture_c/README.md`, `operational/s2/architecture_c/build_guest_base.sh` |
| New scientific and custody modules | `src/thesis_lab/s2_protected.py`, `src/thesis_lab/s2_protected_workflow.py`, `tools/prepare_s2_protected.py` |
| New generated tests | `tests/test_s2_protected_scope.py`, `tests/test_s2_protected_workflow.py`, `tests/test_s2_protected_controller.py` |
| Publication handoff | `handoffs/CDX_FD001_protected_stage_preparation.md` |

The packaging change admits 45 members, including the two new scientific modules. The generated fixture preparer stays in the controller checkout. The existing worker account, service, offline dependency set, original Architecture C launcher, and historical v1 request format were reused.

## Scientific and technical mapping

| Accepted RES requirement | Implementation and generated evidence |
|---|---|
| CDX-P01 frozen evidence | Admits exact immutable projections for model artifacts, selected thresholds, hierarchy, support, contrasts, comparator distributions, policy descriptors, reporting registry and paid/free evidence. The historical verifier binds the documentary freeze SHA-256, five ordered manifest/seal/frozen-file/registry/protected-plan pins and all 15 PRED model sizes and hashes. The pin table comes from the accepted RES contract and independent ENG PRED inventory. Historical model lineage and current protected execution identity are separate. |
| CDX-P02, S06, T01 custody and gates | Dedicated versioned SHIFT and TEST roles, generated-only authority, exact generated lock and prerequisite, stage ledgers, all-five admitted projection hashes, durable consume before package read or attachment, and failure quarantine. TEST requires a closed SHIFT ledger, same freeze and lock, exact hashes of the five sealed results, distinct mock reviewer records and all-five scientific PASS. The historical authorizations are not accepted as empirical release. |
| CDX-S01 and S02 inference and A1c | The unchanged numeric model verifier checks the full fit and both opposite inner-training groups. SHIFT uses ascending engine IDs and index modulo 2 after checking inner-model provenance. Full and cross-fit rows pair exactly. The full-model frozen climatology supplies the comparator on those same eligible keys. The evaluator preserves per-engine Brier pairs, five separate exact fold means, class coverage and sensitivity. Zero or positive in any valid fold cannot be rescued by pooling. TEST runs full-fit inference only. |
| CDX-S03 through S05, T02 | Same accepted replay and six policies, two profiles and applicable rates. Full reporting stays at its separate rate. The frozen B1 family is deserialized with strict veto and unchanged fallback, not rebuilt. Accounting validates serialized packet bytes, refills, balances, decisions, warnings and both trajectory and active cycles. SHIFT reports same-key distribution and occupancy, four-outcome calibration and support, and exact lookup statuses. Both roles report the actual registry key set and full paired warning and communication evidence. |
| CDX-T03 and T04 | Exact registry entries for warning, timely, loss, byte and mechanism results. R3 uses the accepted common-support arithmetic and signed OC. Completed-request transitions are based on the actual debit and fixed post-reply rule. The no-transaction case is distinct from an unresolved full rate. User-visible conclusions are finite cohort only. No alternative method or candidate was adopted. |

The stage outputs are `protected-plan.json`, `probability-streams.json`, `replay-evidence.json`, `diagnostic-evidence.json`, `reporting-results.json`, and `protected-result.json`. The output result binds the preceding files by raw SHA-256 and size. The host keeps the descriptor, durable consume and resource record separately. Protected seals require complete output inventory and structurally valid bindings. The physical controller additionally reconstructs the six worker artifacts on the trusted controller and checks input preservation before sealing. Reviews remain embargoed through terminal closure.

## Local verification

- Final focused run on the committed implementation: **18 passed, 0 failed, 0 skipped** in **184.43 s**. It included 16 new protected tests and two affected v1 compatibility checks. The audit counted zero protected-access attempts and zero prohibited fit, family-construction or reselection attempts.
- The all-five logical exercise produced **6,400 generated SHIFT traces**, 16,590 SHIFT report records, **160 generated TEST traces**, and 3,300 TEST report records. SHIFT used 20 generated engines per fold and TEST explicitly declared one per fold in this exercise. Both completed 27-event ledgers. Every one of the 60 sealed worker files passed an independent size and SHA-256 readback. The standalone per-role replay tests also used two generated engines.
- The fixture CLI completed its plans, packages and registry phases in a private local scratch namespace using placeholder local runtime/platform/descriptor inputs. It created no approvals, ledger, media or guest. Syntax checks passed and the Git source manifest inventory was 45.
- Development corrections: tamper fixtures initially attempted to write read-only files, a selector named a nonexistent legacy test, and one negative test expected the wrong rejection text. The fixtures now recreate their disposable records and verify the actual fail-closed response. The final run covered them.

The focused workflow uses the existing guard plus explicit denial of fit, family-building and threshold-selection entrypoints. Generated model files contain hand-authored numeric trees, training-group descriptors and generated receipts in the accepted verifier format. There was no estimator-family builder call. No physical commands or research host reads occurred. Local dependencies were installed into a workspace scratch environment for CPython 3.13.5, NumPy 2.5.5 and scikit-learn 1.9.1. The repository settings and dependency declarations were preserved. This local runtime is not a measured physical qualification.

To reproduce the focused tests from this branch in that environment:

```bash
export PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
python -B tools/run_s2_trusted_checks.py \
  tests/test_s2_protected_scope.py tests/test_s2_protected_workflow.py \
  tests/test_s2_protected_controller.py \
  tests/test_s2_scope.py::test_s2_scope_exact_payload_and_role \
  tests/test_s2_controller.py::test_s2_runtime_refuses_partial_source_manifest
```

## Next independent review and physical qualification

The [Architecture C runbook](../operational/s2/architecture_c/README.md#generated-protected-qualification-proposal) contains the exact proposed commands and namespace. One physical generated SHIFT scope and one physical generated TEST scope are proposed in `/home/iot/fd001-r3-generated-qualification` with private role and media siblings. In the proposed hybrid procedure fold 0 is physical, folds 1–4 use the explicitly labelled logical operation, and each role has an exact terminal closure. TEST preparation starts after accepted generated SHIFT closure. No host paths were created in this assignment. Proposed settings are one guest at a time, 4 vCPU, 8 GiB RAM, 4 GiB output and 1,800 seconds per physical scope. Those are initial proposals, not validated empirical limits.

ENG should verify the generated-only admission and seal chain, v1 compatibility, exact manifest packaging, input preservation, real guest inventory and process/ACL/backing identity, detached harvest, resource and terminal measurement evidence, and that logical and physical resource evidence remain distinguishable. Independent RES should verify the scientific bindings, report keys and diagnostic availability, unchanged B1 and A1c rules, exact replay evidence, and any covered discrepancies without rerunning accepted fits.

Remaining blockers are independent ENG/RES acceptance, separately authorized physical qualification and its host evidence, and a lawful exact role-only custody decision for real FD001. The historical metadata verifier is implemented against accepted pins and was exercised with a rejected generated substitution. The actual historical bytes were not opened, so a live historical admission readback is still pending when separately authorized. No real protected role-only package has been established. The CLI fails closed for empirical protected requests. The existing TUNE extraction approval does not cover this stage. Subsequent official progression requires distinct PREREG lock, SHIFT release and later TEST clearance after accepted SHIFT PASS.
