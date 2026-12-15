import subprocess
import sys
import unittest
from pathlib import Path


class DigestDemoTests(unittest.TestCase):
    def check_run(self, expected_status, verified, *args):
        script = Path(__file__).with_name("digest_demo.py")
        run = subprocess.run([sys.executable, "-B", str(script), *args],
                             capture_output=True, text=True, timeout=5)
        self.assertEqual(run.returncode, expected_status)
        self.assertEqual(run.stderr, "")
        expected = (
            '{"demo_id": "WORKFLOW_DEMO_001", '
            '"sha256": "f938520e52e7c9d710af7f4f14d4aff6aac692e03624561a607851f365aa6a02", '
            '"verified": ' + verified + '}\n'
        )
        self.assertEqual(run.stdout, expected)

    def test_pinned_digest(self):
        self.check_run(0, "true")

    def test_incorrect_digest(self):
        self.check_run(1, "false", "--expected-sha256", "0" * 64)
