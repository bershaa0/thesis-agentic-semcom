# ENG ONLY — S2 independent software verification

2026-12-06 | **Overall software acceptance FAIL / HOLD.** Exact requested 48/48 independently reproduced PASS; six additional required-contract probes FAIL (generated-only). No physical deployment or guest launch. No empirical fitting, tuning, private A1b record or protected payload access. Stop before physical qualification until bounded CDX correction and affected independent acceptance. No RES deliverable.

## 1. Authority and exact reviewed identity

Implementation 73060d3ae43c741fba2fddf6506b9aea5df2aebf; CDX publication de0af494f94a73665fbe117d77757d0152b16ac5, report handoffs/CDX_S2_implementation_report.md blob a806ab973e8b1d5a445e9b2b12a9a53dc34ebf61. Central d7fb208d054bc83a04a6dfb424da2ab0e9fdf5f7. RES base 93d557feee7030af8004ab01f3ede606e14b0e82; overriding tuning d96a3e26e7ad6638e3933ecff6f291201901fef1; ENG final 6a94c14faf39d731a12d379a7716c4c6d571f78f; approval a2b551fb255692a280285a59b2e14885b47e21b1; workflow d0d655f0ee172b10e4d097da5dad0a06aed974ac. Directly retrieved governing records and exact implementation source. GitHub compare base 9203be771fcfbb067b578882e0aa7be88ae0018d -> implementation: merge base exactly accepted production, ahead3 behind0, 21 changed paths, 19 added and two modified, all within §8. Implementation -> CDX publication ahead1 behind0, only report. Two existing changes: src/thesis_lab/s1_pilot.py (4 additions/1 deletion, numeric prior factoring) and tools/s1_trusted_controller.py (27 additions/23 deletions, media/launch factoring). No changed signed route, original S1 settings, normative or existing tests. No dependency additions. Source reviewed through exact Git blob retrieval and scratch byte identity checks; no full Git clone/archive identity claim. Guest 43-member manifest independently reconstructed exact SHA256 4915f97a7029230ca485c8ae515e514e152813f6417f41f45edd0366e7b72364, matches CDX. S2 settings raw 6eaeb494f66808705a24e281acf64c132d95d58a86f79dff259c326211d29447, S1 settings raw c1b392d28520278965f39605d5de2a5a2202d4d327abc16e9b5f02954b799f62, composite settings fingerprint ce16595480fca37de3a68105382bab8c9513f382fe2b0a3c735b9523f2d800a9. Historical accepted 184/184, P1–P3, G1–G4 and T1–T3 retained only for unchanged mechanisms, not fresh S2 acceptance.

## 2. Actual independent execution and evidence custody

Host host_1681c0106c31b35e, as iot; fresh isolated verification scratch /tmp/eng-s2-73060d3-independent-20261206, exact source tree under source; no project deployment directories touched. Staging operations script_job_bdc7bc6035144e6f9a90a4ff7a885dba, script_job_c0f179016815496bacd80174c2ac1fd8, script_job_49cf040fc88e4dc8a57d80b7d0c88cdf, script_job_b3780ca2ed3d4e619c03a00ac7f138b6, script_job_639b9a3514a24b169b54cc7fbc030822, script_job_91426c008d654d9b8426b815aa645f56, script_job_9393abaf41a7435d8eeaa2d305a79eee, script_job_ee208e3e95a54fbab1cf67e711eaa080 each exit0. First orchestration call hit tool-call count limit after two successful batches; resumed at next unstaged members, no repeated test execution. Exact UTF-8 bytes verified against Git blob SHA1 before scratch write. 58 relevant source/test/fixture files staged, not the entire CDX archive. All 21 changed file SHA256 independently match CDX list (script_job_2fe45943d486430e8749c99c9f00e4b7). Code manifest recheck after execution matches all 43. Approved wheel ZIP 8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105 independently rehashed. Existing pinned Python executable /home/iot/thesis-s1-c/runtime/cpython-3.13.5/python/bin/python3.13, not system PATH; fresh scratch venv --without-pip, offline install from wheels only, pinned constraints and editable .[dev], pip check PASS, exact package import under scratch. No host configuration changes. Python3.13.5 Clang20.1.4, Linux6.11.0-26-generic x86_64, glibc2.39, OpenSSL3.0.13, ACL tools2.3.2; same approved Python/dependencies, host compiler/kernel differ from CDX test environment and are disclosed. PYTEST_DISABLE_PLUGIN_AUTOLOAD=1, PYTHONDONTWRITEBYTECODE=1, OMP_NUM_THREADS=1, LC_ALL=C.UTF-8; PIP_NO_INDEX=1. Original SyntheticOnly guard plus S2 physical tool and protected deployment path guard. No signing-key generation or physical tools invoked by tests. Existing ACL tools used on temporary generated fixtures; no host ACL changes outside scratch.

Job job_df0b358dfeb2, exit0, 116.04s, complete output directly retrieved. Two independent parallel test batches, 32 new nodes PASS 104.18s; 16 exact affected S1 nodes PASS 25.79s; zero failure/skip/protected attempts. Exact 16 legacy selection digest 783fd92f75ac574eb5b279ba5644e0ae89b9dc2e349aaabc2ad3d8237e90702b. Bash -n on actual S2 builder PASS. No physical builder invocation. Positive local_runtime and verify_code_runtime on actual 43-member code in generated dev runtime PASS (script_job_b103003bb2f44a1b9a811aa4242d3224, exit0); generated test runtime hash 9661e6c7b4872fc0287b593ad8bbca28a2318ac28e584129f17e36791c495b93, deps c01899b60b21ffd95a365db005926809f33949ff4383f97a24f91e1a96e59124; not a guest production runtime certificate. Exact source and runtime claims remain bounded to these observed checks.

Reproduction: in the verified scratch source, using the new offline venv, PYTHONPATH=source/tools, run python -u tools/run_s2_trusted_checks.py --basetemp=../tmp-generated tests/test_s2_*.py; second run same guarded runner --basetemp=../tmp-legacy with exact 16 IDs in appendix transcript. Actual absolute basetemp paths under scratch. Full retained transcripts and independent probe code appended below; hash-bound scratch copies retained. The environment transcript records exact install and dependency versions. No raw membership/protected evidence published.

## 3. Coverage and minimum findings

| Group | Disposition | Observed evidence / remaining issue |
|---|---|---|
| V1 | FAIL admission; core fits PASS | Actual three-fit counters in fitted fixture: full40, inner opposite20 each. Portable exact live predictions, complete 40×34 keys, own-training climatology, single-class rejection, no final family before tune. Generated historical helper tests pass, full historical integration E01/E02 fails. |
| V2 | Local artifact checks PASS, admission HOLD | Exact model/tree/lineage/OOF scope, 40 complete endpoint/key streams, six substitution negatives, extra raw-pred.csv rejected by worker inventory. fitted fixture disables _fit before PRED reconstruction and actual TUNE worker/rebuild. No raw pred member used by TUNE, exact accepted own-fold upstream binding checked by worker; actual closed upstream authority E06 remains deficient. |
| V3 | PASS generated | 80 candidate traces, one full predictor stream per tune engine, both non-anchor options win independently on generated cases, ties anchor, missing row rejects. Exact rational equal-engine first-warning loss, no extra byte-price, no other tuning. |
| V4 | PARTIAL | Actual six family scopes each 40 OOF engines, strict zero/positive W veto despite negative mean, distinct engine support, feasible reference fallback; selected alternative thresholds propagated to policy adapters, full G1600 and edge common3/4. Source constructs final families after selection from derived OOF only, paid/free and postdebit branches, per-action OOF comparator and exact reused B1 arithmetic. Need small mock full/cf selected threshold/reporting lineage check and explicit complete reference/forecast binding assertion, no new scientific rule. |
| V5 | PARTIAL | Ten exact TUNE files, frozen manifest excludes self, byte rebuild on retained generated local data with no _fit, wrong inventory rejects, administrative prerequisite/upstream hash changed without local scientific byte change. Future mandatory registry incomplete F04 below. Existing protected-stage mock gates retained, no real shift/test implementation required. |
| V6 | FAIL | Generated stage consume/claim ordering, restart quarantine, preconsume abort, no retry after selection, all-five generated pred closure, atomic seal and simulated detached PRED harvest pass. E03–E06 show additional admission/release gaps. Foreign fixture mutation tests candidate selection only; whole TUNE reconstruction changes aggregate administrative fields. Combine bounded full-artifact sibling-world/no-raw-pred guard in existing workflow test, not another broad suite. |
| V7 | PASS affected subset | All 16 requested S1 nodes independently pass; exact shared numeric factoring and media/ACL/launch regression coverage retained. No unrelated historical rerun. |

### F01 — Historical admission integration (E01/E02; required correction)
src/thesis_lab/s2_trusted.py historical_admission line389 opens confirmation_root/f"fold{fold}.json"; documented actual a1b-confirmed files fold0-manifest.json ... fold4-manifest.json from prior authorized documentary inspection script_job_381b2367290e4c3b9225a2e36efc01e9 in accepted ENG proposal cf6a1bdad2f0304917b8a129fbd5fab4395dda97. No new actual private record access. E01 constructs exact generated documentary layout with all five real typed schedules, generated journal chain/claims/approval projections and generated substitute pins; fails FileNotFoundError at fold0.json. Fix exact names in code, never rename/rewrite original confirmation or create production aliases. E02 uses only generated short-name aliases to isolate second issue: actual historical admission succeeds even after generated custody/fold0-membership.json is changed. s2_scope.py line278 only require_hash(manifest["membership"]); doesn't check actual historical membership record. Fix raw hash of exact existing root/custody/fold{k}-membership.json vs pinned selected manifest field and check its canonical membership/ordered reserve and schedule consistency with accepted Decision A; use previously accepted membership identity, no new source traversal. Generated full historical adapter positive actual file names and changed/missing membership negative. All A1b raw pins otherwise match accepted documentary values in source (confirmation, five manifests, schedule/result/seal, historical ledger/terminal/reviews). Actual private semantic compatibility still pending separate authorized custodian binding review. accepted-s1-terminal.json expected in S2 control root: future custodian must stage byte-exact accepted S1_TERMINAL_VERIFICATION.json with accepted digest, not regenerate. No actual historical records opened here.

### F02 — Stage approval namespace and named authority (E03/E04/E05)
src/thesis_lab/s2_trusted.py approvals lines53–88: generated registry can use reserved empirical CONTROL as Path object and derived generated sibling; no actual path opened or created in probe E03. tools/s2_trusted_controller.py prepare path branch permits approved empirical ROOTS for synthetic spec, and StageLedger lock is entered before explicit namespace validation. Required: closed canonical stage mode/control/root validation before any lock/media/journal creation; generated roots separate from reserved empirical control/pred/tune and -media siblings; empirical only approved exact singleton roots and matching empirical mode; reject generated root reuse, alias/ancestor overlap where relevant, no privilege changes. Preserve generated scratch fixtures and approved future generated physical namespaces. E04: same principal with case/whitespace variant accepted; compare strip().casefold() distinct as accepted S1 check_evidence. E05: empty protocol reference passes after self-consistent rebind. Require nonblank accountable protocol reference and reviewer/researcher distinct named records; no claim cryptographic nonrepudiation. Keep existing trusted operator assumption, not adversarial security subsystem. Check prior independent ENG/RES acceptance reference strings nonblank and distinct. Add focused denial cases using Path objects/mock files only.

### F03 — Upstream PRED terminal release validation (E06)
src/thesis_lab/s2_trusted.py accepted_pred_closure lines398–428: actual prior approvals validated but returned reviewer/researcher identities unused; verifies event names, seal summary and claim vs consume, not exact authorize release, consumed projection, launch descriptor/ISO, event ordering/count or fold binding. E06 metadata-only generated ledger has deliberately wrong fold0 authorize digest and mismatched generated descriptor digests; chain and acceptance digest rebuilt self-consistently, accepted_pred_closure incorrectly returns acceptance. This is a closed-contract consistency defect, not proof of adversarial production compromise. Fix reconstruct exact Release and Consumed from prior registry and actual approval records; require exact 27 event sequence (precommit, five ordered authorize/consume/input-sealed/launch/sealed chains, close), correct scopes/fold and release/claim/consumed hashes, ISO equality, descriptor digest, actual seal summary and exact parent/upstream bindings. Retain independent terminal acceptance requirement and actual upstream file verification in bind_upstream/read_upstream. Add isolated generated release/descriptor/ISO/consume/order substitutions, positive exact closure. No S1 change or new stage.

### F04 — Frozen mandatory reporting registry completeness (static + actual generated artifact)
src/thesis_lab/s2_workflow.py reporting_registry lines74–121. Actual generated artifact has 3793 distinct keys, reported in script_job_c376ac36977243ad9cb1b112d08b4aa2 exit0. Contains marginal-KS/Wasserstein-1 but no explicit marginal probability distributions or paired predictor lineage key/compound schema mapping (required RES base §6; inherited S0 MANDATORY includes risk_marginals and paired_predictor_lineage). A1c-paired-binary-Brier alone has no explicit coverage/structural gate mapping. Retained PRED lineage is not future paired full/inner shift stream lineage. B1 stored family artifacts support evidence; do not duplicate if mapping sufficient. Require explicit versioned registry/compound metric mapping for all RES §6 and S2-08 quantities including full/inner same-key lineage, marginal distributions, A1c actual coverage/structural disposition, B1 matched/omitted support, exact statuses/zero decisions and R3 availability/denominators; use existing diagnostic semantics, fixed E_req cohort plans and protected keys deferred until separately authorized role release. No real shift/test runner or new metric thresholds. Add generated registry completeness and selected-threshold full/cf mock; ensure exact frozen digests and no fabricated zero reasons. This was static/retained artifact inspection, not an additional pytest failure.

### Actual targeted probes
Six scratch-only tests E01–E06 all FAIL expected contract assertions on exact implementation, script_job_a80463ef04a04b1c8bc320d38a8d2f77 exit1, 1.08s pytest, zero protected attempts. They are separate from requested 48/48. Full source and transcript appended. Generated metadata fixture exercises historical decoder's empirical-pilot string with substituted generated pins, not an actual empirical release, fit or source; journal written only in scratch. E06 uses intentionally malformed generated metadata, no guest. No production modification. Required bounded CDX correction within existing allowlist: s2_trusted.py, s2_scope.py as needed, s2_trusted_controller.py, s2_workflow.py, existing new S2 test files, README/guest evidence paths only if concrete necessary; no change accepted S1 modules/settings/tests unless separate bounded approval. Add these six regression cases (tighten E06 to isolate each field), registry mapping and one combined generated full S2 controller prepare/execute/harvest mocked path (PRED then TUNE), with no-fit/raw-pred-open sentinels, selected alternative full/cf propagation, sibling variation and actual stage failure after selection before freeze. Existing test fixture fitted already denies _fit in TUNE/verification, no need repeat unaffected standalone predictor tests solely for this. Reproduce affected 32 S2 nodes plus new cases on corrected commit; retain 16 affected S1 result unless shared code touched; do not repeat broad historical qualification. One correction round recommended, not authorized by this report.

## 4. Controller and guest builder integration review

Actual s2_trusted_controller.py and run_s2_trusted.py, S2 build_guest_base.sh/service/README, shared S1 media and runtime primitives examined. Positive code/runtime check above, bash syntax pass; no actual install. Builder requires fresh authorized code-only Ubuntu24.04 amd64 guest with no /opt/s1, authenticated CPython3.13.5 executable and exact wheel ZIP, 43-member approved source, no network/dependency changes, fixed worker2111:2111. Corrected tmpfiles rule d /run/s1/output - - - - retained, fstab S1_RESERVE ISO9660 ro and S1_OUTPUT ext4 rw nodev,nosuid,noexec; fixed noninteractive unit -IB, PrivateNetwork/Devices, NoNewPrivileges, no capabilities, output root ownership check. Host controller must use production-only offline dependency inventory matching guest runtime exactly (not .[dev] test venv). Shared S1 effective XML, paused admission, QEMU process/ACL, backing, immutable base/input and sibling checks retained; exact S2 descriptor schema/plan/stage, path/media check and stage dispatch. Actual tests simulate physical tools; no evidence actual S2 VM launched, memory/ISO or installed runtime passed. F01–F03 are concrete admission defects; F04 registry contract deficiency. No additional fatal builder syntax defect established. Complete guest journal persistence and memory accounting not demonstrated by current builder (StandardOutput/Error=journal alone does not guarantee persistence). Before freezing authorized generated base, verify existing persistent journal and memory accounting; if absent, minimal code-only guest instrumentation/persistence within approved unit/builder/worker paths with explicit approval, not host changes. Do not claim unavailable guest logs. Generated controller full-path mock and actual target check remain required after correction.

## 5. Minimum subsequent generated physical qualification procedure (proposal ONLY)

Precondition: corrected exact commit, independent affected software PASS, researcher separate generated-only build/deployment/qualification authority, exact generated roots, named operator/reviewer, no empirical roots. No real A1b, source or protected rows. Fresh code-only S2 base, reuse approved host Ubuntu/libvirt/QEMU, pinned tools/ACL policy, CPython/wheels and domain template, no host installer, reboot, networking or service repair. Verify actual corrected guest-source manifest and Git identities (new code digest after correction), build inside authorized clean guest only; record provenance, runtime exact hash and dependency inventory, guest unit, mount rule, immutable base hash, interpreter/tool/platform hashes. Fresh production-only controller venv matching guest dependencies; no shared mutable S1 base or old consumed media. One actual guest at a time; ceilings 4 vCPU,8192MiB,4GiB output, start 1GiB only after measured adequate generated workload/explicit size approval; otherwise approve exact larger size within ceiling before consumption. Stop on insufficiency, no scope retry.

Use synthetic-only generated IDs and deterministic full-length feature generator from existing generated_frame fixture, prospectively set length360 cycles (40×360 PRED and 20×360 TUNE, 21 generated sensor columns, no real trajectory distribution claim); disjoint local roles, exact two20 groups, both classes; same approved model settings and all six profile/rate families. Record generator code/seed/length/data hashes and required counts before any outcome. All five descriptors and generated plans static binding/unique UUID/run/media checks; no empirical IDs. Exact stage registry/approvals and generated confirmation as code requires, all five precommitted before outcomes. Example controller CLI after corrected code and separate authorization: python tools/s2_trusted_controller.py --control CONTROL --stage S2-PRED prepare FOLD --root ROOT, then precommit, execute 0, close as permitted. Use approved exact paths and actual pinned tools/config, not literal placeholders. Only synthetic-audit authority.

Important existing gate: accepted_pred_closure requires all-five PRED scopes SEALED before TUNE. One physical PRED alone cannot lawfully authorize production-controller TUNE. Minimum two physical guests requires explicit generated-only qualification protocol: physical PRED fold0 using actual controller and real detached harvest; remaining four generated PRED scopes software simulations using actual generated fits, exact retained artifacts and no-fit reconstruction, existing StageLedger generated fixture mechanics under the SAME precommitted synthetic-audit registry, with separately identified simulated input/launch evidence and explicit per-fold simulation labels in qualification report. Never describe simulated ledger launch events as physical guest execution; never use such evidence for empirical admission. This is a proposal requiring researcher approval of generated hybrid evidence protocol and exact harness, not a claim currently deployed or validated. All-five generated closure accepted only in synthetic-audit, independent review of actual fold0 physical and other four software dispositions; then exact separate generated TUNE approval with own fold0 actual sealed PRED artifacts. If simulated closure is not approved, STOP and obtain narrow alternative (five actual generated PRED guests or approved generated-only test harness); do not weaken actual all-five PRED gate, forge physical proof or add empirical stage. TUNE fold0 actual generated guest with full-length tune payload and ONLY accepted own-fold numeric/OOF derived artifacts; exact 80 traces and six final families with 40 OOF engines, all ten artifacts and no-fit reconstruction. After successful fold0 TUNE seal, explicitly abort exact next fold1 before consume using abort 1 REGISTRY_SHA SCOPE_SHA and terminal close; fold0 SEALED, fold1 STOP, 2–4 NOT_ATTEMPTED. Generated physical qualification not all-five empirical acceptance. No further guest starts.

Capture one complete evidence packet per actual guest: exact precommit/approval/release/consume/claim/ISO and descriptor identities, actual ordered controller stdout/stderr and exit status, wall-clock timings (prepare, ISO creation, guest boot/worker, shutdown, harvest/reconstruction, total), actual ISO logical bytes/hash, output disk capacity and allocated bytes, artifact per-file bytes/hash, total harvested bytes and ext4 free/used space via read-only guestfish; check input and output inventories, immutable base/input hash and overlay backing chain, exact initial ext4 root uid/gid2111 mode0755. Measure actual memory, not configured ceiling alone: sample QEMU process RSS/VmHWM or equivalent authorized cgroup/libvirt memory statistics while active, distinguish host QEMU vs guest worker peak; record worker memory peak/CPU/runtime from persistent service journal (verify accounting or narrowly approved code-only measurement), controller peak RSS if available; missing measurement explicit STOP before capacity acceptance, no estimates promoted to actual. Sample with bounded interval e.g.2s, record timing and limits; measure actual output size against approved cap, no truncation/drop of mandatory artifacts. Record elapsed worker time within approved timeout and tool job limits; if uncertain interruption quarantine, no retry. Exact effective XML while paused, actual emulator hash/PID/start/UID/GID/groups/AppArmor enforce, allowed fallback only, no NIC/shared channels, correct three disks/DAC/readonly mounts; retain complete media ACL intent/restored and process records, shutdown/no residual domain, exact inode/hash/owner/access restoration, no sibling changes. Guest service journal complete from retained overlay after verified detached shutdown, offline read-only extraction only; include actual fixed worker invocation/runtime/mount/UID and exit evidence, not inference from controller seal alone; no interactive guest console/network/agent. Verify journal persists and capture guest-side measurement before deployment, otherwise bounded approved instrumentation. Read-only harvest all expected files, reject extras/symlinks and empty lost+found requirement, exact canonical reconstruction with fit prohibited, durable seal and terminal close/claims, full output transcript and hashes.

Historical preservation: before/after rehash only approved existing historical ledger/evidence pins (including accepted S1 terminal ledger) under separate lawful read-only authority, no historical payload or private A1b reopening for generated qualification; preserve existing S1 base/roots/claims/media untouched, no broad historical media rehash. Docker service baseline and periodic state/MainPID/activation monotonic timestamp; sample thesis domains active count/identity and unrelated services before/during/after, no interruption or multiple guests, distinguish sampling from continuous proof. Final no active guest or pending ACL, historical hashes unchanged. If authority/measurement/cleanup missing, preserve exact evidence, fail/inconclusive, no automatic repair/restart. One targeted duplicate/interruption physical scenario only if corrected admission/recovery mechanism changes retained T3 assurance; otherwise affected generated software denial and retained T3. Independent ENG review after actual generated target, not physical PASS here.

## 6. Generated artifact measurements and final disposition

Independent short34-cycle generated fixture exactly matches all 15 CDX retained artifact hashes (script_job_2fe45943d486430e8749c99c9f00e4b7); PRED total174802 bytes; TUNE total17862312 bytes; input projection265868 bytes; TUNE worker software32.07485169600113s, reconstruction31.913991711999188s; measurement.json SHA256 11bc1bee23a608738e85d7d830120cb8610e7183d33653c02509858f982192ec. These are generated software timings/file bytes, not actual ISO, full-length capacity, guest RAM or physical execution. TUNE reference-plans.json14410422 bytes, branch-evidence883264, estimator-families1508669, registry650459, candidate-measurements354499. Actual source manifest and all changed file hashes verified; no empirical content in publication.

FAIL/HOLD overall despite original 48/48 PASS. Six independently reproduced additional contract failures and static reporting gap must be resolved. CDX minimum correction F01–F04 and targeted verification, then separate researcher generated qualification authority; no redesign or extra stages. Historical accepted S1 and A1b unchanged, no actual historical rehash in this review because private records prohibited; no claim new historical preservation inspection. Trusted operator/source-to-package attestation, historical failed-media documentation and weaker argv0 process identity fallback retained. No adversarial privileged-host isolation or rollback claim. Branch base central status selected absent separate explicit base; no merge. No tests skipped due environment; staging call-count interruption recovered before execution; no duplicate 48-node run. Additional probes deliberately fail; no silent fixes. Physical qualification NOT AUTHORIZED, B2 UNVERIFIED, final readiness INCONCLUSIVE, PREREG UNLOCKED, D-013 dormant, Phase3B NOT AUTHORIZED. ENG STOP.

## Appendix A — Actual independent evidence hashes and full transcripts
- environment.txt: aa0290b5d848e2ed97085bdf8a184f9a11b2805d935ea3672c25bc26dd17b4f4
- legacy.txt: ebe7e50a1befdbfdf09d7a5973a6709747fb48d653a2bf33f4efc16e836d381b
- generated.txt: 90e61d2dafd5644227c0c19e2d0852751c0591db77e6d3b0a26484e6c884d852
- eng-targeted.txt: 69651d10f7a862f89b2d3bc5b45eec6e40167b5fecdd12974e375ac091e58b88
- eng_targeted.py: bf85744167f4d68fd3ac997b3c025b65ff1ac346152f58c5996c952de50f02fb
- source.sha256: 4915f97a7029230ca485c8ae515e514e152813f6417f41f45edd0366e7b72364

### environment.txt
```text
Python 3.13.5 (main, Jun 12 2025, 12:40:22) [Clang 20.1.4 ]
Linux 6.11.0-26-generic x86_64
glibc 2.39
OpenSSL 3.0.13 30 Jan 2024 (Library: OpenSSL 3.0.13 30 Jan 2024)
getfacl 2.3.2
setfacl 2.3.2
Looking in links: /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/pip-25.0.1-py3-none-any.whl
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/setuptools-80.9.0-py3-none-any.whl
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/wheel-0.45.1-py3-none-any.whl
Installing collected packages: wheel, setuptools, pip
Successfully installed pip-25.0.1 setuptools-80.9.0 wheel-0.45.1
Looking in links: /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels
Obtaining file:///tmp/eng-s2-73060d3-independent-20261206/source
  Checking if build backend supports build_editable: started
  Checking if build backend supports build_editable: finished with status 'done'
  Preparing editable metadata (pyproject.toml): started
  Preparing editable metadata (pyproject.toml): finished with status 'done'
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/numpy-2.5.5-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/pandas-3.1.1-cp313-cp313-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/scikit_learn-1.9.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/pyyaml-6.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/matplotlib-3.11.2-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/pytest-9.2.0-py3-none-any.whl (from thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/contourpy-1.4.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/cycler-0.12.1-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/fonttools-4.69.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/kiwisolver-1.5.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/packaging-26.4-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/pillow-13.0.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/pyparsing-3.3.3-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/python_dateutil-4.0.0-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/iniconfig-2.3.1-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/pluggy-1.7.0-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/pygments-2.21.0-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/scipy-1.18.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/joblib-1.6.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/narwhals-2.29.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/threadpoolctl-3.8.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/cloudpickle-3.1.3-py3-none-any.whl (from joblib>=1.4.0->scikit-learn->thesis-lab==0.1.0)
Processing /tmp/eng-s2-73060d3-independent-20261206/dependencies/wheels/tzdata-2026.6-py2.py3-none-any.whl (from python-dateutil>=2.7->matplotlib->thesis-lab==0.1.0)
Building wheels for collected packages: thesis-lab
  Building editable for thesis-lab (pyproject.toml): started
  Building editable for thesis-lab (pyproject.toml): finished with status 'done'
  Created wheel for thesis-lab: filename=thesis_lab-0.1.0-0.editable-py3-none-any.whl size=1364 sha256=64fe876c445764485b5bca7ec5396d45886208f009d7766ad42b7e270ff47cb0
  Stored in directory: /tmp/pip-ephem-wheel-cache-xpam24hd/wheels/42/ec/76/a9ebdfa26307581eb285132e63c5139a627606c891c04fd995
Successfully built thesis-lab
Installing collected packages: tzdata, threadpoolctl, pyyaml, pyparsing, pygments, pluggy, pillow, packaging, numpy, narwhals, kiwisolver, iniconfig, fonttools, cycler, cloudpickle, scipy, python-dateutil, pytest, joblib, contourpy, scikit-learn, pandas, matplotlib, thesis-lab
Successfully installed cloudpickle-3.1.3 contourpy-1.4.0 cycler-0.12.1 fonttools-4.69.1 iniconfig-2.3.1 joblib-1.6.0 kiwisolver-1.5.1 matplotlib-3.11.2 narwhals-2.29.0 numpy-2.5.5 packaging-26.4 pandas-3.1.1 pillow-13.0.0 pluggy-1.7.0 pygments-2.21.0 pyparsing-3.3.3 pytest-9.2.0 python-dateutil-4.0.0 pyyaml-6.0.4 scikit-learn-1.9.1 scipy-1.18.1 thesis-lab-0.1.0 threadpoolctl-3.8.0 tzdata-2026.6
No broken requirements found.
cloudpickle==3.1.3
contourpy==1.4.0
cycler==0.12.1
fonttools==4.69.1
iniconfig==2.3.1
joblib==1.6.0
kiwisolver==1.5.1
matplotlib==3.11.2
narwhals==2.29.0
numpy==2.5.5
packaging==26.4
pandas==3.1.1
pillow==13.0.0
pip==25.0.1
pluggy==1.7.0
Pygments==2.21.0
pyparsing==3.3.3
pytest==9.2.0
python-dateutil==4.0.0
PyYAML==6.0.4
scikit-learn==1.9.1
scipy==1.18.1
setuptools==80.9.0
thesis-lab==0.1.0
threadpoolctl==3.8.0
tzdata==2026.6
wheel==0.45.1
/tmp/eng-s2-73060d3-independent-20261206/source/src/thesis_lab/__init__.py
```

### legacy.txt
```text
No entry for terminal type "unknown";
using dumb terminal settings.
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /tmp/eng-s2-73060d3-independent-20261206/venv/bin/python
rootdir: /tmp/eng-s2-73060d3-independent-20261206/source
configfile: pyproject.toml
collecting ... collected 16 items

tests/test_s1_pilot.py::test_S1_actual_nonnegative_direct_contrast_cannot_pass PASSED [  6%]
tests/test_s1_trusted.py::test_G2_tampered_result_still_fails_with_consistent_outer_digest PASSED [ 12%]
tests/test_s1_trusted.py::test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files PASSED [ 18%]
tests/test_s1_trusted.py::test_PI03_consume_burn_grants_pause_and_exact_immutable_media PASSED [ 25%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[partial] PASSED [ 31%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[create] PASSED [ 37%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[xml] PASSED [ 43%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[process] PASSED [ 50%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-grant] PASSED [ 56%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-create] PASSED [ 62%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[revoke] PASSED [ 68%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[ambiguous] PASSED [ 75%]
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[valid] PASSED [ 81%]
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[wrong-argv] PASSED [ 87%]
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[owner-drift] PASSED [ 93%]
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[nonpaused] PASSED [100%]

S0 guard: 0 protected access attempts
============================= 16 passed in 25.79s ==============================
Pytest exit 0
```

### generated.txt
```text
No entry for terminal type "unknown";
using dumb terminal settings.
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /tmp/eng-s2-73060d3-independent-20261206/venv/bin/python
rootdir: /tmp/eng-s2-73060d3-independent-20261206/source
configfile: pyproject.toml
collecting ... collected 32 items

tests/test_s2_controller.py::test_s2_worker_refuses_bad_consume_before_reading_role_payload PASSED [  3%]
tests/test_s2_controller.py::test_s2_attach_never_reads_or_constructs_iso_before_consume PASSED [  6%]
tests/test_s2_controller.py::test_s2_guest_unit_retains_fixed_worker_and_output_rule PASSED [  9%]
tests/test_s2_controller.py::test_s2_pred_worker_and_readonly_harvest_match_without_refit PASSED [ 12%]
tests/test_s2_controller.py::test_s2_runtime_refuses_partial_source_manifest PASSED [ 15%]
tests/test_s2_noninterference.py::test_s2_candidate_evidence_independent_of_foreign_files PASSED [ 18%]
tests/test_s2_policy.py::test_s2_tune_complete_and_exact_ties[risk0-0-0] PASSED [ 21%]
tests/test_s2_policy.py::test_s2_tune_complete_and_exact_ties[risk1-0-0] PASSED [ 25%]
tests/test_s2_policy.py::test_s2_tune_complete_and_exact_ties[risk2-0-0] PASSED [ 28%]
tests/test_s2_policy.py::test_s2_tune_alternative_wins_independently[value0-winners0] PASSED [ 31%]
tests/test_s2_policy.py::test_s2_tune_alternative_wins_independently[value1-winners1] PASSED [ 34%]
tests/test_s2_policy.py::test_s2_policy_rates_and_selected_threshold_propagate PASSED [ 37%]
tests/test_s2_policy.py::test_s2_strict_w_and_distinct_engine_support PASSED [ 40%]
tests/test_s2_predictor.py::test_s2_exact_three_fits_and_no_refit_complete_oof PASSED [ 43%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[missing] PASSED [ 46%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[duplicate-cycle] PASSED [ 50%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[wrong-model] PASSED [ 53%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[endpoint] PASSED [ 56%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[nonprobability] PASSED [ 59%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[foreign-role] PASSED [ 62%]
tests/test_s2_predictor.py::test_s2_training_rejects_single_class PASSED [ 65%]
tests/test_s2_scope.py::test_s2_scope_exact_payload_and_role PASSED      [ 68%]
tests/test_s2_scope.py::test_s2_document_raw_pin_precedes_decode PASSED  [ 71%]
tests/test_s2_scope.py::test_s2_historical_exact_five_and_reject_replacement PASSED [ 75%]
tests/test_s2_trusted.py::test_s2_stage_consumption_and_restart_quarantine PASSED [ 78%]
tests/test_s2_trusted.py::test_s2_tune_requires_separate_closed_pred_and_approval PASSED [ 81%]
tests/test_s2_trusted.py::test_s2_preconsume_abort_no_retry PASSED       [ 84%]
tests/test_s2_trusted.py::test_s2_upstream_inventory_and_consume_bindings PASSED [ 87%]
tests/test_s2_trusted.py::test_s2_atomic_seal_requires_actual_reconstruction[False] PASSED [ 90%]
tests/test_s2_trusted.py::test_s2_atomic_seal_requires_actual_reconstruction[True] PASSED [ 93%]
tests/test_s2_trusted.py::test_s2_five_real_generated_pred_seals_bind_tune_registry PASSED [ 96%]
tests/test_s2_workflow.py::test_s2_selected_families_once_and_deterministic_freeze PASSED [100%]

S0 guard: 0 protected access attempts
======================== 32 passed in 104.18s (0:01:44) ========================
Pytest exit 0
```

### eng-targeted.txt
```text
No entry for terminal type "unknown";
using dumb terminal settings.
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /tmp/eng-s2-73060d3-independent-20261206/venv/bin/python
rootdir: /tmp/eng-s2-73060d3-independent-20261206
collecting ... collected 6 items

../eng_targeted.py::test_E01_actual_documentary_filename_shape FAILED    [ 16%]
../eng_targeted.py::test_E02_historical_membership_artifact_mismatch_rejected FAILED [ 33%]
../eng_targeted.py::test_E03_generated_authority_cannot_admit_empirical_control_namespace FAILED [ 50%]
../eng_targeted.py::test_E04_normalized_same_principal_denied FAILED     [ 66%]
../eng_targeted.py::test_E05_empty_protocol_reference_denied FAILED      [ 83%]
../eng_targeted.py::test_E06_prior_release_digest_mismatch_denied FAILED [100%]

=================================== FAILURES ===================================
__________________ test_E01_actual_documentary_filename_shape __________________

tmp_path = PosixPath('/tmp/eng-s2-73060d3-independent-20261206/tmp-eng-targeted/test_E01_actual_documentary_fi0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x773314418fc0>

    def test_E01_actual_documentary_filename_shape(tmp_path,monkeypatch):
        root,confirm,terminal,settings=generated_history(tmp_path,monkeypatch)
>       assert len(historical_admission(root,confirm,terminal,settings))==5
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

../eng_targeted.py:115: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/thesis_lab/s2_trusted.py:389: in historical_admission
    manifest = historical_fold(private_bytes(confirmation_root/f"fold{fold}.json"),
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

path = PosixPath('/tmp/eng-s2-73060d3-independent-20261206/tmp-eng-targeted/test_E01_actual_documentary_fi0/generated-history/custody/a1b-confirmed/fold0.json')

    def private_bytes(path):
        """Read one immutable, owner-only file beneath a private immediate parent."""
        import os
        from pathlib import Path
        import stat
    
        path = Path(path)
        if not path.is_absolute() or path.parent.resolve() != path.parent:
            raise PermissionError("historical record path must be canonical")
        directory = path.parent.stat()
        if directory.st_uid != os.getuid() or directory.st_mode & 0o077:
            raise PermissionError("historical custody directory must be owner-only")
>       with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW), "rb") as stream:
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       FileNotFoundError: [Errno 2] No such file or directory: '/tmp/eng-s2-73060d3-independent-20261206/tmp-eng-targeted/test_E01_actual_documentary_fi0/generated-history/custody/a1b-confirmed/fold0.json'

src/thesis_lab/s2_scope.py:181: FileNotFoundError
__________ test_E02_historical_membership_artifact_mismatch_rejected ___________

tmp_path = PosixPath('/tmp/eng-s2-73060d3-independent-20261206/tmp-eng-targeted/test_E02_historical_membership0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x7733144190f0>

    def test_E02_historical_membership_artifact_mismatch_rejected(tmp_path,monkeypatch):
        # Short aliases only in the generated fixture isolate the second defect.
        root,confirm,terminal,settings=generated_history(tmp_path,monkeypatch,expected_names=False)
        assert len(historical_admission(root,confirm,terminal,settings))==5
        (root/"custody/fold0-membership.json").write_bytes(canonical({"changed":True}))
>       with pytest.raises(PermissionError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE PermissionError

../eng_targeted.py:123: Failed
____ test_E03_generated_authority_cannot_admit_empirical_control_namespace _____

    def test_E03_generated_authority_cannot_admit_empirical_control_namespace():
        # Path object only; do not open or create the actual control path.
        registry,evidence=records(CONTROL)
>       with pytest.raises(PermissionError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE PermissionError

../eng_targeted.py:130: Failed
__________________ test_E04_normalized_same_principal_denied ___________________

tmp_path = PosixPath('/tmp/eng-s2-73060d3-independent-20261206/tmp-eng-targeted/test_E04_normalized_same_princ0')

    def test_E04_normalized_same_principal_denied(tmp_path):
        registry,evidence=records(tmp_path)
        evidence["reviewer"]["name"]="same named principal"
        evidence["researcher"]["name"]=" SAME NAMED PRINCIPAL "
        evidence["researcher"]["reviewer"]=identity(evidence["reviewer"])
>       with pytest.raises(PermissionError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE PermissionError

../eng_targeted.py:139: Failed
___________________ test_E05_empty_protocol_reference_denied ___________________

tmp_path = PosixPath('/tmp/eng-s2-73060d3-independent-20261206/tmp-eng-targeted/test_E05_empty_protocol_refere0')

    def test_E05_empty_protocol_reference_denied(tmp_path):
        registry,evidence=records(tmp_path)
        evidence["protocol"]["reference"]=""
        registry=replace(registry,protocol=identity(evidence["protocol"]))
        evidence["reviewer"].update(registry=registry.fingerprint,protocol=registry.protocol)
        evidence["researcher"].update(registry=registry.fingerprint,protocol=registry.protocol,
                                      reviewer=identity(evidence["reviewer"]))
>       with pytest.raises(PermissionError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE PermissionError

../eng_targeted.py:150: Failed
________________ test_E06_prior_release_digest_mismatch_denied _________________

tmp_path = PosixPath('/tmp/eng-s2-73060d3-independent-20261206/tmp-eng-targeted/test_E06_prior_release_digest_0')

    def test_E06_prior_release_digest_mismatch_denied(tmp_path):
        pred,authority=records(tmp_path)
        reviewer,researcher=approvals(pred,authority,tmp_path)
        claims=tmp_path/"pred.claims"
        claims.mkdir(mode=0o700)
        (claims/"registry").write_bytes(canonical(pred.fingerprint))
        events=[{"event":"precommit","registry":parse(canonical(pred)),"evidence":authority}]
        seals=[]
        summary=[]
        for r in pred.requests:
            release=Release(r,pred.fingerprint,reviewer,researcher)
            con=Consumed.for_release(release)
            (claims/r.scope).write_bytes(canonical(con.fingerprint))
            manifest=identity(("generated-seal",r.fold))
            seals.append(manifest)
            # One malformed prior release identity, while the journal chain and
            # supplied acceptance hash are internally consistent.
            events += [{"event":"authorize","scope":r.scope,"release":"0"*64 if r.fold==0 else release.fingerprint},
                       {"event":"consume","scope":r.scope,"consumed":con.fingerprint},
                       {"event":"input-sealed","scope":r.scope,"iso":"a"*64},
                       {"event":"launch","scope":r.scope,"descriptor":{"generated":r.fold},"iso":"a"*64},
                       {"event":"sealed","scope":r.scope,"fold":r.fold,"manifest":manifest}]
            summary.append({"fold":r.fold,"status":"SEALED","manifest":manifest})
        events.append({"event":"close","summary":summary})
        journal=write_journal(tmp_path/"pred.sqlite",events)
        assert closed_events(tmp_path/"pred.sqlite")[1]==journal
        record={"schema":"s2-c-pred-acceptance-v1","reviewer":"generated-eng","res":"generated-res",
                "status":"PASS","confirmation":pred.confirmation,"registry":pred.fingerprint,
                "journal":journal,"seals":seals}
        tune,_=records(tmp_path,"S2-TUNE",pre=pred)
        tune=replace(tune,requests=tuple(replace(r,prerequisite=identity(record),upstream_manifest=z)
                                        for r,z in zip(tune.requests,seals)))
>       with pytest.raises(PermissionError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE PermissionError

../eng_targeted.py:186: Failed
S0 guard: 0 protected access attempts
=========================== short test summary info ============================
FAILED ../eng_targeted.py::test_E01_actual_documentary_filename_shape - FileNotFoundError: [Errno 2] No such file or directory: '/tmp/eng-s2-73060d3-independent-20261206/tmp-eng-targeted/test_E01_actual_documentary_fi0/generated-history/custody/a1b-confirmed/fold0.json'
FAILED ../eng_targeted.py::test_E02_historical_membership_artifact_mismatch_rejected - Failed: DID NOT RAISE PermissionError
FAILED ../eng_targeted.py::test_E03_generated_authority_cannot_admit_empirical_control_namespace - Failed: DID NOT RAISE PermissionError
FAILED ../eng_targeted.py::test_E04_normalized_same_principal_denied - Failed: DID NOT RAISE PermissionError
FAILED ../eng_targeted.py::test_E05_empty_protocol_reference_denied - Failed: DID NOT RAISE PermissionError
FAILED ../eng_targeted.py::test_E06_prior_release_digest_mismatch_denied - Failed: DID NOT RAISE PermissionError
============================== 6 failed in 1.08s ===============================
```

### source.sha256
```text
c1b392d28520278965f39605d5de2a5a2202d4d327abc16e9b5f02954b799f62  configs/s1_prospective_settings.json
6eaeb494f66808705a24e281acf64c132d95d58a86f79dff259c326211d29447  configs/s2_prospective_settings.json
23f8081d312f48a36d69290bfc6ee7174e1b33e4d4c36b42c45af1c912838894  handoffs/CDX_phase_2_correction_constraints.txt
4566ee5c8811cfc297f27ff181fb927ae8d1cbce9306dbc10677148913237d01  operational/s1/architecture_c/README.md
0c55820642bf9da7f72eb0f7bebe81768157d88abc204588bf8828653cf7d098  operational/s1/architecture_c/build_guest_base.sh
8c6fb5c33c2e42295d899fea5abe8845320bf45b5033d829b4a10c1f2a601da3  operational/s1/architecture_c/domain.xml
1c88c72ddff0d4f807fb5da4b0e3a6c84111429016565134ac54e20acfc5b58a  operational/s1/architecture_c/s1-trusted.service
204f9e946123c4ad4c4381f7273e8c577d0b09d7f95ab3604cf7723d6b515ed9  operational/s2/architecture_c/README.md
23ce1c80daded36b1534f9b03492e9d9a60a2e3b23711031ce9e17a837425309  operational/s2/architecture_c/build_guest_base.sh
c73d565907e6637f6ca0415d878ab8607ec688349c323fb466e4b6fecfd37763  operational/s2/architecture_c/s2-trusted.service
d2ec77f850eb04ca4ee69fb0e9e6e41d0d33f485135f3ff851ac0e87cfd65ee2  pyproject.toml
5f1440049fc7d76b84ce8385a431a36efd1eeaf2205d8dddff0a18327ec880c5  src/thesis_lab/__init__.py
ea84add18b716bc34fa3de4bd7e193b4fa16a3b8f543e8066ce6e54dd8ca93bb  src/thesis_lab/a1.py
646e98fcd3ca28feb255f394ad5d6ee810677cea1a4b8dc01bdf2fe38c6d442d  src/thesis_lab/access.py
dd5e90ae5d64267537f4fd4830b370200ec84b1d415932fcc72bb841ae3b30de  src/thesis_lab/agent.py
a26c79450f1b8a958e90d1d473bb30dbe54365ee05d3931b669ef2f057c7ad8d  src/thesis_lab/b1.py
64c9f083e8696c53f4706521115162a1184206fbd4b13a0db2a27596625cda9f  src/thesis_lab/data.py
8265e6c1b36bfeca567e2e38fa63654ce052e97ae9bfd7a2feaffe3478c46bb5  src/thesis_lab/diagnostics.py
041232ab32d3e03d5751a60e454100c6990c034bfcd1d043d86afa93f37792a3  src/thesis_lab/messages.py
7799e56591af7d2b7638060d506fab1189530e39d12782b4ac928315aa2754b3  src/thesis_lab/policies.py
5642e18507b2a207914dc8494bdc35c4757e02fce3b33a7539311d0f186cc87f  src/thesis_lab/predictor.py
597cc858b31a3fa520a51f833f597fdfc747703eae3d8b70890f183f1483f74c  src/thesis_lab/replay.py
bb3e799f61f8c8563ad140b34f5b7439de61a35249924f206a3713500873f385  src/thesis_lab/s0_diagnostics.py
b8fbf8888832f766039bea0bd47c1ceaa3a367e055f71599a60ae4b88c62d816  src/thesis_lab/s0_replay.py
abb6bdcb51ba3b73f45fdad98bb19f52652dae4d8c202b21d2f780c2ef5f560e  src/thesis_lab/s0_training.py
d795225fd7fef6d85af3ade0a6c8b5d19153f0114b119c08e89004dd56f61f4a  src/thesis_lab/s0_workflow.py
c3eac20c5a4b2ce3fbf27b17b1a40493db7fb6279801f842342a256dede0357c  src/thesis_lab/s1_control.py
4e94e378b6d076c8b814430f27bf989014fe812de8637df02defce864e717c7c  src/thesis_lab/s1_pilot.py
f5c5b658edf2f986e5f2080e888b394242372166634bf9bd19dcf37fc5cbd0ae  src/thesis_lab/s1_scope.py
f6334a7ddebdbbc4e95cc996f536660b2dda68f9bba6d12bffc470bbb3c42475  src/thesis_lab/s1_trusted.py
e5c4a56f77bc557836e219c9ea8506438c915297e80f421c526c24a80bd4d0a0  src/thesis_lab/s2_policy.py
156035dcf5f053c5083af1b218c465a9ce42ed65e5ab446d0acf230d2389ef3b  src/thesis_lab/s2_predictor.py
a035047d098d33e5447c2abe3068feaed26c0a8a3ec907d650e624d633c5693b  src/thesis_lab/s2_scope.py
b8a90d5f8407bcc500f7759e4c3d5f6de1701db144953795f74a808e4ba5963c  src/thesis_lab/s2_trusted.py
7f1967c286c22ba7d1f7c286d1791bbebc9ae43b4ef0ad1234c3ac07fbd1cb47  src/thesis_lab/s2_workflow.py
ce6dafa40b41b9a3554b4d90a7617aeae46a3838bae1916aacaa7e8eee5806f3  src/thesis_lab/scoring.py
89f577d19ed169669d48f5cc1a857cfa12ca2e023008e6246eecb158738de456  src/thesis_lab/stats.py
e465a244f4b261aa1f12285f5966f263ccd7299243827ae0385797bbca676ab9  tools/run_s1_pilot.py
46074aa9b3eb1958d4fde68171b927de3610d5f604e3c1cb66ad032dcc20d137  tools/run_s1_trusted.py
638ae677af8291ffef5788b7d2c73d846fc087a44489699af0ef43ebbae91f0a  tools/run_s2_trusted.py
f6a747bdba68e59c16b2df747c1fbf966726c5db603650a7aeee3e9fcb24b6b0  tools/s1_controller.py
9a057a7175f6a7a26a160274f04b605adfbca73b1a0dc52690bbf078366e6515  tools/s1_trusted_controller.py
c719836677eae2c2d60a308c734773f7452f1e2384b9a310f0f314c87c99e1ce  tools/s2_trusted_controller.py
```

## Appendix B — Exact independent generated probe source
```python
"""Generated metadata-only probes; no real S1/S2 custody paths or data."""
from dataclasses import replace
from pathlib import Path
import sqlite3

import pytest
from thesis_lab.s1_scope import canonical, identity, parse, sha
from thesis_lab.s1_trusted import (
    TrustedRelease, Consumed as S1Consumed, check_evidence, TARGET_CHECKS,
)
from thesis_lab.s2_scope import HistoricalPins
import thesis_lab.s2_scope as scope
from thesis_lab.s2_trusted import (
    CONTROL, Release, Consumed, accepted_pred_closure, approvals, closed_events,
    historical_admission,
)
from test_s1_trusted import study
from test_s2_trusted import records
from test_s2_scope import stage_fixture


def write_journal(path, events):
    db = sqlite3.connect(path)
    try:
        db.execute("CREATE TABLE events(seq INTEGER PRIMARY KEY,digest TEXT UNIQUE NOT NULL,data BLOB NOT NULL)")
        prev = "0"*64
        for seq,event in enumerate(events, 1):
            prev = identity((seq,prev,event))
            db.execute("INSERT INTO events VALUES(?,?,?)",(seq,prev,canonical(event)))
        db.commit()
    finally:
        db.close()
    return prev


def generated_history(tmp_path, monkeypatch, *, expected_names=True):
    # Simulated historical documentary inputs with generated IDs/metadata only.
    # The empirical-pilot string exercises the historical decoder; no real release,
    # worker, source, fit or production ledger is accessed or used.
    root=tmp_path/"generated-history"
    root.mkdir(mode=0o700)
    custody=root/"custody"
    custody.mkdir(mode=0o700)
    confirm=custody/"a1b-confirmed"
    confirm.mkdir(mode=0o700)
    claims=root/"host.claims"
    claims.mkdir(mode=0o700)
    (registry,authority), targets=study(mode="empirical-pilot")
    authority["reviewer"]["checks"]=list(TARGET_CHECKS)
    authority["researcher"]["reviewer"]=identity(authority["reviewer"])
    researcher,reviewer=check_evidence(registry,authority)
    (claims/"registry").write_bytes(canonical(registry.fingerprint))
    events=[{"event":"precommit","registry":parse(canonical(registry)),"evidence":authority}]
    pins=[]
    summary=[]
    for config,schedule,_,_,request,descriptor in targets:
        k=request.fold
        folder=root/f"fold{k}"
        folder.mkdir(mode=0o700)
        sealed=folder/"sealed"
        sealed.mkdir(mode=0o700)
        release=TrustedRelease(request,researcher,reviewer,registry.fingerprint)
        con=S1Consumed.for_release(release)
        (claims/request.scope).write_bytes(canonical(con.fingerprint))
        result=canonical({"scope":request.scope,"science":{"selected":40,"s_plan":"PASS","attempts":[
            {"p":40,"status":"PASS"},{"p":42,"status":"NOT_RUN_FIRST_ADMISSIBLE"},
            {"p":44,"status":"NOT_RUN_FIRST_ADMISSIBLE"}]}})
        seal=canonical({"schema":"s1-c-seal-v1","authority":"trusted-researcher","scope":request.scope,
                        "consumed":con.fingerprint,"reserve":request.data,"config":request.config,
                        "descriptor":request.descriptor,"schedule":request.schedule,
                        "result":sha(result),"selected":40,"scientific":"a"*64})
        (sealed/"result.json").write_bytes(result)
        (sealed/"sealed.json").write_bytes(seal)
        (folder/"schedule.json").write_bytes(canonical(schedule))
        candidate=schedule.candidates[0]
        membership=canonical({"fold":k,"reserve":schedule.reserve})
        (custody/f"fold{k}-membership.json").write_bytes(membership)
        universe=set(schedule.outer.residual+schedule.outer.tune+schedule.outer.test)
        manifest=canonical({"schema":"a1b-selected-manifest-v1","config":request.config,"fold":k,
          "holdout":schedule.holdout,"inner":candidate.inner,"membership":sha(membership),
          "pilot_excluded":sorted(universe-set(schedule.reserve)),"pilot_pool":schedule.pool,
          "predictor":candidate.predictor,"reserve":schedule.reserve,"reserve_data":request.data,
          "schedule":schedule.fingerprint,"scope":request.scope,"seal":sha(seal),
          "selection_result":sha(result),"shift":candidate.shift.engines,"shift_plan":identity(candidate.shift),
          "study":request.study,"test":schedule.outer.test,"tune":schedule.outer.tune})
        name=f"fold{k}-manifest.json" if expected_names else f"fold{k}.json"
        (confirm/name).write_bytes(manifest)
        pins.append((sha(manifest),schedule.fingerprint,sha(result),sha(seal)))
        events += [{"event":"authorize","scope":request.scope,"release":release.fingerprint},
                   {"event":"consume","scope":request.scope,"consumed":con.fingerprint},
                   {"event":"input-sealed","scope":request.scope,"iso":"a"*64},
                   {"event":"launch","scope":request.scope,"descriptor":descriptor,"iso":"a"*64},
                   {"event":"sealed","scope":request.scope,"fold":k,"manifest":sha(seal)}]
        summary.append({"fold":k,"status":"SEALED","manifest":sha(seal)})
    events.append({"event":"close","summary":summary})
    ledger=root/"host.sqlite"
    write_journal(ledger,events)
    terminal=root/"accepted-s1-terminal.json"
    terminal.write_bytes(canonical({"generated_only":True,"ledger":sha(ledger.read_bytes())}))
    confirmation=canonical({"authority":"generated documentary fixture","eng":"a"*40,"res":"b"*40,
        "manifests":[{"fold":k,"manifest":m,"schedule":s,"result":r,"seal":z,
                      "counts":{"pred":40,"shift":20,"tune":20,"test":20}}
                     for k,(m,s,r,z) in enumerate(pins)],"no_fit_authority":True,
        "no_protected_access_authority":True,"no_reallocation":True,
        "registry":registry.fingerprint,"schema":"a1b-researcher-confirmation-v1",
        "status":"IRREVERSIBLY_CONFIRMED","study":registry.study,"terminal_ledger":sha(ledger.read_bytes())})
    (confirm/"confirmation.json").write_bytes(confirmation)
    monkeypatch.setattr(scope,"PRODUCTION",HistoricalPins(sha(confirmation),registry.study,registry.fingerprint,
        sha(ledger.read_bytes()),sha(terminal.read_bytes()),"a"*40,"b"*40,tuple(pins)))
    return root,confirm,terminal,targets[0][0].settings_raw if hasattr(targets[0][0],"settings_raw") else stage_fixture()[1].inherited


def test_E01_actual_documentary_filename_shape(tmp_path,monkeypatch):
    root,confirm,terminal,settings=generated_history(tmp_path,monkeypatch)
    assert len(historical_admission(root,confirm,terminal,settings))==5


def test_E02_historical_membership_artifact_mismatch_rejected(tmp_path,monkeypatch):
    # Short aliases only in the generated fixture isolate the second defect.
    root,confirm,terminal,settings=generated_history(tmp_path,monkeypatch,expected_names=False)
    assert len(historical_admission(root,confirm,terminal,settings))==5
    (root/"custody/fold0-membership.json").write_bytes(canonical({"changed":True}))
    with pytest.raises(PermissionError):
        historical_admission(root,confirm,terminal,settings)


def test_E03_generated_authority_cannot_admit_empirical_control_namespace():
    # Path object only; do not open or create the actual control path.
    registry,evidence=records(CONTROL)
    with pytest.raises(PermissionError):
        approvals(registry,evidence,CONTROL)


def test_E04_normalized_same_principal_denied(tmp_path):
    registry,evidence=records(tmp_path)
    evidence["reviewer"]["name"]="same named principal"
    evidence["researcher"]["name"]=" SAME NAMED PRINCIPAL "
    evidence["researcher"]["reviewer"]=identity(evidence["reviewer"])
    with pytest.raises(PermissionError):
        approvals(registry,evidence,tmp_path)


def test_E05_empty_protocol_reference_denied(tmp_path):
    registry,evidence=records(tmp_path)
    evidence["protocol"]["reference"]=""
    registry=replace(registry,protocol=identity(evidence["protocol"]))
    evidence["reviewer"].update(registry=registry.fingerprint,protocol=registry.protocol)
    evidence["researcher"].update(registry=registry.fingerprint,protocol=registry.protocol,
                                  reviewer=identity(evidence["reviewer"]))
    with pytest.raises(PermissionError):
        approvals(registry,evidence,tmp_path)


def test_E06_prior_release_digest_mismatch_denied(tmp_path):
    pred,authority=records(tmp_path)
    reviewer,researcher=approvals(pred,authority,tmp_path)
    claims=tmp_path/"pred.claims"
    claims.mkdir(mode=0o700)
    (claims/"registry").write_bytes(canonical(pred.fingerprint))
    events=[{"event":"precommit","registry":parse(canonical(pred)),"evidence":authority}]
    seals=[]
    summary=[]
    for r in pred.requests:
        release=Release(r,pred.fingerprint,reviewer,researcher)
        con=Consumed.for_release(release)
        (claims/r.scope).write_bytes(canonical(con.fingerprint))
        manifest=identity(("generated-seal",r.fold))
        seals.append(manifest)
        # One malformed prior release identity, while the journal chain and
        # supplied acceptance hash are internally consistent.
        events += [{"event":"authorize","scope":r.scope,"release":"0"*64 if r.fold==0 else release.fingerprint},
                   {"event":"consume","scope":r.scope,"consumed":con.fingerprint},
                   {"event":"input-sealed","scope":r.scope,"iso":"a"*64},
                   {"event":"launch","scope":r.scope,"descriptor":{"generated":r.fold},"iso":"a"*64},
                   {"event":"sealed","scope":r.scope,"fold":r.fold,"manifest":manifest}]
        summary.append({"fold":r.fold,"status":"SEALED","manifest":manifest})
    events.append({"event":"close","summary":summary})
    journal=write_journal(tmp_path/"pred.sqlite",events)
    assert closed_events(tmp_path/"pred.sqlite")[1]==journal
    record={"schema":"s2-c-pred-acceptance-v1","reviewer":"generated-eng","res":"generated-res",
            "status":"PASS","confirmation":pred.confirmation,"registry":pred.fingerprint,
            "journal":journal,"seals":seals}
    tune,_=records(tmp_path,"S2-TUNE",pre=pred)
    tune=replace(tune,requests=tuple(replace(r,prerequisite=identity(record),upstream_manifest=z)
                                    for r,z in zip(tune.requests,seals)))
    with pytest.raises(PermissionError):
        accepted_pred_closure(tmp_path,record,tune)
```
