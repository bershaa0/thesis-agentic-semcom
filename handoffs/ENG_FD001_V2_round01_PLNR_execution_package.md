# PLNR execution package — FD001 V2 Round 05 (supersedes Round 01)

**Physical dispatch: NOT READY; offline intake READY once authenticated aggregate files are located.** ENG-R01-01 and integrated technical rebind PASS. No defensible maximum-envelope fixture can yet be instantiated. It is not a request to repeat any retained qualification. No server command was executed by ENG.

## Stage 0 — executable offline intake (PLNR, no protected files)

Use an existing authorized checkout of the private repository; create a disposable detached worktree from exact rebound tooling T 5d8d8a39e2d0658c5204638671801111b379ff3a. Use the already-submitted *aggregate-only* evidence if it is available through the approved evidence route. Do not copy raw data, roster, estimator contents or protected payloads into this worktree. The SHA must come from the independent verifier, not from hashing an untrusted file and calling it authenticated.

~~~sh
set -eu
umask 077
: "${REPO:?existing authorized checkout}"
: "${RECEIPT_DIR:?new private evidence directory}"
: "${BOUNDS:?existing authenticated aggregate-only JSON path}"
: "${VERIFIED_SHA256:?independently verified exact input digest}"
S=9aa6b0761e25342aa264475fe3413e6dbbd3bac4
C=5d8d8a39e2d0658c5204638671801111b379ff3a
git -C "$REPO" fetch origin "$C"
W=$(mktemp -d)
git -C "$REPO" worktree add --detach "$W/tree" "$C"
trap 'git -C "$REPO" worktree remove "$W/tree"; rmdir "$W"' EXIT
test "$(git -C "$W/tree" rev-parse HEAD)" = "$C"
mkdir -m 700 "$RECEIPT_DIR"
git -C "$W/tree" rev-parse HEAD > "$RECEIPT_DIR/tooling.txt"
test "$(git -C "$W/tree" rev-parse HEAD^)" = "$S"
printf "%s\n" "$S" > "$RECEIPT_DIR/source.txt"
test "$(git -C "$W/tree" rev-parse HEAD:tools/run_s2_trusted.py)" = d06544d9c4f4bf72d966a7a98a4e7618961520c0
printf "%s  %s\n" a878fce571c67820046bf37240ed8bc99bae8453d4bf5eced64f55bb959210ec "$W/tree/operational/s2/preexecution-evidence/source-pins.json" | sha256sum -c
python3 --version > "$RECEIPT_DIR/python.txt" 2>&1
printf '%s  %s\n' "$VERIFIED_SHA256" "$BOUNDS" | sha256sum -c
python3 -B "$W/tree/operational/s2/preexecution-evidence/validate.py" bounds --verified-sha256 "$VERIFIED_SHA256" < "$BOUNDS" > "$RECEIPT_DIR/conditional-sizing.json" 2> "$RECEIPT_DIR/validator.stderr"
sha256sum "$RECEIPT_DIR/conditional-sizing.json" > "$RECEIPT_DIR/conditional-sizing.sha256"
~~~

The corrected calculator is accepted for conditional arithmetic only. Source S and tooling T are accepted; inventory SHA-256 cb394666895af82aba748a03240bd312c789923ce72865cda8c96f7cdffea624. Run once for each approved role, all five ordered fold commitments, in separate receipts. Review all fit flags, actual source pins, exact metadata and independent attestation. Do not treat status CONDITIONAL_ARITHMETIC_ONLY or a zero exit as authorization. No new owner request if already-submitted evidence can be recovered. If no authenticated aggregate file is available, record MISSING_EVIDENCE_LOCATION and stop.

## Stage 1 — fixture admission (not yet executable)
Source anchors: S 9aa6b0761e25342aa264475fe3413e6dbbd3bac4, T 5d8d8a39e2d0658c5204638671801111b379ff3a, worker blob d06544d9c4f4bf72d966a7a98a4e7618961520c0. Source rebind complete; authenticate runtime, platform and base/media identities separately.
Existing fixture reference only: lifecycle harness at 54ac50a8243a00d40b8d7cd74193d09b4e50f24a, blob 65b221bf3d260c372840380ac8cd47dd22d2f828, SHA-256 6b252c1d2dea104d4963edd344b95ab9986aab3371be1f442477de3058d29aab; 48-slot serializer at 59df5293c2612dd1fed3b1ee5bf6535641a215ca, blob 69329363d72f66f4b8133bd3b694c7010d5f5723, SHA-256 d43ac3d39f270e1af1025fe9d3e51144a9232b21ed3dc59966586892df728a61. Neither fixture dominates an unknown frozen maximum. Do not run either again. Existing prepare_s2_protected.py has registry phases; not an authorized Round 01 entrypoint.

After bounds acceptance, compare each phase/resource with retained evidence. Only uncovered phase maxima justify new measurement. CDX/ENG must pin a new generated-only fixture and manifest showing coverage of each needed per-file byte cap, role cycles, monitor/support occurrences and computational branching, parsed objects, temporary buffers and actual ISO/extraction/rebuild/seal path. Componentwise maxima may require more than one distinct fixture because time, object shape, storage and memory need not be monotone in serialized size. Do not construct fake padded science or assume random dense support is reachable. Exact new fixture SHA, generated-only harness command and expected elapsed duration are currently undefined because bounds and dominance proof are absent. Do not substitute an invented executable command. A standalone opaque-copy fixture cannot establish worker replay runtime or memory.

## Stage 2 — runner and measurement requirements for the admitted fixture
PLNR owns execution, no server access by ENG. Nonprotected Architecture C scope; isolated generated root, no authority records, no production guest, no shared mounts, no registry/precommit. Effective 4 vCPU, 12,288 MiB guest, 34,359,738,368 B output, one guest. Shared host free >=96 GiB at admission or split media>=32 GiB/evidence>=64 GiB, and calculated phase budgets plus independently justified remaining reserve; MemAvailable >=12 GiB is floor only, actual host minimum from accepted phase calculation plus reserve. Linux cgroup v2, pinned libvirt/QEMU, guestfish, xorriso, ext4 and Python runtime. If host lacks the calculated headroom, STOP, do not launch. No retry. Expected duration cannot be predicted from existing distinct workloads; successful full lifecycle must fit internal 1800 s, external independent 2400 s per fold, concurrency 1; no shared 3600 s parent deadline. Scheduler-issued evidence separate.

Run the following read-only measurement commands only against the newly admitted generated scope, with exact IDs supplied by its harness. Do not inspect unrelated data paths. Capture timestamped samples at each phase transition and <=50 ms intervals for process/memory/disk counters, plus cgroup high-water values (sampling alone cannot prove peaks). A validated harness must align these with the phase names in conditional-sizing.json. Missing PID/cgroup identity or unavailable high-water is HOLD, not zero.

~~~sh
date -u +%FT%T.%NZ
python3 --version
nproc
grep -E '^(MemTotal|MemAvailable):' /proc/meminfo
# MEDIA and EVIDENCE are generated-only pool paths.
findmnt -T "$MEDIA" -o TARGET,SOURCE,FSTYPE,MAJ:MIN
findmnt -T "$EVIDENCE" -o TARGET,SOURCE,FSTYPE,MAJ:MIN
df -B1 --output=source,size,used,avail,target "$MEDIA" "$EVIDENCE"
stat -f -c '%S %b %f %a' "$MEDIA" "$EVIDENCE"
du -B1 -s "$GENERATED_SCOPE"
# Only exact recorded generated guest UUID; capture effective XML at launch.
virsh dominfo "$GENERATED_UUID"
virsh dumpxml "$GENERATED_UUID"
# For each scoped controller/QEMU PID, record PID/start identity and cgroup.
cat "/proc/$PID/stat" "/proc/$PID/cgroup"
grep -E '^(VmRSS|VmHWM):' "/proc/$PID/status"
# CGROUP is independently resolved from that PID in cgroup v2.
for f in memory.current memory.peak memory.max memory.events cpu.stat cgroup.procs; do
  cat "$CGROUP/$f"
done
# Guest worker service: same cgroup counters plus guest MemTotal, MemAvailable.
# Detached generated image only, after confirmed guest shutdown; never mount RW.
stat -c '%s %b %B' "$GENERATED_OUTPUT_IMAGE"
dumpe2fs -h "$GENERATED_OUTPUT_IMAGE"
~~~

Capture per-phase prepare/attach/run-detach/extract/journal/rebuild/seal/retain/failure data including allocated image/overlay/ISO bytes, staging and scratch allocation, filesystem IDs, initial/terminal free/reserved/usable bytes, current and peak controller and QEMU cgroup and RSS, worker cgroup and guest OS remainder, guest MemTotal, host MemAvailable, CPU usage, OOM/limit deltas and concurrent workload inventory. Avoid double-count shared pages or guest backing. Record artifact exact lengths/hashes and equality. Use per-scope monotonic phase timestamps and process/cgroup identity including boot/start ticks. Output paths under new private RECEIPT_DIR: source.txt, fixture-manifest.json, runner-identity.json, phase-samples.jsonl, guest-worker.json, detached-ext4.txt, artifact-index.json, terminal.json, cleanup.json, SHA256SUMS. No sensitive payload bytes in Git.

## Acceptance and cleanup
PASS only if admitted generated workload actually covers independently accepted bounds for the measured phases; effective tuple exact; output clean, seven required members, detached worker-usable free>=6,871,947,674 B (>=6,871,949,312 B at 4 KiB); host per-pool allocated peaks within authenticated phase budget and retained free reserve; guest charges <= actual MemTotal and accepted bound, controller/QEMU/other host disjoint charges within host budget, no OOM/kill/limit events, correct bytes and hashes, elapsed <=1800 s and authenticated external scope contract where applicable. No inference from mere lack of OOM. Failure or missing receipt: stop further dispatch; cancel exact generated scope via qualified supervisor, preserve receipts, verify no surviving guest/process/cgroup or pending media grant, restore recorded ACLs and clean only exact generated temp paths after evidence retention. Do not manually remove any protected claim, shared base, unrelated service or previous evidence. Record cleanup and hash receipts; no automatic retry.

This is a conditional execution contract plus an executable offline intake, not a fully runnable maximum-envelope experiment. A real fixture identity, specific full command and runtime estimate cannot be supplied until the missing authenticated bounds are resolved. PLNR's immediate action is evidence retrieval and offline intake, not another physical run.


## Round 05 immediate executable action and decision
Before any measurement, recover the existing owner evidence through its approved location; no duplicate owner request. PLNR Round 04 issue #13 explicitly records Project/Library search without an authenticated aggregate match. Round 05 ENG checked the integration and ENG trees, Issues #10/#13, repository issue search for aggregate/bounds, V2 branch listing and CI artifact listing (empty). No authenticated aggregate JSON or verified digest located in these reviewed records. This is a location/identity dependency, not evidence that the owner's submission is absent everywhere.

Run Stage 0 once per role with a distinct private receipt directory. Verify output all five fold records and flags with:
~~~sh
python3 - "$RECEIPT_DIR/conditional-sizing.json" <<'PY'
import json,sys
v=json.load(open(sys.argv[1]))
assert v["status"]=="CONDITIONAL_ARITHMETIC_ONLY"
assert v["source_inventory_sha256"]=="cb394666895af82aba748a03240bd312c789923ce72865cda8c96f7cdffea624"
assert [f["fold"] for f in v["folds"]]==list(range(5))
keys=("fits_guest_reserve","fits_host_disk","fits_controller_headroom_checks","fits_guest_memory","fits_host_memory")
for f in v["folds"]:
    print(f["fold"], {k:f[k] for k in keys})
if not all(f[k] is True for f in v["folds"] for k in keys):
    raise SystemExit(2)
PY
~~~
An all-true result is necessary, not sufficient: issuer authentication and actual phase/resource bounds must be independently supported, CPU time separately bounded, and current host headroom verified. If existing evidence establishes these for every fold, no new physical workload is necessary. Otherwise identify uncovered phase(s) and submit a generated-only fixture/harness identity and coverage proof before physical dispatch. No maximum fixture, exact command or duration can be honestly fixed before that input; measurement commands and thresholds above apply only after admission. The 19 CI tests are already accepted and must not be rerun just for this package. No deployment, V1 change, protected access or main merge. External watchdog and RES remain independent HOLDs.
