# ENG independent P-D01 automation correction round 1 review — 2026-12-03
## Disposition
FAIL for automated researcher execution; substantial corrections verified, residual parser correction and unresolved actual approval/trust and APT integration gates. This is a bounded review of WORK-SETUP v2, not reopening the accepted S1 software or physical planning. No actual host installation, deployment, service operation, reboot, key generation, protected-data inspection or O01–O16 execution.
Original ENG review 7a94bc1b3dc57e4a006da795f6e0d8cc701bc4fb (retrieved exact report; blob b24781dddf56f426c9245f59b3210234624021ed). Preparation d0e8db6ecd21a8b106ca5ea2134b67577f1d6279; accepted implementation f7ead82ebe254944482f88f7ef5fd88d1eba0e51; contract a2ae4bfe779318035faed7ec7b5be7a9956f9aef. P-D01 only remains authorized. Review starting branch HEAD 7a94bc1b3dc57e4a006da795f6e0d8cc701bc4fb.
## Archive identity and executed evidence
Exact local attachment Thesis_PD01_Automation_v2.zip, 29478 bytes, SHA256 096007b167e66c1fdd34b2c3a15123a359db2cbac0160d581dbe4cd603b55538 (computed twice). ZIP testzip returned None (CRC PASS); 15 unique regular members, all under pd01_v2/, no traversal or symlink members; seven executable shell files, eight nonexecutables. Fresh private extraction to disposable /tmp workspace. sha256sum -c SHA256SUMS: 14/14 OK; manifest itself is the fifteenth member. All seven .sh parsed successfully with bash -n. Archive hash establishes reviewed byte identity, not supplier signature.
Inventory (file, uncompressed bytes):
- 00_preflight.sh 116
- 01_install_dependencies.sh 145
- 02_install_python.sh 113
- 03_verify_environment.sh 113
- CORRECTION_MATRIX.md 3854
- ENG_CHECKLIST.md 3840
- README.md 10587
- SHA256SUMS 1148
- VALIDATION.md 2179
- apt-guard.sh 92
- dispatch.sh 585
- engine.py 26282
- rules.py 5668
- setup.sh 1032
- test_regressions.py 13665
Independent rerun of submitted suite: python3 -I -B test_regressions.py, actual exit 0, CPython 3.13.5, GNU Bash 5.2.37, 20 tests in 0.029s, OK. Scope generated fixtures and mocked system boundaries, not an actual APT transaction. Exact test methods:
test_R01_decision; test_R01_exact_post_state; test_R01_privileged_drift; test_R01_real_apply_order_with_mocked_apt; test_R02_additive_and_noop; test_R02_rejections; test_R03_apt_driver_abort_before_first_dpkg; test_R03_protocol_v1_and_cache; test_R04_chain_and_host; test_R04_interruption_blocks_reentry; test_R04_old_markers; test_R04_verified_chain_and_changed_predecessor; test_R05_authentication_before_build; test_R05_build_unreachable_on_bad_auth; test_R05_staged_permissions_and_bytes; test_R06_altered_prefix; test_R06_mismatched_or_missing_receipt; test_R07_decline; test_R07_locked_and_no_run_all; test_R07_stale_approval_before_apply.
Additional independently authored parser probes, executed against exact unmodified rules.py:
1. Input:
The following NEW packages will be installed:
  alpha:all
0 upgraded, 1 newly installed, 0 to remove and 0 not upgraded.
Inst alpha (1.0 Ubuntu:24.04/noble [amd64])
Conf alpha (1.0 Ubuntu:24.04/noble [amd64])
Expected reject inconsistent explicit NEW architecture. Actual accepted {'alpha': ['1.0', 'amd64', 'Ubuntu:24.04/noble']}. Defect: final comparison strips architecture qualifiers from NEW listing. This does not demonstrate wrong archive installation because archive and action checks remain, but contradicts strict grammar and exact identity requirement.
2. Same valid action plan with NEW alpha (unqualified) plus trailing Reading package lists... after Conf. Expected rejection of out-of-order header for claimed closed grammar. Actual accepted same normalized plan. Lower severity; require precise sequencing or explicitly justified accepted grammar. No claim real APT emits either malformed input. No actual host apt/sudo invoked in review.
## R01–R07 closure matrix
| Finding | Disposition | Exact review basis / residual |
|---|---|---|
| R01 | PARTIAL / blocked for actual use | engine.py:133–247,255–279 separates isolated refresh/simulation/download/control review from apply, binds prepare record to signed approval, rechecks full state, versions, index/cache/runtime/effective config and exact argv, reconciles poststate. Strong improvement. Actual transaction export lacks full Packages index bytes (395–403); independent signed index-to-archive proof requires exact authenticated index material or local witness. Effective isolated profile deliberately omits host APT hooks/preferences; local policy must explicitly permit it. Maintainer scripts/installed triggers and helpers may still interrupt services; snapshots detect but do not prevent interruption. Existing independent signing identity/channel unavailable in this review, and actual transaction absent. No service preservation affirmation or apply approval issued. |
| R02 | FAIL — residual | rules.py:20–58 rejects unknown actions, existing packages, upgrades/removals, duplicate/mismatched Inst/Conf and inconsistent action counts. Both extra probes above accepted. Explicit NEW qualifier mismatch must reject; enforce or document ordering grammar with regression. |
| R03 | CLOSED in static/mock scope; target gate pending | rules.py:68–79 exact canonical direct child, unique regular non-symlink single-link archive, identity/hash, complete set; engine.py:255–264 actual guard entry binds prior record and signed decision, exclusive durable receipt; apt-guard.sh invokes fixed path. Mock model passed partial/duplicate/extra rejection before dpkg stub. Actual Ubuntu APT callback grouping and interaction with locks/hooks have not been independently observed; any incompatible grouping must stop, not weaken. |
| R04 | CLOSED in static/mock scope; target gate pending | engine.py:65–88,99–130,408–465 root-owned deployment, archive/member checks, host/code/predecessor chain, private logs, pending record and exclusive lock. Baselines include boot/reboot, modular service/socket invocation IDs, running container identities/start times/restarts, system Python. Preserve trust provisioning and evidence; freeze keyring/trust configuration for exact run as recommended hardening. Snapshot continuity limitation acknowledged. |
| R05 | PARTIAL / target gate pending | engine.py:35–38,281–355: pinned digest and full fingerprint, official source URL, detached signature, status checks, digest metadata cross-check, unprivileged build and DESTDIR altinstall, no overwrite publication, pre/post interpreter and tree checks. Independent public digest corroboration below; actual key download/cryptographic release verification not performed, DNS error. Staged runtime and host checks not actually executed. Never treat Sigstore metadata digest as Sigstore signature validation. |
| R06 | CLOSED in static/mock scope; actual installation evidence pending | engine.py:357–393 revalidates signed approval, guard receipt, exact poststate, retained source, installed tree ownership/hash, interpreter/imports and required tool versions. No bare .ok acceptance. Target versions and logs must be returned before acceptance; no VM/appliance test. |
| R07 | CLOSED in static/mock scope | setup.sh fixed menu, default preflight, explicit single-action dispatch, exits on failure, no later-stage path. dispatch.sh strict allowlist, fixed sudo/Python path, launcher log. Four numbered wrappers use same gate. Locked/invalid selections and declined/stale/interrupted states tested. No actual signing or stage execution. |
## Source and dependency identity
Public lookup independently corroborates that PSF identifies Thomas Wouters as 3.13 source signer with key ID A821E680E5FA6305 and links the public key (https://www.python.org/downloads/metadata/pgp/); official 3.13.5 page provides XZ and GPG/Sigstore links (https://www.python.org/downloads/release/python-3135/). Debian signed-upload metadata reporting the upstream source and Buildroot historical source hash both corroborate 93e583f243454e6e9e4588ca2c2662206ad961659863277afcdb96801647d640 (https://tracker.debian.org/news/1747974/accepted-python313-3135-2deb13u1-source-into-proposed-updates/ ; https://lists.busybox.net/pipermail/buildroot/2025-August/785015.html search result). Full pin in package 7169605F62C751356D054A26A821E680E5FA6305; only suffix independently verified through PSF page; WORK's full-key derivation is not an independent ENG computation. Attempted public key retrieval with curl -fLsS --max-time 8 https://github.com/Yhg1s.gpg failed exit 6: Could not resolve host: github.com. No actual source archive or signature fetched/verified. No key created or imported on target. Ubuntu official package index confirms guestfish and libguestfs-tools are available in Noble, with guestfish a dependency of the latter (https://packages.ubuntu.com/noble/guestfish ; https://packages.ubuntu.com/noble/libguestfs-tools). Actual host solver plan unknown.
## Script verdicts (readiness, not just syntax)
| File | Verdict |
|---|---|
| 00_preflight.sh | LOCKED for v2 provisioning until artifact disposition and actual trust configuration resolved; inventory logic PASS static. |
| 01_install_dependencies.sh | FAIL, residual R02 and actual independent signer/transaction gate. |
| 02_install_python.sh | LOCKED pending valid dependency receipt and actual source authentication; side-by-side design passes static review. |
| 03_verify_environment.sh | LOCKED pending completed verified installation; verification design passes static/mock review. |
| apt-guard.sh | PASS static/mock protocol scope only, target invocation remains required before apply. |
| dispatch.sh | PASS static/mock scope only. |
| setup.sh | PASS static/mock scope only; do not invoke deployed manager yet. |
| engine.py | FAIL for automated apply pending residual/gates above. |
| rules.py | FAIL residual grammar. |
| test_regressions.py | PASS 20/20, incomplete coverage of extra probes. |
| P-D02–10 | LOCKED, no route supplied, separate authority. |
## Consolidated next actions (bounded; no broader redesign)
A. WORK-SETUP: fix explicit NEW architecture comparison and grammar sequencing in rules.py; add the two reproduced cases and valid qualified/unqualified controls. Do not change accepted scientific code or broaden dependencies.
B. WORK-SETUP/PLANNER: make remote review export sufficient to independently verify signed index-to-Package metadata linkage (include exact relevant authenticated Packages index bytes or define independently witnessed local verification with exact digests); ensure trust file/keyring identity frozen for run, and specify real APT protocol verification on authorized disposable target-equivalent Ubuntu. No mutating tests on researcher host during review.
C. PLANNER/researcher: resolve independent approval channel. V2 specifically requires an existing authenticated ENG OpenPGP signing identity and public keyring for a detached approval within 24h. No such usable signing identity or facility has been supplied or established in this conversation. ENG cannot generate keys or fake signature/claim signing capability. No operator self-signature or bypass; either supply an existing independently authenticated signer or separately approve a bounded alternative that preserves exact transaction approval, independent authority and fail-closed root verification. This is an operational dependency introduced by v2, not evidence that cryptographic gate is defective.
D. Before any actual application: independently review real Ubuntu transaction, full provenance, exact actual hook/trigger/service continuity and local policy; decline if interruption cannot be excluded. Confirm free space and exact paths, existing Docker/MySQL name, modular libvirt and MicroStack status. Authenticate real CPython archive/full release fingerprint and detached signature before extract. Actual APT callback and build compatibility remain to be demonstrated within authorized scope. Preserve pending evidence, no automatic recovery or reboot.
## Researcher instructions
Do not run v2 provisioning block, sudo dispatch, menu actions, apply, Python build or verification as acceptance yet. Safe now: verify uploaded ZIP SHA256; extract to fresh user-owned directory after archive inspection; inside pd01_v2 run sha256sum -c SHA256SUMS, bash -n on each .sh, python3 -I -B test_regressions.py. These are offline read-only/fixture checks; no installation. Existing authorized manual read-only inventory remains available; no actual transaction application without independent exact review. Keep existing services, system Python, data/disks untouched. Do not issue fake approval or edit pending markers.
Actual installation NOT_RUN. O01–O16 NOT_RUN. Operational B2 UNVERIFIED. Empirical readiness INCONCLUSIVE. PREREG unlocked; D-013 dormant; no protected access, allocation, activation, merge or Phase 3B. Original accepted S1 software unaffected.
