# ENG — Corrected Stage B probe acceptance
2026-12-11. **HOLD — required review bundle unavailable.** No execution-readiness acceptance or approved command issued. This is an evidence availability blocker, not an observed implementation defect.

## Authority and evidence availability
Prior ENG Stage B disposition at 49f0c5fd36ccb6a99a8c4314564425172030320b, handoffs/ENG_FD001_telemetry_stage_B_disposition.md, exact retrieved blob a59b35c76790de1ae2520162fc079b5b7a66abab matches supplied authority. Current assignment requests review of attached CDX bundle. Local available attachment inventory and targeted uploaded-file search found no requested bundle, README, Python sources, native fixture source/binary or SHA256SUMS. The sole accessible local attachment Pasted text.txt is an unrelated earlier FD001 protected-stage technical readiness assignment. No exact CDX repository path or commit supplied as alternative source. Do not infer executable contents from names, expected hashes or previous design recommendations.

## Expected identities (supplied, NOT independently verified)
- stage_b_probe.py 274e35bbb2101e7ae14789cfe6c78d7bd070c802300bb3b9e89226d49fbb6655
- stage_b_collector.py ab54b35554dad99d55e561df6900495f99c7409f4b1b7d6ebbd16db84a46a328
- stage_b_fixture 1e1ec42ab124a51cf294ba1867fc0e550607edb1b92d36b1d3c4d777d872f0db
- SHA256SUMS 682e2ffc9ca0a7a8306e2d33ad87c4d1a5aa77fdb22d5a344aba6503a25c65c2

All four actual hashes unverified; native build provenance, ABI, privilege isolation, process cases, wait4, explicit page touching, cgroup delegation and retention, allocation/workload/deadline limits, failure handling and cleanup unreviewed. No mocked test results available. No approved exact execution procedure can be derived from absent source.

## Minimum resolution and conditional review criteria
Supply the original complete archive with README, all source including native fixture, actual executable, SHA256SUMS, build command/toolchain and provenance, and any claimed offline test evidence; alternatively exact accessible immutable repository paths/commit containing these bytes. Verify manifest hash first, safe inventory and each actual file hash, then inspect source and binary provenance without executing unknown bundle. Compare exact documented invocation and temporary single-capability route against prior ENG disposition. No server access needed for review. Return targeted acceptance only after actual inspection; no Stage A repetition.
Prior requirements remain: candidate CAP_NET_ADMIN in initial user namespace with correct host namespace context, no broad grant to iot or whole controller; correlated registration before workload, no persistent changes, exact identity and loss checks; normal and leader-first cases with independent wait4 and explicitly touched resident allocation; fresh exclusive retained cgroup, direct memory.peak/cpu.stat and terminal retention, actual delegation preflight; maximum64MiB explicit allocation, one workload at a time, whole-probe120s deadline including cleanup, fail closed and retain evidence. These are governing review criteria, not verified properties of the absent bundle or approval of a particular privilege command. Installed TASKSTATS ABI and final process-wide RSS semantics, cgroup charge/retention, capability availability and systemd terminal accounting must still be demonstrated by separately authorized execution. Stop before execution if any hash, provenance, privilege, preflight or review requirement fails. No Stage C authorization.

## Disposition
HOLD pending actual bundle. No source or binary inspection possible; no executable hashes computed, no tests run, no exact command approved. Targeted attachment search, authority read and publication only. Zero SentinelX calls; no server access, implementation, installation, permanent privilege changes, QEMU, protected access, TEST preparation or historical investigation. Previous Stage B blockers unchanged. ENG STOP.
