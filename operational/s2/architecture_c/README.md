# S2 trusted-operator Architecture C

Generated software verification is the only authorized execution in this assignment. Keep the physical S1 base, scopes, ledgers and media as historical evidence. Guest qualification, PRED release, and TUNE extraction and release each require separate authority.

## Code-only build and preparation

Use a fresh private code-only guest and the pinned offline CPython 3.13.5 wheel environment from S1. Export only the paths below from the reviewed S2 implementation commit. The controller runs from that code with the same offline dependencies and source manifest.

```bash
mkdir code
git archive "${IMPLEMENTATION_SHA:?reviewed S2 commit}" -- pyproject.toml src/thesis_lab \
  configs/s1_prospective_settings.json configs/s2_prospective_settings.json \
  handoffs/CDX_phase_2_correction_constraints.txt tools/run_s1_pilot.py tools/run_s1_trusted.py \
  tools/s1_controller.py tools/s1_trusted_controller.py tools/run_s2_trusted.py \
  tools/s2_trusted_controller.py operational/s1/architecture_c operational/s2/architecture_c |
  tar -xf - -C code
(cd code && find . -type f -printf '%P\0' | LC_ALL=C sort -z | xargs -0 sha256sum) > source.sha256
```

With separate build authorization, invoke the builder inside the verified code-only guest. It uses the unchanged worker account 2111:2111 and shared mount labels, retains the corrected output tmpfiles rule and installs the fixed S2 dispatch service. Keep the existing accepted S1 domain template, host ACL/pinning procedure and scope-specific runtime verification. Copy the exact immutable S2 runtime and manifest to the controller.

```bash
bash code/operational/s2/architecture_c/build_guest_base.sh \
  --authorized-s2-code-only-guest "$PWD/code" "$PWD/source.sha256" \
  "$APPROVED_WHEEL_ZIP" "$APPROVED_CPYTHON_3135_PATH" "$APPROVED_CPYTHON_3135_EXECUTABLE_SHA256"
```

The authorized future empirical layout uses /home/iot/thesis-s2-c-control, /home/iot/thesis-s2-c-pred and /home/iot/thesis-s2-c-tune with the exact dedicated -media siblings. The controller admits one stage guest at a time under a common lock. Generated plans and targets use separate private roots and generated IDs. Prepare five foldN/prepare.json and foldN/plan.json files in each approved stage tree, and pin the canonical media policy, utility identities and emulator digest as in the S1 physical runbook. Stage media preparation creates fresh overlay and output disks. Output capacity is target-specific and requires a representative generated size check.

```bash
controller=code/tools/s2_trusted_controller.py
"$PINNED_PYTHON" "$controller" --control "$CONTROL" --stage "$STAGE" prepare "$FOLD" --root "$STAGE_ROOT"
```

## Admission and terminal handling

Construct canonical all-five registry and approval records from the reviewed stage contract and the types in thesis_lab.s2_scope and thesis_lab.s2_trusted. They bind the exact pre-access plan, platform, descriptor, media role, code and runtime. Store the registry and approvals in the relevant private pred/ or tune/ subdirectory of the common control root. Use the actual historical S1 records for the future empirical verifier, or the schema-separated generated confirmation for fixture runs.

PRED uses exactly the previously confirmed R40 payload bytes with a new role-specific header. TUNE first requires a separate independent all-five PRED acceptance record and the matching closed journal, consumed claims and manifest identities. Only the matching fold's retained models, derived OOF, pred evidence and upstream consume/plan/seal projection accompany TUNE. The two roles share no raw sensor source. Only authorized local rows and endpoints are staged. Future protected plans are opaque digests.

```bash
"$PINNED_PYTHON" "$controller" --control "$CONTROL" --stage "$STAGE" precommit
"$PINNED_PYTHON" "$controller" --control "$CONTROL" --stage "$STAGE" execute "$FOLD"
"$PINNED_PYTHON" "$controller" --control "$CONTROL" --stage "$STAGE" close
```

The controller seals after exact shutdown and media restoration, read-only output harvest and pure reconstruction. Invalid or uncertain consumption is terminal. Preserve grants, journal and evidence if exact cleanup cannot be established. For a known preconsume technical stop, use `abort FOLD REGISTRY_SHA SCOPE_SHA`, then exact close. Close keeps remaining folds NOT_ATTEMPTED. Review remains embargoed until terminal stage closure. Do not retry a consumed scope, replace a stage registry, clear claims, reuse old media, or proceed across a failed stage. Close or stopped disposition confers no protected access authority.

## Generated protected qualification proposal

The R3 source manifest has 45 entries. The two protected science modules are
installed in the existing code-only guest by the same builder. The host-only
fixture tool `tools/prepare_s2_protected.py` remains in the reviewed controller
checkout and outside the guest export. The source manifest and runtime for this
guest bind the R3 source. They are distinct from the historical PRED/TUNE model
lineage.

The proposed control root is `/home/iot/fd001-r3-generated-qualification`. Its
sibling roots end in `-shift` or `-test`, each with a matching `-media`
directory. After separate operational authorization, stage the qualified
controller runtime and new 45-file manifest at each role root. Use the existing
Architecture C steps to stage the private media policy, platform pin, new
code-only base and five private media directories. Scope `fold0` is the only
physical representative in each role. Folds 1–4 use the generated logical
controller, which writes expressly labelled logical resource evidence and
runs the same science without creating an ISO or launching a guest. The
registry and one-use ledger enforce sequencing. The physical representative
does not qualify the other folds’ physical execution. The initial proposed
envelope is 4 vCPU, 8192 MiB RAM, 4 GiB output and 1,800 seconds per physical
scope. Account for the five private output reservations and retained evidence
when sizing storage. These proposals require operational approval.

Run from the verified R3 controller checkout with the qualified interpreter.
The fixture tool prints the exact proposed registry identity. The independent
reviewer and researcher supply the separate named approvals.

```bash
set -euo pipefail
umask 077
export PYTHONPATH="$PWD/src:$PWD/tools" PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
CONTROL=/home/iot/fd001-r3-generated-qualification
PY=/home/iot/thesis-s1-c/runtime/controller-venv/bin/python

prepare_role() {
    local stage=$1 root="$CONTROL-$2"
    "$PY" -B tools/prepare_s2_protected.py --control "$CONTROL" --stage "$stage" \
      --runtime-json "$root/runtime.json" --phase plans
    for fold in 0 1 2 3 4; do
        "$PY" -B tools/s2_trusted_controller.py --control "$CONTROL" --stage "$stage" \
          prepare "$fold" --root "$root"
    done
    "$PY" -B tools/prepare_s2_protected.py --control "$CONTROL" --stage "$stage" \
      --runtime-json "$root/runtime.json" --phase packages
    "$PY" -B tools/prepare_s2_protected.py --control "$CONTROL" --stage "$stage" \
      --runtime-json "$root/runtime.json" --phase registry
}

run_approved_role() {
    local stage=$1
    "$PY" -B tools/s2_trusted_controller.py --control "$CONTROL" --stage "$stage" precommit
    "$PY" -B tools/s2_trusted_controller.py --control "$CONTROL" --stage "$stage" execute 0
    for fold in 1 2 3 4; do
        "$PY" -B tools/s2_trusted_controller.py --control "$CONTROL" --stage "$stage" \
          execute-generated-logical "$fold"
    done
    "$PY" -B tools/s2_trusted_controller.py --control "$CONTROL" --stage "$stage" close
}

# Recovery02 uses these functions only after the code-only smoke below.
```

For each role, `approvals.json` contains the exact `target` and `protocol`
from `target-protocol.json`, plus `reviewer` and `researcher` projections in
the checked `s2-c-review-v1` and `s2-c-decision-v1` schemas. Bind the exact
registry, target and protocol SHA-256 identities emitted by the proposal.
The named researcher decision binds the canonical reviewer hash, and the
protocol reference binds the generated lock. Before any TEST preparation,
retain the original reviewers’ `test/shift-acceptance.json` in the checked
`s2-c-generated-shift-acceptance-v1` schema. It binds the SHIFT registry,
generated lock, frozen projection, terminal chain and ordered five
`protected-result.json` hashes. Each named ENG and RES PASS record binds that
same chain and result list. The controller checks the seals and all-five
directional, coverage, reporting and structural results independently.

### Recovery02 code-only telemetry smoke

Recovery01 job `job_b23b05ed7983` consumed generated TEST fold 0 and
quarantined it before science. Preserve its journal, claims, approvals,
overlay, detached disk and all other evidence in place. If still open,
reconcile pending grants and close once under the original authorized
controller and custody procedure. Never reopen a closed journal. Require
STOP followed by four NOT_ATTEMPTED dispositions, no seal and restored
ACLs. Any mismatch stops recovery. Do not copy or rerun SHIFT.

Use the reviewed 45-file export and rebuild a fresh code-only base with
the builder above. Keep the approved kernel, systemd, CPython, dependencies,
mounts and domain policy. Use the same frozen base bytes later for TEST.
Use a unified cgroup v2 guest. The unit requests default CPU weight, CPU
accounting and memory accounting. Only ENOENT on the service's cpu.max
means quota information is unavailable. It never means unlimited or zero.
A readable file must contain a valid quota or max and period. An unreadable
file, capability drift or malformed value stops qualification.

Before **any** new TEST plans or registry, use the actual offline KVM host.
Set RECOVERY01_CONTROL to the absolute original generated control path.
Use the pinned controller interpreter, environment and umask above. Create
the private 0700 sibling directories once as the approved operator.

```bash
CONTROL="${RECOVERY01_CONTROL:?original generated control}-recovery02"
SMOKE="$CONTROL-smoke"
mkdir -m 0700 "$CONTROL" "$SMOKE" "$SMOKE-media"
for i in 0 1 2 3 4; do
    mkdir -m 0700 "$SMOKE/fold$i" "$SMOKE-media/fold$i"
done
```

Install the approved immutable base as `$SMOKE-media/base.qcow2` (0400)
and the exact guest runtime.json and source.sha256 in `$SMOKE`. Supply
the normal platform.json and media-policy.json there with the exact smoke
media path and corresponding policy hash. The TEST platform must match
apart from its own path-specific policy digest. No input package, plan,
release, consumed claim, registry, approval or scientific files belong on
smoke media. From the verified controller checkout run once.

```bash
"$PY" -B tools/s2_trusted_controller.py --control "$CONTROL" --stage S2-TEST telemetry-smoke
```

This launches the real service on a fresh overlay with one challenge on
the read-only ISO. The worker verifies mounts, identity, code and runtime,
samples before and after a CPU and memory probe with a synced 2 MiB file,
then validates and syncs its sidecar. Both snapshots require a dedicated
child-free invocation, boot ID, PID/start ticks, UID/GID, CPU count and
affinity, physical RAM, CPU usage, memory limit/current/peak/events,
process CPU, RSS high-water and monotonic time. Missing mandatory fields,
nonpositive deltas, regressing counters or OOM stop the run.

The controller uses the physical headroom checks, paused XML and PID
admission, QEMU sampling, poweroff and detachment, ACL restoration, clean
ext4 accounting, read-only exact harvest and journal correlation. It
recomputes the probe and validates worker and host measurements. Keep the
whole private smoke tree including smoke-launch.json, worker-telemetry.json,
smoke-resource.json, smoke-complete.json and media records under fold0.
Require exit zero, printed receipt SHA-256, independent inspection of the
actual measurements and any unavailable reasons, and completion within
1,800 seconds. Never use a local unit test or a stale receipt as admission.
On failure preserve everything and stop. For a pending smoke grant only,
use the same command with `smoke-cleanup` in place of `telemetry-smoke`.
It only reconciles the recorded launch.

Only after successful review provision fresh `$CONTROL-test` and
`$CONTROL-test-media` with the same base, runtime, manifest and approved
envelope. Use `prepare_role S2-TEST test` above. The prerequisite binds
the immutable original SHIFT acceptance, the exact code-only transition,
the stopped Recovery01 registry, chain and claim, and the smoke receipt.
Obtain new independent ENG and researcher decisions for the exact proposed
five-fold registry before any precommit. Only one Recovery02 batch is in
scope, physical fold 0 then logical folds 1–4 in order. Any new technical
stop ends this authority. No empirical access or official lock is implied.

### Prospective protected telemetry

New protected precommits require `s2-c-protected-seal-v2`. Historical v1
seals remain readable. The accepted generated SHIFT chain, results, original
lock, settings and freeze remain fixed. When the verified TEST runtime is
present, the prospective generated lock substitutes only its code and runtime
hashes. The new target still requires its own approvals.

For the physical representative, retain the six scientific artifacts and
`worker-telemetry.json` on the output disk. The worker samples its dedicated
service at protected dispatch and after syncing science. Process CPU and
monotonic elapsed are interval deltas. Linux ru_maxrss is process lifetime
KiB converted to bytes. Service usage_usec is a delta. memory.peak is
cgroup charge to date. Finalization lies outside this interval. OOM events,
children, missing counters or identity drift stop qualification.

The read-only observer starts before launch and polls the existing PID
record. The paused process evidence and effective XML bind the observations.
Allow one second from observed admission to first sample and at most two
seconds between live observations or to process disappearance. Record actual
intervals and blind bounds. Sampled RSS maxima are lower bounds only.
Retain exact invocation systemd CPU where readable and explicit reasons
otherwise. No TASKSTATS or separate collector qualification is required.

Check available host memory and disk before release and again before launch.
Reserve space for the output and two copies for harvest and sealing. Verify
the detached clean filesystem, allocation, free space and restored ACLs.
Keep `protected-resource.json` and the physical worker sidecar privately
beside the sealed directory. Generated logical folds use only host process
CPU, elapsed, process lifetime RSS high-water and exact output accounting.

The seal indexes science and operational files separately. The ledger
projects a protected commit to SEALED only with its matching completion
witness in the published directory. Check successful invocation exit as well
as the closed ledger. The 1,800-second qualification deadline includes
attachment through final sync. Blocking kernel calls may return late.
On failure preserve evidence, quarantine the scope, reconcile pending
grants using the accepted cleanup path and verify shutdown. Never retry
consumed work. Use the existing abort path before consumption.

The empirical protected mode is denied during R3. Historical metadata
authentication does not supply protected role custody. A separate exact
researcher decision must establish the custody adapter and lawful exposure
boundary before preparing or consuming a real payload.
