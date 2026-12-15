#!/usr/bin/env python3
"""Systemd main-process dispatcher for one globally serialized FD001 V2 fold."""
import argparse, os, re, subprocess, sys, time
from pathlib import Path
from s2_watchdog_common import (CONTROL, LEASE_ROOT, OPERATOR_GID, OPERATOR_UID,
    REQUEST_ROOT, acquire_lock, cgroup_unit, digest, lease_path, load_policy,
    pending_leases, read_request, secure_dir, state_read, state_write, unit_for)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--request-id",required=True)
    args=ap.parse_args()
    policy,policy_raw=load_policy()
    secure_dir(REQUEST_ROOT,0,OPERATOR_GID,0o750)
    secure_dir(LEASE_ROOT,OPERATOR_UID,OPERATOR_GID,0o700)
    request,request_raw=read_request(args.request_id,policy_raw)
    unit=unit_for(args.request_id)
    if cgroup_unit()!=unit:
        raise PermissionError("request does not match the systemd unit")
    invocation=os.environ.get("INVOCATION_ID","")
    if re.fullmatch(r"[0-9a-f]{32}",invocation) is None:
        raise PermissionError("missing systemd invocation identity")
    age=time.time_ns()-request["created_ns"]
    if age < -30_000_000_000 or age > 300_000_000_000:
        raise PermissionError("stale or future request")
    fd=acquire_lock(policy["lock_path"],blocking=False)
    lease=lease_path(args.request_id)
    if lease.exists() or pending_leases(except_id=args.request_id):
        os.close(fd)
        raise PermissionError("unreconciled prior lane lease blocks new admission")
    record={"schema":"fd001-v2-watchdog-lease-v1","request_id":args.request_id,
        "stage":request["stage"],"fold":request["fold"],"unit":unit,
        "invocation_id":invocation,"request_sha256":digest(request_raw),
        "state":"running","created_ns":time.time_ns()}
    state_write(lease,record,create=True)
    env={"PATH":"/usr/bin:/bin","HOME":"/home/iot","OMP_NUM_THREADS":"1",
         "OPENBLAS_NUM_THREADS":"1","PYTHONDONTWRITEBYTECODE":"1",
         "PYTHONPATH":policy["source_root"]+":"+policy["tools_root"],
         "INVOCATION_ID":invocation,"FD001_WATCHDOG_REQUEST_ID":args.request_id,
         "FD001_LANE_LOCK_FD":str(fd),"FD001_LANE_LOCK_PATH":policy["lock_path"]}
    command=[policy["python"],"-B",policy["controller"],"--control",policy["control"],
             "--stage",request["stage"],"execute",str(request["fold"])]
    try:
        child=subprocess.run(command,env=env,pass_fds=(fd,),check=False)
        record["state"]="completed" if child.returncode==0 else "cleanup_required"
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
        print("FD001 watchdog dispatch rejected; preserve evidence: "+type(exc).__name__,file=sys.stderr)
        sys.exit(1)
