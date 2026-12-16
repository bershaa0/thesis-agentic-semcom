"""Fail-closed helpers for the prospective FD001 V2 host watchdog."""
import fcntl, hashlib, json, os, re, stat, time
from pathlib import Path

POLICY_PATH=Path("/etc/fd001-v2-watchdog/policy.json")
LOCK_PATH=Path("/run/lock/fd001-v2-protected-lane.lock")
REQUEST_ROOT=Path("/var/lib/fd001-v2-watchdog-requests")
LEASE_ROOT=Path("/var/lib/fd001-v2-watchdog/leases")
RECEIPT_ROOT=Path("/var/lib/fd001-v2-watchdog/receipts")
CONTROL=Path("/home/iot/thesis-s2-c-protected-v2")
UNIT_PREFIX="fd001-v2-fold@"
CLEANUP_PREFIX="fd001-v2-cleanup@"
OPERATOR_UID=1000
OPERATOR_GID=1000
ROOT_GID=1000
POLICY_KEYS={"schema","control","controller","controller_sha256","python","python_target","python_sha256",
 "source_root","tools_root","source_manifest_sha256","dispatcher","dispatcher_sha256","cleanup","cleanup_sha256",
 "submitter","submitter_sha256","common","common_sha256",
 "lock_path","request_root","lease_root","receipt_root","timeout_seconds"}
REQUEST_KEYS={"schema","request_id","stage","fold","policy_sha256","created_ns"}
LEASE_KEYS={"schema","request_id","stage","fold","unit","invocation_id","request_sha256","state","created_ns"}

def require(ok,msg):
    if not ok: raise ValueError(msg)

def _pairs(items):
    d={}
    for k,v in items:
        require(k not in d,"duplicate JSON key")
        d[k]=v
    return d

def parse(raw):
    return json.loads(raw,object_pairs_hook=_pairs)

def digest(raw): return hashlib.sha256(raw).hexdigest()

def _lstat(path):
    p=Path(path)
    s=p.lstat()
    require(not stat.S_ISLNK(s.st_mode),"symlink forbidden")
    return s

def secure_dir(path,uid,gid,mode):
    s=_lstat(path)
    require(stat.S_ISDIR(s.st_mode) and (s.st_uid,s.st_gid,stat.S_IMODE(s.st_mode))==(uid,gid,mode),
            "directory owner/mode mismatch")
    return s

def secure_read(path,uid,gid,mode,limit=65536):
    p=Path(path); before=_lstat(p)
    require(stat.S_ISREG(before.st_mode) and before.st_nlink==1 and
            (before.st_uid,before.st_gid,stat.S_IMODE(before.st_mode))==(uid,gid,mode),
            "file owner/mode/type mismatch")
    fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW)
    try:
        after=os.fstat(fd)
        require((before.st_dev,before.st_ino)==(after.st_dev,after.st_ino),"file changed during open")
        raw=os.read(fd,limit+1)
        require(len(raw)<=limit,"file exceeds size limit")
        return raw
    finally: os.close(fd)

def secure_program(path,expected):
    p=Path(path); s=_lstat(p)
    require(p.is_absolute() and p.resolve()==p and stat.S_ISREG(s.st_mode) and s.st_nlink==1 and not (stat.S_IMODE(s.st_mode)&0o022),
            "program path must be regular, single-link and not group/world writable")
    h=hashlib.sha256()
    fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW)
    try:
        while True:
            b=os.read(fd,1024*1024)
            if not b: break
            h.update(b)
    finally: os.close(fd)
    require(h.hexdigest()==expected,"program digest mismatch")
    return p

def secure_interpreter(path,target,expected):
    p=Path(path); s=p.lstat()
    require(p.is_absolute() and p.resolve()==Path(target) and Path(target).is_absolute(),
            "interpreter symlink target mismatch")
    t=_lstat(target)
    require(stat.S_ISREG(t.st_mode) and os.access(target,os.X_OK) and
            not (stat.S_IMODE(t.st_mode)&0o022),"interpreter target is not immutable executable")
    h=hashlib.sha256()
    fd=os.open(target,os.O_RDONLY|os.O_NOFOLLOW)
    try:
        while True:
            b=os.read(fd,1024*1024)
            if not b: break
            h.update(b)
    finally: os.close(fd)
    require(h.hexdigest()==expected,"interpreter target digest mismatch")
    return p

def load_policy():
    raw=secure_read(POLICY_PATH,0,ROOT_GID,0o440)
    p=parse(raw)
    require(type(p) is dict and set(p)==POLICY_KEYS,"policy fields mismatch")
    require(p["schema"]=="fd001-v2-watchdog-policy-v1" and p["control"]==str(CONTROL) and
            p["lock_path"]==str(LOCK_PATH) and p["request_root"]==str(REQUEST_ROOT) and
            p["lease_root"]==str(LEASE_ROOT) and p["receipt_root"]==str(RECEIPT_ROOT) and
            p["timeout_seconds"]==2400,"policy constants mismatch")
    for k in ("controller_sha256","python_sha256","source_manifest_sha256","dispatcher_sha256","cleanup_sha256",
              "submitter_sha256","common_sha256"):
        require(type(p[k]) is str and re.fullmatch(r"[0-9a-f]{64}",p[k]) is not None,"bad digest")
    for k in ("controller","python","python_target","source_root","tools_root","dispatcher","cleanup","submitter","common"):
        require(type(p[k]) is str and Path(p[k]).is_absolute(),"bad absolute path")
    require(Path(p["source_root"]).name=="src" and Path(p["tools_root"]).name=="tools",
            "source/tool roots mismatch")
    secure_program(p["controller"],p["controller_sha256"])
    secure_interpreter(p["python"],p["python_target"],p["python_sha256"])
    for path_key,digest_key in (("dispatcher","dispatcher_sha256"),("cleanup","cleanup_sha256"),
                                ("submitter","submitter_sha256"),("common","common_sha256")):
        secure_program(p[path_key],p[digest_key])
    require(Path(p["controller"]).parent==Path(p["tools_root"]) and
            Path(p["source_root"])==Path(p["tools_root"]).parent/"src" and
            Path(p["common"]).resolve()==Path(__file__).resolve() and
            Path(p["dispatcher"]).resolve()==Path(__file__).resolve().with_name("s2_watchdog_dispatch.py") and
            Path(p["cleanup"]).resolve()==Path(__file__).resolve().with_name("s2_watchdog_cleanup.py") and
            Path(p["submitter"]).resolve()==Path(__file__).resolve().with_name("s2_watchdog_submit.py"),
            "controller/source/common deployment binding mismatch")
    require(os.access(p["python"],os.X_OK),"pinned Python interpreter is not executable")
    manifest=Path(p["tools_root"]).parent/"source.sha256"
    manifest_raw=secure_read(manifest,0,0,0o444,limit=262144)
    require(digest(manifest_raw)==p["source_manifest_sha256"],"controller source manifest digest mismatch")
    for k in ("source_root","tools_root"):
        s=_lstat(p[k]); require(p[k] == str(Path(p[k]).resolve()) and stat.S_ISDIR(s.st_mode),"source root not directory")
    return p,raw

def read_request(request_id,policy_raw):
    require(re.fullmatch(r"[0-9a-f]{32}",request_id) is not None,"invalid request id")
    path=REQUEST_ROOT/(request_id+".json")
    raw=secure_read(path,0,ROOT_GID,0o440)
    r=parse(raw)
    require(type(r) is dict and set(r)==REQUEST_KEYS and r["schema"]=="fd001-v2-watchdog-request-v1",
            "request schema mismatch")
    require(r["request_id"]==request_id,"request ID does not match its filename")
    require(r["policy_sha256"]==digest(policy_raw),"request policy digest mismatch expected="+digest(policy_raw)[:12]+" received="+str(r["policy_sha256"])[:12])
    require(r["stage"] in {"S2-SHIFT","S2-TEST"},"request stage is not a protected stage")
    require(type(r["fold"]) is int and not isinstance(r["fold"],bool) and 0<=r["fold"]<=4,
            "request fold is outside the five-fold contract")
    require(type(r["created_ns"]) is int and r["created_ns"]>0,"request creation timestamp is invalid")
    return r,raw

def unit_for(request_id): return UNIT_PREFIX+request_id+".service"

def cgroup_unit():
    rows=Path("/proc/self/cgroup").read_text().splitlines()
    found=[]
    for row in rows:
        if row.startswith("0::/system.slice/"):
            found.append(row.removeprefix("0::/system.slice/"))
    require(len(found)==1 and re.fullmatch(r"fd001-v2-fold@[0-9a-f]{32}\.service",found[0]) is not None,
            "not running in the dedicated host watchdog unit")
    return found[0]

def acquire_lock(path=LOCK_PATH,blocking=False,timeout=60):
    s=_lstat(path)
    require(stat.S_ISREG(s.st_mode) and s.st_nlink==1 and
            (s.st_uid,s.st_gid,stat.S_IMODE(s.st_mode))==(0,OPERATOR_GID,0o660),
            "global lane lock owner/mode mismatch")
    fd=os.open(path,os.O_RDWR|os.O_NOFOLLOW)
    opened=os.fstat(fd)
    require((opened.st_dev,opened.st_ino)==(s.st_dev,s.st_ino),"lock changed during open")
    os.set_inheritable(fd,True)
    if blocking:
        deadline=time.monotonic()+timeout
        while True:
            try: fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB); break
            except BlockingIOError:
                if time.monotonic()>=deadline:
                    os.close(fd); raise TimeoutError("global lane lock acquisition timed out")
                time.sleep(.05)
    else:
        try: fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            os.close(fd); raise PermissionError("another protected lane owns the global lock")
    return fd

def state_read(path):
    raw=secure_read(path,OPERATOR_UID,OPERATOR_GID,0o600)
    return parse(raw),raw

def state_bytes(value):
    """Return canonical bytes used by durable state records."""
    return (json.dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()

def state_write(path,value,create=False):
    p=Path(path); p.parent
    data=state_bytes(value)
    if create:
        fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        try:
            view=memoryview(data)
            while view:
                n=os.write(fd,view);view=view[n:]
            os.fsync(fd)
        finally: os.close(fd)
    else:
        s=_lstat(p)
        require(stat.S_ISREG(s.st_mode) and s.st_nlink==1 and
                (s.st_uid,s.st_gid,stat.S_IMODE(s.st_mode))==(OPERATOR_UID,OPERATOR_GID,0o600),
                "state file owner/mode mismatch")
        tmp=p.with_name(p.name+".tmp-"+str(os.getpid()))
        fd=os.open(tmp,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        try:
            view=memoryview(data)
            while view:
                n=os.write(fd,view);view=view[n:]
            os.fsync(fd)
        finally: os.close(fd)
        os.replace(tmp,p)
    dfd=os.open(p.parent,os.O_RDONLY|os.O_DIRECTORY)
    try: os.fsync(dfd)
    finally: os.close(dfd)

def lease_path(request_id): return LEASE_ROOT/(request_id+".json")
def receipt_path(request_id): return RECEIPT_ROOT/(request_id+".json")

def pending_leases(except_id=None):
    secure_dir(LEASE_ROOT,OPERATOR_UID,OPERATOR_GID,0o700)
    found=[]
    with os.scandir(LEASE_ROOT) as entries:
        for entry in entries:
            require(re.fullmatch(r"[0-9a-f]{32}\.json",entry.name) is not None,
                    "unexpected lease entry; fail closed")
            item,_=state_read(entry.path)
            require(type(item) is dict and item.get("schema")=="fd001-v2-watchdog-lease-v1" and
                    item.get("request_id")==entry.name[:-5] and
                    item.get("state") in {"running","cleanup_required","completed","cleaned","rejected"},
                    "invalid lease record")
            if item.get("request_id")!=except_id and item.get("state") in {"running","cleanup_required"}:
                found.append(item["request_id"])
    return found

def show_unit(unit,keys):
    import subprocess
    r=subprocess.run(["/usr/bin/systemctl","show",unit,*[f"--property={k}" for k in keys]],
                     check=True,capture_output=True,text=True,timeout=5,
                     env={"PATH":"/usr/bin:/bin","LC_ALL":"C"})
    pairs=[line.split("=",1) for line in r.stdout.splitlines()]
    require(all(len(x)==2 for x in pairs) and len(pairs)==len(keys),"systemd property response mismatch")
    return dict(pairs)
