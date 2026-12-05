# ENG — Final P1–P3 physical evidence acceptance
2026-12-05. Implementation fa4934e42eca41827bc5906b7c817b6e8ff62504; governing amendment 23dc4b4a8a5330a1726c77fe4a84230728826eca; independent software acceptance b082f68a943fdb2613b591cf974fe0cb4f5a8c7e (60 executed +124 retained, no rerun).

## Decision
P1 CORE PASS; combined P1 INCONCLUSIVE pending retrieval of existing service-access transcript. P2 PASS; P3 PASS within disposable evidence scope. No new physical or software defect established. Full physical acceptance and migration readiness remain conditional on documentary closure of P1. No new probe requested.

## Independent read-only evidence
SentinelX as iot UID1000, read-only file reads, hashing, getfacl and virsh read-only listing. All eight requested pins independently matched:
| Directory / record | SHA256 |
|---|---|
| s1c-final-p123-4e934399/FINAL_P123_RESULT.json | 755ab6196d753a4b03a2be046918612ebaa35ec3e460ddbeaddc5447be565bc4 |
| primary fold0/effective-domain.xml | 74474ee00e3a24738d7229f514edb7cc9a5a67c45bbb904dec80e883e7cd9887 |
| primary fold0/media-process.json | 2e5455232459daebf0a9642025b039f0adf928667d63ba22cd1c67b94a689b0e |
| primary fold0/media-acl-restored.json | 61eef0b301673b42f1a94dc8d53db3d5815aba67e19a758afb7d319e232a965c |
| s1c-final-isolation-3a1acb70/ISOLATION_RESULT.json | 4f3af3a69aec22aea544615217eff4426ee161396183415386319ef0fb31829d |
| supplemental probe.json | baeb704f18fe66742ca9f47700a0e9b8e5ca1350e231b419567c94c5b9886b1d |
| supplemental fold0/media-acl-intent.json | 8572dd945ad2a5fcd9da1f9aa28ac2982a784d96d647ca8311e7f886479a3176 |
| supplemental fold0/media-acl-restored.json | 14c44ed36d58f3b891c5b0f4c0b7b3d6696b911a918c4f4d3433044ada11e89f |

Primary controller.py SHA256 133c909bdc7a8bc9997cc9c464ec836d2a42e99197a6ed9806e44e339bcf84bf and template.xml 8c6fb5c33c2e42295d899fea5abe8845320bf45b5033d829b4a10c1f2a601da3 match accepted implementation evidence. Primary platform digest 617ba6d742319a9a3da9e3b566ec1b4a802a592653f429c930618ee768c65a8b matches result. Current emulator hash 8a35ccba41582fc6c38b9df85fc9e35fa1d42f414d2d7d8090ee9b2f5e7c0854 matches platform and process record. Both restored markers bind exact actual intent file hashes. Independently rehashed all eight baseline media files in each disposable scope: 16/16 match. All six objects in each scope match recorded inode, baseline ACL and owner1000:1000 (12/12). Primary PID110859 absent; read-only libvirt listing excludes both disposable UUIDs. Original study host.sqlite absent. No VM launch, software tests, privilege changes or registered scope consumption by ENG.

## P1
Primary result explicitly P1 PARTIAL, P1_core PASS. Effective XML exact four source DAC relabel=no, explicit qcow2 backing, readonly ISO, dynamic domain DAC and AppArmor relabel=yes, accepted q35 controllers and implicit devices. UUID 72e9792a-7fac-4940-810d-f332be04a1d6, PID110859/start2247446 match durable PID and process evidence. UID/GID64055:993, groups993/64055, exact argv0 and emulator, UUID-bound enforce profile. Actual permission-denied-argv0 method errno13 on /proc/110859/exe. Trusted operator fallback accepted by amendment, not kernel executing-inode proof. Institutional acceptance remains separate.

Supplemental result binds exact primary result digest and job_ea67aa607977485b9a73a7769d403726, records 29/29 access checks and exact service identity/groups. Researcher reports six successful operations and 23 expected denials. Direct notifications_get for that exact job returned not_found (expired or acknowledged possible), request hreq_49220cb4b1f84272. No per-operation transcript present in inspected evidence directory. Aggregate record and restored ACLs support DAC isolation but do not independently establish each active access operation, especially control/sibling denials. Cannot silently substitute aggregate for requested actual transcript. Accept joint DAC-only plus actual AppArmor evidence approach in principle; not a second live confinement test. P1 remains INCONCLUSIVE solely on missing transcript. Recover existing transcript, not rerun.

## P2
PASS within trusted-operator model. Primary result domain absent, no resume, eight hashes unchanged; restored marker binds intent. Supplemental restoration PASS, eight hashes unchanged. Independent present-state read-only checks confirm all 12 baseline ACLs, owners and inodes, 16 hashes, primary PID absent and both domains absent. No privileged repair reported. No privileged exhaustive open-handle scan performed; absence of exact process/domain and successful restoration is accepted within bounded model, not proof against malicious unrelated host processes.

## P3
PASS within disposable scope. Primary result records actual amended validator rejection 'unapproved effective XML: seclabel', resumed=false, domain absent, restored intent and unchanged hashes. Accepted controller/template identities independently matched. Negative mutation is recorded evidence, not newly executed by reviewer. Disposable authorization adapters intentionally avoid registered study consumption; not evidence of full registered ledger execution.

## Readiness and limits
No additional physical probe or software correction recommended. Full P1–P3 closure pending existing transcript only; migration and generated T1–T3 preparation readiness conditional on that closure and separate researcher authorization. Preserve historical failed/diagnostic and both current disposable directories; no reuse of disposable media. Follow exact three-file copy refresh and downstream rebinding in amendment, no old approval transfer. T1–T3 NOT_RUN; empirical readiness INCONCLUSIVE; PREREG UNLOCKED; Phase3B NOT AUTHORIZED. No protected data or empirical execution. ENG STOP after verified publication.
