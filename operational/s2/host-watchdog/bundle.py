#!/usr/bin/env python3
"""Verify the candidate or install and roll back inert files in a scoped root."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import stat

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
PREFIX = Path("opt/fd001-v2-watchdog")
ETC = Path("etc/fd001-v2-watchdog")
STATE = Path("var/lib/fd001-v2-watchdog")
UNITDIR = Path("etc/systemd/system")
UNITS = ("fd001-v2-fold@.service", "fd001-v2-cleanup@.service")
MARKER = PREFIX / "installation.json"
PINNED = "70b0470460ea15b26091abb35d7c40b01662c2c6"
MEMBERS = {
    "dispatcher": "s2_watchdog_dispatch.py", "cleanup": "s2_watchdog_cleanup.py",
    "submitter": "s2_watchdog_submit.py", "common": "s2_watchdog_common.py",
}
FILES = {
    **{f"tools/{name}": PREFIX / name for name in (*MEMBERS.values(), "s2_resource_admission.py")},
    "operational/s2/resource-admission/policy.json": PREFIX / "resource-policy.json",
    **{f"operational/s2/guest-runtime/{name}": PREFIX / "guest-profile" / name
       for name in ("build-inputs.json", "dependencies.json", "fstab.fragment", "layout.json",
                    "requirements.lock", "wheels.json")},
    "operational/s2/preexecution-evidence/validate.py": PREFIX / "resource_calculator.py",
    "operational/s2/resource-admission/fold-proof.schema.json": PREFIX / "fold-proof.schema.json",
    **{f"operational/s2/host-watchdog/{name}": PREFIX / "units" / name
       for name in (*UNITS, "fd001-v2-watchdog.tmpfiles")},

}
SHARED = {name: PREFIX / "code" / name for name in (
    "pyproject.toml", "configs/s1_prospective_settings.json", "configs/s2_prospective_settings.json",
    "handoffs/CDX_phase_2_correction_constraints.txt", "tools/run_s1_pilot.py",
    "tools/run_s1_trusted.py", "tools/s1_controller.py", "tools/s1_trusted_controller.py",
    "tools/run_s2_trusted.py", "tools/s2_trusted_controller.py",
    *(f"operational/s1/architecture_c/{name}" for name in
      ("README.md", "build_guest_base.sh", "domain.xml", "s1-trusted.service")),
    *(f"operational/s2/architecture_c/{name}" for name in ("README.md", "build_guest_base.sh", "s2-trusted.service")),
    *(str(path.relative_to(REPO)) for path in sorted((REPO / "src/thesis_lab").glob("*.py"))),
)}
CONFIG = {
    PREFIX: (0, 0, 0o755), ETC: (0, 1000, 0o750), ETC / "resource-proofs": (0, 1000, 0o750),
    STATE: (0, 1000, 0o750), STATE / "leases": (1000, 1000, 0o700),
    STATE / "receipts": (1000, 1000, 0o700),
    Path("var/lib/fd001-v2-watchdog-requests"): (0, 1000, 0o750),
}
HEX = re.compile(r"(?!0{64})[0-9a-f]{64}")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def pin(data):
    from hashlib import sha1

    return {"size": len(data), "sha256": digest(data),
            "git_blob": sha1(f"blob {len(data)}\0".encode() + data).hexdigest()}


def emit_source_manifest():
    require(len(SHARED) == 45, "unexpected size of controller source export")
    inputs = {path: {**pin((REPO / path).read_bytes()), "destination": dest.as_posix()}
              for path, dest in sorted({**FILES, **SHARED}.items())}
    admin = {name: pin((HERE / name).read_bytes()) for name in (
        "bundle.py", "prepare_runtime.py", "rollback.sh", "runtime-prerequisites.json")}
    recipe = HERE.parent / "guest-runtime"
    guest_recipe_paths = [recipe / name for name in ("README.md", "prepare.py", "storage.py", "verify_payload.py")]
    guest_recipe_paths.extend(path for path in (recipe / "rootfs").rglob("*") if path.is_file())
    guest_recipe = {path.relative_to(REPO).as_posix(): pin(path.read_bytes())
                    for path in sorted(guest_recipe_paths)}
    return {"schema": "fd001-v2-bundle-source-v1", "watchdog_base": PINNED, "members": inputs,
            "admin": admin, "guest_recipe": guest_recipe,
            "controller_source_manifest_sha256": digest(controller_manifest(inputs))}


def controller_manifest(inputs):
    return "".join(f"{inputs[path]['sha256']}  {path}\n" for path in sorted(SHARED)).encode()


def verify_source():
    bound = json.loads((HERE / "source-manifest.json").read_bytes())
    require(bound == emit_source_manifest(), "source manifest does not match the bundle")
    return bound


def strict_units(root):
    required = {
        UNITS[0]: {"Type": "exec", "User": "iot", "Group": "iot", "Slice": "system.slice",
                   "RuntimeMaxSec": "40min", "TimeoutStopSec": "15s", "KillMode": "control-group",
                   "SendSIGKILL": "yes", "Restart": "no", "OnFailure": "fd001-v2-cleanup@%i.service",
                   "ExecStart": "/usr/bin/python3 -B /opt/fd001-v2-watchdog/s2_watchdog_dispatch.py --request-id %i"},
        UNITS[1]: {"Type": "oneshot", "User": "iot", "Group": "iot", "Slice": "system.slice",
                   "TimeoutStartSec": "120s", "TimeoutStopSec": "10s", "KillMode": "control-group",
                   "SendSIGKILL": "yes", "Restart": "no", "After": "fd001-v2-fold@%i.service",
                   "ExecStart": "/usr/bin/python3 -B /opt/fd001-v2-watchdog/s2_watchdog_cleanup.py --request-id %i"},
    }
    for name in UNITS:
        text = (root / name).read_text()
        lines = [line.split("=", 1) for line in text.splitlines() if "=" in line]
        props = dict(lines)
        require(len(lines) == len(props) and "[Install]" not in text, "unexpected unit override or enablement")
        common = {"MemoryMax": "5G", "CPUQuota": "400%", "OOMPolicy": "kill"}
        for key, value in {**required[name], **common}.items():
            require(props.get(key) == value, f"{name}: mismatched {key}")


def safe_path(root, relative):
    require(not relative.is_absolute() and ".." not in relative.parts, "path escaped target")
    dest = root / relative
    require(dest.parent.resolve() == dest.parent, "target parent contains a symlink")
    return dest


def install_file(path, data, mode, owner=(0, 0)):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW, mode)
    with os.fdopen(fd, "wb") as target:
        os.fchown(target.fileno(), *owner)
        os.fchmod(target.fileno(), mode)
        target.write(data)
        target.flush()
        os.fsync(target.fileno())


def ownership(path):
    item = path.lstat()
    return item.st_uid, item.st_gid, stat.S_IMODE(item.st_mode)


def approvals(path, expected, source):
    require(path is not None and expected is not None, "exact accepted prerequisites required")
    require(path.is_file() and path.resolve() == path and path.stat().st_uid == 0
            and not path.stat().st_mode & 0o022, "approval record must be immutable to the operator")
    raw = path.read_bytes()
    require(digest(raw) == expected, "prerequisite digest mismatch")
    data = json.loads(raw)
    template = json.loads((HERE / "runtime-prerequisites.json").read_bytes())
    require(set(data) == set(template) and data["schema"] == template["schema"]
            and data["status"] == "ACCEPTED" and data["intended_host"] == template["intended_host"],
            "approval fields or status mismatch")
    for key in template:
        if key.endswith("_sha256"):
            require(type(data[key]) is str and HEX.fullmatch(data[key]), f"unresolved {key}")
        elif template[key] is None:
            require(type(data[key]) is str and data[key].strip(), f"unresolved {key}")
    require(data["bundle_source_manifest_sha256"] == digest((HERE / "source-manifest.json").read_bytes()),
            "approved complete bundle source manifest differs")
    require(data["controller_source_manifest_sha256"] == source["controller_source_manifest_sha256"],
            "approved controller source differs from bundle")
    profile = json.loads((HERE.parent / "guest-runtime/build-inputs.json").read_bytes())
    require((data["python_version"], data["python_sha256"], data["requirements_sha256"],
             data["dependency_inventory_sha256"]) ==
            (profile["cpython"]["version"], profile["cpython"]["executable_sha256"],
             profile["wheel_lock_sha256"], profile["dependency_inventory_sha256"]),
            "approved host controller runtime differs from FD001 candidate")
    return data


def watchdog_policy(data, source):
    members = source["members"]
    opt = "/" + PREFIX.as_posix()
    return {
        "schema": "fd001-v2-watchdog-policy-v1", "control": "/home/iot/thesis-s2-c-protected-v2",
        "controller": opt + "/code/tools/s2_trusted_controller.py",
        "controller_sha256": members["tools/s2_trusted_controller.py"]["sha256"],
        "source_root": opt + "/code/src", "tools_root": opt + "/code/tools",
        "source_manifest_sha256": source["controller_source_manifest_sha256"],
        "python": opt + "/venv/bin/python", "python_target": data["python_target"],
        "python_sha256": data["python_sha256"], "timeout_seconds": 2400,
        "lock_path": "/run/lock/fd001-v2-protected-lane.lock",
        "request_root": "/var/lib/fd001-v2-watchdog-requests",
        "lease_root": "/" + (STATE / "leases").as_posix(), "receipt_root": "/" + (STATE / "receipts").as_posix(),
        **{kind: opt + "/" + name for kind, name in MEMBERS.items()},
        **{f"{kind}_sha256": members[f"tools/{name}"]["sha256"] for kind, name in MEMBERS.items()},
    }


def check_installed(root, source, *, mock_root):
    for name, spec in source["members"].items():
        path = safe_path(root, Path(spec["destination"]))
        require(path.is_file() and not path.is_symlink() and ownership(path) == (0, 0, 0o444)
                and pin(path.read_bytes()) == {key: spec[key] for key in ("size", "sha256", "git_blob")},
                f"changed installed member {name}")
    manifest = root / PREFIX / "code/source.sha256"
    require(ownership(manifest) == (0, 0, 0o444) and manifest.read_bytes() == controller_manifest(source["members"]),
            "installed controller manifest mismatch")
    require(ownership(root / MARKER) == (0, 0, 0o444), "invalid installation marker")
    for relative, expected in CONFIG.items():
        path = safe_path(root, relative)
        require(path.is_dir() and not path.is_symlink() and ownership(path) == expected,
                f"unsafe directory {relative}")
    for name in UNITS:
        path = safe_path(root, UNITDIR / name)
        require(path.is_symlink() and os.readlink(path) == "/dev/null", f"missing runtime mask for {name}")
    strict_units(root / PREFIX / "units")
    if not mock_root:
        require(not (root / ETC / "policy.json").exists(), "unexpected startable watchdog policy")


def install(root, source, *, mock_root, approval=None):
    require(os.geteuid() == 0 and root.is_dir() and root.resolve() == root, "root and canonical target required")
    if not mock_root:
        require(approval is not None and os.uname().nodename == approval["intended_host"], "wrong approved host")
        require(digest(Path("/etc/machine-id").read_bytes()) == approval["host_identity_sha256"],
                "approved host identity differs")
    reserved = (PREFIX, ETC, STATE, Path("var/lib/fd001-v2-watchdog-requests"),
                *(UNITDIR / name for name in UNITS))
    require(all(not os.path.lexists(safe_path(root, path)) for path in reserved), "existing deployment paths")
    if not mock_root:
        for directory in (Path("/etc/systemd/system"), Path("/run/systemd/system"), Path("/usr/lib/systemd/system")):
            require(not any(directory.glob("fd001-v2-fold@*")) and not any(directory.glob("fd001-v2-cleanup@*")),
                    "existing systemd unit or override")
    created = []
    try:
        # Keep reviewed templates out of the systemd unit search path. Masks are an extra guard.
        unitdir = safe_path(root, UNITDIR)
        unitdir.mkdir(parents=True, exist_ok=True)
        for name in UNITS:
            path = unitdir / name
            path.symlink_to("/dev/null")
            created.append(path)
        for rel, (uid, gid, mode) in CONFIG.items():
            path = safe_path(root, rel)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.mkdir(mode=mode)
            created.append(path)
            os.chown(path, uid, gid)
            path.chmod(mode)
        for name, spec in source["members"].items():
            target = safe_path(root, Path(spec["destination"]))
            target.parent.mkdir(parents=True, exist_ok=True)
            install_file(target, (REPO / name).read_bytes(), 0o444)
        install_file(root / PREFIX / "code/source.sha256", controller_manifest(source["members"]), 0o444)
        if approval is not None:
            policy = encode(watchdog_policy(approval, source))
            require(digest(policy) == approval["watchdog_policy_sha256"], "approved watchdog policy digest mismatch")
            install_file(root / ETC / "policy.json.disabled", policy, 0o440, (0, 1000))
        install_file(root / MARKER, encode({"mode": "masked", "mock_root": mock_root}), 0o444)
        check_installed(root, source, mock_root=mock_root)
    except BaseException:
        for path in reversed(created):
            if path.is_symlink():
                path.unlink()
            elif path.exists():
                shutil.rmtree(path)
        raise


def rollback(root, source, *, mock_root):
    require(os.geteuid() == 0, "root required")
    check_installed(root, source, mock_root=mock_root)
    for rel in (STATE / "leases", STATE / "receipts", Path("var/lib/fd001-v2-watchdog-requests"),
                ETC / "resource-proofs"):
        require(not any((root / rel).iterdir()), "preserve durable state and resolve with the operator")
    expected = {root / Path(spec["destination"]) for spec in source["members"].values()}
    expected.update({root / MARKER, root / PREFIX / "code/source.sha256"})
    installed = {path for path in (root / PREFIX).rglob("*") if not path.is_dir() or path.is_symlink()}
    require(installed == expected and not (root / PREFIX / "venv").exists(),
            "foreign file or runtime present; preserve for reviewed rollback")
    require({path.name for path in (root / ETC).iterdir()} <= {"resource-proofs", "policy.json.disabled"}
            and {path.name for path in (root / STATE).iterdir()} == {"leases", "receipts"},
            "foreign state or config present; preserve for reviewed rollback")
    for path in (PREFIX, ETC, STATE, Path("var/lib/fd001-v2-watchdog-requests")):
        shutil.rmtree(root / path)
    for name in UNITS:
        (root / UNITDIR / name).unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("source-manifest", "dry-run", "install-disabled", "verify", "rollback",
                                           "render-policy"))
    parser.add_argument("--root", type=Path)
    parser.add_argument("--approvals", type=Path)
    parser.add_argument("--approved-sha256")
    args = parser.parse_args()
    if args.action == "source-manifest":
        print(encode(emit_source_manifest()).decode(), end="")
        return
    source = verify_source()
    strict_units(HERE)
    if args.action == "dry-run":
        print(encode({"deployment": "disabled", "source_manifest_verified": True,
                      "controller_export_members": len(SHARED), "units": list(UNITS),
                      "prerequisites": json.loads((HERE / "runtime-prerequisites.json").read_bytes())}).decode(), end="")
        return
    if args.action == "render-policy":
        data = approvals(args.approvals, args.approved_sha256, source)
        print(encode(watchdog_policy(data, source)).decode(), end="")
        return
    require(args.root is not None and args.root.is_absolute(), "an explicit absolute target root is required")
    root = args.root
    mock_root = root != Path("/")
    require(root.resolve() == root, "canonical target root required")
    if args.action == "install-disabled":
        approval = None if mock_root else approvals(args.approvals, args.approved_sha256, source)
        install(root, source, mock_root=mock_root, approval=approval)
    elif args.action == "verify":
        check_installed(root, source, mock_root=mock_root)
    else:
        rollback(root, source, mock_root=mock_root)
    print(f"{args.action}: PASS ({root})")


if __name__ == "__main__":
    main()
