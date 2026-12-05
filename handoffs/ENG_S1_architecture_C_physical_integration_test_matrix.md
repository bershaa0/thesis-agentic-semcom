# ENG — targeted physical integration correction acceptance matrix
2026-12-05 | Companion to ENG_S1_architecture_C_physical_integration_contract.md. All rows prospective NOT_RUN. Historical independent acceptance 102/102 at f57b718c82ded201425c752e439401c53f60727e, report 2ee2455f8f6fb884d223d1dbb6f21c83a2a77275. Generated only; no signing-key regeneration, protected data or unrelated regression.

## A. Independent generated software checks
| ID | Exact test obligation | Acceptance |
|---|---|---|
| PI01 | Separate media-policy/root validation; canonical policy/tool pins; exact descriptor v2 and all five disjoint paths/inodes | Accept exact configuration; reject changed policy, arbitrary root, symlink, hardlink, path escape, special file, foreign owner, default ACL, unexpected member and shared writable media. Private control tree retains 0700. |
| PI02 | At-rest and active ACL model with generated stat/ACL fixtures; mask, named UID and owner/group rules | Reject broad read/list/write, owning-group grants, wrong UID, ACL/default ACL drift; exact active grant only current fold/base; siblings untouched. |
| PI03 | Controller attach/launch sequence with actual local ledger and generated mock tools | No ACL grant or ISO assembly before durable consume; exact ISO seal and launch burn precede grant/create; no foreign reads; paused validation before resume. |
| PI04 | Inject partial ACL apply, create failure, wrong XML/process label, interruption after grant or launch, failed cleanup and ambiguous UUID | Quarantine terminal; stop only exact recorded domain; no cleanup on live/ambiguous domain; cleanup pending blocks further execution and close; no retry or replacement authority; restore exact ACL after absence. |
| PI05 | Successful shutdown/harvest and A01 preconsume abort/close including outstanding ACL intent | Revoke grants before harvest; immutable base/input unchanged; private sealed output fully rebuilt; preconsume journal-only close retains earlier seals and cannot skip unresolved cleanup. |
| PI06 | Observed effective XML fixture adapted to generated descriptor and expected default DAC; exact closed grammar | Accept only observed implicit devices and benign metadata, including positive disk source indices; correct identity/resources/disk/backing/readonly and enforced AppArmor; no operator DAC. |
| PI07 | Parametrize mutations of four implicit devices, source/index/backing, aliases/addresses/controllers, emulator/root/labels | Reject duplicate/missing/wrong PS2, audio, watchdog, extra attrs/source/children, host evdev, arbitrary extra PCI/USB, noncanonical index, foreign path, writable ISO, extra backing, MAC disabled/complain, wrong uid/gid/groups, graphics/console/channel/NIC/share/hostdev/namespaced extensions. No vCPU resume on reject. |
| PI08 | Pre-precommit artifact migration/rebind | Reject any existing ledger/claims, consumed/uncertain media, stale approval/registry/header/schedule, changed file identity; new runtime/config/schedule/descriptor/target bindings validated. Preserve old records. No actual data. |

Minimum existing reruns (original assertions preserved; update generated fixture to exact v2 bindings and effective XML, not weaken assertions):
- tests/test_s1_trusted.py::test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files
- tests/test_s1_trusted.py::test_G3_never_open_package_before_durable_consume
- tests/test_s1_trusted.py::test_G3_concurrent_consume_and_duplicate_attach_launch
- tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[consume], [launch], [after-result-files], [restored-db] (four exact nodes)
- tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[interrupted-authorization], [failed-preflight]
- tests/test_s1_trusted.py::test_A01_abort_cannot_replace_consumed_quarantine
- tests/test_s1_trusted.py::test_G2_runtime_digest_and_precommit_records_are_rechecked
- tests/test_s1_trusted_noninterference.py::test_G4_earlier_sealed_foreign_outcomes_do_not_change_target_science
- tests/test_s1_trusted_noninterference.py::test_G4_sibling_sentinel_is_never_read_via_local_package

These 13 named original nodes plus new PI01–PI08 parametrizations form the initial targeted inventory; exact new node IDs/counts supplied by CDX. Retain all other historical independent results after diff/dependency review (89 original nodes if no further affected dependencies); not a predetermined PASS. No G1 or signed legacy rerun solely because host-only operational manifest changes; scientific code/settings/signed wrappers unchanged, historical G1 evidence retained. If changed shared dependency invalidates a node, justify exact added rerun only; no general suite. Use original SyntheticOnly guard, pinned CPython 3.13.5 offline deps, bounded file-backed batches, zero protected attempts. Publish exact source hashes, actual node outcomes, retained IDs, logs and failures; ENG independent reruns targeted inventory only.

## B. Disposable physical integration acceptance — separate authorization before actions
| ID | Action | Required observed result |
|---|---|---|
| P1 | One disposable blank media tree under selected sibling media layout; use standard QEMU UID 64055/GID 993, exact named-user ACLs, transient create paused; no resume | Actual default DAC launch succeeds without iot identity/global permission changes. Capture effective XML, exact QEMU process UID/GID/groups and AppArmor enforce. Corrected validator passes. No QEMU access to private control or sibling-fold generated sentinels. No unrelated domain/service changes. |
| P2 | Destroy exact observed disposable UUID, verify disappearance and no handles; revoke exact ACLs and validate restoration | At-rest ownership/modes/ACLs exact, base/input bytes unchanged, disposable writable media integrity recorded (no expectation of byte equality if legitimate QEMU metadata changes; disclose and never reuse uncertain media). No persistent domain. |
| P3 | One bounded negative case using disposable fixture: missing intended ACL OR altered effective XML validated while paused; cleanup | Fail closed before resume, exact cleanup and no broadened grant. Prefer combine with P1/P2 via preflight/negative XML mutation in memory; no extra launch unless needed to establish concrete default DAC behavior. |

Do not treat prior iot-DAC paused probe as P1 PASS. Default libvirt DAC relabel/restoration and process observability remain actual checks. If standard identity cannot access exact media, or privilege is necessary to restore owner/ACL, stop with evidence; no alternative broad grant. No actual thesis VM, protected data or scientific pilot in P1–P3. Reuse P1–P3 evidence in subsequent T2 where directly applicable, but paused disposable guest does not prove actual mounts/worker/noninterference.

## C. Deployment artifact reuse/rebinding matrix
| Artifact | Reuse decision | Exact identity action |
|---|---|---|
| Ubuntu upstream image + signed checksum | REUSE | Historical authenticated bytes unchanged; reverify pinned hash, no new download. |
| CPython 3.13.5 + approved wheel ZIP | REUSE | Existing provenance/hash, wheel SHA256 8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105. |
| Guestfish launcher/libraries/appliance, installed host tools | REUSE | Recheck existing tool hashes, add ACL tool and emulator pins to platform. |
| Controller venv and guest installed dependencies | REUSE | Exact accepted dependency digest 446b254434205e077af6222c0475279dfe789239fa839c5c813d6c43a2fe598c if unchanged; verify import/pip check. |
| Code-only base | REFRESH COPY | Existing original remains immutable; update exact changed source members, source manifest and embedded runtime code digest, verify new image hash. No full rebuild unless safe bounded refresh impossible. |
| 32-member source export | REBIND | Exact new Git blobs, new source.sha256 digest (host and guest same). |
| runtime.json | REBIND | Code field changes; dependency/settings/worker fields unchanged if verified. New runtime digest. |
| PilotConfig and five schedules | RECOMPILE | New code/runtime/config/schedule identities, same approved scientific memberships and IDs. |
| Domain template | CONDITIONAL REUSE | Keep bytes if unchanged; otherwise new hash. |
| Media policy and platform.json | NEW/REBIND | Exact sibling media policy, ACL tools/emulator identity, new platform digest. |
| Five old output disks | CONDITIONAL REUSE | Only provably unconsumed empty exact fresh media, hash/size/label/worker-owner/unique inode and no active handle; move/copy exclusively to new paths, otherwise new output. |
| Five old overlays | RECREATE | Fresh overlays bound to new immutable base path/hash. Preserve old evidence. |
| Generated reserve rows/endpoints | CONDITIONAL REUSE | Existing exact generated bytes/data digests if verified; no protected access. |
| Reserve headers | REGENERATE | New exact scope identity; data digest unchanged only when bytes unchanged. |
| Input ISOs | CREATE LATER | Absent now; create/seal only after new durable consume. |
| Five descriptor records | REGENERATE | v2 media policy, paths, base/overlay/output, template, code/runtime/config/schedule. |
| UUID/study/run | CONDITIONAL REUSE | Only proven never consumed/launched and no collision; uncertain/consumed scope terminal, no retry. |
| Protocol | CONDITIONAL REUSE | Exact generated authority covers revised target or obtain new reference/digest. |
| Target/registry/reviewer/researcher/approvals | REGENERATE | New target, registry and exact decisions; preserve old records historical only. |
| Ledger/claims/seals | NO REUSE/NO RESET | Old absent metadata observed; prove no precommit/consume uncertainty. Create new only after exact approval. |

## D. Final remaining qualification
After exact corrected software acceptance and P1–P3 pass, prepare/rebind five descriptors, one new consolidated reviewer package and researcher exact generated batch approval. T1 complete generated pilot and read-only rebuild; T2 five descriptors and two fresh actual guest isolation/mount/worker/sentinel checks; T3 duplicate start denial and controlled post-consume interruption/quarantine. Combine T1/T2 when permitted; do not require five full physical science runs. Separate exact authorized generated test scopes for terminal interruption; never retry consumed scope. One independent evidence review after actual qualification. No empirical authority, protected access, PREREG lock or Phase 3B. All prospective rows NOT_RUN; software historical 102/102 preserved.
