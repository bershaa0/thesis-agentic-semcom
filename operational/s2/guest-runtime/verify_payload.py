#!/usr/bin/env python3
"""Verify the exact staged FD001 payload before any detached-image application."""
import argparse
import json
import os
from pathlib import Path
import stat

from prepare import digest, require


def verify(root, expected):
    manifest = root / "payload.json"
    require(manifest.is_file() and not manifest.is_symlink() and digest(manifest) == expected,
            "payload manifest digest mismatch")
    entries = json.loads(manifest.read_bytes())
    indexed = {entry["path"]: entry for entry in entries}
    require(len(indexed) == len(entries), "duplicate payload paths")
    actual_paths = {path.relative_to(root).as_posix() for path in root.rglob("*")}
    require(actual_paths == set(indexed) | {"payload.json"} and "payload.json" not in indexed,
            "unexpected payload inventory")
    for name, entry in indexed.items():
        path = root / name
        info = path.lstat()
        fields = {"path", "mode"}
        require(f"{stat.S_IMODE(info.st_mode):04o}" == entry["mode"], f"changed permissions: {name}")
        if path.is_symlink():
            require(set(entry) == fields | {"link"} and os.readlink(path) == entry["link"]
                    and path.resolve().is_relative_to(root), f"changed link: {name}")
        elif path.is_file():
            require(set(entry) == fields | {"sha256"} and digest(path) == entry["sha256"],
                    f"changed file: {name}")
        else:
            require(path.is_dir() and set(entry) == fields, f"foreign payload entry: {name}")
    return len(entries)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("payload", type=Path)
    cli.add_argument("manifest_sha256")
    args = cli.parse_args()
    count = verify(args.payload.resolve(), args.manifest_sha256)
    print(json.dumps({"payload_entries_verified": count, "payload_sha256": args.manifest_sha256}, sort_keys=True))
