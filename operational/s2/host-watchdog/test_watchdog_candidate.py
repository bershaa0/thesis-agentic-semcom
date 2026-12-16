import hashlib, json, os, re, stat, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import s2_watchdog_common as c
import s2_watchdog_submit as submit
import s2_watchdog_dispatch as dispatch
import s2_watchdog_cleanup as cleanup

class CommonTests(unittest.TestCase):
    def test_duplicate_json_rejected(self):
        with self.assertRaises(ValueError): c.parse('{"a":1,"a":2}')

    def test_exact_unit_name(self):
        rid="a"*32
        self.assertEqual(c.unit_for(rid),f"fd001-v2-fold@{rid}.service")
        self.assertIsNotNone(re.fullmatch(r"fd001-v2-fold@[0-9a-f]{32}\.service",c.unit_for(rid)))
        with self.assertRaises(PermissionError): dispatch.validate_dispatch_binding(rid,{"request_id":rid,"stage":"S2-SHIFT","fold":0},"fd001-v2-fold@"+rid+"x.service","b"*32)

    def test_cgroup_binding(self):
        rid="b"*32
        with patch.object(Path,"read_text",return_value=f"0::/system.slice/fd001-v2-fold@{rid}.service\n"):
            self.assertEqual(c.cgroup_unit(),f"fd001-v2-fold@{rid}.service")
        with patch.object(Path,"read_text",return_value="0::/user.slice/session.scope\n"):
            with self.assertRaises(ValueError): c.cgroup_unit()

    def test_secure_read_rejects_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"file";p.write_text("ok");p.chmod(0o600)
            self.assertEqual(c.secure_read(p,os.geteuid(),os.getegid(),0o600),b"ok")
            q=Path(d)/"link";q.symlink_to(p)
            with self.assertRaises((ValueError,OSError)): c.secure_read(q,os.geteuid(),os.getegid(),0o600)

    def test_global_lock_excludes_second_dispatcher(self):
        if os.geteuid()!=0: self.skipTest("requires root to model root:iot lock")
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"lock";p.touch();os.chown(p,0,c.OPERATOR_GID);p.chmod(0o660)
            fd=c.acquire_lock(p)
            try:
                with self.assertRaises(PermissionError): c.acquire_lock(p)
            finally: os.close(fd)
            fd2=c.acquire_lock(p);os.close(fd2)

    def test_pending_lease_blocks_new_admission(self):
        if os.geteuid()!=0: self.skipTest("requires root to model iot-owned lease")
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"leases";root.mkdir();os.chown(root,c.OPERATOR_UID,c.OPERATOR_GID);root.chmod(0o700)
            with patch.object(c,"LEASE_ROOT",root):
                rid="c"*32
                lease={"schema":"fd001-v2-watchdog-lease-v1","request_id":rid,"state":"running"}
                p=root/(rid+".json");c.state_write(p,lease,create=True);os.chown(p,c.OPERATOR_UID,c.OPERATOR_GID)
                self.assertEqual(c.pending_leases(),[rid])
                lease["state"]="cleaned";c.state_write(p,lease);os.chown(p,c.OPERATOR_UID,c.OPERATOR_GID)
                self.assertEqual(c.pending_leases(),[])

class DispatchTests(unittest.TestCase):
    def test_valid_dispatch_binding(self):
        rid="d"*32
        request={"request_id":rid,"stage":"S2-TEST","fold":4}
        dispatch.validate_dispatch_binding(rid,request,c.unit_for(rid),"e"*32)
        for bad in [
            {"request_id":rid,"stage":"S2-TEST","fold":True},
            {"request_id":rid,"stage":"S2-PRED","fold":0},
            {"request_id":rid,"stage":"S2-SHIFT","fold":5},
        ]:
            with self.assertRaises(PermissionError):
                dispatch.validate_dispatch_binding(rid,bad,c.unit_for(rid),"e"*32)
        with self.assertRaises(PermissionError):
            dispatch.validate_dispatch_binding(rid,request,c.unit_for(rid),"bad")

    def test_command_is_exact_controller_execute(self):
        p={"python":"/pinned/python","controller":"/pinned/tools/s2_trusted_controller.py","control":"/fixed/control"}
        r={"stage":"S2-SHIFT","fold":2}
        self.assertEqual(dispatch.controller_command(p,r),[
            "/pinned/python","-B","/pinned/tools/s2_trusted_controller.py",
            "--control","/fixed/control","--stage","S2-SHIFT","execute","2"])

class CleanupTests(unittest.TestCase):
    def setUp(self):
        self.unit="fd001-v2-fold@"+"f"*32+".service"
        self.lease={"invocation_id":"a"*32}
        self.props={"Id":self.unit,"MainPID":"0","InvocationID":"a"*32,"Result":"timeout",
            "ActiveState":"failed","NRestarts":"0","RuntimeMaxUSec":"40min",
            "KillMode":"control-group","Restart":"no","SendSIGKILL":"yes","User":"iot"}

    def test_failed_unit_policy_accepts_timeout(self):
        cleanup.validate_failed_unit(self.props,self.unit,self.lease)

    def test_failed_unit_policy_rejects_mutations(self):
        for key,value in [("MainPID","123"),("ActiveState","active"),("NRestarts","1"),
            ("RuntimeMaxUSec","1h"),("KillMode","process"),("Restart","always"),
            ("SendSIGKILL","no"),("User","root"),("Result","success"),
            ("InvocationID","b"*32)]:
            p=dict(self.props);p[key]=value
            with self.subTest(key=key),self.assertRaises(PermissionError):
                cleanup.validate_failed_unit(p,self.unit,self.lease)


class PolicyTests(unittest.TestCase):
    def test_root_owned_policy_pins_every_helper_and_source(self):
        if os.geteuid()!=0: self.skipTest("requires root-owned policy fixture")
        import s2_watchdog_submit as submit
        with tempfile.TemporaryDirectory() as d:
            base=Path(d); code=base/"code"; src=code/"src"; tools=code/"tools"
            src.mkdir(parents=True);tools.mkdir()
            (src/"thesis_lab").mkdir()
            controller=tools/"s2_trusted_controller.py";controller.write_text("# pinned controller\n");controller.chmod(0o444)
            manifest=code/"source.sha256";manifest.write_text("test manifest\n");manifest.chmod(0o444)
            target=base/"python-real";target.write_text("not executed\n");target.chmod(0o755)
            venv=base/"venv";venv.mkdir();python=venv/"python";python.symlink_to(target)
            wrappers={"dispatcher":Path(dispatch.__file__),"cleanup":Path(cleanup.__file__),
                      "submitter":Path(submit.__file__),"common":Path(c.__file__)}
            value={"schema":"fd001-v2-watchdog-policy-v1","control":str(c.CONTROL),
                "controller":str(controller),"controller_sha256":hashlib.sha256(controller.read_bytes()).hexdigest(),
                "python":str(python),"python_target":str(target.resolve()),
                "python_sha256":hashlib.sha256(target.read_bytes()).hexdigest(),
                "source_root":str(src),"tools_root":str(tools),
                "source_manifest_sha256":hashlib.sha256(manifest.read_bytes()).hexdigest(),
                "lock_path":str(c.LOCK_PATH),"request_root":str(c.REQUEST_ROOT),
                "lease_root":str(c.LEASE_ROOT),"receipt_root":str(c.RECEIPT_ROOT),
                "timeout_seconds":2400}
            for k,p in wrappers.items():
                value[k]=str(p);value[k+"_sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
            policy=base/"policy.json";policy.write_text(json.dumps(value,sort_keys=True));policy.chmod(0o440);os.chown(policy,0,c.ROOT_GID)
            with patch.object(c,"POLICY_PATH",policy):
                loaded,_=c.load_policy()
                self.assertEqual(loaded["timeout_seconds"],2400)
                bad=dict(value);bad["timeout_seconds"]=1800
                policy.chmod(0o640);policy.write_text(json.dumps(bad,sort_keys=True));policy.chmod(0o440);os.chown(policy,0,c.ROOT_GID)
                with self.assertRaises(ValueError):c.load_policy()


class ControllerGuardTests(unittest.TestCase):
    def test_controller_guard_binds_parent_unit_and_inherited_lock(self):
        import ast, fcntl, types
        candidates=[Path(__file__).with_name("s2_trusted_controller.py")]
        if len(Path(__file__).parents)>3:
            candidates.append(Path(__file__).parents[3]/"tools"/"s2_trusted_controller.py")
        source=next((p for p in candidates if p.exists()),None)
        self.assertIsNotNone(source,"candidate controller source missing")
        tree=ast.parse(source.read_text())
        node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=="require_empirical_watchdog_lane")
        rid="9"*32;unit=f"fd001-v2-fold@{rid}.service";inv="8"*32;parent=321
        row=f"0::/system.slice/{unit}"
        props={"Id":unit,"MainPID":str(parent),"InvocationID":inv,"RuntimeMaxUSec":"40min",
               "KillMode":"control-group","Restart":"no","SendSIGKILL":"yes","User":"iot","ActiveState":"active"}
        with tempfile.TemporaryDirectory() as d:
            lock=Path(d)/"lane.lock";lock.touch();os.chown(lock,0,1000);lock.chmod(0o660)
            fd=os.open(lock,os.O_RDWR);os.set_inheritable(fd,True);fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
            try:
                env={"INVOCATION_ID":inv,"FD001_WATCHDOG_REQUEST_ID":rid,
                     "FD001_LANE_LOCK_FD":str(fd),"FD001_LANE_LOCK_PATH":"/run/lock/fd001-v2-protected-lane.lock"}
                fake_os=types.SimpleNamespace(getppid=lambda:parent,environ=env,geteuid=lambda:1000,
                    get_inheritable=os.get_inheritable,fstat=os.fstat,
                    stat=lambda p,follow_symlinks=False:os.fstat(fd))
                fake_subprocess=types.SimpleNamespace(run=lambda *a,**k:types.SimpleNamespace(
                    stdout="\n".join(k+"="+v for k,v in props.items())))
                ns={"Path":Path,"os":fake_os,"subprocess":fake_subprocess,"re":re,"stat":stat,"fcntl":fcntl}
                exec(compile(ast.Module(body=[node],type_ignores=[]),"guard","exec"),ns)
                with patch.object(Path,"read_text",return_value=row):
                    ns[node.name]()
                for key,bad in [("MainPID","999"),("RuntimeMaxUSec","1h"),("KillMode","process"),
                                ("Restart","always"),("SendSIGKILL","no"),("User","root"),("ActiveState","inactive")]:
                    original=props[key];props[key]=bad
                    with patch.object(Path,"read_text",return_value=row),self.assertRaises(PermissionError):
                        ns[node.name]()
                    props[key]=original
                with patch.object(Path,"read_text",return_value="0::/user.slice/session.scope"),self.assertRaises(PermissionError):
                    ns[node.name]()
            finally:
                os.close(fd)


class Round32RegressionTests(unittest.TestCase):
    def test_submitter_main_writes_request_consumable_by_dispatch_reader(self):
        from types import SimpleNamespace
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            policy_raw=b"round32-policy-fixture"
            with patch.object(submit.os,"geteuid",return_value=0), \
                 patch.object(submit.sys,"argv",["s2_watchdog_submit.py","S2-SHIFT","0"]), \
                 patch.object(submit,"load_policy",return_value=({},policy_raw)), \
                 patch.object(submit,"secure_dir"), \
                 patch.object(submit,"REQUEST_ROOT",root), \
                 patch.object(submit.os,"fchown"), \
                 patch.object(submit.subprocess,"run",return_value=SimpleNamespace(returncode=0,stderr="",stdout="")), \
                 patch.object(c,"REQUEST_ROOT",root), \
                 patch.object(c,"secure_read",side_effect=lambda path,*a,**k:Path(path).read_bytes()):
                self.assertEqual(submit.main(),0)
                files=list(root.glob("*.json"))
                self.assertEqual(len(files),1)
                request_id=files[0].stem
                request,raw=c.read_request(request_id,policy_raw)
                self.assertEqual(request["request_id"],request_id)
                self.assertEqual(request["stage"],"S2-SHIFT")
                self.assertEqual(request["fold"],0)
                self.assertTrue(raw.endswith(b"\\n"))
                self.assertFalse(raw.endswith(b"\\\\n"))

    def test_cleanup_receipt_hash_matches_exact_persisted_bytes(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"receipt.json"
            receipt={"schema":"fd001-v2-watchdog-cleanup-receipt-v1",
                     "request_id":"a"*32,"status":"CLEANED_OR_NO_GUEST"}
            c.state_write(path,receipt,create=True)
            persisted=path.read_bytes()
            lease={"cleanup_receipt_sha256":c.digest(c.state_bytes(receipt))}
            self.assertEqual(lease["cleanup_receipt_sha256"],c.digest(persisted))
            self.assertTrue(persisted.endswith(b"\\n"))
            self.assertFalse(persisted.endswith(b"\\\\n"))


if __name__=="__main__": unittest.main(verbosity=2)
