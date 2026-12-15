# FD001 V2 external host watchdog — candidate only

**Status: implementation candidate; not installed, not independently accepted, and not execution authority.**
The accepted source S and tooling T are unchanged. This host-side package is separate from the guest-side
`s2-trusted.service` in Architecture C.

## Purpose

A single systemd host unit is the main dispatcher for one fold. The dispatcher acquires one global
exclusive flock, writes a durable per-request lease, and starts the pinned controller as its child.
The controller inherits the lock descriptor and must prove that its parent is the unit MainPID,
that both processes share the exact cgroup, and that systemd enforces the fixed 40-minute,
no-restart, control-group-kill policy.

A non-zero controller exit leaves a blocking `cleanup_required` lease. A systemd timeout or any
other unit failure triggers the independent cleanup template. Cleanup verifies the failed unit's
terminal state and invocation identity, acquires the same global lock, inspects only exact pending
media intent and active guest metadata, and calls the existing controller `close` path only when
an exact pending ACL intent exists. That path destroys the exact journaled guest, restores its
media ACLs and terminalizes the stage. If a guest is active without a matching pending intent,
cleanup refuses to guess and leaves the lease blocking. Cleanup failure also leaves the lease
blocking. A new dispatch is refused while any unresolved lease exists, preventing a new run from
racing ahead of OnFailure cleanup.

A successful fold records a completed lease and releases the global lock. A failed fold cannot
be retried under the same request ID. The existing stage ledger remains authoritative for
one-use consumption, sealing, and NOT_ATTEMPTED dispositions.

## Files

- `tools/s2_watchdog_common.py`: strict policy/request/lease parsing, fixed paths, digest checks and flock.
- `tools/s2_watchdog_dispatch.py`: one-shot main process and controller child.
- `tools/s2_watchdog_cleanup.py`: OnFailure exact-scope reconciliation.
- `tools/s2_watchdog_submit.py`: root-only one-shot request creator.
- `tools/s2_trusted_controller.py`: candidate guard on empirical `execute`.
- `fd001-v2-fold@.service`: 2,400-second external watchdog template.
- `fd001-v2-cleanup@.service`: independent cleanup template.

## Deployment layout (must be reviewed and provisioned separately)

Install immutable host helper scripts under `/opt/fd001-v2-watchdog/`, and an immutable controller
source export under `/opt/fd001-v2-watchdog/code/` with `src/`, `tools/` and the exact
root-owned `source.sha256` (0444). Copy the approved controller virtual environment to
`/opt/fd001-v2-watchdog/venv/` as a root-owned, non-writable tree so the venv entrypoint and
its `pyvenv.cfg` cannot be replaced by the operator account. The controller must be the reviewed candidate with the guard, and its normal
runtime verification must still pass against the approved source manifest and runtime.json.

The pinned Python invocation path is `/opt/fd001-v2-watchdog/venv/bin/python`. The policy
pins both that exact path and the resolved regular executable target plus target SHA-256; the
target must not be group/world writable. The venv tree must be root-owned and non-writable by
iot. Do not substitute system Python or a different venv.

Create the following exact directories and ownership before installing the policy:

```sh
install -d -o root -g iot -m 0750 /etc/fd001-v2-watchdog
install -d -o root -g iot -m 0750 /run/fd001-v2-watchdog
install -d -o root -g iot -m 0750 /run/fd001-v2-watchdog/requests
install -d -o iot -g iot -m 0700 /var/lib/fd001-v2-watchdog
install -d -o iot -g iot -m 0700 /var/lib/fd001-v2-watchdog/leases
install -d -o iot -g iot -m 0700 /var/lib/fd001-v2-watchdog/receipts
install -o root -g iot -m 0660 /dev/null /run/lock/fd001-v2-protected-lane.lock
```

Install helper scripts root-owned and non-writable by group/other. Install both unit templates
as root:root 0644 under `/etc/systemd/system/`. Install the policy root:iot 0440 at
`/etc/fd001-v2-watchdog/policy.json`. Enable only after ENG/CDX review and a separate deployment
decision. The policy is a strict JSON object with exactly these fields:

```json
{
  "schema": "fd001-v2-watchdog-policy-v1",
  "control": "/home/iot/thesis-s2-c-protected-v2",
  "controller": "/opt/fd001-v2-watchdog/code/tools/s2_trusted_controller.py",
  "controller_sha256": "<64 lowercase hex>",
  "python": "/opt/fd001-v2-watchdog/venv/bin/python",
  "python_target": "<exact readlink -f result>",
  "python_sha256": "<SHA-256 of python_target>",
  "source_root": "/opt/fd001-v2-watchdog/code/src",
  "source_manifest_sha256": "<SHA-256 of root-owned code/source.sha256>",
  "tools_root": "/opt/fd001-v2-watchdog/code/tools",
  "dispatcher": "/opt/fd001-v2-watchdog/s2_watchdog_dispatch.py",
  "dispatcher_sha256": "<64 lowercase hex>",
  "cleanup": "/opt/fd001-v2-watchdog/s2_watchdog_cleanup.py",
  "cleanup_sha256": "<64 lowercase hex>",
  "submitter": "/opt/fd001-v2-watchdog/s2_watchdog_submit.py",
  "submitter_sha256": "<64 lowercase hex>",
  "common": "/opt/fd001-v2-watchdog/s2_watchdog_common.py",
  "common_sha256": "<64 lowercase hex>",
  "lock_path": "/run/lock/fd001-v2-protected-lane.lock",
  "request_root": "/run/fd001-v2-watchdog/requests",
  "lease_root": "/var/lib/fd001-v2-watchdog/leases",
  "receipt_root": "/var/lib/fd001-v2-watchdog/receipts",
  "timeout_seconds": 2400
}
```

The example intentionally contains placeholders and is not an installable policy. The candidate
does not generate or authenticate the policy on behalf of the administrator.

## Operation after separate acceptance

Create one request as root:

```sh
sudo /usr/bin/python3 -B /opt/fd001-v2-watchdog/s2_watchdog_submit.py S2-SHIFT 0
```

Use only the exact stage and fold separately approved for execution. The submitter writes an
immutable request and starts `fd001-v2-fold@<request-id>.service` non-blocking. The host unit
runs the controller's existing `execute` action. It does not create approvals, prepare packages,
precommit registries, release custody, or bypass the controller's one-use ledger.

On timeout at 2,400 seconds, systemd terminates the entire dispatcher/controller cgroup with
SIGKILL after the 15-second stop grace and starts `fd001-v2-cleanup@<request-id>.service`.
Cleanup has its own 120-second ceiling. It never retries consumed work. A cleanup failure or
unknown guest/media state leaves the lease in `cleanup_required`, blocking every new run.

Do not remove request, lease, receipt, journal, claims, or media evidence as routine cleanup.
Do not start a second fold while an unresolved lease exists. No protected execution is permitted
until HOLD01, HOLD02, HOLD03/04 and the separate researcher/PREREG decisions are satisfied.

## Qualification still required

The candidate must pass:
1. Python compilation and adversarial unit tests.
2. Actual host systemd integration test using only generated dummy processes: independent client exit,
   shared global lock, concurrent rejection, RuntimeMaxSec, cgroup-wide reaping, OnFailure cleanup,
   lock reacquisition, durable cleanup receipt, and stale-lease blocking.
3. ENG review of exact candidate and policy schema.
4. A separate deployment authorization and metadata-only installed-unit verification.
5. A generated-only dispatcher-to-cleanup end-to-end rehearsal before any protected release.

This package does not claim that a 2,400-second watchdog is deployed. It is an implementation
candidate for review and generated-only qualification.
