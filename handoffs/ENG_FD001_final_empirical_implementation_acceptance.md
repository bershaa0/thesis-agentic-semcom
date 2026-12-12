# ENG — Final empirical implementation acceptance
2026-12-12. Conditional source-level PASS; empirical operation HOLD pending operational bindings. Implementation 03d0a6ca8384e09d703399af00d4ade46a8ee337, sole parent bf92e4ce81cc2d36d95a1ed68289a3bb476a7ee3. ENG contract 532aa2809c28ffec6ed746b8f97668eef20e3e47; RES draft 31abaa6c96dcea8d4f303932c0c2e941a14d9413. Exact ten changed paths within allowlist: s2_scope, s2_trusted, s2_protected, s2_protected_workflow, host-only prepare_s2_empirical_custody, run_s2_trusted, s2_trusted_controller, test_s2_empirical_custody, Architecture C README, CDX handoff. No predictor/policy/telemetry infrastructure redesign. Reviewed targeted commit delta, current interfaces, RES exposure revision and CDX transcript. CDX 18 tests6.20s plus2 tests1.71s, zero fits/audited protected opens; Python3.12.14, fabricated data and mocked physical adapter, not independent rerun or actual pinned-runtime proof. Manifest 8fb81e813224e885ed7f045437d4732df704bd4b5be48961f72c4498580ce7fc, extractor 5000ac520224ad72cd56a4868224daebde84454587bf1011753ad64515c26ae2 accepted from CDX inventory, not independently rehashed. No material source blocker identified in reviewed interfaces.

## Findings
Custody permission authenticates root-owned decision store, lock, source digest/parser/Decision B, named roles, overlap and conflict ratification, exact role release and prior closure before exclusive synced ROLE.custody burn. Historical membership and mixed source opens inside operation after burn. Source read-only nofollow regular single-link immutable, raw SHA and identity checked; historical parser streams blocks, retains only authorized role union, validates canonical rows/endpoints. Cross-fold overlap explicitly trusted, no global unseen claim. Historical admission pins original S1 ledger/confirmation/membership; role_plans exact partition and protected plan; certificate binds independent roster, payload and custody decision. Historical closure pins PRED/TUNE journals and accepted PRED record, exact claims/seals, admit_historical_projections verifies frozen projections and 4498 no-eligible contrasts; admit_fold pins same-fold models/TUNE seal/frozen/reporting. EmpiricalRequest v2 exact real confirmation/freeze/source/runtime/config; v1 generated separate. Fixed control /home/iot/thesis-s2-c-protected and stage/media siblings; registry/claims exclusive, run label cannot reset. Physical-only CLI, generated logical/smoke denied. Same-fold certificate in header; no mixed source or foreign role packages in guest. Existing physical observer, worker sidecar, harvest/reconstruction, v2 seal and witness reused. Controller trusted operational reads of staged all-five packages before execution consume are under earlier stage custody burn, not scientific release; private output and generic exceptions, trusted operator/root boundary, not OS-proof embargo. Official lock authenticates document digest and decision draft, historical and deployment pins; implementation commit and human references authenticated by administrator out of band (code checks format, not Git or signatures). Separate exact registry approvals and root-attested execution decision bind receipt. TEST requires closed empirical SHIFT, exact claims, same lock/freeze, physical full20 all five, coverage and strictly negative A1c, exact ENG/RES acceptance. closed_events invokes terminal_events verify=True, rehashes science and operational files and verifies witness commit and timing; tighter empirical deadline checked in SHIFT gate. Actual timely external exits mandatory as before. No retries, preserve failure/incomplete custody, abort preconsume or quarantine consumed then close. No automatic release. No further source change requested.

## Deployment (not authorized by this report)
Use approved offline checkout, fresh build workspace and exact implementation. Export code-only archive with paths in README:
```bash
set -euo pipefail
umask 077
IMPLEMENTATION_SHA=03d0a6ca8384e09d703399af00d4ade46a8ee337
mkdir code
git archive "$IMPLEMENTATION_SHA" -- pyproject.toml src/thesis_lab configs/s1_prospective_settings.json configs/s2_prospective_settings.json handoffs/CDX_phase_2_correction_constraints.txt tools/run_s1_pilot.py tools/run_s1_trusted.py tools/s1_controller.py tools/s1_trusted_controller.py tools/run_s2_trusted.py tools/s2_trusted_controller.py operational/s1/architecture_c operational/s2/architecture_c | tar -xf - -C code
(cd code && find . -type f -printf '%P\0' | LC_ALL=C sort -z | xargs -0 sha256sum) > source.sha256
test "$(wc -l < source.sha256)" -eq 45
echo '8fb81e813224e885ed7f045437d4732df704bd4b5be48961f72c4498580ce7fc  source.sha256' | sha256sum -c -
(cd code && sha256sum -c ../source.sha256)
```
Within separately authorized code-only build guest, approved wheel and CPython3.13.5 pins:
```bash
bash code/operational/s2/architecture_c/build_guest_base.sh --authorized-s2-code-only-guest "$PWD/code" "$PWD/source.sha256" "$APPROVED_WHEEL_ZIP" "$APPROVED_CPYTHON_3135_PATH" "$APPROVED_CPYTHON_3135_EXECUTABLE_SHA256"
```
Retain actual runtime.json, source.sha256, immutable powered-off base, dependency and platform/media pins. Host controller from same exact checkout including host-only extractor (not guest archive), verify extractor SHA above. Pinned controller /home/iot/thesis-s1-c/runtime/controller-venv/bin/python subject to actual runtime compatibility. Before lock bind actual code/runtime/base/platform, historical source path and immutable raw digest, historical private record availability, named custodian/administrator/researcher/ENG/RES, custody and retention policy, final PREREG and independent RES acceptance. Approve 4vCPU8192MiB4GiB one guest and justified seconds <=1800; no default empirical sizing. Root-owned /etc/thesis-s2-protected 0750 trusted group, 0440 single-link policy.json resources.json PREREG.md prereg.json lock-decision.json, then current role-custody.json. Canonical JSON exact official_lock/custody_permission schemas; administrator authenticates actual references and exact implementation. Current role only private 0700 control/root/media and fold0..4, base0400, runtime/source/platform/media-policy files; role subdirectory absent before propose. Preserve historical roots read-only. Source path must be regular single-link nonwritable; no raw source inspection before custody. Both platform hashes can be bound without TEST extraction.
From full verified controller checkout, after separate lock and SHIFT custody approval:
```bash
set -euo pipefail
umask 077
export PYTHONPATH="$PWD/src:$PWD/tools" PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/iot/thesis-s1-c/runtime/controller-venv/bin/python
CONTROL=/home/iot/thesis-s2-c-protected
STAGE=S2-SHIFT
ROLE=shift
ROOT="$CONTROL-$ROLE"
controller() { "$PY" -B tools/s2_trusted_controller.py --control "$CONTROL" --stage "$STAGE" "$@"; }
"$PY" -B tools/prepare_s2_empirical_custody.py --stage "$STAGE" extract
for fold in 0 1 2 3 4; do controller prepare "$fold" --root "$ROOT"; done
"$PY" -B tools/prepare_s2_empirical_custody.py --stage "$STAGE" propose
```
STOP for exact registry clearance and researcher execution approval. Install approvals.json in control/role and root-attested role-execution.json binding exact approval bundle/registry/receipt. Then separately authorized:
```bash
controller precommit
for fold in 0 1 2 3 4; do controller execute "$fold"; done
controller close
```
Retain each actual invocation exit/time privately. Stop on failure; exact abort fold registry scope for preconsume failure after precommit, quarantine/cleanup/close for consumed failure, no retry. Terminal independent ENG/RES review only after closure; install root-attested shift-acceptance.json exact chain/results/lock/freeze and both PASS projections only after actual timely exits and A1c/coverage/structural/reporting PASS. Then separate TEST custody and execution decisions, STAGE=S2-TEST ROLE=test ROOT="$CONTROL-$ROLE", same procedure and same base/runtime/lock, no SHIFT repeat. No new generated qualification or broad regressions required by this review. Actual empirical deployment compatibility remains to be demonstrated under separate authority; no server access, fitting, protected data, execution, official lock or merge. ENG STOP.
