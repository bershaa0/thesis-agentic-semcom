"""Generated worker entrypoint checks with small fake output and no stage operations."""

from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import run_s2_trusted as worker


class OutputCapacityTests(unittest.TestCase):
    def run_fixture(self, path, mode, size, limit, error=None):
        stage = "generated-output-probe"
        request = SimpleNamespace(mode=mode, stage=stage, code="fake", runtime="fake")
        release = SimpleNamespace(request=request)
        consumed = object()
        snapshot = Mock(return_value={})
        files = {"science.json": b"x" * size}
        telemetry = {"fixture": True}
        plan = SimpleNamespace(verify=Mock())
        with patch.multiple(
            worker, V2_RAW_OUTPUT_BYTES=limit, EmpiricalRequest=SimpleNamespace,
            Release=SimpleNamespace(from_mapping=lambda _: release),
            Consumed=SimpleNamespace(from_mapping=lambda _: consumed, for_release=lambda _: consumed),
            ProtectedPlan=SimpleNamespace(from_bytes=lambda _: plan), PROTECTED_STAGES={stage: None},
            worker_snapshot=snapshot, regular_file=lambda *args: b"{}", inventory=Mock(),
            protected_payload=lambda *args: (None, None), protected_outputs=lambda *args: files,
            worker_record=lambda *args: telemetry,
        ):
            if error is None:
                worker.work(path, path, None, "fake", "fake")
            else:
                with self.assertRaisesRegex(ValueError, error):
                    worker.work(path, path, None, "fake", "fake")
        return snapshot.call_count, files, worker.canonical(telemetry)

    def test_science_at_ceiling_is_stopped_before_any_write(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work)
            snapshots, _, _ = self.run_fixture(path, worker.EMPIRICAL_PROTECTED, 64, 64,
                                               "no room for worker telemetry")
            self.assertEqual(list(path.iterdir()), [])
            self.assertEqual(snapshots, 1)
        self.assertEqual(worker.V2_RAW_OUTPUT_BYTES, 32 * 2**30)

    def test_exact_combined_ceiling_preserves_old_bytes_and_sidecar_overage_stops(self):
        telemetry_bytes = len(worker.canonical({"fixture": True}))
        for extra in (0, 1):
            with self.subTest(extra=extra), tempfile.TemporaryDirectory() as work:
                path = Path(work)
                snapshots, files, telemetry = self.run_fixture(
                    path, worker.EMPIRICAL_PROTECTED, 64 - telemetry_bytes + extra, 64,
                    "worker telemetry exceed raw capacity" if extra else None,
                )
                self.assertEqual((path/"science.json").read_bytes(), files["science.json"])
                self.assertEqual(snapshots, 2)
                if extra:
                    self.assertFalse((path/worker.SIDECAR).exists())
                else:
                    self.assertEqual((path/worker.SIDECAR).read_bytes(), telemetry)

    def test_generated_path_does_not_apply_empirical_ceiling(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work)
            _, files, telemetry = self.run_fixture(path, "generated-protected", 128, 1)
            self.assertEqual((path/"science.json").read_bytes(), files["science.json"])
            self.assertEqual((path/worker.SIDECAR).read_bytes(), telemetry)


if __name__ == "__main__":
    unittest.main()
