"""One-use fold admission and monotonic deadline for an external scope adapter."""

from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
from time import monotonic_ns, sleep, time_ns

NS = 10**9
POLICY = {
    "schema": "fd001-v2-external-watchdog-candidate-v1",
    "per_fold_timeout_seconds": 2400,
    "concurrency": 1,
    "retries": 0,
    "shared_parent_timeout_seconds": None,
}


class Denied(PermissionError):
    """No fold was started."""


def policy_identity(raw):
    expected = encode(POLICY)
    if raw != expected:
        raise Denied("candidate policy differs from the approved execution contract")
    return hashlib.sha256(raw).hexdigest()


def encode(record):
    return json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False).encode() + b"\n"


def sync_directory(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def exclusive_record(path, value):
    fd = os.open(path, os.O_WRONLY | os.O_NOFOLLOW | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(encode(value))
        stream.flush()
        os.fsync(stream.fileno())
    sync_directory(path.parent)


@contextmanager
def admission(state, fold):
    if (re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", fold) is None
            or not state.is_absolute() or state.resolve(strict=True) != state):
        raise Denied("unsafe state directory or fold identity")
    meta = state.stat()
    if not stat.S_ISDIR(meta.st_mode) or meta.st_uid != os.getuid() or meta.st_mode & 0o077:
        raise Denied("state must be an exclusive private runner directory")
    fd = os.open(state/"active.lock", os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    try:
        lock = os.fstat(fd)
        if not stat.S_ISREG(lock.st_mode) or lock.st_nlink != 1 or lock.st_uid != os.getuid():
            raise Denied("unsafe admission lock")
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise Denied("another fold is active") from exc
        pending = state/"inflight.json"
        attempted = state/f"{fold}.attempt.json"
        if os.path.lexists(pending):
            raise Denied("previous scope cleanup or receipt is unresolved")
        if os.path.lexists(attempted):
            raise Denied("fold already attempted")
        # A terminated supervisor leaves this barrier in place for reconciliation.
        exclusive_record(pending, {"fold": fold})
        exclusive_record(attempted, {"fold": fold, "claimed_utc_ns": time_ns()})
        yield pending
    finally:
        os.close(fd)


def outcome(scope, deadline_ns, clock=monotonic_ns):
    """The deadline wins when an exit is first observed at or after the boundary."""
    while True:
        status = scope.poll_exit()
        observed = clock()
        if observed >= deadline_ns:
            return "timeout", status, observed
        if status is not None:
            return ("completed" if status == 0 else "workload_failure"), status, observed
        sleep(min((deadline_ns-observed)/NS, 0.01))


def run_once(state, fold, raw_policy, prepare_scope, *, effective_parent_deadline):
    digest = policy_identity(raw_policy)
    if effective_parent_deadline is not None:
        raise Denied("shared parent deadline conflicts with independent fold execution")
    with admission(Path(state), fold) as pending:
        return supervise(fold, digest, pending, prepare_scope, POLICY["per_fold_timeout_seconds"] * NS)


def supervise(fold, digest, pending, prepare_scope, timeout_ns):
    """Called under admission. Only generated tests inject a shorter timeout."""
    scope = None
    status = observed = None
    errors = []
    result = {
        "schema": "fd001-v2-watchdog-candidate-receipt-v1", "fold": fold,
        "policy_sha256": digest, "effective_timeout_ns": timeout_ns, "start_ns": None,
        "deadline_ns": None, "start_utc_ns": None, "attempt": 1,
    }
    reason = "scope_setup_failure"
    try:
        # Adapter must return a contained, held execution boundary. If setup
        # fails before it can return a scope, its own rollback is required.
        scope = prepare_scope()
        result["scope"] = scope.identity
        exclusive_record(pending.parent/f"{fold}.scope.json", {"fold": fold, "scope": scope.identity,
                                                               "policy_sha256": digest})
        result["start_utc_ns"] = time_ns()
        start = monotonic_ns()
        result.update(start_ns=start, deadline_ns=start+timeout_ns)
        scope.release(deadline_ns=start+timeout_ns)
        reason, status, observed = outcome(scope, start+timeout_ns)
    except KeyboardInterrupt:
        reason = "supervisor_interrupted"
        observed = monotonic_ns()
    except Exception as exc:
        reason = "scope_error"
        errors.append(str(exc))

    cleanup = {"verified_empty": False}
    if scope is not None:
        try:
            cleanup = scope.cleanup()
        except (Exception, KeyboardInterrupt) as exc:
            errors.append(f"cleanup: {type(exc).__name__}: {exc}")
    verified = cleanup.get("verified_empty") is True
    if reason == "completed" and (not verified or cleanup.get("forced") is not False):
        reason = "incomplete_or_forced_cleanup"
    code = {"completed": 0, "timeout": 124, "supervisor_interrupted": 130}.get(reason, 1)
    result.update(reason=reason, exit_code=code, observed_ns=observed, workload_status=status,
                  cleanup=cleanup, errors=errors, finish_ns=monotonic_ns(), finish_utc_ns=time_ns())
    exclusive_record(pending.parent/f"{fold}.receipt.json", result)
    if verified:
        pending.unlink()
        sync_directory(pending.parent)
    return result
