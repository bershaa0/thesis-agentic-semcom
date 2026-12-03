# ENG independent P-D01 V3 final verification — 2026-12-03
VERDICT: CONDITIONAL PASS — reviewed automation design accepted for P-D01 provisioning, inventory and isolated transaction preparation/export only at present; actual application remains subject to exact transaction-specific approval and mandatory physical checkpoints. No actual installation is claimed. No residual blocking defect found in the focused V3 changes under the expressly approved Option B trust model.
Starting HEAD and previous review 7e873a85f4e457e92f608472787b734456ed0560; previous report retrieved directly, blob 82f6a537e8d8ed881546880450ce06cf9e8f7a21. Preparation d0e8db6ecd21a8b106ca5ea2134b67577f1d6279; accepted implementation f7ead82ebe254944482f88f7ef5fd88d1eba0e51; contract a2ae4bfe779318035faed7ec7b5be7a9956f9aef. [Exact Option B authorization](researcher_PD01_option_B_authorization.md), commit 805ef5b444ed9eb364ff0f4f24824e9b5a3b73af. No scientific or accepted S1 software review reopened.
## Exact artifact and change inventory
Actual local attachment Thesis_PD01_Automation_v3.zip: 31602 bytes; SHA256 d29dc3ec26330b2c5b66285ef01999f967eda52c9fd32bcf55dd107b41986370 matches researcher pin. ZIP testzip None; 15 unique regular members, all under pd01_v3/, no absolute/traversal paths or links; 14/14 internal SHA256 checks OK (manifest itself is fifteenth). Seven Bash files pass bash -n. Compared actual V2 archive, SHA256 096007b167e66c1fdd34b2c3a15123a359db2cbac0160d581dbe4cd603b55538, to V3 by relative member name and content: no additions/removals, all 15 members changed. Shell wrappers/guard/dispatch/menu move fixed deployment paths from v2 to v3; engine.py implements provenance/export, policy/trust binding, Option B, retained receipt and researcher confirmation; rules.py changes parser sequencing/qualifier matching; tests add six methods; documentation and checksums refreshed.
Inventory (uncompressed bytes): 00_preflight.sh 116; 01_install_dependencies.sh 145; 02_install_python.sh 113; 03_verify_environment.sh 113; CORRECTION_MATRIX.md 2396; ENG_CHECKLIST.md 3497; README.md 14197; SHA256SUMS 1148; VALIDATION.md 1885; apt-guard.sh 92; dispatch.sh 585; engine.py 28418; rules.py 6139; setup.sh 1032; test_regressions.py 18723. Total uncompressed 78599 bytes.
## Actual independent executions
Fresh disposable extraction, archive CRC and member checks, SHA256, Bash syntax. Actual command python3 -I -B test_regressions.py: exit 0, 26 tests in 0.031s, OK. All 20 previous named methods rerun: R01 decision/exact poststate/privileged drift/real apply order with mocked apt; R02 additive/noop/rejections; R03 abort before dpkg/protocol v1 cache; R04 chain/host/interruption/old markers/changed predecessor; R05 authentication/build unreachable on bad auth/staged permissions; R06 altered prefix/missing or mismatched receipt; R07 decline/locked no run-all/stale approval. Six additional methods passed: test_V301_ENG_parser_reproductions_and_controls; test_V302_ambient_policy_change_blocks_after_matching_artifacts; test_V302_provenance_hash_pins; test_V303_missing_and_altered_publication; test_V303_operator_yes_is_insufficient; test_V304_missing_physical_gates_stop.
Separately authored 17 actual targeted checks against unmodified engine.py/rules.py (no actual host commands):
PASS original architecture mismatch rejected
PASS original late header rejected
PASS qualified valid accepted
PASS unqualified valid accepted
PASS duplicate heading rejected
PASS exact publication accepted
PASS altered bytes rejected
PASS wrong transaction rejected
PASS expired rejected
PASS future issued rejected
PASS wrong commit URL rejected
PASS negative decision rejected
PASS missing callback rejected
PASS unconfirmed continuity rejected
PASS blank evidence rejected
PASS overlong expiry rejected
PASS actual export contains complete fixture index bytes and provenance files (called export with temporary root and fixture archives/indexes; tar reopened and exact expected member names asserted, mock mkstemp redirected to disposable directory).
Total 26 supplied tests + 17 additional checks, 43 satisfactory, zero failures. Counts are test methods/checks not all distinct assertions. No target APT invocation, source build, cryptographic signature verification, service or host mutation performed; fixture/mock scope only.
## R01–R07 final disposition
| Finding | Design disposition | Mandatory physical gates |
|---|---|---|
| R01 | CLOSED conditionally: engine.py configure_apt/prepare/export/tx_check/check_publication/approval/apply/guard; isolated signed sources, all raw index bytes, indextargets mapping, keyring evidence, exact package archive hashes and metadata, runtime/handler manifest, policy and trust hash drift, explicit two-digest confirmation, pre-apply and callback revalidation, exact reconciliation. | Actual provenance, prospective service continuity, effective APT policy, target-equivalent real callback/locking and independent transaction publication before apply. |
| R02 | CLOSED: rules.py parse_plan explicit NEW qualifier must match action arch, headers only canonical order before sections and summary, duplicate headings denied; both prior repros rejected and valid controls passed. | Real solver output must conform; stop on unexpected grammar, no parser bypass. |
| R03 | CLOSED static/mock: canonical direct regular archive, exact single link, byte/version/arch match, full unique callback group, exclusive receipt; unchanged rules check_guard, changed approval rechecked in actual guard. | Independently observe equivalent APT callback v1 fd0 grouping before dpkg and applicable locking; incompatible grouping stops. |
| R04 | CLOSED static/mock: root-owned pinned release, host/predecessor chain, pending marker/exclusive lock, expanded ambient config and trust hash binding, relevant service/container/boot/system Python snapshots. | Fresh paths, exact running MySQL container, local maintenance coordination, no drift; preserve pending evidence on failure. Snapshots do not prove continuous uptime. |
| R05 | CLOSED design conditionally: unchanged pinned source digest and full release fingerprint, actual detached OpenPGP status and independent digest checks before extraction, clean nonroot staged altinstall, no overwrite publication, staged/final probes and manifest. | Independently authenticate full PSF-linked key fingerprint before transaction approval, actual source detached signature and digest before build. Prior review's DNS failure remains unresolved as physical checkpoint; no actual verification here. |
| R06 | CLOSED static/mock: verify_install_record rechecks original publication bytes, exact approval time, confirmation, guard receipt and complete package delta; verify rechecks release provenance, installed tree, owner, interpreter/imports and required tool versions and host continuity. | Actual final verification and ENG evidence acceptance after installation. |
| R07 | CLOSED static/mock: fixed P-D01-only menu and dispatch, explicit approval phrase, no run-all, stop after failure, evidence export; later stages no route. | Researcher independently checks publication provenance and actual stage results; no bypass. |
## Option B boundary
check_publication validates exact raw SHA256, commit-shaped pinned expected repository URL/path derived from prepare digest, exact decision schema, scope/verdict, gates, reviewer/evidence reference, integer time bounds within 24h of preparation, and continuity affirmation. protected() checks root ownership/no write permissions for others/no symlinks. perform() requires full APPLY <prepare hash> <publication hash> phrase; apply() and guard() recheck approval and state, retained record binds original bytes and phrase. Missing/altered/stale/mismatched evidence fails closed in supplied and additional tests. Local code cannot prove the URL actually exists or the publication was authored by independent ENG; a trusted root operator could fabricate self-consistent evidence. Researcher explicitly accepted this limitation for P-D01 and must verify actual authenticated repository publication and author, exact digest, current validity/nonwithdrawal and evidence before confirmation. This is not a residual defect under the approved trust model. No local ENG private key needed or created; upstream CPython and Ubuntu cryptography and later custody/anchor signing unchanged.
## Mandatory release checkpoints
A. Before provisioning: verify exact ZIP and member inventory; existing Ubuntu 24.04 amd64 host, actual Docker MySQL container, free space and fresh root paths. Preserve existing installs; occupied path/partial state stops. Provisioning only within P-D01 authorization. No installation of packages in preflight.
B. Before isolated refresh: inspect ambient and isolated effective APT profiles; local policy must permit omission of ambient hooks/preferences; if unsure stop. Actual package preparation downloads only, no dpkg install. Return private export (including exact raw full indexes, InRelease, index-targets, trusted-keyring copy, candidate archives, handler controls, profiles) via approved private channel, not public GitHub raw host data.
C. Before apply: ENG independently authenticates Ubuntu keyring, verifies each InRelease and exact suite/component/architecture/MetaKey, decodes full Packages index and compares uncompressed signed Release SHA256/length, matches each .deb stanza Package/Architecture/Version/Filename/Size/SHA256 to actual bytes and normalized plan; independently reviews full preflight/prepare chain and policy, effective options, installed handlers/maintainer scripts/triggers/called helpers and boot/initramfs/service impact. If evidence incomplete, request private supplement or local witnessed verification; no approval on excerpts alone. Establish actual APT v1 fd0 complete grouping before dpkg and locking on separately authorized disposable target-equivalent Ubuntu; no actual researcher-host modification as a test. Independently retrieve PSF-linked key and compute full fingerprint 7169605F62C751356D054A26A821E680E5FA6305; source SHA256 93e583f243454e6e9e4588ca2c2662206ad961659863277afcdb96801647d640 previously corroborated. No actual transaction or callback or full key evidence available here. Do not approve if services cannot be preserved. Only then publish handoffs/ENG_PD01_transaction_<prepare digest>.json at immutable commit with exact README schema and expiry. This report is NOT that approval.
D. Before apply researcher retrieves genuine raw approval through authenticated GitHub at exact commit, verifies author/verdict/no withdrawal, compares independent published SHA256 and prepare digest, installs approval.json and publication.json root-owned mode 0600 per README, types exact two-digest APPLY phrase. If stale, altered, missing or mismatch, STOP. No automatic retry or broad upgrades.
E. Before Python build require exact package reconciliation/guard receipt, actual source hash, official release metadata digest and detached OpenPGP signature with full expected fingerprint; no Sigstore signature claim. Build unprivileged DESTDIR altinstall to fresh /opt/cpython-3.13.5 only; no system Python replacement. Final checks and logs before ENG completion. No reboot/service interruption authorized.
## Researcher execution instructions (only A/B released now)
From directory containing ZIP on selected Ubuntu computer as normal user:
```bash
printf '%s  %s\n' d29dc3ec26330b2c5b66285ef01999f967eda52c9fd32bcf55dd107b41986370 Thesis_PD01_Automation_v3.zip | sha256sum -c -
```
Only if OK, extract in fresh private directory and run sha256sum -c SHA256SUMS, bash -n on each .sh, python3 -I -B test_regressions.py inside pd01_v3. Verify actual MySQL name with sudo docker --host unix:///var/run/docker.sock ps --format '{{.Names}} {{.Status}}'; df -h /opt /var/lib /var/tmp; /usr/bin/python3 --version. No guessing name. Fresh provisioning following README, using exact accepted hash:
```bash
(
set -eu
zipfile="$PWD/Thesis_PD01_Automation_v3.zip"
expected=d29dc3ec26330b2c5b66285ef01999f967eda52c9fd32bcf55dd107b41986370
read -r -p 'Exact existing running MySQL container name: ' mysql
[[ $mysql =~ ^[a-zA-Z0-9][a-zA-Z0-9_.-]*$ ]]
printf '%s  %s\n' "$expected" "$zipfile" | sha256sum -c -
base=/opt/thesis-pd01-v3
conf=/etc/thesis-pd01-v3
for p in "$base" "$conf" /var/lib/thesis-pd01-v3 /opt/cpython-3.13.5; do
  sudo test ! -e "$p" && sudo test ! -L "$p" || exit 1
done
sudo mkdir -m 0755 -- "$base"
sudo install -m 0644 -- "$zipfile" "$base/release.zip"
printf '%s  %s\n' "$expected" "$base/release.zip" | sha256sum -c -
sudo unzip -q "$base/release.zip" -d "$base"
sudo mkdir -m 0700 -- "$conf"
printf '{"zip_sha256":"%s","mysql_container":"%s"}\n' "$expected" "$mysql" | sudo tee "$conf/trust.json" >/dev/null
sudo chmod 0600 "$conf/trust.json"
)
```
Run bash /opt/thesis-pd01-v3/pd01_v3/setup.sh. Select 1; return preflight output. Select 2 only after confirming local policy allows isolated refresh, then 3 to export private review; send export securely and exact prepare digest; select 0. Do not choose 4, 5 or 6 until appropriate gates above. 7 exports private records/logs for recovery; do not delete pending marker, prefix or partial artifacts. No P-D02–10 route. Existing V1/V2 state must not be modified; disclose any earlier partial install to ENG.
## Final boundaries
P-D01 design CONDITIONAL PASS, preparation release only now; installation NOT_RUN, actual transaction approval NOT ISSUED. O01–O16 NOT_RUN, B2 UNVERIFIED, empirical readiness INCONCLUSIVE, PREREG unlocked, D-013 dormant. No host modification, service interruption, reboot, key generation, vault, deployment, operational audit or protected data access by ENG; no merge or Phase 3B. Accepted S1 software unchanged. Control returned to PLANNER after publication verification.
