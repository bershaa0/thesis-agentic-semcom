# FD001 generated TEST fold 0 — detached disk correction and recovery

Base `c30a3832ffde5f3634943a31201715b01660d72d`
Correction `1053f859cc46086552d6b0f3e7c6c55cd3c6b734`

The operator reports successful shutdown, restored ACLs and a clean detached
filesystem with the corrected command. CDX made no host or guest access.
The failed registry identified by ENG commit
`63d45cfbe727e6fa0ed11411a6adb262c4b61682` is
`ffac4663e50bf7b9f3defeb5c2319cbc4907c240515a7f2d854a51f8f1e97ecd`.
Verify this against the incident ledger before acting.

## Immediate disposition without another execution

1. Keep the failed batch stopped. Preserve the existing operator transcript
   for the read-only disk check. There is no need to run it again.
   Under authorized private custody, with no writer or live guest, preserve
   a consistent read-only snapshot of the control, TEST and TEST media
   trees before any close. Include test.sqlite and any sidecars, claims,
   registry, approvals, descriptor, runtime, manifests, ISO, overlay and
   backing identity, output.raw, XML, PID/process and ACL records, available
   observer logs, command output, elapsed time and failure status. Record
   hashes, sizes, paths, permissions and ACLs separately. Preserve sparse
   files and keep output embargoed. Leave the originals in place.
2. Verify the journal chain, exact scope, consume, launch, quarantine,
   absence of success and terminal state. If already closed, leave it closed.
   For an open quarantined batch, only if authorized for terminal cleanup,
   use the original c30a383 checkout, original runtime and original roots.
   Confirm no pending grants, no active guest and intact media before close.
   Stop for reconciliation on any mismatch. The ordinary close appends a
   terminal record, so retain the pre-close snapshot and the post-close
   chain separately. Never issue abort, execute or harvest on this claim.

```bash
CONTROL=/home/iot/fd001-r3-generated-qualification
PY=/home/iot/thesis-s1-c/runtime/controller-venv/bin/python
"$PY" -B tools/s2_trusted_controller.py --control "$CONTROL" --stage S2-TEST close
```

3. Expect fold 0 STOP and folds 1–4 NOT_ATTEMPTED given only the reported
   attempt. Preserve the close transcript and verify the terminal summary.
   No SHIFT execution, guest boot, replay or new TEST work is needed to
   preserve evidence and dispose of the failed batch.

## Why the existing disk cannot yield an ordinary PASS

The controller restored media before detached_disk failed. It had yet to
validate the seven output members, reconstruct science, persist the host
resource record or commit a witnessed seal. QEMU observations were in
memory at that point. Check for independently retained contemporaneous
evidence under custody. The disk cannot supply missing host samples or a
timely successful controller exit. Do not infer either from clean ext4.
The ledger rejects further execution after quarantine and harvest requires
the live launch capability. The original 1800-second interval cannot restart.

If separately authorized, preserve a read-only forensic assessment of the
snapshot outside the ledger. A retrospective disposition would require an
explicit researcher exception and ENG decision covering the exact failed
scope, missing evidence, deadline and embargo. No current path grants a
success seal or continuation to fold 1. Never clear claims, rewrite history,
backdate a witness or mix old artifacts into a new registry.

## Only if a new generated qualification is expressly authorized

A new study needs explicit authority for a distinct batch after this STOP.
Use a fresh namespace with the exact accepted read-only SHIFT predecessor
projection, unchanged freeze and settings, new TEST media, scopes, target,
protocol, registry and fresh ENG and researcher decisions. Preserve the
failed namespace and the original SHIFT evidence. No approvals carry over.
Use only one physical representative, fold 0, then logical folds 1–4 only
after timely witnessed success. No repeated SHIFT or separate collector run.

The controller now invokes the pinned tool as follows.

```sh
guestfish --ro --format=raw -a output.raw run : tune2fs-l /dev/sda
```

The 45-member export includes the controller. A host-only substitution
would break identity. Use the existing sorted GNU SHA-256 export recipe
at the correction commit. Only two exported members change.

| Item | SHA-256 |
|---|---|
| c30a383 manifest | dcf4ee75d1fda80379c7ad61cbff3c5ff098dfd9d3b0fe19338504a8cc305d68 |
| c30a383 runtime from ENG | ef75a24bffceff69727a256ec5244e3a3e79696f240312e098ea621593f82008 |
| tools/s2_trusted_controller.py | be41a54247410db13daa45df4712833dd5de31c080833667e7c744eeb4273f50 |
| src/thesis_lab/s2_trusted.py | 3b3e339b7ee02e6aa1512332be6f17c2420456e549bd239b4c6054d2d8660ca3 |
| Controller fix with prior trusted module, comparison only | da27ef099cf5ebae94a0161d37b6eccc92d7b1666f76144aed962f9bcad86af4 |
| Final corrected manifest | 89355aa3ce24c4a13524ba7b13c223b5d221b70aaed9d8b8e53aca6d5327ed47 |

The trusted module reverses its own digest to the c30a383 module digest
for comparison against the controller-only intermediate pin. This preserves
the exact 44 other entries and avoids self-reference. Keep the historical
registry, chain, review and non-code runtime checks intact.

If an approved offline update route exists, use a fresh private clone of
the verified, powered-off, unused c30a383 code-only base. Never use the
failed overlay or alter the original base. Replace only the two exported
members, regenerate source.sha256 and canonical runtime.json changing
only code to the final manifest digest. Preserve ownership and read-only
modes, exclude stale bytecode, verify the editable import, all 45 hashes
and unchanged dependencies. Otherwise use the existing fresh code-only
build procedure. Verify matching host and guest exports and runtime,
including historical SHIFT runtime equality after code reversal. Recompute
the actual runtime, immutable base and base-manifest identities before any
new preparation. No new runtime or base hash was measured here.

## Focused offline evidence

The regression in tests/test_s2_protected_controller.py asserts the exact
read-only argument sequence, including separate run and colon arguments.
It retains dirty-disk and capacity rejection. The other two selected
checks cover inventory and the generated transition with synthetic records.
No physical invocation was performed.

```bash
PYTHONPATH=src:tools python -B - <<'PY'
import sys, unittest, run_s2_trusted_checks
sys.argv = ["tools/run_s2_trusted_checks.py", "--telemetry"]
unittest.defaultTestLoader.testNamePatterns = [
    "*test_detached_inventory_clean_and_capacity",
    "*test_exact_source_inventory",
    "*test_historical_shift_prerequisite_and_downgrade",
]
raise SystemExit(run_s2_trusted_checks.main())
PY
```

```text
test_detached_inventory_clean_and_capacity (offline_telemetry.TelemetryTests.test_detached_inventory_clean_and_capacity) ... ok
test_exact_source_inventory (offline_telemetry.TelemetryTests.test_exact_source_inventory) ... ok
test_historical_shift_prerequisite_and_downgrade (offline_telemetry.TelemetryTests.test_historical_shift_prerequisite_and_downgrade) ... ok

----------------------------------------------------------------------
Ran 3 tests in 9.152s

OK
45-member GNU source manifest SHA-256 89355aa3ce24c4a13524ba7b13c223b5d221b70aaed9d8b8e53aca6d5327ed47
S0 guard: 0 protected access attempts
R3 guard: 0 prohibited fit, reconstruction or reselection attempts
```

Exit status 0. No incident recovery action or execution authority is implied.
