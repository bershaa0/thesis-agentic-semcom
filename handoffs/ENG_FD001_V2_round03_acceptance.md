# ENG FD001 V2 Round 03

**ENG-R01-01: PASS for focused correction; isolated candidate integration READY; final integrated acceptance HOLD pending rebind and actual integrated tests. Overall resource HOLD.**

Reviewed e8253e776be13bd84861c2a6b6af4849e9266994, parent 26a9441cbb4e1293a2d1f19b64ba45fb51401c89; exact integrated source 6053fa57d07795268aaf0fccfb59dd2ec2bd728b; ENG starting HEAD 6994b2978ea384d3bb28435f3852f88b52686e4d verified. Issue #13 latest assignment read.

## Source verification
Independently extracted the 15 literal name/size/SHA-256 triples from HISTORICAL_MODELS in pinned src/thesis_lab/s2_protected.py blob 6015300a3751723331b994912d67e8c291ddae0f, and compared to corrected source register: all 15 match both size and digest. No model contents opened.

| Fold | Full | Inner 0 | Inner 1 |
|---|---:|---:|---:|
| 0 | 22124 | 22189 | 22181 |
| 1 | 22096 | 22091 | 21995 |
| 2 | 22220 | 22025 | 22242 |
| 3 | 21959 | 22156 | 21776 |
| 4 | 22128 | 21886 | 22250 |

ENG Round 01 transcription errors corrected: fold3 inner1 22063 -> 21776; fold4 full 21776 -> 22128. The old commit remains immutable.

Independently computed SHA-256 over retrieved UTF-8 bytes using a JS implementation checked against standard SHA-256("abc") known answer ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad:
- source-pins.json blob 00ebe4a25ffddd82e80f98a95af0fb37b1727a99, SHA256 75d5e3efa0b86d683f0e371546b682b7bbbc221db2ce252cb5d5fc1d9fba1ea2 (matches validator PINS_SHA256).
- bounds.schema.json blob d28ef1d4a047df8e309ab7968d6cb9413e5336db, SHA256 ec8475600d5a3d2df551d1cf3add83276bb7cf7dbf19844bb01f6baefe793206.
- watchdog.schema.json blob 0236e6c6883da74ab15363b838b47414217e293e, SHA256 be91b32b5e402ec5098f836e85e6fedc9512b267cd541eff74dd6f246507e7bb.
- validate.py blob e91a4e2cf1cca2fcd0b59d510f568830b8d8bfbf, SHA256 3ef3f397a5f32a082d9a3d6898d26b03bd149c5600ec19fc2007ca280423a031.
- test_validate.py blob 944ba8d4df7d0daa03396666aef0ccf5e294dace, SHA256 ecb9a80bc77c430846fe59506628557e98d32dcf5d6b44350793f15dac876a07.
- Ordered compact sorted-key candidate_sources inventory independently hashed to 10d05a5549fdfc5f1993f7104b4b9480764e1a9c4a0c902852594e522ae0fd0f, matching pin. This checks register self-consistency, not a fresh rehash of all production files.

Validator checks exact input digest, exact pinned register and schema digest, candidate and source inventory, ordered fold commitments, subject and distinct receipt identity, then strict zip of five fold/model rows. All three required upstream sizes must be >= pinned mandatory size. Equality passes; below fails with specific path. New fixture uses exact sizes; recalculated staging uses 16*8192+3*24576+4096, and memory uses actual three model sizes. No protected data read. Validator remains conditional arithmetic, not issuer authentication or resource release.

## Actual independent regression evidence
Local sandbox Python 3.13.5 executed the retrieved bounds function transcribed verbatim into an isolated synthetic harness with pinned_inputs and artifact/disk/memory helpers stubbed. Both roles, all 15 fold/model pairs, equality, +1 and -1, freshly recomputed synthetic fold subject: 90 cases, 60 accepted and 30 rejected at expected model-specific path; exit 0. No production module imports or host operations.
Command: python3 -B /tmp/eng-r03/check.py
Actual stdout:
    3.13.5
    Extracted bounds function: 90 boundary cases passed (60 accepted, 30 rejected; both roles).
    Intake/schema and disk/memory calculation stubbed; not full CDX unittest execution.
Exit 0.
Exact full repository checkout unavailable in local sandbox (git ls-remote failed DNS resolution). This is an extracted-function check, not an exact checkout execution of nine CDX tests. CDX transcript blob c705be42b6a2aeb4d9f66b5a6b651fbe1e047bb0 reports nine passes in 0.183s; reviewed all nine named checks and focused change; not independently rerun. Pin hashes checked independently as above. Full focused exact-source tests required on assembled integration candidate. No prior qualification repeated.

Joint trajectory semantics PASS: for actual max m and sum t across 20 positive lengths, m+19<=t<=20m. Given independent authenticated ceilings M0>=1,T0>=20, m<=min(M0,T0-19)=M and t<=min(T0,20M)=T. Then M+19<=T<=20M. Issuer must attest normalized pair; validator does not rewrite signed input. These are bounds, not attained maxima; require encoding limit M<2^32.

## Integration readiness
Original worker blob at candidate e00a7190ab315d3f7aba7d337df4b26bbcdb9b1b; corrected blob at CDX e8253e7 d06544d9c4f4bf72d966a7a98a4e7618961520c0, independently computed SHA256 aa910833a11a64134e99951923bf8f2d93670332e1ce517cb13392a61000c316. Prior worker delta review remains PASS. Guard applies empirical only, rejects scientific sum >=32 GiB before writes and combined overage before telemetry write; equality allowed; detached usable reserve remains independent. No new concrete defect found in focused correction. No actual patch apply by ENG; CDX reports patch SHA256 20131cf0495f70e9bea581aceeaee53fbdeaf667abe4115058359d735e491097.

PLNR may proceed in an isolated candidate branch, not main, no deployment:
1. Start exact 6053fa57d07795268aaf0fccfb59dd2ec2bd728b. Verify original blob. Extract only worker patch with git diff --binary 26a9441cbb4e1293a2d1f19b64ba45fb51401c89^ 26a9441cbb4e1293a2d1f19b64ba45fb51401c89 -- tools/run_s2_trusted.py > worker.patch; verify patch digest, git apply --check worker.patch, git apply worker.patch, git hash-object tools/run_s2_trusted.py; require corrected blob and SHA256 above. Inspect exact diff, no scientific/V1 changes.
2. Commit source-only delta first, name immutable source commit S. Copy reviewed corrected evidence tooling into subsequent isolated tooling commit T, not broad merge. Rebuild all ordered candidate_sources rows from S (path, commit, byte length, git blob, SHA256), recheck exact historical fold/model literals, compute compact sorted-key UTF-8 inventory digest without newline. Update integrated_candidate and matching constants in both schemas where applicable, schema digests and PINS_SHA256 in validator. Keep S separate from T to avoid self-referential commit hash; verify every pinned production file is identical in T and S. Record both SHAs and diff. Rebind runtime/platform/base/media separately.
3. On T execute python3 -B -m unittest discover -s operational/s2/preexecution-evidence -p test_validate.py -k BoundsTests -v (9 expected); python3 -B -m unittest discover -s operational/s2/preexecution-evidence -p test_worker_capacity.py -v (3 expected); also focused watchdog schema/binding checks affected by rebind (test_validate.py -k WatchdogTests, 6 expected) without deployed watchdog or physical test. Require zero failures/skips, exit 0; git diff --check against exact base and compile changed Python files. Retain raw logs tied to S,T and exact fixture/tool blob identities. Verify old candidate/source binding rejects, new binding passes, pin/schema tampering rejects, all floors retained, successful worker bytes unchanged and reserve checks intact. ENG must inspect assembled result before final acceptance.
4. PLNR retrieve already-submitted aggregate evidence through approved route, no duplicate owner request. Re-attest fold subjects and candidate/source/runtime/platform/base/media bindings to new identities; do not silently relabel old receipts. Current physical qualification remains NOT READY until authenticated bounds and integrated evidence accepted.

No PR12 reopening, no Q32/lifecycle/opaque-copy/serializer rerun, no protected access, deployment, V1 change, main merge or server execution. External watchdog and RES factual/scientific HOLDs unchanged.
