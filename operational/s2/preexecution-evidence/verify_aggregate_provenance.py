#!/usr/bin/env python3
"""Reproduce the WRK-AGG evidence hashes and check a future aggregate offline."""

import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import subprocess
import sys

import derive_sizing as sizing


def canonical(value):
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False
    ).encode("utf-8")


def read_source(row, snapshot_dir):
    path = row["path"]
    if snapshot_dir is None:
        raw = subprocess.check_output(["git", "show", f"{row['commit']}:{path}"])
    else:
        raw = (snapshot_dir / Path(path).name).read_bytes()
    git_blob = sha1(f"blob {len(raw)}\0".encode("ascii") + raw).hexdigest()
    sizing.require(
        (len(raw), git_blob, sha256(raw).hexdigest())
        == (row["bytes"], row["git_blob"], row["sha256"]),
        f"source bytes or digest mismatch: {path}",
    )
    return raw


def load_pins(raw):
    sizing.require(sha256(raw).hexdigest() == sizing.PIN, "CDX source pin mismatch")
    pins = sizing.parse(raw)
    inventory = pins["candidate_sources"]
    sizing.require(
        sha256(canonical(inventory)).hexdigest() == pins["source_inventory_sha256"],
        "candidate inventory digest mismatch",
    )
    sizing.require(
        [fold["fold"] for fold in pins["frozen_folds"]] == list(range(5)),
        "wrong order in pinned fold commitments",
    )
    return pins


def audit_manifest(manifest, snapshot_dir=None):
    sizing.require(
        manifest["schema"] == "wrk-fd001-v2-aggregate-provenance-v1",
        "wrong evidence manifest schema",
    )
    sources = {row["name"]: read_source(row, snapshot_dir) for row in manifest["sources"]}
    sizing.require(len(sources) == len(manifest["sources"]), "duplicate source name")
    pins = load_pins(sources["pins"])
    partial = sizing.parse(sources["partial"])
    for field in ("candidate", "source_inventory_sha256"):
        expected = pins["integrated_candidate" if field == "candidate" else field]
        sizing.require(manifest[field] == partial[field] == expected, f"{field} mismatch")
    sizing.require(
        partial["status"] == "PARTIAL_NOT_STAGE0_INPUT"
        and partial["source_pins_blob"]
        == next(row["git_blob"] for row in manifest["sources"] if row["name"] == "pins"),
        "wrong partial record or source pin",
    )
    expected_models = []
    for fold, models in enumerate(pins["historical_models"]):
        sizes = {name: model["size"] for name, model in models.items()}
        expected_models.append(
            {"fold": fold, "model_bytes": sizes, "total_model_bytes": sum(sizes.values())}
        )
    sizing.require(
        partial["model_size_metadata"] == expected_models, "partial model-size metadata mismatch"
    )
    sizing.require(
        manifest["disposition"] == "BLOCKED" and manifest["authenticated_aggregate"] is None,
        "the historical audit records a missing authenticated aggregate",
    )
    return {
        "status": "SOURCE_HASHES_VERIFIED_AGGREGATE_MISSING",
        "sources_verified": len(sources),
        "candidate_inventory_entries": len(pins["candidate_sources"]),
        "source_inventory_sha256": pins["source_inventory_sha256"],
        "model_size_folds_verified": len(expected_models),
    }


def check_aggregate(raw, role, issuer_digest, reviewer_digest, pins):
    sizing.require(len(raw) <= 65536, "aggregate exceeds CDX size limit")
    actual = sha256(raw).hexdigest()
    for digest in (issuer_digest, reviewer_digest):
        sizing.require(
            re.fullmatch(r"[a-f0-9]{64}", digest) and digest == actual,
            "exact issuer and independently reproduced SHA-256 must both match",
        )
    metadata = sizing.parse(raw)
    sizing.require(type(metadata) is dict, "aggregate object required")
    sizing.require(raw == canonical(metadata), "aggregate is not canonical UTF-8 JSON")
    result = sizing.derive(pins, role, metadata)
    return {
        "status": "DIGEST_AND_CDX_CONTRACT_VERIFIED",
        "role": role,
        "folds": [fold["fold"] for fold in result["folds"]],
        "input_sha256": actual,
        "stage0_ready": result["stage0_ready"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    audit = commands.add_parser("audit", help="reproduce the committed blocked evidence package")
    audit.add_argument("manifest", type=Path)
    audit.add_argument("--snapshot-dir", type=Path, help="byte-exact source files by basename")
    check = commands.add_parser("check", help="check a future issuer/reviewer-verified CDX input")
    check.add_argument("aggregate", type=Path)
    check.add_argument("--role", choices=sizing.ROLES, required=True)
    check.add_argument("--issuer-sha256", required=True, help="digest from the authenticated issuer record")
    check.add_argument("--reviewer-sha256", required=True, help="digest independently supplied by the reviewer")
    args = parser.parse_args()
    try:
        if args.command == "audit":
            result = audit_manifest(sizing.parse(args.manifest.read_bytes()), args.snapshot_dir)
        else:
            pins = load_pins(Path(__file__).with_name("source-pins.json").read_bytes())
            with args.aggregate.open("rb") as stream:
                raw = stream.read(65537)
            result = check_aggregate(raw, args.role, args.issuer_sha256, args.reviewer_sha256, pins)
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as exc:
        print(f"REJECTED: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
