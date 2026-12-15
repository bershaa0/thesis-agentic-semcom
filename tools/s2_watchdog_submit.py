#!/usr/bin/env python3
"""Root-only one-shot request creator for the FD001 V2 host watchdog."""
import json, os, secrets, stat, subprocess, sys, time, uuid
from pathlib import Path
from s2_watchdog_common import (OPERATOR_GID, POLICY_PATH, REQUEST_ROOT, digest,
    load_policy, secure_dir, unit_for)

def main():
    if os.geteuid()!=0: raise PermissionError("submitter must run as root")
    if len(sys.argv)!=3: raise SystemExit("usage: s2_watchdog_submit.py S2-SHIFT|S2-TEST FOLD")
    stage=sys.argv[1]
    if stage not in {"S2-SHIFT","S2-TEST"}: raise ValueError("invalid protected stage")
    try: fold=int(sys.argv[2])
    except ValueError: raise ValueError("fold must be an integer") from None
    if str(fold)!=sys.argv[2] or fold not in range(5): raise ValueError("invalid fold")
    policy,raw=load_policy()
    secure_dir(REQUEST_ROOT,0,OPERATOR_GID,0o750)
    request_id=uuid.uuid4().hex
    value={"schema":"fd001-v2-watchdog-request-v1","request_id":request_id,
           "stage":stage,"fold":fold,"policy_sha256":digest(raw),"created_ns":time.time_ns()}
    data=(json.dumps(value,sort_keys=True,separators=(",",":"))+"\\n").encode()
    path=REQUEST_ROOT/(request_id+".json")
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o440)
    try:
        os.fchown(fd,0,OPERATOR_GID)
        view=memoryview(data)
        while view:
            n=os.write(fd,view);view=view[n:]
        os.fsync(fd)
    finally: os.close(fd)
    dfd=os.open(REQUEST_ROOT,os.O_RDONLY|os.O_DIRECTORY)
    try: os.fsync(dfd)
    finally: os.close(dfd)
    unit=unit_for(request_id)
    result=subprocess.run(["/usr/bin/systemctl","start","--no-block",unit],
                          capture_output=True,text=True,timeout=10,check=False)
    if result.returncode:
        print(json.dumps({"request_id":request_id,"unit":unit,"status":"START_FAILED",
                          "request_preserved":True,"error":result.stderr.strip()}))
        return 1
    print(json.dumps({"request_id":request_id,"unit":unit,"status":"QUEUED",
                      "request_sha256":digest(data)}))
    return 0
if __name__=="__main__":
    try: sys.exit(main())
    except Exception as exc:
        print("FD001 watchdog request rejected: "+type(exc).__name__,file=sys.stderr);sys.exit(1)
