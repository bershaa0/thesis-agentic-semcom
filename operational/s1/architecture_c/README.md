# Architecture C S1 execution

This package implements the S1-only trusted-operator route. The historical signed route stays available under its original authority. Institutional acceptance of the trusted-operator model, named operator and independent reviewer, approval of the private project path, approved guest actions and generated target qualification are separate prerequisites before deployment. An empirical batch also needs separate custody and exact batch release. The generated examples confer no deployment or data permission.

## 1. Prepare the reproducible guest

Use the approved Ubuntu 24.04 amd64 guest image and existing KVM/QEMU and libvirt. Verify the image and CPython artifact through the trusted distribution chain and keep the exact image/OS/kernel/library/tool digests. Install or build CPython 3.13.5 only inside the authorized code-only guest. The controlling program also needs a private runtime with the pinned Python and NumPy/scikit-learn dependencies so it can rebuild and verify the report. An approved relocatable CPython runtime with the pinned wheels can run the controller from the project directory without changing system Python or compiling Python on the host. Stop if your approved environment lacks a compatible runtime, confinement, KVM or a safe image utility path. Confirm one thesis guest at a time, at most four vCPUs and 8192 MiB. Unrelated guests and services may continue.

On a source-connected system, export only the named code files from the exact reviewed implementation SHA. Make the SHA-256 manifest in that isolated export.

```bash
mkdir code
git archive "${IMPLEMENTATION_SHA:?exact reviewed commit}" -- \
  pyproject.toml configs/s1_prospective_settings.json src/thesis_lab \
  handoffs/CDX_phase_2_correction_constraints.txt tools/run_s1_pilot.py \
  tools/run_s1_trusted.py tools/s1_controller.py tools/s1_trusted_controller.py \
  operational/s1/architecture_c | tar -xf - -C code
(cd code && find . -type f -printf '%P\0' | sort -z | xargs -0 sha256sum) > source.sha256
```

With those files, the approved CP313 wheel ZIP and the authenticated interpreter available in the code-only build guest, run the following there under the separate guest build authorization.

```bash
bash code/operational/s1/architecture_c/build_guest_base.sh \
  --authorized-code-only-guest "$PWD/code" "$PWD/source.sha256" \
  "$PWD/S0_verification_5fbc74a_wheels_cp313_linux_x86_64.zip" \
  "$APPROVED_CPYTHON_3135_PATH" "$APPROVED_CPYTHON_3135_EXECUTABLE_SHA256"
```

The interpreter argument must be CPython **3.13.5**. The build performs offline installation from the pinned CP313 ZIP, checks dependencies, installs the fixed nonroot worker with UID/GID 2111 and sets up the two labelled mounts. Export the exact `/opt/s1/runtime.json`, dependency listing and base build evidence before freezing the base. Power off the code-only build guest and store its verified qcow2 as `base.qcow2` under the dedicated sibling media root described below. Set its mode to 0400, retain the exact SHA-256, and confirm the image has no external backing. The base contains code and public configuration only. Guest build networking ends before the base is frozen and before any data is staged.

## 2. Prepare five private states and records

Use `/home/iot/thesis-s1-c` as the private control root and `/home/iot/thesis-s1-c-media` as its dedicated media sibling. The two roots and all ten `fold0`–`fold4` directories have owner 1000:1000, mode 0700 and no named or default ACL at rest. The private root keeps `runtime.json`, `source.sha256`, approvals, journals, schedules, packages, XML, logs and sealed results. Its sibling has only `base.qcow2` (0400) and five media directories. Each media fold contains its own fresh `overlay.qcow2` and `output.raw` (0600), and, only after durable consume, its own `input.iso` (0400). All media are local, with disjoint regular file inodes, no extra mounts or links, and exact parents. Verify that the existing ancestors already permit traverse. Stop if they do not.

Install the controller from the exact code export using the approved offline editable installation. Its interpreter, imports, distribution inventory and source must match the guest's runtime record. Write the following canonical policy in the private control root using the pinned Python. The three media identity pins come from locally reviewed bytes. To generate the new platform record, use the existing authenticated platform JSON as the input and verify its original platform tools before accepting the new record.

```bash
PYTHONPATH="$CODE/tools" "$PINNED_PYTHON" - "$PROJECT" "${OLD_PLATFORM:?approved historical platform.json}" <<'PY'
from pathlib import Path
import sys
from thesis_lab.s1_scope import canonical, parse, regular_file, sha
from thesis_lab.s1_trusted import write_private
from s1_trusted_controller import EMULATOR, ACL_TOOLS, platform_spec
from s1_controller import file_hash

project, old = map(Path, sys.argv[1:])
platform = parse(regular_file(old.parent, old.name))
for name, entry in platform["tools"].items():
    if file_hash(entry["path"]) != entry["sha256"]:
        raise SystemExit(f"Changed historical platform tool {name}")
policy = canonical({"schema": "s1-c-media-policy-v1",
                    "root": str(project.with_name(project.name + "-media")),
                    "operator_uid": 1000, "operator_gid": 1000,
                    "qemu_uid": 64055, "qemu_gid": 993})
for name, path in ACL_TOOLS.items():
    platform["tools"][name] = {"path": path, "sha256": file_hash(path)}
platform["versions"].update(media_policy_sha256=sha(policy),
                            qemu_emulator_sha256=file_hash(EMULATOR))
raw = canonical(platform)
platform_spec(raw, sha(policy))
write_private(project / "media-policy.json", policy)
write_private(project / "platform.json", raw)
PY
```

The controller uses the existing local libvirt system socket, standard QEMU UID 64055/GID 993 and default AppArmor. Platform tools are `virsh`, `qemu_img`, `mkfs_ext4`, `guestfish`, `xorriso`, `getfacl` and `setfacl`, each pinned by absolute path and SHA-256. The emulator pin covers `/usr/bin/qemu-system-x86_64`. No global service, ancestor permission or operator group changes are part of this procedure.

For generated qualification use `synthetic-audit` and generated IDs and rows. Under subsequent exact ID-only authority, the custodian obtains `schedule.json` with `canonical(compile_schedule(config, outer))`; derive all five `outer` objects from the same authorized ID universe with the unchanged `outer_folds`. Here `config` comes from `runtime_config(project_root, mode)`. No folds or rows are manufactured to fill missing authority.

Each fold-private `prepare.json` contains exactly these fields:

| Field | Value |
|---|---|
| `schema` | `s1-c-descriptor-v2` |
| `study`, `fold`, `run`, `mode` | Chosen study, integer fold 0–4, unique run and the exact batch mode |
| `uuid` | Five independently chosen canonical UUIDs |
| `vcpus`, `memory`, `output_bytes` | Positive integers within ceilings of 4, 8192 MiB and 4 GiB |
| `data` | `identity([rows_sha256, endpoints_sha256])` from the exact separately authorized local reserve package |

Place only the canonical schedule and preparation record in each fold at this stage. Prepare all five overlays and output disks before precommit.

```bash
control="$CODE/tools/s1_trusted_controller.py"
for k in 0 1 2 3 4; do
  "$PINNED_PYTHON" "$control" --root "$PROJECT" --mode "$MODE" prepare "$k"
done
```

Each `descriptor.json` is written exclusively by prepare and binds the exact media policy, paths, base, template, output and overlay hashes, code, runtime, configuration and schedule. One physical base supports five immutable approved private states. A partial preparation stops for diagnosis and requalification under the authorized generated setup. Reuse of writable media is rejected.

Create canonical records with the installed `thesis_lab.s1_scope.canonical` and compute each digest with `identity` (for canonical file bytes, `sha256sum` gives the same hex digest). This is the exact input layout for `registry.json` and `approvals.json`.

| Record | Exact fields and binding |
|---|---|
| `target` | `schema=s1-c-target-v1`, `kind=generated` or `empirical`, `code` and `runtime` from the descriptors, and `platform` from the exact `platform.json` digest. |
| `protocol` | `schema=s1-c-protocol-v1`, `authority=trusted-researcher`, exact `study`, `mode`, `purpose=generated` or `empirical`, `protocol_record` and `custody_record`. Each inline record contains exactly `schema` (`s1-c-protocol-record-v1` or `s1-c-custody-record-v1`), `study`, `kind`, `status=APPROVED` and human `reference` to the actual approved record. |
| `registry.json` | `schema=s1-c-registry-v1`, `authority=trusted-researcher`, `study`, `mode`, `target=identity(target)`, `protocol=identity(protocol)`, `requests` in exact fold order. Construct the five `ReleaseRequest` values directly from descriptor fields `study,fold,run,mode,data,config,schedule,code,runtime`, with `descriptor=identity(descriptor)`, `prerequisite=identity(protocol)` and the existing `stage=S1,role=reserve,purpose=direct-pilot`. |
| `reviewer` | `schema=s1-c-review-v1`, `authority=independent-reviewer`, `name`, exact `registry,target,code,runtime` digests, `kind`, observed `status=PASS`, `checks` in exact order G1–G4 plus T1–T3 for empirical authority, and `evidence` containing exactly `schema=s1-c-review-evidence-v1,kind,target,reference`. The reference identifies the actual evidence reviewed. |
| `researcher` | `schema=s1-c-decision-v1`, `authority=trusted-researcher`, `name`, exact `registry,target,reviewer,protocol` digests, `kind`, `status=APPROVED`, and the actual decision `reference`. |
| `approvals.json` | Exactly `target,protocol,reviewer,researcher` as inline canonical records. A digest alone does not substitute for a local record. |

To derive the registry from the exact records, place reviewed canonical `target.json` and `protocol.json` at the private project root and run this with the pinned controller environment. This only assembles the proposed registry. The reviewer and researcher then record their decisions against its exact digest.

```bash
"$PINNED_PYTHON" - "$PROJECT" <<'PY'
from dataclasses import asdict
from pathlib import Path
import sys
from thesis_lab.s1_control import ReleaseRequest
from thesis_lab.s1_scope import canonical, identity, parse, regular_file
from thesis_lab.s1_trusted import TrustedRegistry, write_private

root = Path(sys.argv[1])
read = lambda path: parse(regular_file(path.parent, path.name))
target = read(root / "target.json")
protocol = read(root / "protocol.json")
requests = []
for k in range(5):
    record = read(root / f"fold{k}" / "descriptor.json")
    request = ReleaseRequest(**{key: record[key] for key in
        ("study", "fold", "run", "mode", "data", "config", "schedule", "code", "runtime")},
        descriptor=identity(record), prerequisite=identity(protocol))
    requests.append(request)
registry = TrustedRegistry(requests[0].study, requests[0].mode, identity(target),
                           identity(protocol), tuple(requests))
write_private(root / "registry.json", canonical(asdict(registry)))
print(registry.fingerprint)
PY
```

Once both decisions exist as canonical `reviewer.json` and `researcher.json`, bundle those exact records with the same target and protocol.

```bash
"$PINNED_PYTHON" - "$PROJECT" <<'PY'
from pathlib import Path
import sys
from thesis_lab.s1_scope import canonical, parse, regular_file
from thesis_lab.s1_trusted import write_private
root = Path(sys.argv[1])
records = {name: parse(regular_file(root, name + ".json"))
           for name in ("target", "protocol", "reviewer", "researcher")}
write_private(root / "approvals.json", canonical(records))
PY
```

The custodian stages `foldN/package` as a private exact directory with `reserve.csv`, `endpoints.json` and `header.json`. Use `encode_rows` and sorted canonical endpoint pairs. The exact header fields are `schema=s1-c-reserve-v1`, `authority=trusted-researcher`, `scope=request.scope`, `source=generated` for generated authority or `certified-reserve` for empirical authority, and `rows,endpoints` as the respective SHA-256 values. Stage only data expressly authorized for this local reserve. The controller does not enumerate the package before consume. Construction of any actual reserve package remains a separate custody procedure.

## 3. Fixed operator sequence

```bash
"$PINNED_PYTHON" "$control" --root "$PROJECT" --mode "$MODE" precommit
batch_completed=1
for k in 0 1 2 3 4; do
  if ! "$PINNED_PYTHON" "$control" --root "$PROJECT" --mode "$MODE" consume "$k" attach launch harvest; then
    batch_completed=0
    printf 'Stop at fold %s. Follow the terminal-abort procedure before review.\n' "$k" >&2
    break
  fi
done
if [ "$batch_completed" -eq 1 ]; then
  "$PINNED_PYTHON" "$control" --root "$PROJECT" --mode "$MODE" close
fi
```

The explicit consume, attach, launch and harvest phases run within one exclusive host controller process. Separate processes cannot take over a consumed run. The controller assembles and seals the ISO after consume. After the durable launch burn it records the exact ACL intent, baseline, immutable hashes and inodes before making any grant. The only active named-user grant is for UID 64055. It adds traverse on the sibling root and the current fold, read on base and input, and read/write on overlay and output. The mask is exactly the named-user permission, with owning group and other set to `---`. The resulting modes are 0710, 0440 and 0660 respectively. Sibling folds stay 0700 and the control tree gets no QEMU ACL. The controller inspects the closed effective XML, exact QEMU process identity and groups, and the UUID-bound AppArmor enforce profile before the initial activation. A default DAC label may be absent only with the same independent process check. The overlay, its explicitly bound qcow2 base, the output and the input ISO each declare exactly one source DAC `relabel="no"` label. Domain DAC and AppArmor remain dynamic. At every ownership check all media must belong to 1000:1000, including while paused. Ownership drift stops admission or cleanup.

The controller verifies the approved emulator file digest before and after the paused observation. It requires the exact kernel `/proc/PID/exe` target when readable. Only EACCES or EPERM from that exact link permits `permission-denied-argv0` evidence. The exact argv0, PID and start time, UUID/name, UID/GID and groups, paused effective XML and enforced AppArmor profile still have to match. The private durable `media-process.json` records the method and its link or denial evidence before initial activation. Argv0 is user-space evidence and can be forged. This fallback assumes the Architecture C trusted host and operator. If institutional assurance requires kernel-backed evidence, stop on a denied link. Other observation failures stop while paused. It then starts that fresh guest once and waits for transient shutdown; there is no saved-state resume path. After exact domain and process disappearance, the controller verifies baseline ownership, removes only the recorded grants and rechecks the immutable media and sibling metadata. It then reads the output with libguestfs in read-only mode. The controller rebuilds the scientific report from the local safe numeric fit artifact and certified data, synchronizes both sealed files and their directory, and commits the terminal record. Do not inspect results until the batch is closed. Reviewers receive the sealed directories and recorded logs after closure.

### Terminal abort before consumption

If the controller stops after authorization and before consume, or a technical preflight fails before consume, stop the loop. Use the original private project root, mode, canonical `registry.json` and `approvals.json`. Set `STOPPED_FOLD` to the exact fold that stopped. Derive the two identities from the precommitted registry.

```bash
read -r REGISTRY_SHA SCOPE_SHA < <("$PINNED_PYTHON" - "$PROJECT" "$STOPPED_FOLD" <<'PY'
import sys
from thesis_lab.s1_scope import parse, regular_file
from thesis_lab.s1_trusted import TrustedRegistry

registry = TrustedRegistry.from_mapping(parse(regular_file(sys.argv[1], "registry.json")))
request = registry.requests[int(sys.argv[2])]
print(registry.fingerprint, request.scope)
PY
)
"$PINNED_PYTHON" "$control" --root "$PROJECT" --mode "$MODE" abort "$STOPPED_FOLD" \
  --registry-sha256 "$REGISTRY_SHA" --scope-sha256 "$SCOPE_SHA"
"$PINNED_PYTHON" "$control" --root "$PROJECT" --mode "$MODE" close
```

Abort checks the original decision records, registry, exact next fold and scope under the host ledger lock. It accepts a fold with no local events or only its exact authorization and no consume claim. It records terminal STOP without opening reserve files, inspecting guest media or invoking virtualization tools. This journal-only close works without a platform tool only when no media cleanup is outstanding. The close result preserves earlier seals and lists later folds as NOT_ATTEMPTED. Review remains embargoed until close. Abort is final for this batch and cannot grant a retry or replacement run.

If consumption occurred or is uncertain, use the existing quarantine and close procedure instead. The abort command rejects consumed, sealed, future, foreign and already terminal scopes. If the registry, approvals or ledger cannot be verified, keep the run stopped and preserve the evidence.

Keep `host.sqlite`, its local claims and lock, and the per-fold state outside guest snapshots and ordinary restore workflows. After an interrupted or uncertain consume, the next locked open records quarantine. Close may stop only an exact observed domain whose launch was journaled for this batch. Close reconciles an unresolved intent using the precommitted descriptor, exact scope and UUID. Keep the intent and create/PID/restoration records. No ACL is removed while the domain or recorded process still exists or its identity is uncertain. If any sampled owner differs from the operator, a foreign ACL or inode appears, or disappearance cannot be established, leave cleanup pending and preserve the evidence for ENG. Do not repair ownership with privilege, manually clear the journal, copy the media into a replacement run, or retry. A later exact close may complete cleanup when uncertainty is resolved, without restoring execution authority. Pre-consume generated technical faults may only be corrected and requalified under separate permission. Trusted humans and host can alter storage or fabricate records; the local mechanism addresses ordinary failure, duplicate execution and partial restore, and relies on governance for local record authenticity. Whole-host rollback, deliberate repeats, privilege or collusion, theft and ordinary prior knowledge are outside this assurance.

## 4. Verification

Use the approved offline CP313 bundle and isolated allowlisted source. Run the exact ENG amendment node inventory under the synthetic access guard using the commands in the correction handoff. This targeted inventory requires no signing keys. Historical independent results apply to the unaffected nodes.

Under separate authorization, P1–P3 must first establish real default DAC paused launch, exact process UID/GID/groups and AppArmor enforce, isolation from the private control and sibling fold sentinels, exact destroy and media-handle disappearance, ACL and owner restoration, immutable media hash preservation, and a negative check before resume. Preserve the observed default effective XML. The successful source-label diagnostic and the earlier failed disposable evidence are historical. Preserve both probe directories and media. Use the actual corrected controller and a separate authorized disposable scope for formal P1–P3.

Independent ENG verifies the targeted correction and affected historical tests before physical qualification. Under separate generated target authority, record T1 exact installed runtime and one end-to-end generated report, T2 all five descriptor checks and two fresh actual guest device/mount/confinement and sentinel checks, and T3 one duplicate attempt and one interrupted consumed run. Retain the exact source/runtime/target hashes, expected and observed behavior, bounded command transcripts and named operator. Obtain independent evidence approval before actual custody or release. The existing Ubuntu host and its unrelated workloads are outside the installer and controller scope.

## 5. Bounded offline migration before any precommit

These commands are for an independently reviewed, separately authorized **generated** target, with no active thesis guest. Use the existing authenticated Ubuntu image/provenance, CPython 3.13.5, approved wheel ZIP and installed dependencies, guestfish appliance and libvirt configuration. Check the original approved hashes of each. The wheel ZIP SHA-256 is `8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105`.

1. Run the exact pre-precommit check against the old private control tree. Independently reconcile the old registry and launch history, verify no precommit, consume, live domain, media handle or uncertain scope, and stop if any is present or unclear. This command checks exact local marker paths only. The old registry `7c170639fcc4319055a5e291309199707c143b7169a0ab6903a702265f931ad4` and target `fcaf08423b3a2f18d77d1a6569049326884a17d9766f20e2f4c32741fe8e3200` are historical evidence. Preserve the complete old control tree in authorized private historical storage and preserve all old media bytes. Prepare an empty approved control and media pair at the target paths in §2. If the old tree occupies the intended control path, record its archival location before preparing the empty path. Establish absence of default ACL and exact ownership for both fresh trees.

   ```bash
   "$PINNED_PYTHON" "$CODE/tools/s1_trusted_controller.py" \
     --root "${OLD_PROJECT:?exact historical root}" --mode synthetic-audit migration-check
   ```

2. Export the exact 32 source members as in §1. In a private scratch area, offline and with no guest or host mounts, refresh **a copy** of the old immutable image. The environment variables below point to the exact approved guestfish launcher, qemu-img, historical base and new code and manifest. Run this from the manifest directory with a fresh `PROJECT-media` that has no `base.qcow2`. Stop on any failed command. The physical image still derives from `f57b718c82ded201425c752e439401c53f60727e`. After independent acceptance, refresh its copy once, directly to the final implementation. The exact cumulative delta is the controller, domain template and this runbook.

   ```bash
   set -euo pipefail
   umask 077
   test "$(id -u):$(id -g)" = 1000:1000
   : "${PROJECT:?new control root}" "${CODE:?exact 32-member source export}"
   : "${GUESTFISH:?verified launcher}" "${QEMU_IMG:?verified tool}" "${OLD_BASE:?immutable historical image}"
   media="${PROJECT}-media"
   revised="$media/base.qcow2"
   test ! -e "$revised" && test ! -L "$revised"
   historical=b62f03e6be2dd6023384f2e877665dd7de7da37cd268800b4ee1316c0b540b23
   printf '%s  %s\n' "$historical" "$OLD_BASE" | sha256sum --check
   work=$(mktemp -d "$PROJECT/.offline-refresh.XXXXXX")
   old_image=(--ro --format=qcow2 -a "$OLD_BASE" -i)
   for name in source.sha256 runtime.json dependencies.txt; do
     "$GUESTFISH" "${old_image[@]}" download "/opt/s1/$name" "$work/old-$name"
   done
   evidence=(/etc/fstab /etc/tmpfiles.d/s1-trusted.conf /etc/systemd/system/s1-trusted.service)
   for path in "${evidence[@]}"; do
     "$GUESTFISH" "${old_image[@]}" download "$path" "$work/old-${path##*/}"
   done

   "$PINNED_PYTHON" - "$work" source.sha256 <<'PY'
from pathlib import Path
import sys
from thesis_lab.s1_scope import canonical, parse, sha
from thesis_lab.s1_trusted import write_private

work, new_manifest = map(Path, sys.argv[1:])
old = (work / "old-source.sha256").read_bytes()
new = new_manifest.read_bytes()
def entries(raw):
    return {path: digest for digest, path in (line.split("  ", 1) for line in raw.decode().splitlines())}
prior, revised = entries(old), entries(new)
assert len(prior) == len(revised) == 32 and prior.keys() == revised.keys()
assert {path for path in prior if prior[path] != revised[path]} == {
    "tools/s1_trusted_controller.py", "operational/s1/architecture_c/domain.xml",
    "operational/s1/architecture_c/README.md"}
runtime = parse((work / "old-runtime.json").read_bytes())
assert runtime["code"] == sha(old) and runtime["python"] == "3.13.5"
assert runtime["dependencies"] == "446b254434205e077af6222c0475279dfe789239fa839c5c813d6c43a2fe598c"
runtime["code"] = sha(new)
write_private(work / "runtime.json", canonical(runtime))
PY
   cp --no-clobber --reflink=never --sparse=always -- "$OLD_BASE" "$revised"
   chmod 0600 "$revised"
   edit=(--rw --format=qcow2 -a "$revised" -i)
   for path in tools/s1_trusted_controller.py operational/s1/architecture_c/domain.xml \
     operational/s1/architecture_c/README.md; do
     "$GUESTFISH" "${edit[@]}" upload "$CODE/$path" "/opt/s1/source/$path"
     "$GUESTFISH" "${edit[@]}" chmod 0444 "/opt/s1/source/$path"
   done
   "$GUESTFISH" "${edit[@]}" upload "$PWD/source.sha256" /opt/s1/source.sha256
   "$GUESTFISH" "${edit[@]}" upload "$work/runtime.json" /opt/s1/runtime.json
   "$GUESTFISH" "${edit[@]}" chmod 0444 /opt/s1/source.sha256
   "$GUESTFISH" "${edit[@]}" chmod 0444 /opt/s1/runtime.json
   inspect=(--ro --format=qcow2 -a "$revised" -i)
   while IFS= read -r line; do
     path=${line#*  }
     "$GUESTFISH" "${inspect[@]}" download "/opt/s1/source/$path" "$work/member"
     printf '%s  %s\n' "${line%%  *}" "$work/member" | sha256sum --check
   done < source.sha256
   for name in source.sha256 runtime.json dependencies.txt; do
     "$GUESTFISH" "${inspect[@]}" download "/opt/s1/$name" "$work/new-$name"
   done
   cmp source.sha256 "$work/new-source.sha256"
   cmp "$work/runtime.json" "$work/new-runtime.json"
   cmp "$work/old-dependencies.txt" "$work/new-dependencies.txt"
   for path in "${evidence[@]}"; do
     "$GUESTFISH" "${inspect[@]}" download "$path" "$work/new-${path##*/}"
     cmp "$work/old-${path##*/}" "$work/new-${path##*/}"
   done
   "$QEMU_IMG" info --output=json --backing-chain "$revised" |
     "$PINNED_PYTHON" -c 'import json,sys; chain=json.load(sys.stdin); assert len(chain)==1 and chain[0]["format"]=="qcow2"'
   chmod 0400 "$revised"
   printf '%s  %s\n' "$historical" "$OLD_BASE" | sha256sum --check
   sha256sum "$revised" source.sha256 "$work/runtime.json"
   install -m 0400 source.sha256 "$PROJECT/source.sha256"
   install -m 0400 "$work/runtime.json" "$PROJECT/runtime.json"
   ```

   Review any further recorded worker, mount or image inventory evidence against the previous base before accepting the new image. The offline copy runs no guest worker; verify the installed guest dependency/runtime digest independently during qualification. If the bounded copy cannot be safely refreshed, preserve it as evidence and seek separate authorization for a code-only refresh or rebuild from the existing artifacts. Reuse the controller venv only with the same package inventory and exact import location. Run its offline dependency check and verify the host and guest manifests match.

3. Write the new media policy/platform records from §2. Recompile all five schedules against the new runtime and code. Use only the historical generated study IDs 1001–1100. The comparison below permits a new configuration digest while requiring unchanged scientific membership and ordering. The old schedules must have independently verified historical identities.

   ```bash
   PYTHONPATH="$CODE/tools" "$PINNED_PYTHON" - "$PROJECT" "${HISTORICAL_ROOT:?old private archive}" <<'PY'
from pathlib import Path
import sys
from thesis_lab.data import outer_folds
from thesis_lab.s1_scope import canonical, compile_schedule, parse, regular_file
from thesis_lab.s1_trusted import write_private
from s1_trusted_controller import runtime_config

project, historical = map(Path, sys.argv[1:])
config, _ = runtime_config(project, "synthetic-audit")
for outer in outer_folds(range(1001, 1101)):
    name = f"fold{outer.fold_id}"
    old = parse(regular_file(historical / name, "schedule.json"))
    raw = canonical(compile_schedule(config, outer))
    new = parse(raw)
    assert old["config"] != new["config"]
    assert {k: v for k, v in old.items() if k != "config"} == {k: v for k, v in new.items() if k != "config"}
    write_private(project / name / "schedule.json", raw)
PY
   ```

4. Prepare five v2 descriptors with fresh overlays and output disks using §2. Preserve the five old disk pairs as historical artifacts. Pin the final template bytes and hash in all five new descriptors. Reuse generated reserve rows and endpoints only if their exact approved bytes match. Use the new descriptor/code/runtime/config/schedule/platform digests to assemble a new target and registry. Regenerate reserve headers from the new requests with exact data hashes. Keep ISOs absent until durable consume. A previous UUID, study or run identifier is eligible only with independent proof of no earlier consumption or launch and no collision. If uncertain, preserve the old scope and stop; a separate authorized generated qualification is required.
5. Present a single revised target/registry package and exact protocol/custody reference for independent review. Reuse the protocol bytes only if its authorization covers the revised target. Obtain new exact reviewer and researcher decisions bound to the new target and registry before precommit. Old approvals, journals, claims and seals are historical records. P1–P3 and T1–T3 remain separate qualification steps. This migration grants no deployment, data or execution authority.
