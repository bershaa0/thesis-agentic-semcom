import copy
import json
import unittest

from verify_evidence import (
    EvidenceError, load_evidence, json_lines, serialized_sha256, sha256,
    verify_deadline, verify_generic_jobs, verify_host_readback, verify_offline_attempts,
    verify_recovery, verify_staging, verify_staging_receipt,
)


class EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.docs, cls.captures = load_evidence()
        cls.readback = cls.captures["sentinelx-readback.json"]
        cls.notifications = cls.readback["notifications"]
        _, *rows = json_lines(cls.docs["staging_receipts"].decode())
        cls.deadline, cls.recovery, cls.cancel = (row["data"] for row in rows)
        cls.revision = {f"{kind}_sha256": sha256(cls.docs[f"staging_{kind}"])
                        for kind in ("program", "unit")}
        report = cls.docs["wrk02_upstream"].decode()
        cls.generic = json.loads(report.split("```json\n", 1)[1].split("\n```", 1)[0])

    def test_retained_evidence(self):
        verify_offline_attempts(self.readback)
        self.assertEqual(verify_host_readback(self.captures["host-readback.json"], self.docs, self.generic),
                         "rancher-server")
        self.assertEqual(verify_generic_jobs(self.notifications, self.generic), (2.745404, 6))
        self.assertEqual(verify_staging(self.docs, self.captures, self.notifications), 2_400_152_621)

    def test_receipt_digest_rejects_modified_bytes(self):
        data = copy.deepcopy(self.deadline)
        data["receipt"]["cleanup_finished"]["wall_ns"] += 1
        with self.assertRaisesRegex(EvidenceError, "receipt digest"):
            verify_staging_receipt(data, self.revision, "timeout", ("main", "child", "grandchild"))

    def test_process_record_from_another_invocation_is_rejected(self):
        data = copy.deepcopy(self.deadline)
        data["receipt"]["before"][1]["invocation_id"] = self.recovery["receipt"]["invocation_id"]
        data["receipt_sha256"] = serialized_sha256(data["receipt"])
        with self.assertRaisesRegex(EvidenceError, "process identity"):
            verify_staging_receipt(data, self.revision, "timeout", ("main", "child", "grandchild"))

    def test_pid_reuse_breaks_the_generic_readback_join(self):
        changed = copy.deepcopy(self.generic)
        changed["timeout_processes_after"]["processes"][0]["start_ticks"] += 1
        with self.assertRaisesRegex(EvidenceError, "PID/start-tick join"):
            verify_generic_jobs(self.notifications, changed)

    def test_using_submission_as_deadline_boundary_fails(self):
        data = copy.deepcopy(self.deadline)
        data["systemd"]["ActiveEnterTimestampMonotonic"] = str(data["request"]["submitted"]["monotonic_usec"])
        with self.assertRaisesRegex(EvidenceError, "deadline boundary"):
            verify_deadline(data, data["receipt"])

    def test_systemd_stop_success_cannot_turn_cancel_into_success(self):
        data = copy.deepcopy(self.cancel)
        data["receipt"]["status"] = "succeeded"
        data["receipt_sha256"] = serialized_sha256(data["receipt"])
        with self.assertRaisesRegex(EvidenceError, "terminal status"):
            verify_staging_receipt(data, self.revision, "cancelled", ("main", "child", "grandchild"))

    def test_recovery_before_cleanup_is_rejected(self):
        recovery = copy.deepcopy(self.recovery["receipt"])
        recovery["request"]["submitted"]["monotonic_usec"] = self.deadline["receipt"]["cleanup_started"][
            "monotonic_usec"
        ]
        with self.assertRaisesRegex(EvidenceError, "recovery must follow cleanup"):
            verify_recovery(self.deadline["receipt"], recovery)

    def test_offline_error_cannot_be_substituted_with_missing_unit(self):
        readback = copy.deepcopy(self.readback)
        attempt = next(row for row in readback["reads"] if row.get("path", "").endswith("fd001-v2-fold@.service"))
        attempt["result"]["error"] = "not_found"
        with self.assertRaisesRegex(EvidenceError, "recorded as inaccessible"):
            verify_offline_attempts(readback)

    def test_loaded_candidate_cannot_be_reported_absent(self):
        readback = copy.deepcopy(self.captures["host-readback.json"])
        results = readback["exec"]["production_properties"]["result"]
        results["output"] = results["output"].replace("LoadState=not-found", "LoadState=loaded", 1)
        with self.assertRaisesRegex(EvidenceError, "units are absent"):
            verify_host_readback(readback, self.docs, self.generic)


if __name__ == "__main__":
    unittest.main()
