"""Fixed noninteractive Architecture C guest entrypoint."""

from importlib.metadata import distributions
import os
from pathlib import Path
import platform
import runpy
from thesis_lab.s1_scope import PilotConfig, SETTINGS_HASH, load_schedule, parse, regular_file, sha
from thesis_lab.s1_trusted import (
    Consumed, TrustedRelease, TrustedReserve, exact_fields, run_trusted_pilot,
    sync_directory, write_private,
)

INPUT = Path("/run/s1/input")
OUTPUT = Path("/run/s1/output")
INSTALL = Path("/opt/s1")
WHEEL_BUNDLE = "8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105"


def dependency_inventory():
    from thesis_lab.s1_scope import canonical
    return canonical(sorted((d.metadata["Name"].casefold(), d.version) for d in distributions()))


def guest_runtime(raw):
    local = exact_fields(parse(raw), "schema code settings python dependencies wheels uid gid os mounts")
    if ((local["schema"], local["python"], local["settings"], local["wheels"], local["os"]) !=
            ("s1-c-runtime-v1", "3.13.5", SETTINGS_HASH, WHEEL_BUNDLE, "ubuntu-24.04-amd64")
            or local["mounts"] != "fixed-iso9660-ro-ext4-rw"
            or any(type(local[key]) is not int or local[key] <= 0 for key in ("uid", "gid"))):
        raise PermissionError("guest runtime is outside the pinned Architecture C contract")
    return local


def verify_code(root, manifest):
    source = Path(root).resolve()
    seen = set()
    for line in manifest.decode("utf-8").splitlines():
        digest, name = line.split("  ", 1)
        path = source / name
        if (path.resolve() != path or source not in path.parents or path in seen
                or sha(regular_file(path.parent, path.name)) != digest):
            raise PermissionError("code file differs from pinned manifest")
        seen.add(path)


def verify_runtime(local, source, code_manifest):
    import thesis_lab

    source = Path(source).resolve()
    if (platform.python_version() != local["python"] or sha(dependency_inventory()) != local["dependencies"]
            or sha(code_manifest) != local["code"]
            or not Path(thesis_lab.__file__).resolve().is_relative_to(source / "src")):
        raise PermissionError("active interpreter, code or installed dependency identity differs")
    verify_code(source, code_manifest)


def main():
    if os.getuid() == 0:
        raise PermissionError("guest worker must be nonroot")
    runpy.run_path(str(Path(__file__).with_name("run_s1_pilot.py")))["verify_mounts"]()
    raw = regular_file(INSTALL, "runtime.json")
    local = guest_runtime(raw)
    code_manifest = regular_file(INSTALL, "source.sha256")
    if (os.getuid(), os.getgid()) != (local["uid"], local["gid"]):
        raise PermissionError("worker identity differs from the approved runtime")
    verify_runtime(local, INSTALL / "source", code_manifest)
    if {entry.name for entry in INPUT.iterdir()} != {"release.json", "consumed.json", "schedule.json", "package"}:
        raise PermissionError("unexpected worker input inventory")
    release = TrustedRelease.from_mapping(parse(regular_file(INPUT, "release.json")))
    consumed = Consumed.from_mapping(parse(regular_file(INPUT, "consumed.json")))
    consumed.verify_release(release)
    if {entry.name for entry in OUTPUT.iterdir()} - {"lost+found"}:
        raise PermissionError("output must be fresh")
    config = PilotConfig(consumed.request.mode, local["code"], sha(raw),
                         regular_file(INSTALL / "source/configs", "s1_prospective_settings.json"))
    schedule = load_schedule(config, regular_file(INPUT, "schedule.json"))
    reserve = TrustedReserve.open(INPUT / "package", config, schedule, consumed)
    result = run_trusted_pilot(config, schedule, reserve, consumed)
    write_private(OUTPUT / "result.json", result)
    sync_directory(OUTPUT)


if __name__ == "__main__":
    main()
