#!/usr/bin/env python3
"""Systemd main-process dispatcher for one globally serialized FD001 V2 fold."""
import argparse, os, re, subprocess, sys, time
from s2_resource_admission import REJECTED_EXIT
from pathlib import Path
from s2_watchdog_common import (CONTROL, LEASE_ROOT, OPERATOR_GID, OPERATOR_UID,
    REQUEST_ROOT, RECEIPT_ROOT, acquire_lock, cgroup_unit, digest, lease_path, load_policy,
    pending_leases, read_request, secure_dir, receipt_path, state_bytes, state_write, unit_for)

def validate_dispatch_binding(request_id,request,unit,invocation):
    if unit!=unit_for(request_id) or request.get("request_id")!=request_id:
        raise PermissionError("request does not match the systemd unit")
    if request.get("stage") not in {"S2-SHIFT","S2-TEST"} or type(request.get("fold")) is not int or isinstance(request.get("fold"),bool) or request["fold"] not in range(5):
        raise PermissionError("request stage/fold is not permitted")
    if re.fullmatch(r"[0-9a-f]{32}",invocation or "") is None:
        raise PermissionError("missing systemd invocation identity")

def controller_command(policy,request):
    return [policy["python"],"-B",policy["controller"],"--control",policy["control"],
            "--stage",request["stage"],"execute",str(request["fold"])]

def terminal_receipt(request_id, request_raw, unit, invocation, status, result):
    receipt = {"schema": "fd001-v2-watchdog-terminal-receipt-v1", "status": status,
               "request_id": request_id, "request_sha256": digest(request_raw),
               "unit": unit, "invocation_id": invocation, "controller_exit": result,
               "completed_ns": time.time_ns()}
    state_write(receipt_path(request_id), receipt, create=True)
    return digest(state_bytes(receipt))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--request-id",required=True)
    args=ap.parse_args()
    policy,policy_raw=load_policy()
    secure_dir(REQUEST_ROOT,0,OPERATOR_GID,0o750)
    secure_dir(LEASE_ROOT,OPERATOR_UID,OPERATOR_GID,0o700)
    secure_dir(RECEIPT_ROOT,OPERATOR_UID,OPERATOR_GID,0o700)
    request,request_raw=read_request(args.request_id,policy_raw)
    unit=unit_for(args.request_id)
    invocation=os.environ.get("INVOCATION_ID","")
    validate_dispatch_binding(args.request_id,request,cgroup_unit(),invocation)
    lease = lease_path(args.request_id)
    receipt = receipt_path(args.request_id)
    if lease.exists() or receipt.exists():
        raise PermissionError("this watchdog request is already terminal or in use")
    fd = None
    try:
        age = time.time_ns() - request["created_ns"]
        if age < -30_000_000_000 or age > 300_000_000_000:
            raise PermissionError("stale or future request")
        fd = acquire_lock(policy["lock_path"], blocking=False)
        if lease.exists() or receipt.exists():
            raise PermissionError("this watchdog request is already terminal or in use")
        if pending_leases(except_id=args.request_id):
            raise PermissionError("unreconciled prior lane lease blocks new admission")
    except BaseException:
        if fd is not None:
            os.close(fd)
        if not lease.exists() and not receipt.exists():
            terminal_receipt(args.request_id, request_raw, unit, invocation, "REJECTED_BEFORE_DISPATCH", None)
        raise
    record={"schema":"fd001-v2-watchdog-lease-v1","request_id":args.request_id,
        "stage":request["stage"],"fold":request["fold"],"unit":unit,
        "invocation_id":invocation,"request_sha256":digest(request_raw),
        "state":"running","created_ns":time.time_ns()}
    try:
        state_write(lease,record,create=True)
    except BaseException:
        os.close(fd)
        raise
    env={"PATH":"/usr/bin:/bin","HOME":"/home/iot","OMP_NUM_THREADS":"1",
         "OPENBLAS_NUM_THREADS":"1","PYTHONDONTWRITEBYTECODE":"1",
         "PYTHONPATH":str(Path(__file__).parent)+":"+policy["source_root"]+":"+policy["tools_root"],
         "INVOCATION_ID":invocation,"FD001_WATCHDOG_REQUEST_ID":args.request_id,
         "FD001_LANE_LOCK_FD":str(fd),"FD001_LANE_LOCK_PATH":policy["lock_path"]}
    command=controller_command(policy,request)
    try:
        child=subprocess.run(command,env=env,pass_fds=(fd,),check=False)
        if child.returncode in (0, REJECTED_EXIT):
            status = "REJECTED_BEFORE_CONSUME" if child.returncode == REJECTED_EXIT else "COMPLETED"
            record["terminal_receipt_sha256"] = terminal_receipt(
                args.request_id, request_raw, unit, invocation, status, child.returncode)
            record["state"] = "rejected" if child.returncode == REJECTED_EXIT else "completed"
        else:
            record["state"] = "cleanup_required"
        record["controller_exit"]=child.returncode
        record["completed_ns"]=time.time_ns()
        state_write(lease,record)
        return child.returncode
    except BaseException as exc:
        record["state"]="cleanup_required"
        record["dispatcher_error"]=type(exc).__name__
        record["completed_ns"]=time.time_ns()
        state_write(lease,record)
        raise
    finally:
        os.close(fd)

if __name__=="__main__":
    try: sys.exit(main())
    except Exception as exc:
        print("FD001 watchdog dispatch rejected; preserve evidence: "+type(exc).__name__+": "+str(exc)[:180],file=sys.stderr)
        sys.exit(1)
