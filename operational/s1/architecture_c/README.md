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

The interpreter argument must be CPython **3.13.5**. The build performs offline installation from the pinned CP313 ZIP, checks dependencies, installs the fixed nonroot worker with UID/GID 2111 and sets up the two labelled mounts. Export the exact `/opt/s1/runtime.json`, dependency listing and base build evidence before freezing the base. Power off the code-only build guest and store its verified qcow2 as `base.qcow2` under the approved project root. Remove write bits, retain the exact SHA-256, and confirm the image has no external backing. The base contains code and public configuration only. Guest build networking ends before the base is frozen and before any data is staged.

## 2. Prepare five private states and records

Use a private, nonsynchronized project root (0700) outside guest media, with `fold0` through `fold4` (0700), the code-only `base.qcow2`, exported `runtime.json`, the same `source.sha256` used for the base, and canonical `platform.json`. Install the controller copy from the exact code export with the same offline `-e .` dependency installation used in the guest build. The controller checks the interpreter, installed distribution set, source manifest and import path before use. The latter contains exactly `schema: s1-c-platform-v1`, `tools` and `versions`. Each tool key `virsh`, `qemu_img`, `mkfs_ext4`, `guestfish`, `xorriso` has only an absolute installed `path` and exact `sha256`. Record approved OS/kernel/libvirt/QEMU and relevant utility versions in `versions`. The controller uses the existing local system libvirt Unix socket. Confirm approved access and default MAC enforcement for the prepared private media during qualification. If the existing confinement or permissions cannot safely expose only those media files, stop before any release.

For generated qualification use `synthetic-audit` and generated IDs and rows. Under subsequent exact ID-only authority, the custodian obtains `schedule.json` with `canonical(compile_schedule(config, outer))`; derive all five `outer` objects from the same authorized ID universe with the unchanged `outer_folds`. Here `config` comes from `runtime_config(project_root, mode)`. No folds or rows are manufactured to fill missing authority.

Each fold-private `prepare.json` contains exactly these fields:

| Field | Value |
|---|---|
| `schema` | `s1-c-descriptor-v1` |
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

Each `descriptor.json` is written exclusively by prepare. One physical base supports five immutable approved private states. A partial preparation stops for diagnosis and requalification under the authorized generated setup. Reuse of writable media is rejected.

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

The explicit consume, attach, launch and harvest phases run within one exclusive host controller process. Separate processes cannot take over a consumed run. The controller assembles the ISO after consume, checks its exact digest before attachment, and inspects actual effective live XML and default confinement while vCPUs are held at initial startup. It then starts that fresh guest once and waits for transient shutdown; there is no saved-state resume path. The output is read with libguestfs in read-only mode. The controller rebuilds the scientific report from the local safe numeric fit artifact and certified data, synchronizes both sealed files and their directory, and commits the terminal record. Do not inspect results until the batch is closed. Reviewers receive the sealed directories and recorded logs after closure.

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

Abort checks the original decision records, registry, exact next fold and scope under the host ledger lock. It accepts a fold with no local events or only its exact authorization and no consume claim. It records terminal STOP without opening reserve files, inspecting guest media or invoking virtualization tools. This journal-only close works even if a platform tool is unavailable. The close result preserves earlier seals and lists later folds as NOT_ATTEMPTED. Review remains embargoed until close. Abort is final for this batch and cannot grant a retry or replacement run.

If consumption occurred or is uncertain, use the existing quarantine and close procedure instead. The abort command rejects consumed, sealed, future, foreign and already terminal scopes. If the registry, approvals or ledger cannot be verified, keep the run stopped and preserve the evidence.

Keep `host.sqlite`, its local claims and lock, and the per-fold state outside guest snapshots and ordinary restore workflows. After an interrupted or uncertain consume, the next locked open records quarantine. Close may stop only an exact observed domain whose launch was journaled for this batch. If a target is ambiguous, stop and retain the evidence. Pre-consume generated technical faults may only be corrected and requalified under separate permission. Trusted humans and host can alter storage or fabricate records; the local mechanism addresses ordinary failure, duplicate execution and partial restore, and relies on governance for local record authenticity. Whole-host rollback, deliberate repeats, privilege or collusion, theft and ordinary prior knowledge are outside this assurance.

## 4. Verification

Use the approved offline CP313 bundle and isolated allowlisted source. Run `tools/run_s1_trusted_checks.py --legacy-synthetic-keys /exact/existing/test-only/fixture-directory all` with CPython 3.13.5. The legacy fixture directory supplies existing disposable synthetic keys for the unchanged signed tests. Architecture C itself uses no keys.

Independent ENG verifies G1–G4 and affected historical tests before deployment. Under separate generated target authority, record T1 exact installed runtime and one end-to-end generated report, T2 all five descriptor checks and two fresh actual guest device/mount/confinement and sentinel checks, and T3 one duplicate attempt and one interrupted consumed run. Retain the exact source/runtime/target hashes, expected and observed behavior, bounded command transcripts and named operator. Obtain independent evidence approval before actual custody or release. The existing Ubuntu host and its unrelated workloads are outside the installer and controller scope.
