# FD001 · 32 GiB recovery qualification · HOLD

Procedure only. No build, guest, registry, qualification or approval has been performed by this handoff. Use one fresh, isolated generated SHIFT fold 0 to test storage. This cannot release a scientific result, clear a quarantine or authorize recovery. Leave every V1 byte, path, claim, disk and authorization untouched. Exclude all empirical inputs, TEST, fitting, retuning, official lock, replacement registry and main merge. Carry forward all unaffected qualifications, including telemetry and science. Do not repeat smoke, prior generated batches or standalone logical qualification.

## Approval to request

> Authorize a named operator on the identified isolated Architecture C host for one fresh code-only build and generated-only qualification under the candidate, source manifest and exact fixture recipe below. Permit five synthetic declarations solely for the required controller precommit, one physical S2-SHIFT execute 0, administrative pre-consume abort 1, close, detached read-only verification and scoped cleanup. No other consume, launch, logical run, retry or successor. Limit to 4 vCPUs, 8192 MiB, one active guest, 34359738368 output bytes and 1800 seconds. Preserve all failed evidence. Require exact generated target approval before precommit.

Wait for that separate grant before step 1. It must identify operator, host, fresh ID, build inputs, independent reviewer and researcher. Build permission alone grants no execution. If generated bookkeeping is excluded, stop. The stock controller cannot precommit a single declaration. Never substitute an empirical registry.

## 1 · Code and bindings

Use candidate d36a5c35781622d1421b987cf993783ea4b1c75e, direct child of 03d0a6ca8384e09d703399af00d4ade46a8ee337. Only these runtime source hashes change.

```text
2590251ccc5eeffe861a5175f78fd99c4804c81d43b111a2ce2dade95c4172ea  src/thesis_lab/s2_trusted.py
bcfc0e0c39e6fd020d9ceae72fb385b6aa50feebe034527dc081af0bb3f03fc1  tools/s1_trusted_controller.py
d7aa11ccf9f9d06e4e323b5d69811b9b98a3f365d83acef324a8aeb521dc9b5e  tools/s2_trusted_controller.py
```

Use the two literal code-only export/build blocks in candidate operational/s2/architecture_c/README.md with IMPLEMENTATION_SHA set to the candidate, in a new private build area and a fresh code-only builder. Require 45 GNU sorted entries and source.sha256 digest 4eb3b36ce6b913df6080c19ad1e36c8a27501ebae994c0169055dcfa89bc9d6d. Keep approved offline wheels, CPython 3.13.5, OS, mounts, worker 2111:2111, settings, template and tool pins. Shut down the builder before stress. Record fresh immutable base SHA-256 and actual canonical runtime SHA-256. Require runtime.code equal the new manifest. Replacing only code in memory with 8fb81e813224e885ed7f045437d4732df704bd4b5be48961f72c4498580ce7fc and hashing canonical JSON must recover 51351cfe00739e899bbdb226f3766f6dc749bbbac48756fdc93fcb50de4e6d37. Reject drift. Do not open V1 for comparison.

Use the approved controller interpreter PY and exact export CODE with the accepted offline installation. BUILD contains fresh runtime.json, source.sha256 and base.qcow2. REPO is a clean code-only candidate checkout supplying the host fixture helper. Use absolute paths. On the host as iot 1000:1000, in one fail-fast Bash session:

```bash
set -euo pipefail
umask 077
[[ ${ID:?} =~ ^[a-z0-9]{8,16}$ ]]
CONTROL=/home/iot/fd001-q32-$ID
ROOT=$CONTROL-shift
MEDIA=$ROOT-media
JOB=$CONTROL-work
mkdir -m 700 "$CONTROL" "$ROOT" "$MEDIA" "$JOB"
for i in 0 1 2 3 4; do mkdir -m 700 "$MEDIA/fold$i"; done
install -m 400 "$BUILD/base.qcow2" "$MEDIA/base.qcow2"
install -m 600 "$BUILD/runtime.json" "$BUILD/source.sha256" "$ROOT/"
cd "$CODE"
export PYTHONPATH="$CODE/src:$CODE/tools" PYTHONDONTWRITEBYTECODE=1
sha256sum --check --quiet "$ROOT/source.sha256"
sha256sum "$ROOT/source.sha256" "$ROOT/runtime.json" "$MEDIA/base.qcow2"
PROJECT=$ROOT
PINNED_PYTHON=$PY
```

Run the canonical platform/media-policy Python block from operational/s1/architecture_c/README.md with those variables and OLD_PLATFORM an authenticated independent platform input outside V1. Only the media-root binding and derived policy/platform hashes may change. Retain private 0700 directories, no aliases, shared inodes, ancestor changes or default ACLs. Verify isolation, no active guest, no pending restoration and exact pins. Record generated resource tuple, UUIDs, fresh media hashes, descriptors and downstream scope/target/protocol digests. No production resources file is edited.

## 2 · Host-only stimulus

This fixture changes synthetic inputs only. No modification to the 45 files, models, thresholds, policy logic, diagnostics, output format or timing. The stock 34-cycle fixture and 4 GiB telemetry smoke cannot establish this result. Save the following as "$JOB/fixture.py" (0600) and bind SHA-256 d51bdfcc33f6a9834fc3033d80645cac36d368b72980277e3d7f53e6bc1d59ab in the approval. It runs only the pinned helper with checked text substitutions in memory.

```python
import hashlib, sys
from pathlib import Path
src = Path(sys.argv.pop(1))
raw = src.read_bytes()
if hashlib.sha256(raw).hexdigest() != "8a35fa3ca7f7fd8673b492cf1caecd7759f4af1821202826b59d002cdefe3d0d":
    raise SystemExit("fixture helper mismatch")
s = raw.decode()
def change(old, new):
    global s
    if s.count(old) != 1:
        raise SystemExit(old)
    s = s.replace(old, new)
change('"output_bytes": 4 * 2**30,', '"output_bytes": 34359738368 if fold == 0 else 4294967296,')
change('"generated-protected-fixture", fold, f"{role}{fold}"',
       '"generated-q32", fold, f"stress{fold}"')
change('range(1, 35)', 'range(1, 363 if fold == 0 else 35)')
change('(e, 34) for e in engines', '(e, 362 if fold == 0 else 34) for e in engines')
change('else cycle)]', 'else (1 if fold == 0 else cycle))]')
change('            paid_free = []', '''            paid_free = []
            if fold == 0 and rate == 80:
                state = Observation(risk=0.07, age=0, risk_change=Fraction(0),
                    balance=Fraction(0), last_delivery="push", profile=profile,
                    feasible=frozenset({Action.WAIT}))
                parent = (hierarchy.roots[grid.classify(state)],)
                counts = tuple((e, 362) for e in predictor)
                pop = tuple((e,t) for e in predictor for t in range(1,363))
                deployment = dict(identity=identity(("q32",ref_id,pop)), contrasts=[],
                    support=[((parent,Action.WAIT),(counts,len(pop),0))],
                    forecasts=[((parent,Action.WAIT,Action.WAIT),
                        dict(probabilities=probs,engine_rows=counts,parent=parent,
                             reference=Action.WAIT,feasible=(Action.WAIT,),row_keys=pop))])
            elif fold == 0:
                deployment = empty''')
exec(compile(s, str(src), "exec"), {"__name__":"__main__", "__file__":str(src)})
```

```bash
fixture() {
  "$PY" -B "$JOB/fixture.py" "$REPO/tools/prepare_s2_protected.py" \
    --control "$CONTROL" --stage S2-SHIFT --runtime-json "$ROOT/runtime.json" --phase "$1"
}
ctl() {
  "$PY" -B tools/s2_trusted_controller.py --control "$CONTROL" --stage S2-SHIFT "$@"
}
sha256sum "$JOB/fixture.py" "$REPO/tools/prepare_s2_protected.py"
fixture plans
for i in 0 1 2 3 4; do ctl prepare "$i" --root "$ROOT"; done
fixture packages
fixture registry
"$PY" -B - "$CONTROL" <<'PY'
from pathlib import Path
import sys
from thesis_lab.s1_scope import parse
from thesis_lab.s2_trusted import Registry
r = Registry.from_mapping(parse((Path(sys.argv[1])/"shift/registry.json").read_bytes()))
print(r.fingerprint, r.target, r.protocol, r.requests[0].scope, r.requests[1].scope)
PY
```

The generated mock lock and five-entry record are disposable qualification bookkeeping. Folds 1–4 retain stock 4 GiB placeholders, never attach or launch. Require exact fold 0 descriptor values (the controller only checks ceilings). Require fresh local raw media, no stale ISO, separate immutable base, and at preparation completion and launch at least 96 GiB free on a shared filesystem or 32 GiB media plus 64 GiB evidence if split. Require at least 8192 MiB MemAvailable and additional host capacity for QEMU, extraction, reconstruction and sealing. Abort on unsafe headroom.

## 3 · Size model and acceptance envelope

Use 20 invented IDs 1041–1060, 362 cycles each, both probability streams and both profiles. For each combination use fixed_age, decision_aware, periodic, event and edge_alarm at 80/160/320 plus full at 1600. This yields 64 groups × 20 = 1,280 traces, 463,360 trace cycles and 12 × 20 × 362 = 86,880 decision-aware monitor slots. Require 3,318 ordered SHIFT reporting keys. No padding files.

Constant low input avoids early warnings. For each 80-rate decision-aware run expect the bootstrap at 1, request at 6, push at 16, then 31 through 351 every 20 cycles (16-byte packet, 24-byte transaction, 0.8 bytes/cycle). The WAIT-only supported cell covers ages 0–4 after each of 18 pushes, balance below 8 and zero risk change. Hence 90 × 20 × 2 × 2 = 7,200 matches. Verify this prediction from sealed data. The deliberately dense synthetic population has 40 × 362 ordered keys. Compact JSON uses 1 + 40 × (9×9 + 90×10 + 263×11) = 154,961 bytes per array. Three copies in diagnostics (prior, V0, forecast) and one in reporting (V0) contribute 4,462,876,800 bytes alone, exceeding 4 GiB.

Use these conservative planning allowances as mandatory measured file ceilings. The residual allowances cover variable JSON, including nested metadata, and are assumptions to check, not proven universal serializer limits.

|Output|Calculation|Maximum bytes|
|---|---|---:|
|Replay|8 KiB per trace cycle|3,795,845,120|
|Diagnostics|21,600 arrays + 32 KiB per monitor slot|6,194,041,440|
|Reporting|7,200 arrays + 2 MiB per reporting entry|8,074,069,536|
|Plan, streams, result and worker combined|1 GiB|1,073,741,824|
|Total|sum|19,137,697,920|

Leaves 15,222,040,448 bytes before filesystem overhead. This is a conditional bound for this stimulus. A fully dense population in every decision slot would cost 86,880 × 154,961 bytes even for one copy, and four copies would exceed 32 GiB. Never extrapolate this qualification to arbitrary support distributions or treat truncated V1 sizes as complete. Require independent sizing before any future empirical use.

## 4 · Exact approval, one invocation, terminal stop

Pause before precommit. Require independent ENG PASS then distinct researcher APPROVED over the exact generated registry, target and protocol plus the operator grant above. Bind fixture, build, platform, resources, descriptor, scope 0 and administrative stop scope 1 in their references. Write canonical private "$CONTROL/shift/approvals.json" with target and protocol from target-protocol.json and reviewer/researcher objects per src/thesis_lab/s2_trusted.py approvals(). Use s2-c-review-v1 / independent-eng and s2-c-decision-v1 / researcher, each with name, status, registry, target, protocol, reference. Researcher also binds reviewer by canonical identity. No self-issued approval. Set REGISTRY and SCOPE1 from signed values, compare to printed hashes. Preserve logs privately.

```bash
: "${REGISTRY:?}" "${SCOPE1:?}"
ctl precommit
ctl execute 0
ctl abort 1 "$REGISTRY" "$SCOPE1"
ctl close
```

Run execute as its own sequential scheduler step with 2400 s outer watchdog, zero retries, independent preparation and close/cleanup steps. Retain the enforced 1800 s invocation including reconstruction, seal and witness. Record monotonic wall time and exit status. Never put five invocations inside a 3600 s parent. For any separately authorized future batch use one independent timed job per scope in strict ledger order, no overlap or shared short parent. This grant ends after fold 0.

Abort 1 only following successful seal. It records the planned administrative preconsume-technical-stop because a five-entry ledger otherwise cannot close early. Never describe this as a five-fold pass. On error or timeout stop dispatch, preserve evidence and claims, use the existing controller close/recovery path for pending restoration and quarantine. For a known unconsumed first scope only, obtain exact abort 0 authority before closing. Never retry a consume, fabricate a witness or inspect results before terminal close.

## 5 · Post-close pass gates

* Run closed_events(Path(CONTROL)/"shift.sqlite") from thesis_lab.s2_trusted under pinned Python, retaining chain digest. Require only fold 0 authorized, consumed and launched once, witnessed protected-commit projected as sealed, fold 1 stopped without claim, other three NOT_ATTEMPTED. Require exit zero, elapsed at most 1800 s and completion.json commit matching the journal strictly before the internal deadline. Require verified sealed.json v2 scientific and operational indexes and controller byte-for-byte reconstruction. No logical substitute.
* With no target active, use pinned guestfish --ro --format=raw -a "$MEDIA/fold0/output.raw" run : tune2fs-l /dev/sda. Require raw length and descriptor 34359738368, clean S1_OUTPUT, no needs_recovery, positive allocated space and exact agreement with protected-resource.json disk. Require 5 × free blocks × block size ≥ 34359738368 (at least 6,871,947,674 bytes or 1,677,722 blocks at 4096) and at least 20% of filesystem capacity. Also report reserved blocks and require the same floor after subtracting reserved blocks for worker-usable headroom. Host sparse allocation does not establish guest free space.
* Require empty lost+found and exactly protected-plan.json, probability-streams.json, replay-evidence.json, diagnostic-evidence.json, reporting-results.json, protected-result.json and worker-telemetry.json, all regular single-link files. For each name use pinned guestfish --ro --format=raw -a "$MEDIA/fold0/output.raw" -m /dev/sda checksum sha256 "/$name" and stat the member. Match lengths and hashes against extracted indexes and sealed files under "$ROOT/fold0/sealed" (worker and protected-resource.json under "$ROOT/fold0"). Record totals, ceilings above, actual free percentage and raw logical/allocated bytes. Require combined output above 4294967296 and all size gates.
* Stream the sealed JSON with a reviewed read-only external reader. Require generated-full, PASS/COMPLETE, inventory 1280, fit_count 0, both 7,240-row streams, all unique group/engine combinations and full lengths. Match ordered records[].key exactly to protected-plan.report_keys and SHIFT-filtered upstream reporting-registry.keys, no missing/duplicate/extra entries. Verify the three diagnostic populations and reporting V0 arrays at all 7,200 specified matches, no others. Preserve unavailable values and scientific dispositions unchanged.
* Require physical v2 host and worker records tied to this exact consume, descriptor, registry, guest and artifact indexes. Verify all existing check_worker/check_physical requirements, CPU times, wall timings, worker RSS high-water and cgroup peaks, host QEMU samples and peaks, systemd evidence, headroom at both checks and clean shutdown. Record optional unavailable fields explicitly. Reject OOM, missing mandatory measurements, sampling violations or resource drift.
* Verify zero active or residual target domains/processes, no pending media or mounts, restored ACLs and modes, unchanged base and unrelated media, no residual QEMU access, no network/host shares or out-of-scope input, no leftover extraction or staging directories. Preserve private sealed outputs, journal, operator logs, claims, restoration and disk evidence under the retention decision. Do not delete evidence or change global ACLs. Any failed gate means HOLD. Report the first failing gate, no repeat.

### Read-only reconciliation commands

After successful close only, run these additional checks from CODE. They count the repeated compact arrays without materializing multi-gigabyte JSON objects. Keep the existing controller checks and the operator containment inspection above.

```bash
"$PY" -B - "$CONTROL" "$ROOT" "$MEDIA" "$REGISTRY" "$SCOPE1" <<'PY'
import mmap, re, subprocess, sys
from pathlib import Path
from thesis_lab.s1_scope import canonical, parse
from thesis_lab.s2_trusted import closed_events
def require(ok, label):
    if not ok:
        raise SystemExit("HOLD "+label)
def read(p):
    return parse(p.read_bytes())
control, root, media = map(Path, sys.argv[1:4])
fold = root/"fold0"
sealed = fold/"sealed"
events, chain = closed_events(control/"shift.sqlite")
print("chain", chain)
require([r["status"] for r in events[-1]["summary"]] ==
        ["SEALED","STOP"]+["NOT_ATTEMPTED"]*3, "closure")
seal = read(sealed/"sealed.json")
require(seal["registry"] == sys.argv[4], "registry")
for tag in ("authorize","consume","launch","sealed","quarantine"):
    require([e["scope"] for e in events if e["event"] == tag] ==
            [sys.argv[5] if tag == "quarantine" else seal["scope"]], tag)
desc = read(fold/"descriptor.json")
cap = 34359738368
require((desc["vcpus"],desc["memory"],desc["output_bytes"]) == (4,8192,cap), "resources")
host = read(fold/"protected-resource.json")
require(host["execution"] == "physical" and host["output_capacity"] == cap, "physical")
disk = media/"fold0/output.raw"
gf = read(root/"platform.json")["tools"]["guestfish"]["path"]
def fish(*args):
    return subprocess.check_output([gf,"--ro","--format=raw","-a",str(disk),*args],text=True).strip()
def fields(raw):
    return dict(line.split(": ",1) for line in raw.splitlines() if ": " in line)
fs = fields(fish("run",":","tune2fs-l","/dev/sda"))
block = int(fs["Block size"])
free = block*int(fs["Free blocks"])
usable = free-block*int(fs["Reserved block count"])
size = disk.stat()
require(fs["Filesystem state"] == "clean" and fs["Filesystem volume name"] == "S1_OUTPUT"
        and "needs_recovery" not in fs["Filesystem features"].split()
        and cap == size.st_size and usable*5 >= cap and
        host["disk"] == dict(state="clean",logical_bytes=cap,allocated_bytes=size.st_blocks*512,
                             capacity_bytes=block*int(fs["Block count"]),free_bytes=free), "disk")
print("disk",host["disk"],"usable",usable,"percent",100*usable/cap)
index = dict(seal["artifacts"])
require(len(index)==6 and sum(e["size"] for e in index.values())==host["scientific_output_bytes"],"science")
index["worker-telemetry.json"] = seal["operational"]["worker-telemetry.json"]
mount = ("-m","/dev/sda")
require(set(fish(*mount,"ls","/").splitlines()) == set(index)|{"lost+found"}
        and not fish(*mount,"ls","/lost+found"),"members")
for name, entry in index.items():
    info = fields(fish(*mount,"stat","/"+name))
    require(int(info["nlink"])==1 and int(info["size"])==entry["size"] and
            fish(*mount,"checksum","sha256","/"+name)==entry["sha256"],name)
    print(name,entry)
total = sum(e["size"] for e in index.values())
for name, limit in [("replay-evidence.json",3795845120),("diagnostic-evidence.json",6194041440),
                    ("reporting-results.json",8074069536)]:
    require(index.pop(name)["size"]<=limit,name+" ceiling")
require(sum(e["size"] for e in index.values())<=2**30 and 2**32<total<=19137697920,"budget")
print("total",total)
r = read(sealed/"protected-result.json")
require((r["cohort"]["kind"],r["structural"],r["reporting"],r["inventory"],r["fit_count"]) ==
        ("generated-full","PASS","COMPLETE",1280,0),"result")
keys = [k for k in read(fold/"upstream/reporting-registry.json")["keys"] if k["role"]=="shift"]
require(keys==read(sealed/"protected-plan.json")["report_keys"] and
        len(keys)==len(set(map(canonical,keys)))==3318,"keys")
streams = read(sealed/"probability-streams.json")["streams"]
expected = [(e,t) for e in range(1041,1061) for t in range(1,363)]
require(set(streams)=={"p_full","p_cf"} and
        all(sorted((e,t) for e,t,p in rows)==expected for rows in streams.values()),"streams")
groups = [[k[x] for x in ("stream","profile","rate","policy")] for k in keys if k["metric"]=="outcome"]
require(len(groups)==64 and {k[-1] for k in groups}==
        {"fixed_age","decision_aware","periodic","event","edge_alarm","full"},"groups")
pop = canonical([(e,t) for e in range(1001,1041) for t in range(1,363)])
for name, copies in [("diagnostic-evidence.json",21600),("reporting-results.json",7200),
                     ("replay-evidence.json",0)]:
    with (sealed/name).open("rb") as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as data:
        if copies:
            pos = count = 0
            while (hit := data.find(pop,pos)) >= 0:
                count += 1
                pos = hit+len(pop)
            require(count==copies,name+" population count")
        prefix = b'{"key":'
        if name=="reporting-results.json":
            require([data[m.end():m.end()+len(k)+9]==k+b',"value":'
                     for m,k in zip(re.finditer(re.escape(prefix),data),map(canonical,keys),strict=True)]
                    == [True]*3318,"ordered reports")
        if name=="replay-evidence.json":
            for g in groups:
                require(data.find(prefix+canonical(g)+b',"metrics":')>=0,"group")
            for field in (b'"observed_cycles":362,',b'"trajectory_cycles":362'):
                require(sum(1 for _ in re.finditer(field,data))==1280,"cycles")
print("Reconciliation complete. Check remaining operator gates.")
PY
```
