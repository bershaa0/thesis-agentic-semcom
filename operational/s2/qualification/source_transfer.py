#!/usr/bin/env python3
"""Export a selective Git proof and verify it before materializing source files."""
import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

PREFIXES = ("src/thesis_lab/", "tests/", "tools/", "operational/s2/",
            "operational/s1/architecture_c/", "configs/")
EXACT = {"pyproject.toml", "handoffs/CDX_phase_2_correction_constraints.txt"}
COMMIT = re.compile(r"[0-9a-f]{40}")


def allowed(name):
    path = PurePosixPath(name)
    if path.as_posix() != name or path.is_absolute() or ".." in path.parts:
        return False
    if name.startswith("operational/s2/guest-runtime/") and path.suffix in {
        ".lock", ".fragment", ".conf", ".disabled",
    }:
        return True
    return name in EXACT or (name.startswith(PREFIXES) and path.suffix in {
        ".py", ".json", ".sh", ".toml", ".service", ".xml", ".md", ".tmpfiles",
    })


def git(where, *args, data=None):
    return subprocess.run(["git", "-C", str(where), *args], input=data, capture_output=True, check=True).stdout


def listing(root, commit):
    records = git(root, "ls-tree", "-rz", commit, "--", *PREFIXES, *sorted(EXACT)).split(b"\0")
    for record in filter(None, records):
        info, path = record.decode().split("\t", 1)
        mode, kind, oid = info.split()
        if allowed(path):
            if mode not in {"100644", "100755"} or kind != "blob":
                raise ValueError(f"unsafe source member: {path}")
            yield path, oid


def create(root, commit, archive):
    if git(root, "rev-parse", f"{commit}^{{commit}}").decode().strip() != commit:
        raise ValueError("commit identity mismatch")
    members = {}
    objects = {commit, git(root, "rev-parse", f"{commit}^{{tree}}").decode().strip()}
    for name, blob in listing(root, commit):
        raw = git(root, "cat-file", "blob", blob)
        members[name] = {"git_blob": blob, "sha256": sha256(raw).hexdigest(), "size": len(raw)}
        objects.add(blob)
        for ancestor in PurePosixPath(name).parents:
            if ancestor != PurePosixPath("."):
                objects.add(git(root, "rev-parse", f"{commit}:{ancestor}").decode().strip())
    pack = git(root, "pack-objects", "--stdout", "--window=0", data=("\n".join(sorted(objects))+"\n").encode())
    manifest = json.dumps({"commit": commit, "members": members}, sort_keys=True, indent=2).encode()+b"\n"
    with ZipFile(archive, "x", ZIP_DEFLATED) as output:
        for name, payload in (("transfer.json", manifest), ("source.pack", pack)):
            from zipfile import ZipInfo
            output.writestr(ZipInfo(name), payload, compress_type=ZIP_DEFLATED)
    return {"commit": commit, "archive_sha256": sha256(archive.read_bytes()).hexdigest(),
            "transfer_manifest_sha256": sha256(manifest).hexdigest(), "members": len(members)}


def verify(archive, commit, expected_sha, dest):
    if sha256(archive.read_bytes()).hexdigest() != expected_sha:
        raise ValueError("transfer archive digest mismatch")
    if dest.exists():
        raise ValueError("expected an unused destination")
    with ZipFile(archive) as source, TemporaryDirectory() as work:
        if sorted(source.namelist()) != ["source.pack", "transfer.json"]:
            raise ValueError("unexpected transfer archive members")
        metadata = source.read("transfer.json")
        manifest = json.loads(metadata)
        if manifest["commit"] != commit or not manifest["members"]:
            raise ValueError("wrong commit or empty source")
        git(work, "init", "-q")
        git(work, "index-pack", "--stdin", data=source.read("source.pack"))
        commit_raw = git(work, "cat-file", "commit", commit)
        if git(work, "hash-object", "-t", "commit", "--stdin", data=commit_raw).decode().strip() != commit:
            raise ValueError("Git commit object does not match the authorized identity")
        verified = {}
        for name, info in manifest["members"].items():
            if not allowed(name):
                raise ValueError("unexpected member path")
            oid = git(work, "rev-parse", f"{commit}:{name}").decode().strip()
            raw = git(work, "cat-file", "blob", oid)
            if info != {"git_blob": oid, "sha256": sha256(raw).hexdigest(), "size": len(raw)}:
                raise ValueError(f"verified Git member digest differs: {name}")
            verified[name] = raw
    dest.mkdir()
    for name, raw in verified.items():
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
    return {"commit": commit, "archive_sha256": expected_sha,
            "transfer_manifest_sha256": sha256(metadata).hexdigest(), "members": len(verified)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("create", "verify"))
    parser.add_argument("commit")
    parser.add_argument("archive", type=Path)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--sha256")
    parser.add_argument("--dest", type=Path)
    args = parser.parse_args()
    if not COMMIT.fullmatch(args.commit):
        parser.error("an exact commit ID is required")
    if args.action == "create":
        result = create(args.root, args.commit, args.archive)
    else:
        if args.sha256 is None or args.dest is None:
            parser.error("verification needs --sha256 and --dest")
        result = verify(args.archive, args.commit, args.sha256, args.dest)
    print(json.dumps(result, sort_keys=True))
