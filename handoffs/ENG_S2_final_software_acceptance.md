# ENG ONLY — S2 final independent software correction acceptance
2026-12-06. **PASS — bounded generated software acceptance at corrected pin. F01–F04 CLOSED within generated-software scope.** Physical qualification remains separately authorized and not executed. No empirical access, private A1b record inspection, real fitting/tuning, deployment, host configuration, shift/test access, PREREG lock or Phase 3B. ENG only.

## 1. Exact governing records and correction provenance
Corrected implementation 68d7372efc655c523342913d993a1047ade3fc1d; CDX corrected publication 223d3a6907c5838547a83e24d8613129535733ac, handoffs/CDX_S2_implementation_report.md blob 23e216672137562c08e59ae37cd64a3924a7759a; central 7219cf4a13936195fd49b59c32404df614a94448; previous independent findings 9cb387ea743c78104bead640b5cd40052caed011; correction authority ddf04abe04d59340662ffad3d85205431a1733d2; final ENG contract 6a94c14faf39d731a12d379a7716c4c6d571f78f; workflow d0d655f0ee172b10e4d097da5dad0a06aed974ac. RES settings 93d557feee7030af8004ab01f3ede606e14b0e82 and overriding addendum d96a3e26e7ad6638e3933ecff6f291201901fef1 retained under approval a2b551fb255692a280285a59b2e14885b47e21b1. Retrieved governing correction/status, previous findings/qualification procedure, final ENG contract, workflow, corrected CDX report and actual changed source/tests through exact Git references. No new scientific adjudication.

GitHub comparison original implementation 73060d3ae43c741fba2fddf6506b9aea5df2aebf -> corrected: exact merge base original implementation, ahead3 behind0; eight S2 modified implementation/test paths plus previously added CDX report. Corrected -> publication ahead1 behind0, existing report only. All eight paths authorized under original §8 and correction scope; no shared S1 or dependency/settings/builder changes. Original production base 9203be771fcfbb067b578882e0aa7be88ae0018d retained by ancestry. Exact changed Git blob and SHA256 verified independently:
```text
src/thesis_lab/s2_scope.py 820e3cf7a06b914585bf5e71e29d92568a3bf422 556eeb45712ef6a67fbf77ad27400900732feee1b7c59511275e056638c7f372
src/thesis_lab/s2_trusted.py 4a8a4a576fb27bd96404f8f420bd8db9c63c561b 55a4510ffaca743211c1c69ae550eef30efa2ff403f1f2d844c9077f3baa0bec
src/thesis_lab/s2_workflow.py 25ad617dd884176b61e3de9d3d25fe3824ca5796 049b0939e17b2667ee0b5f74f479db6f64dbeabee64ec87a7f4ac7bf58220be1
tests/test_s2_controller.py 2dfb9f51ed4e8a12ed8f3152fd71210d9113463e 1e7ae4d4c2da6bc9976265581a294487f573c22257b4f78b4af7e489bcc1d131
tests/test_s2_scope.py 86f9683b153e1565b1c5fe9395127437bd238e61 902b6fb28db327a2fc33bfdcd6c176c3fe15d84822ed4f59bf62dd8983da2044
tests/test_s2_trusted.py 57b881db4a8b516139210d73c19f283a6c185aa9 0a721c6b50a04fbb53fb8ec96a28fa36f69141be69a0d3cc64f12776c3f5e02e
tests/test_s2_workflow.py 60fdb06bf1b8dd45e3df4aed9d244ef43009f8e3 f907e9034a90628fd8da9fdc4b7c2ebef72ebc935eef4aee8a7a399b60e37ed2
tools/s2_trusted_controller.py 155a06deaaa1d60972f8f2b42f9ebb95cefe94d6 a211e7011f0ffb73c0b2d7989cf62cd5642e88aec5c1277dd34da50a38882d1b
```
Independent staging script_job_e9d7ea0eb0c24934b69ba3db08087d0e exit0. Prior 43-member manifest and every member verified before scratch copy; only eight changed exact Git blobs staged into /tmp/eng-s2-68d7372-independent-20261206/source. Copied prior exact relevant 58-file source/test export excluding generated caches/egg-info, not CDX's full 76-file export. Prior scratch source and venv preserved; no full archive identity claim. Corrected 43-member manifest SHA256 8afa686a5a1556e8fea4ab19470f75a1f68d253df6828a430c241a07f3b87164 independently matches CDX. Retained exact approved settings and runtime dependencies. script_job_dec9d6d943204653be909af26cab8799 rechecked manifest after test start, unchanged builder bash -n PASS, retained prior legacy transcript and node list hashes match. No prior S1 nodes rerun.

## 2. Actual independent execution
Host host_1681c0106c31b35e, as iot; existing verified offline venv /tmp/eng-s2-73060d3-independent-20261206/venv/bin/python; Python3.13.5 Clang20.1.4, pinned NumPy2.5.5/scikit-learn1.9.1/pytest9.2.0. No dependency installation or environment change needed. PYTHONPATH explicitly corrected scratch source/src and source/tools; direct import location check PASS. pip check PASS, exact dependency list retained below. Prior approved wheel ZIP identity 8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105 retained from independent prior verification, not a new archive hash. PIP_NO_INDEX=1, PYTHONNOUSERSITE=1, PYTHONDONTWRITEBYTECODE=1, PYTEST_DISABLE_PLUGIN_AUTOLOAD=1, OMP_NUM_THREADS=1, LC_ALL=C.UTF-8. Existing generated guard prohibits FD001/protected deployment access, physical commands and signing-key generation. No host configuration changes. Existing approved scratch environment reused via explicit import binding, not mistaken import from original editable installation.

Actual SentinelX job job_1778a5ea0c16, exit0, duration137.82s, started 2026-12-06T17:10:00.503188Z, finished 2026-12-06T17:12:18.328187Z. Full result retrieved, no truncation. 58 affected nodes pass in102.24s, one intentionally deselected because run separately; combined node passes137.16s; total59/59 (32 original +27 corrected/new), zero failures/skips/protected attempts. No duplicate test batch. Retained independent16 S1 passes job_df0b358dfeb2, 25.79s at original pin, transcript ebe7e50a1befdbfdf09d7a5973a6709747fb48d653a2bf33f4efc16e836d381b; legacy.nodes 783fd92f75ac574eb5b279ba5644e0ae89b9dc2e349aaabc2ad3d8237e90702b; original environment aa0290b5d848e2ed97085bdf8a184f9a11b2805d935ea3672c25bc26dd17b4f4. No changed shared S1 dependency; retain historical184/184 and P1–P3,G1–G4,T1–T3 for unchanged mechanisms, not new passes. No separate rerun of obsolete Appendix B fixtures: E01–E06 incorporated with corrected exact names and isolated valid baseline substitutions. Original six failures remain preserved at original pin.

Exact reproduction (already executed; no repeat needed):
```bash
out=/tmp/eng-s2-68d7372-independent-20261206
old=/tmp/eng-s2-73060d3-independent-20261206
cd "$out/source"
export PYTHONPATH="$out/source/src:$out/source/tools" PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 OMP_NUM_THREADS=1 LC_ALL=C.UTF-8 PIP_NO_INDEX=1
export S2_MEASUREMENT_DIR="$out/artifact-measurements" S2_CORRECTION_EVIDENCE_DIR="$out/artifact-measurements"
"$old/venv/bin/python" -u tools/run_s2_trusted_checks.py --basetemp="$out/tmp-affected" tests/test_s2_*.py -k 'not test_F01_F04_combined_mocked_controller_pair_and_terminal_stop'
"$old/venv/bin/python" -u tools/run_s2_trusted_checks.py --basetemp="$out/tmp-combined" tests/test_s2_controller.py::test_F01_F04_combined_mocked_controller_pair_and_terminal_stop
```
Actual batches ran concurrently; no host deployment. Full transcripts appended.

## 3. F01–F04 closure matrix
| Finding | Independent source and executed regression | Verdict |
|---|---|---|
| F01 / E01–E02 | s2_trusted.historical_admission opens exact fold{k}-manifest.json and custody/fold{k}-membership.json, validates accepted terminal bytes/ledger/claims/result/seal/schedule. s2_scope.historical_fold binds membership raw hash to selected manifest AND accepted Decision A pin, requires canonical bytes, typed fold, exact ordered reserve and documented role/schedule projections when present. Generated full five-fold admission succeeds; changed/missing membership and changed terminal bytes denied. | CLOSED generated |
| F02 / E03–E05 | namespace checks absolute canonical paths, exact empirical singleton or distinct generated siblings, reserved overlap, aliases before lock/media. StageLedger mode defaults synthetic; controller checks prepare mode or approval registry before entering ledger. Distinct principal normalization strip/casefold, nonblank protocol, distinct nonblank upstream review references. Five reserved cases, separate pre-lock alias/mode cases, equal normalized principal and empty/whitespace protocol all pass. | CLOSED generated |
| F03 / E06 | accepted_pred_closure reconstructs exact release and consumed from prior approval records, requires 27 events, canonical ordered five-event chains, exact descriptor/ISO/consume/claim/fold/seal and terminal summary, local parent/prerequisite/manifest/config/code/runtime, exact mode/confirmation and distinct upstream review references. Positive baseline and independent negative variants release, consume, descriptor, ISO, event order, summary, count, blank/same ref, claim, parent all pass. Host and worker retain upstream bundle verification. | CLOSED generated |
| F04 | reporting_registry-v2 has explicit compound schemas and keys for paired predictor lineage, same-key full/cf marginals, A1c coverage/structural disposition, B1 matched/omitted support, five lookup statuses/zero engines, R3 availability/denominators, occupancy reductions and required cohort coverage. Pred40 OOF keys local, shift/test20 plan digest with keys deferred. Threshold bindings for both streams, selected reference/postreply, edge3/4, full1600. Registry completeness test and combined freeze/forecast/selected alternative mock pass. | CLOSED generated |

Production historical pin comparison independently against accepted Decision A publication 87b3447b573e734f27c93f1a012142c77e107f2a (not private record reads):
0 83d34525fd3ab1660b4057c1465b5605d632a4dfeb6311e6e11e6d1f32eb7780
1 b1584289b1a5b134876587e110d8ac71c49f5c226d581c6511c8b4d0cf7f30ba
2 1a06157de832388fa04d8c9c98c89026c3eb1cffa711daed5aa47fb776154286
3 33b800f7ae9b883821f18727c1389b7dd3756cd1460f56b64a3cfad20dcf9379
4 a909ba7bcc5bcbf5a7676c8cfe88c984a7435571a9238b8d1cd7a45d75760881
All five match exactly. Historical manifest/confirmation/result/seal/schedule/review pins preserved. Decision A documented sealed_complement is residual minus reserve20, not universe minus reserve; matches p40 shift role. Actual private record shape/canonical bytes and semantic compatibility still require separate authorized custody review before empirical admission; generated fixture cannot prove actual files available. No alias/rename/regeneration of historical records authorized. Existing trusted operator/source-to-package and historical media limitations retained. This is correction acceptance, not adversarial security certification. No new concrete defect within bounded review; no extra targeted tests warranted beyond corrected suite and source/pin comparison.

V1 PASS generated with historical binding caveat; V2 PASS generated local derived artifact and corrected upstream authority; V3 PASS deterministic complete candidate selection; V4 PASS generated selected threshold/forecast/reference and exact reused B1 arithmetic; V5 PASS generated immutable freeze/registry and no-fit reconstruction; V6 PASS generated stage separation, ordered authority/consume and no retry/noninterference; V7 retained PASS16 at previous pin with no affected shared dependency. Actual future shift/test instrumentation/results and empirical source binding not verified. Registry v2 is prospective schema, not actual measured diagnostics.

## 4. Combined generated controller evidence
Actual combined test executes two generated worlds, all five PRED folds per world, mocked physical boundary tools/launch/shutdown/ACL operations, real controller preparation/admission/consume/ISO projection, actual worker fitting/replay and detached mock harvest/reconstruction. Fit log exactly30 PRED (15 each world, three per fold full40/inner20/inner20), zero TUNE or reconstruction fits. os.open sentinel rejects raw PRED rows/endpoints during TUNE for exercised paths; exact upstream inventory rejects raw pred extras. Actual generated TUNE selects A7/8,B1/2, six final OOF scopes with40 each; complete80 candidate traces, retained forecast keys/reference/feasibility and probabilities sum1, selected threshold same-key full/cf mock crosses exactly; frozen registry digest and selected identity checked. Changed generated sibling outcomes and aggregate prior acceptance differ; all10 local TUNE files byte-identical across the two worlds, administrative seals differ. Source tests actual generated sibling candidate evidence from supplied generated streams, not two complete physical stages. Failure after selection before final_families on TUNE fold1: authorize,consume,input-sealed,launch,quarantine, durable claim retained, no seal, retry denied terminal before stale-media probes, terminal summary SEALED,STOP,NOT_ATTEMPTED x3. Separate world preconsume abort also closes. No actual guest/ISO/filesystem/ACL behavior newly qualified. Actual combined.json SHA256 0c3a993c89969ebdd36a4d3feff424ef88b33a9242e19416b6da6ad4b6dfd643, retrieved script_job_fe53abf061b7466e9c119a3560fece77 exit0, included below. Local ten output sizes sum19052116 bytes, matches CDX total, reference-plans hash and sibling outcome hashes match; other artifact/administrative hashes differ from CDX due to path-bound descriptor/parent/consumed context, not a claim cross-environment byte equality; actual within-world-pair equality directly demonstrated. Short32–40-cycle fixtures, not representative full-length physical memory/ISO proof. Retained actual generated artifacts and complete logs in scratch, no private data exported.

## 5. Final next-stage generated physical qualification authorization (proposal, NOT execution)
Reuse previous ENG report §5; finalize exact proposed resource/namespace choices subject to researcher approval. Corrected software PASS removes prior F01–F04 blocker. Do NOT activate empirical roots or accept a real A1b release. Researcher must separately authorize:
A. Exact corrected code pin 68d7372efc655c523342913d993a1047ade3fc1d and source manifest 8afa686a5a1556e8fea4ab19470f75a1f68d253df6828a430c241a07f3b87164, code-only clean guest build on existing approved host, existing pinned CPython/wheel bundle and S1 domain template, named human custodian/researcher, PLANNER operator, independent ENG and RES for generated stage reviews; no new installer, host changes, network or historical source reads.
B. Exact proposed synthetic-only namespace: common control /home/iot/s2-generated-68d7372-q01; stage roots /home/iot/s2-generated-68d7372-q01-pred and /home/iot/s2-generated-68d7372-q01-tune; dedicated media siblings /home/iot/s2-generated-68d7372-q01-pred-media and /home/iot/s2-generated-68d7372-q01-tune-media. Study proposed s2-generated-68d7372-q01, synthetic-audit only. Confirm all nonexistent/fresh, canonical, disjoint, owner1000:1000 private0700, no links/ACL/mount substitutions, existing traversable ancestors. If any collision STOP, obtain new exact approval; no overwrite. Separate immutable code-only S2 base copied with exact hashes to each media sibling, distinct inodes, 0400. Pinned production-only controller venv must match actual guest dependency inventory (not dev verification venv). Verify all43 files, interpreter/wheel/runtime/config/tool/emulator/platform identities before preparation.
C. Exact proposed resources for each of the two actual qualification guests: 4 vCPU,8192MiB RAM,4294967296-byte (4GiB) sparse raw ext4 output, same qualified C mechanism and fixed K48 communication budget. Use upper approved output ceiling rather than risk one-use stop from unmeasured full-length growth; no physical allocation yet, adequacy NOT established. Check available host space/RAM and generated projected sizes before authority; no service interruption or oversubscription. If resources insufficient STOP, separate approved bounded size decision. Fixed output ownership2111:2111 mode0755, corrected tmpfiles rule; no change to qualified mount/ACL/backing template. One actual guest at a time, no new physical interruption test unless concrete changed assurance found; retain T3 and generated negatives.
D. Deterministic generated full-length workload: 40 pred engines, two opposite20 groups,20 tune engines disjoint within each fold; length360 cycles each, 14,400 PRED rows and7,200 TUNE rows, canonical 26-column complete causal inputs, generated IDs outside empirical ID convention, existing generated_frame generator or exact reviewed deterministic variant, both training classes and complete trajectories. Precommit generator identity/length/role plan, payload hashes, exact five descriptors/UUID/run identities, no actual FD001 or A1b access; synthetic confirmation only. Stress all six profile/rate configurations, 80 tune traces, full OOF branch/forecast inventory. 360 chosen engineering representative length, not empirical population claim. Do not select outcomes or modify workload after precommit. No guarantee of worst-case branch workload. Record actual generator and measured outcomes transparently.
E. Explicitly approve generated-only HYBRID qualification harness before execution: production accepted_pred_closure still requires all-five PRED SEALED. One actual physical PRED alone cannot admit TUNE. Exactly one physical PRED fold0 through actual controller, real ISO/guest/harvest and no-fit reconstruction; other four PRED scopes use generated software simulation through actual StageLedger and retained artifact validation under SAME precommitted synthetic registry. Bind per-fold execution kind (fold0 physical,1–4 simulated), approved harness identity and exact synthetic-only protocol/approval reference before any outcome, persist distinct labeled simulated ISO/launch evidence in separate qualification record; no forged physical proof, no simulation in empirical namespace, no alteration of production all-five gate. The combined test proves generated mocked controller path, not a finished production/physical hybrid harness. PLANNER must provide exact bounded harness/preparation plan for independent ENG review and researcher approval, without modifying production, before activating this mixed qualification. If unavailable/not approved, STOP; choose separate approved generated-only harness or five actual generated PRED guests, not silent bypass. All five generated PRED seals and terminal closure, independent review of actual physical fold0 and simulated remainder explicitly distinguished, separate exact generated PRED acceptance and TUNE approval. TUNE fold0 uses only physical PRED fold0 sealed derived numeric/OOF bundle and local generated tune20. Execute one actual TUNE guest, exact deterministic selection and six OOF families/freeze, no fit or raw pred reopening. Terminal abort next fold1 before consume using exact registry/scope hashes then close SEALED,STOP,NOT_ATTEMPTED x3. No extra physical guests.
F. Exact stage review/authorization sequence: separate code-only build and generated preparation approval, exact prepared PRED target/registry/platform/reviewer/researcher bindings and execution approval before consume, all-five generated PRED closure review, separate TUNE target/registry and execution approval, exact generated TUNE terminal review. Before build, verify journal persistence and memory accounting inside proposed code-only guest recipe. Current unchanged builder/service logs to journal but persistent journal and actual memory accounting not independently demonstrated; if absent request bounded authorized guest-only instrumentation before freezing base, no host changes. Require full journal retrieval offline after detached shutdown, not merely inferred success. No actual preparation in this review.

Minimum actual evidence per physical guest: exact precommit/approval/release/consume/claim/descriptor/ISO hashes and chained events; full controller stdout/stderr/exit, prepare/attach/boot/worker/shutdown/harvest/reconstruction/total times; actual ISO logical bytes/hash, output logical/allocated size, read-only ext4 free/used space, exact file hashes/sizes and total; immutable base/input hashes and backing chain, initial output UID/GID/mode; actual guest-worker peak memory and runtime from persistent journal/accounting, host QEMU RSS/VmHWM or equivalent authorized sample, controller peak where available; sample2s bounded interval, distinguish host/guest/limits, no substitution of configured memory for measured. Exact paused XML, QEMU PID/start/UID/GID/groups/AppArmor enforce/emulator hash, permitted argv0 fallback limitation, fixed three disks/DAC, no NIC/shared channels, guest actual UID2111/GID2111 no capabilities/NoNewPrivileges/seccomp, mounts ISO9660 ro/ext4 rw nosuid,nodev,noexec, no foreign access, actual unit invocation/exit and journal. Record ACL intent/restore all six paths, inode/owner and sibling integrity, verified shutdown/detach, no active guest/pending ACL, read-only harvest exact inventory and reconstruction without fitting, durable seal/claims/terminal close. Preserve complete evidence, never drop mandatory artifacts to meet cap, stop/quarantine uncertain or missing required measurement; no retry or repair. Historical preservation under separate lawful read-only authority: compare four historical and accepted S1 terminal ledger hashes and approved nonpayload evidence before/after, no A1b/payload reopening, no broad rehash. Docker and unrelated service continuity via sampled state/MainPID/activation monotonic timestamp; one exact active guest, no simultaneous guests; samples not continuous proof. Actual memory/capacity/time and journal remain unverified; separate generated target binding and terminal review required. No empirical approval, no PREREG lock.

## 6. Final disposition and limitations
Independent generated software PASS 59/59; F01–F04 CLOSED within bounded generated scope, no open correction finding. Retain16 S1 and historical unaffected qualification, no rerun. Actual generated physical qualification remains NOT AUTHORIZED, exact hybrid harness/protocol and target bindings require approval. Actual private historical compatibility/provenance deferred to separately authorized custodian review before empirical release. B2 UNVERIFIED, final readiness INCONCLUSIVE, PREREG UNLOCKED, D-013 dormant, Phase3B NOT AUTHORIZED. Proposed generated paths, study,360 cycles, 4vCPU/8GiB/4GiB resource choice, and hybrid procedure are ENG design decisions, not deployed or measured. No new infrastructure investigation, real fit/tune, private A1b, empirical payload, protected shift/test, host modification, guest build/launch or production changes. Continue existing ENG branch, publish this report only. No RES deliverable. ENG STOP.

## Appendix — Actual independent execution evidence
All following retained files independently retrieved from corrected scratch and SHA256 verified. Full node transcripts (58+1) and machine-readable combined evidence are actual independent results, not CDX report copies.
- affected.txt: 088f8d2893dc360c06edb218e8388c67c59877e6004a8bd592e6e114226375fa
- combined.txt: 680c9a78d25bbcb51de93aa493f0e0efe54964b889f5641b27dd74e3979f9734
- dependencies.txt: 10e92f4e04194d113de3e298e47bf1178aae8e08330e826b1b88ba2f19b604ca
- source.sha256: 8afa686a5a1556e8fea4ab19470f75a1f68d253df6828a430c241a07f3b87164
- artifact-measurements/combined.json: 0c3a993c89969ebdd36a4d3feff424ef88b33a9242e19416b6da6ad4b6dfd643
### affected.txt
```text
No entry for terminal type "unknown";
using dumb terminal settings.
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /tmp/eng-s2-73060d3-independent-20261206/venv/bin/python
rootdir: /tmp/eng-s2-68d7372-independent-20261206/source
configfile: pyproject.toml
collecting ... collected 59 items / 1 deselected / 58 selected

tests/test_s2_controller.py::test_s2_worker_refuses_bad_consume_before_reading_role_payload PASSED [  1%]
tests/test_s2_controller.py::test_s2_attach_never_reads_or_constructs_iso_before_consume PASSED [  3%]
tests/test_s2_controller.py::test_s2_guest_unit_retains_fixed_worker_and_output_rule PASSED [  5%]
tests/test_s2_controller.py::test_s2_pred_worker_and_readonly_harvest_match_without_refit PASSED [  6%]
tests/test_s2_controller.py::test_s2_runtime_refuses_partial_source_manifest PASSED [  8%]
tests/test_s2_controller.py::test_F02_prepare_rejects_aliases_and_mode_before_lock PASSED [ 10%]
tests/test_s2_noninterference.py::test_s2_candidate_evidence_independent_of_foreign_files PASSED [ 12%]
tests/test_s2_policy.py::test_s2_tune_complete_and_exact_ties[risk0-0-0] PASSED [ 13%]
tests/test_s2_policy.py::test_s2_tune_complete_and_exact_ties[risk1-0-0] PASSED [ 15%]
tests/test_s2_policy.py::test_s2_tune_complete_and_exact_ties[risk2-0-0] PASSED [ 17%]
tests/test_s2_policy.py::test_s2_tune_alternative_wins_independently[value0-winners0] PASSED [ 18%]
tests/test_s2_policy.py::test_s2_tune_alternative_wins_independently[value1-winners1] PASSED [ 20%]
tests/test_s2_policy.py::test_s2_policy_rates_and_selected_threshold_propagate PASSED [ 22%]
tests/test_s2_policy.py::test_s2_strict_w_and_distinct_engine_support PASSED [ 24%]
tests/test_s2_predictor.py::test_s2_exact_three_fits_and_no_refit_complete_oof PASSED [ 25%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[missing] PASSED [ 27%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[duplicate-cycle] PASSED [ 29%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[wrong-model] PASSED [ 31%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[endpoint] PASSED [ 32%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[nonprobability] PASSED [ 34%]
tests/test_s2_predictor.py::test_s2_derived_oof_rejects_substitution[foreign-role] PASSED [ 36%]
tests/test_s2_predictor.py::test_s2_training_rejects_single_class PASSED [ 37%]
tests/test_s2_scope.py::test_s2_scope_exact_payload_and_role PASSED      [ 39%]
tests/test_s2_scope.py::test_s2_document_raw_pin_precedes_decode PASSED  [ 41%]
tests/test_s2_scope.py::test_s2_historical_exact_five_and_reject_replacement PASSED [ 43%]
tests/test_s2_trusted.py::test_s2_stage_consumption_and_restart_quarantine PASSED [ 44%]
tests/test_s2_trusted.py::test_s2_tune_requires_separate_closed_pred_and_approval PASSED [ 46%]
tests/test_s2_trusted.py::test_s2_preconsume_abort_no_retry PASSED       [ 48%]
tests/test_s2_trusted.py::test_s2_upstream_inventory_and_consume_bindings PASSED [ 50%]
tests/test_s2_trusted.py::test_s2_atomic_seal_requires_actual_reconstruction[False] PASSED [ 51%]
tests/test_s2_trusted.py::test_s2_atomic_seal_requires_actual_reconstruction[True] PASSED [ 53%]
tests/test_s2_trusted.py::test_s2_five_real_generated_pred_seals_bind_tune_registry PASSED [ 55%]
tests/test_s2_trusted.py::test_E01_actual_documentary_filename_shape PASSED [ 56%]
tests/test_s2_trusted.py::test_E02_historical_membership_artifact_mismatch_rejected[changed] PASSED [ 58%]
tests/test_s2_trusted.py::test_E02_historical_membership_artifact_mismatch_rejected[missing] PASSED [ 60%]
tests/test_s2_trusted.py::test_E02_historical_membership_artifact_mismatch_rejected[terminal] PASSED [ 62%]
tests/test_s2_trusted.py::test_E03_generated_authority_cannot_admit_empirical_control_namespace[control0] PASSED [ 63%]
tests/test_s2_trusted.py::test_E03_generated_authority_cannot_admit_empirical_control_namespace[control1] PASSED [ 65%]
tests/test_s2_trusted.py::test_E03_generated_authority_cannot_admit_empirical_control_namespace[control2] PASSED [ 67%]
tests/test_s2_trusted.py::test_E03_generated_authority_cannot_admit_empirical_control_namespace[control3] PASSED [ 68%]
tests/test_s2_trusted.py::test_E03_generated_authority_cannot_admit_empirical_control_namespace[control4] PASSED [ 70%]
tests/test_s2_trusted.py::test_E04_normalized_same_principal_denied PASSED [ 72%]
tests/test_s2_trusted.py::test_E05_empty_protocol_reference_denied[] PASSED [ 74%]
tests/test_s2_trusted.py::test_E05_empty_protocol_reference_denied[ \t] PASSED [ 75%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[none] PASSED [ 77%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[release] PASSED [ 79%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[consume] PASSED [ 81%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[descriptor] PASSED [ 82%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[iso] PASSED [ 84%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[event-order] PASSED [ 86%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[summary] PASSED [ 87%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[extra-event] PASSED [ 89%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[blank-ref] PASSED [ 91%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[same-ref] PASSED [ 93%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[claim] PASSED [ 94%]
tests/test_s2_trusted.py::test_E06_prior_release_digest_mismatch_denied[parent] PASSED [ 96%]
tests/test_s2_workflow.py::test_s2_selected_families_once_and_deterministic_freeze PASSED [ 98%]
tests/test_s2_workflow.py::test_F04_reporting_required_metrics_and_cohorts PASSED [100%]

S0 guard: 0 protected access attempts
================= 58 passed, 1 deselected in 102.24s (0:01:42) =================
Pytest exit 0
```

### combined.txt
```text
No entry for terminal type "unknown";
using dumb terminal settings.
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /tmp/eng-s2-73060d3-independent-20261206/venv/bin/python
rootdir: /tmp/eng-s2-68d7372-independent-20261206/source
configfile: pyproject.toml
collecting ... collected 1 item

tests/test_s2_controller.py::test_F01_F04_combined_mocked_controller_pair_and_terminal_stop PASSED [100%]

S0 guard: 0 protected access attempts
======================== 1 passed in 137.16s (0:02:17) =========================
Pytest exit 0
```

### dependencies.txt
```text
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
556eeb45712ef6a67fbf77ad27400900732feee1b7c59511275e056638c7f372  src/thesis_lab/s2_scope.py
55a4510ffaca743211c1c69ae550eef30efa2ff403f1f2d844c9077f3baa0bec  src/thesis_lab/s2_trusted.py
049b0939e17b2667ee0b5f74f479db6f64dbeabee64ec87a7f4ac7bf58220be1  src/thesis_lab/s2_workflow.py
ce6dafa40b41b9a3554b4d90a7617aeae46a3838bae1916aacaa7e8eee5806f3  src/thesis_lab/scoring.py
89f577d19ed169669d48f5cc1a857cfa12ca2e023008e6246eecb158738de456  src/thesis_lab/stats.py
e465a244f4b261aa1f12285f5966f263ccd7299243827ae0385797bbca676ab9  tools/run_s1_pilot.py
46074aa9b3eb1958d4fde68171b927de3610d5f604e3c1cb66ad032dcc20d137  tools/run_s1_trusted.py
638ae677af8291ffef5788b7d2c73d846fc087a44489699af0ef43ebbae91f0a  tools/run_s2_trusted.py
f6a747bdba68e59c16b2df747c1fbf966726c5db603650a7aeee3e9fcb24b6b0  tools/s1_controller.py
9a057a7175f6a7a26a160274f04b605adfbca73b1a0dc52690bbf078366e6515  tools/s1_trusted_controller.py
a211e7011f0ffb73c0b2d7989cf62cd5642e88aec5c1277dd34da50a38882d1b  tools/s2_trusted_controller.py
```

### artifact-measurements/combined.json
```text
{"artifact_inventory":{"branch-evidence.json":{"bytes":1598500,"sha256":"ef104e51cc678d51929edc032430726ad58349289b5994eb0b6e9453f38d7cde"},"candidate-measurements.json":{"bytes":409963,"sha256":"a570363e013f50aa5f03bda4f5edd19385e8dd31d75403ceacf8069dd6d64b72"},"estimator-families.json":{"bytes":1881742,"sha256":"d73124bc93a1a208b7f882f4658ba744035ff29fca58cc4f07fe09fd645c049c"},"frozen-fold.json":{"bytes":2200,"sha256":"2598b8378bf696f9872f7f80b74c861d7ded0f6b8ce712094c13546cf7416e3d"},"policy-config.json":{"bytes":937,"sha256":"56ff081ab0df0034e54c5c429002925d80e95ee6bae3a6af72f075f1b570a2ca"},"reference-plans.json":{"bytes":14410422,"sha256":"ea173c8f3293e02de3cf671ee98ec97d7744f046dc4eae13f8e29dd7246acffb"},"reporting-registry.json":{"bytes":687961,"sha256":"cf7f3ec804ea7df6dbf5b7b75c8098deb621d224b2af1bd9502555298d2e8ea3"},"selected-thresholds.json":{"bytes":557,"sha256":"a2880c9bcfef48705bab3bda951a0bb6f6d49ec1539b6e7aa038c9e0fe230faa"},"tune-plan.json":{"bytes":1315,"sha256":"6997894f23065f5d413332c9550e8392f64cd2aa34810972be1589e7c46934ac"},"tune-streams.json":{"bytes":58519,"sha256":"cec47c3ab00655431afed5b933323594473843149aaf33190a0727c0f4ebd476"}},"failure_events":["authorize","consume","input-sealed","launch","quarantine"],"failure_terminal":["SEALED","STOP","NOT_ATTEMPTED","NOT_ATTEMPTED","NOT_ATTEMPTED"],"fit_counts":{"pred":30,"tune_and_reconstruction":0},"generated_only":true,"mocked_physical_boundaries":true,"reference_scopes":6,"separate_stage_seals":["4668abf69f3c29398cf1226bd4fa2a30a5bbf74e972d7072a7456c82172f8fc8","a2dbe302267aa7f436c7c524498f49e5001a643c595286415b414ae0401e655f"],"sibling_outcome_hashes":["6f2fcde892d3f9addb03e57927d5eb560e5765c107f66268b62401fede81dac3","668ac5a3fbca1fedc3f625508d319bd6992d8a2234cc0a5225d00d9b508b6539"],"tune_selection":{"A":{"denominator":8,"numerator":7},"B":{"denominator":2,"numerator":1}},"upstream_acceptance_hashes":["301a4f16e37e3355fd92e8c9e1088366f20306f068c004ae4c7bd2845b1c60fd","565dce1c79135cab67f2a3267cd85e27d82117e7bed79a20fb943bb6ed7c1aa6"],"whole_artifacts_byte_identical":true}```

