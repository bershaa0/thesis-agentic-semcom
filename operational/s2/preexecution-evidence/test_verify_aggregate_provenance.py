from hashlib import sha256
import unittest

import test_derive_sizing as cdx
import verify_aggregate_provenance as verifier


class VerifyAggregateTests(unittest.TestCase):
    def check_bytes(self, raw, role="shift"):
        digest = sha256(raw).hexdigest()
        return verifier.check_aggregate(raw, role, digest, digest, cdx.PINS)

    def test_existing_cdx_fixtures_remain_conditional(self):
        for role in ("shift", "test"):
            with self.subTest(role=role):
                result = self.check_bytes(verifier.canonical(cdx.fixture(role)), role)
                self.assertEqual(result["folds"], [0, 1, 2, 3, 4])
                self.assertFalse(result["stage0_ready"])

    def test_wrong_issuer_or_reviewer_hash(self):
        raw = verifier.canonical(cdx.fixture("shift"))
        digest = sha256(raw).hexdigest()
        wrong = sha256(raw + b"\n").hexdigest()
        for issuer, reviewer in ((wrong, digest), (digest, wrong)):
            with self.subTest(issuer=issuer), self.assertRaisesRegex(ValueError, "SHA-256"):
                verifier.check_aggregate(raw, "shift", issuer, reviewer, cdx.PINS)

    def test_noncanonical_bytes(self):
        raw = verifier.canonical(cdx.fixture("shift")) + b"\n"
        with self.assertRaisesRegex(ValueError, "canonical"):
            self.check_bytes(raw)

    def test_duplicate_key(self):
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            self.check_bytes(b'{"schema":"one","schema":"two"}')

    def test_null_is_not_a_valid_aggregate(self):
        with self.assertRaisesRegex(ValueError, "object required"):
            self.check_bytes(b"null")

    def test_missing_and_reordered_folds(self):
        record = cdx.fixture("shift")
        record["folds"].reverse()
        with self.assertRaisesRegex(ValueError, "fold order"):
            self.check_bytes(verifier.canonical(record))
        record["folds"].pop()
        with self.assertRaisesRegex(ValueError, "five folds"):
            self.check_bytes(verifier.canonical(record))

    def test_role_and_source_binding(self):
        record = cdx.fixture("test")
        with self.assertRaisesRegex(ValueError, "role"):
            self.check_bytes(verifier.canonical(record))
        record["source_inventory_sha256"] = sha256(b"wrong inventory").hexdigest()
        with self.assertRaisesRegex(ValueError, "source inventory"):
            self.check_bytes(verifier.canonical(record), "test")


if __name__ == "__main__":
    unittest.main()
