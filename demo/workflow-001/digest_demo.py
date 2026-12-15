"""Verify the SHA-256 digest of a fixed synthetic input."""

import argparse
import hashlib
import hmac
import json

SYNTHETIC_INPUT = b"workflow-demo-001:synthetic"
EXPECTED_SHA256 = "f938520e52e7c9d710af7f4f14d4aff6aac692e03624561a607851f365aa6a02"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expected-sha256", default=EXPECTED_SHA256)
    args = parser.parse_args()
    digest = hashlib.sha256(SYNTHETIC_INPUT).hexdigest()
    verified = hmac.compare_digest(digest.encode("ascii"), args.expected_sha256.encode("utf-8"))
    print(json.dumps({"demo_id": "WORKFLOW_DEMO_001", "sha256": digest, "verified": verified},
                     sort_keys=True))
    return 0 if verified else 1


if __name__ == "__main__":
    raise SystemExit(main())
