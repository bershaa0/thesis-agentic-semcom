#!/usr/bin/env python3
"""Independent OnFailure reconciler for one exact FD001 V2 fold lease."""
import argparse, json, os, re, subprocess, sys, time
from pathlib import Path
from s2_watchdog_common import (LEASE_ROOT, OPERATOR_GID, OPERATOR_UID, RECEIPT_ROOT,
    acquire_lock, digest, lease_path, load_policy, pending_leases, read_request,
    receipt_path, secure_dir, show_unit, state_bytes, state_read, state_write, unit_for)

UNIT_KEYS=("Id","MainPID","InvocationID","Result","ActiveState","NRestarts",
           "RuntimeMaxUSec","KillMode","Restart","SendSIGKILL","User")

def _env(policy,invocation,request_id,fd):
    return {"PATH":"/usr/bin:/bin","HOME":"/home/iot","OMP_NUM_THREADS":"1",
        "OPENBLAS_NUM_THREADS":"1","PYTHONDONTWRITEBYTECODE":"1",
        "PYTHONPATH":policy["source_root"]+":"+policy["tools_root"],
        "INVOCATION_ID":invocation,"FD001_WATCHDOG_REQUEST_ID":request_id,
        "FD001_LANE_LOCK_FD":str(fd),"FD001_LANE_LOCK_PATH":policy["lock_path"]}

def _probe(policy,request,invocation,request_id,fd):
    snippet=("import json,sys; from pathlib import Path; "
      "sys.path[:0]=["+repr(policy["source_root"])+","+repr(policy["tools_root"])+"]; "
      "import s2_trusted_controller as c; "
      "control=Path("+repr(policy["control"])+"); "
      "_,root=c.namespace(control,"+repr(request["stage"])+",c.EMPIRICAL_PROTECTED); "
      "pending=c.media.pending_media(root); tools,_=c.media.pinned_tools(root); "
      "active=bool(c.media._active_thesis(tools)); "
      "print(json.dumps({'pending_folds':list(pending),'active_guest':active}))")
    run=subprocess.run([policy["python"],"-B","-c",snippet],env=_env(policy,invocation,request_id,fd),
        pass_fds=(fd,),capture_output=True,text=True,timeout=15,check=False)
    if run.returncode!=0:
        raise RuntimeError("cleanup preflight failed: "+run.stderr.strip()[:240])
    value=json.loads(run.stdout.strip())
    if (set(value) != {"pending_folds", "active_guest"} or type(value["pending_folds"]) is not list
            or any(type(fold) is not int or fold not in range(5) for fold in value["pending_folds"])
            or type(value["active_guest"]) is not bool):
        raise RuntimeError("invalid cleanup preflight response")
    return value

def validate_failed_unit(props,unit,lease):
    if (props.get("Id")!=unit or props.get("InvocationID")!=lease.get("invocation_id") or
        props.get("MainPID")!="0" or props.get("ActiveState")!="failed" or
        props.get("NRestarts")!="0" or props.get("RuntimeMaxUSec")!="40min" or
        props.get("KillMode")!="control-group" or props.get("Restart")!="no" or
        props.get("SendSIGKILL")!="yes" or props.get("User")!="iot" or props.get("Result")=="success"):
        raise PermissionError("failed unit does not match the qualified watchdog policy")

def require_empty_cgroup(unit):
    """The failed systemd invocation must have no remaining controller processes."""
    path = Path("/sys/fs/cgroup/system.slice") / unit / "cgroup.events"
    try:
        events = dict(line.split() for line in path.read_text().splitlines())
    except FileNotFoundError:
        if path.parent.exists() or not (Path("/sys/fs/cgroup") / "cgroup.controllers").is_file():
            raise PermissionError("could not verify the failed unit cgroup") from None
        return
    if events.get("populated") != "0":
        raise PermissionError("failed unit cgroup is still populated")


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--request-id",required=True);args=ap.parse_args()
    policy,policy_raw=load_policy()
    secure_dir(LEASE_ROOT,OPERATOR_UID,OPERATOR_GID,0o700)
    secure_dir(RECEIPT_ROOT,OPERATOR_UID,OPERATOR_GID,0o700)
    request,request_raw=read_request(args.request_id,policy_raw)
    unit=unit_for(args.request_id)
    lease_file = lease_path(args.request_id)
    if not lease_file.exists():
        receipt, _ = state_read(receipt_path(args.request_id))
        if (receipt.get("status"), receipt.get("request_sha256"), receipt.get("unit")) != (
            "REJECTED_BEFORE_DISPATCH", digest(request_raw), unit
        ):
            raise PermissionError("no exact terminal pre-dispatch record")
        validate_failed_unit(show_unit(unit, UNIT_KEYS), unit, receipt)
        require_empty_cgroup(unit)
        return 0
    lease,lease_raw=state_read(lease_file)
    if (lease.get("request_id")!=args.request_id or lease.get("unit")!=unit or
        lease.get("request_sha256")!=digest(request_raw) or lease.get("stage")!=request["stage"] or
        lease.get("fold")!=request["fold"] or lease.get("state") not in {"running","cleanup_required","completed","rejected"}):
        raise PermissionError("lease/request identity mismatch")
    props=None
    deadline=time.monotonic()+8
    while time.monotonic()<deadline:
        props=show_unit(unit,UNIT_KEYS)
        if props["ActiveState"]=="failed" and props["MainPID"]=="0": break
        time.sleep(.1)
    if not props or props["ActiveState"]!="failed" or props["MainPID"]!="0":
        raise RuntimeError("failed execution unit has not reached terminal state")
    validate_failed_unit(props,unit,lease)
    require_empty_cgroup(unit)
    fd=acquire_lock(policy["lock_path"],blocking=True,timeout=60)
    try:
        if lease["state"] == "rejected":
            receipt, raw = state_read(receipt_path(args.request_id))
            if (receipt.get("status"), digest(raw)) != ("REJECTED_BEFORE_CONSUME", lease["terminal_receipt_sha256"]):
                raise PermissionError("invalid terminal resource rejection receipt")
            return 0
        if receipt_path(args.request_id).exists():
            raise PermissionError("cleanup receipt already exists; preserve evidence")
        if pending_leases(except_id=args.request_id):
            raise PermissionError("another unresolved lane lease exists")
        before=_probe(policy,request,lease["invocation_id"],args.request_id,fd)
        action="no_pending_media_or_live_guest; ledger_preserved"
        controller_exit=None
        if before["pending_folds"]:
            if before["pending_folds"] != [request["fold"]]:
                raise PermissionError("pending intents differ from the failed fold")
            command=[policy["python"],"-B",policy["controller"],"--control",policy["control"],
                     "--stage",request["stage"],"close"]
            child=subprocess.run(command,env=_env(policy,lease["invocation_id"],args.request_id,fd),
                pass_fds=(fd,),capture_output=True,text=True,timeout=100,check=False)
            controller_exit=child.returncode
            if child.returncode!=0:
                raise RuntimeError("controller close failed; exact evidence preserved")
            action="controller_close_restored_pending_media_and_terminalized_batch"
        elif before["active_guest"]:
            raise RuntimeError("active guest without exact pending ACL intent; no guessed cleanup")
        after=_probe(policy,request,lease["invocation_id"],args.request_id,fd)
        if after!={"pending_folds":[],"active_guest":False}:
            raise RuntimeError("post-cleanup guest or media state remains unresolved")
        receipt={"schema":"fd001-v2-watchdog-cleanup-receipt-v1","request_id":args.request_id,
          "unit":unit,"invocation_id":lease["invocation_id"],"unit_result":props["Result"],
          "request_sha256":digest(request_raw),"lease_before_sha256":digest(lease_raw),
          "preflight":before,"postflight":after,"action":action,"controller_close_exit":controller_exit,
          "completed_ns":time.time_ns(),"status":"CLEANED_OR_NO_GUEST"}
        state_write(receipt_path(args.request_id),receipt,create=True)
        lease["state"]="cleaned";lease["cleanup_receipt_sha256"]=digest(state_bytes(receipt))
        lease["cleaned_ns"]=time.time_ns()
        state_write(lease_path(args.request_id),lease)
        print(json.dumps({"request_id":args.request_id,"action":action,"status":"CLEANED"}))
        return 0
    except BaseException as exc:
        lease["state"]="cleanup_required";lease["cleanup_error"]=type(exc).__name__
        lease["cleanup_attempt_ns"]=time.time_ns()
        state_write(lease_path(args.request_id),lease)
        raise
    finally: os.close(fd)

if __name__=="__main__":
    try: sys.exit(main())
    except Exception as exc:
        print("FD001 watchdog cleanup incomplete; lease remains blocking: "+type(exc).__name__+": "+str(exc)[:180],file=sys.stderr)
        sys.exit(1)
