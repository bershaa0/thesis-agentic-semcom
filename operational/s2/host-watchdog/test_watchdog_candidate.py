import hashlib, json, os, re, stat, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import s2_watchdog_common as c
import s2_watchdog_dispatch as dispatch
import s2_watchdog_cleanup as cleanup

class CommonTests(unittest.TestCase):
    def test_duplicate_json_rejected(self):
        with self.assertRaises(ValueError): c.parse('{"a":1,"a":2}')

    def test_exact_unit_name(self):
        rid="a"*32
        self.assertEqual(c.unit_for(rid),f"fd001-v2-fold@{rid}.service")
        self.assertIsNotNone(re.fullmatch(r"fd001-v2-fold@[0-9a-f]{32}\.service",c.unit_for(rid)))
        with self.assertRaises(ValueError): dispatch.validate_dispatch_binding(rid,{"request_id":rid,"stage":"S2-SHIFT","fold":0},"fd001-v2-fold@"+rid+"x.service","b"*32)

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

if __name__=="__main__": unittest.main(verbosity=2)
