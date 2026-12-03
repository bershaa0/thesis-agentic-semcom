"""Fixed Architecture C host command; all execution phases share one process."""

import argparse
import json
import os
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from uuid import UUID
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

from run_s1_trusted import guest_runtime, verify_runtime
from s1_controller import Binaries, file_hash, safe_path, verify_shutdown
from thesis_lab.s1_scope import PilotConfig, canonical, identity, load_schedule, parse, regular_file, require_hash, sha
from thesis_lab.s1_trusted import (
    TrustedLedger, TrustedRegistry, TrustedReserve, exact_fields, sync_directory,
    validate_trusted_result, write_private,
)

TEMPLATE = Path(__file__).resolve().parents[1] / "operational/s1/architecture_c/domain.xml"
TOOL_NAMES = ("virsh", "qemu_img", "mkfs_ext4", "guestfish", "xorriso")
DEVICES = {"disk", "controller", "memballoon", "video", "emulator"}
SPEC = "schema study fold run mode uuid vcpus memory output_bytes data"
DESCRIPTOR = (SPEC + " name base base_hash overlay overlay_hash input output output_hash sealed "
              "code runtime config schedule template uid gid")


def record(directory, filename):
    return parse(regular_file(directory, filename))


def pinned_tools(root):
    raw = regular_file(root, "platform.json")
    settings = exact_fields(parse(raw), "schema tools versions")
    if settings["schema"] != "s1-c-platform-v1" or not settings["versions"]:
        raise PermissionError("exact qualified platform record required")
    exact_fields(settings["tools"], " ".join(TOOL_NAMES))
    programs = {}
    for kind in TOOL_NAMES:
        item = exact_fields(settings["tools"][kind], "path sha256")
        path = Path(item["path"])
        if not path.is_absolute() or file_hash(path) != require_hash(item["sha256"]):
            raise PermissionError("missing or changed pinned local tool")
        programs[kind] = str(path)
    return Binaries(**programs), sha(raw)


def runtime_config(root, mode):
    raw = regular_file(root, "runtime.json")
    runtime = guest_runtime(raw)
    source = Path(__file__).resolve().parents[1]
    verify_runtime(runtime, source, regular_file(root, "source.sha256"))
    return (PilotConfig(mode, runtime["code"], sha(raw),
                        regular_file(source / "configs", "s1_prospective_settings.json")), runtime)


def media_paths(root, fold):
    if type(fold) is not int or fold not in range(5):
        raise ValueError("invalid fold")
    folder = root / f"fold{fold}"
    if folder.resolve() != folder or folder.stat().st_mode & 0o077:
        raise PermissionError("exact private fold directory required")
    return folder, {"base": str(root / "base.qcow2"),
                    "overlay": str(folder / "overlay.qcow2"),
                    "input": str(folder / "input.iso"),
                    "output": str(folder / "output.raw"),
                    "sealed": str(folder / "sealed")}


def check_spec(spec):
    exact_fields(spec, SPEC)
    if (spec["schema"] != "s1-c-descriptor-v1" or spec["mode"] not in {"synthetic-audit", "empirical-pilot"}
            or str(UUID(spec["uuid"])) != spec["uuid"]
            or any(not isinstance(spec[key], str) or re.fullmatch(r"[A-Za-z0-9_-]{1,64}", spec[key]) is None
                   for key in ("study", "run"))
            or any(type(spec[key]) is not int or not 1 <= spec[key] <= cap
                   for key, cap in (("vcpus", 4), ("memory", 8192), ("output_bytes", 4*1024**3)))):
        raise PermissionError("descriptor exceeds the approved target or identity scope")
    require_hash(spec["data"])


def backing(tools, path):
    return json.loads(tools.call("qemu_img", "info", "--output=json", "--backing-chain", path))


def prepare(root, fold, tools, mode):
    folder, paths = media_paths(root, fold)
    if any((root / name).exists() for name in ("host.sqlite", "host.claims")):
        raise PermissionError("private disks must be prepared before immutable precommitment")
    spec = record(folder, "prepare.json")
    check_spec(spec)
    if spec["fold"] != fold or spec["mode"] != mode:
        raise PermissionError("explicit preparation mode or fold differs")
    config, runtime = runtime_config(root, mode)
    schedule = load_schedule(config, regular_file(folder, "schedule.json"))
    if schedule.outer.fold_id != fold:
        raise PermissionError("wrong local schedule")
    base = safe_path(root, paths["base"])
    if base.stat().st_mode & 0o222 or [item["format"] for item in backing(tools, base)] != ["qcow2"]:
        raise PermissionError("code-only base must be read-only and have no external backing")
    for path in (paths[key] for key in ("overlay", "output", "input", "sealed")):
        if safe_path(root, path, exists=False).exists():
            raise PermissionError("refuse reused fold path")
    tools.call("qemu_img", "create", "-f", "qcow2", "-F", "qcow2", "-b", base, paths["overlay"])
    Path(paths["overlay"]).chmod(0o600)
    with Path(paths["output"]).open("xb") as stream:
        stream.truncate(spec["output_bytes"])
    Path(paths["output"]).chmod(0o600)
    tools.call("mkfs_ext4", "-F", "-m", "0", "-L", "S1_OUTPUT", "-E",
               f'root_owner={runtime["uid"]}:{runtime["gid"]}', paths["output"])
    descriptor = {**spec, **paths, "base_hash": file_hash(base), "overlay_hash": file_hash(paths["overlay"]),
                  "output_hash": file_hash(paths["output"]), "name": f's1c-{spec["study"]}-{spec["run"]}',
                  "code": config.code, "runtime": config.runtime, "config": config.fingerprint,
                  "schedule": schedule.fingerprint, "template": file_hash(TEMPLATE),
                  "uid": runtime["uid"], "gid": runtime["gid"]}
    write_private(folder / "descriptor.json", canonical(descriptor))
    sync_directory(folder)


def validate_descriptor(root, descriptor, request, config, runtime, *, has_iso=False):
    exact_fields(descriptor, DESCRIPTOR)
    check_spec({name: descriptor[name] for name in SPEC.split()})
    if (identity(descriptor) != request.descriptor
            or any(descriptor[key] != getattr(request, key) for key in (
                "study", "fold", "run", "mode", "data", "config", "code", "runtime", "schedule",
            )) or (config.fingerprint, config.code, config.runtime) != (request.config, request.code, request.runtime)
            or (descriptor["uid"], descriptor["gid"]) != (runtime["uid"], runtime["gid"])
            or descriptor["name"] != f's1c-{request.study}-{request.run}'
            or descriptor["template"] != file_hash(TEMPLATE)):
        raise PermissionError("descriptor differs from approved local request")
    folder, paths = media_paths(root, request.fold)
    if any(descriptor[name] != path for name, path in paths.items()):
        raise PermissionError("descriptor escapes the exact fold-specific paths")
    for name in ("base", "overlay", "output"):
        path = safe_path(root, descriptor[name])
        info = path.stat()
        if info.st_nlink != 1 or info.st_mode & (0o222 if name == "base" else 0o077):
            raise PermissionError("unsafe image ownership mode or sharing")
        if file_hash(path) != require_hash(descriptor[f"{name}_hash"]):
            raise PermissionError("base, overlay or initial output disk changed")
    if Path(descriptor["output"]).stat().st_size != descriptor["output_bytes"]:
        raise PermissionError("output disk differs from resource ceiling")
    iso = safe_path(root, descriptor["input"], exists=has_iso)
    if (iso.exists() != has_iso or (has_iso and iso.stat().st_mode & 0o222)
            or safe_path(root, descriptor["sealed"], exists=False).exists()):
        raise PermissionError("stale, writable or unexpected ISO or result location")
    return folder


def render_domain(descriptor):
    raw = TEMPLATE.read_bytes()
    if sha(raw) != descriptor["template"]:
        raise PermissionError("unexpected domain template")
    return raw.decode().format_map({key: escape(str(value), {'"': "&quot;"})
                                    for key, value in descriptor.items()})


def effective_domain(raw, descriptor):
    """Check local running (initially paused) domain and its effective wiring."""
    tree = ET.fromstring(raw)
    if (tree.attrib.get("type") != "kvm" or tree.findtext("uuid") != descriptor["uuid"]
            or tree.findtext("name") != descriptor["name"] or tree.findtext("on_reboot") != "destroy"
            or tree.findtext("on_crash") != "destroy" or tree.findtext("on_poweroff") != "destroy"
            or tree.findtext("memory") is None
            or int(tree.findtext("memory")) * {"KiB": 1, "MiB": 1024}[tree.find("memory").get("unit")]
               != descriptor["memory"]*1024 or int(tree.findtext("vcpu")) != descriptor["vcpus"]
            or tree.find("./cpu").get("mode") != "host-passthrough"
            or any(tree.find(tag) is not None for tag in ("launchSecurity", "sysinfo", "metadata", "memoryBacking"))
            or any("}" in element.tag for element in tree.iter())):
        raise PermissionError("wrong effective guest identity or platform policy")
    labels = [node for node in tree.findall("seclabel") if node.get("model") in {"apparmor", "selinux"}]
    if not labels or any(label.get("type") != "dynamic" or not label.findtext("label") for label in labels):
        raise PermissionError("effective default MAC confinement was not observed")
    devices = tree.find("devices")
    if devices is None or any(device.tag not in DEVICES for device in devices):
        raise PermissionError("unexpected effective device or interactive channel")
    requested = {"vda": ("disk", "qcow2", descriptor["overlay"], False),
                 "sda": ("cdrom", "raw", descriptor["input"], True),
                 "vdb": ("disk", "raw", descriptor["output"], False)}
    actual = {}
    for disk in devices.findall("disk"):
        target, source, driver = (disk.find(key) for key in ("target", "source", "driver"))
        if disk.get("type") != "file" or target is None or source is None or driver is None:
            raise PermissionError("effective disk must be the exact private file")
        dev = target.get("dev")
        if (dev in actual or target.get("bus") != ("sata" if dev == "sda" else "virtio")
                or set(source.attrib) != {"file"} or disk.find("shareable") is not None
                or disk.find("mirror") is not None or disk.find("auth") is not None):
            raise PermissionError("unapproved effective disk properties")
        chain = disk.find("backingStore")
        if chain is not None and len(chain):
            direct = chain.find("source")
            deeper = chain.find("backingStore")
            if (dev != "vda" or direct is None or direct.attrib != {"file": descriptor["base"]}
                    or deeper is not None and len(deeper)):
                raise PermissionError("unapproved live disk backing")
        actual[dev] = (disk.get("device"), driver.get("type"), source.get("file"), disk.find("readonly") is not None)
    if actual != requested:
        raise PermissionError("effective disk allowlist mismatch")
    if any(node.get("type") not in {"pci", "sata", "usb"}
           or node.get("type") == "usb" and node.get("model") != "none"
           for node in devices.findall("controller")):
        raise PermissionError("unexpected effective controller")
    if any(node.find("model") is None or node.find("model").get("type") != "none"
           for node in devices.findall("video")) or any(node.get("model") != "none"
                                                       for node in devices.findall("memballoon")):
        raise PermissionError("effective graphics or memory device is enabled")


def attach(ledger, release, consumed, descriptor, folder, config, schedule, tools):
    """Assemble local input only after durable consume; record exact ISO bytes."""
    consumed.verify_release(release)
    ledger.require_live(consumed, phase="consume")
    reserve = TrustedReserve.open(folder / "package", config, schedule, consumed)
    with TemporaryDirectory(dir=folder) as work:
        staging = Path(work)
        package = staging / "package"
        package.mkdir()
        for path, raw in (
            (staging / "release.json", canonical(release)), (staging / "consumed.json", canonical(consumed)),
            (staging / "schedule.json", canonical(schedule)), (package / "header.json", reserve.header),
            (package / "reserve.csv", reserve.rows_bytes), (package / "endpoints.json", reserve.endpoints_bytes),
        ):
            write_private(path, raw)
        image = Path(descriptor["input"])
        if image.exists():
            raise PermissionError("refuse existing ISO")
        tools.call("xorriso", "-as", "mkisofs", "-R", "-V", "S1_RESERVE", "-uid", "0", "-gid", "0",
                   "-file-mode", "0444", "-dir-mode", "0555", "-o", image, staging)
    image.chmod(0o400)
    iso_hash = file_hash(image)
    ledger.seal_input(consumed, iso_hash)
    return reserve, iso_hash


def _active_thesis(tools):
    return [name for name in tools.vm("list", "--name").decode().splitlines() if name.startswith("s1c-")]


def _stop_exact(tools, descriptor):
    if descriptor["name"] in _active_thesis(tools):
        if tools.vm("domuuid", descriptor["name"]).strip().decode() != descriptor["uuid"]:
            raise PermissionError("refuse to stop a different domain")
        tools.vm("destroy", descriptor["uuid"])


def launch(ledger, consumed, descriptor, folder, iso_hash, tools):
    ledger.require_live(consumed, phase="input-sealed")
    if _active_thesis(tools) or file_hash(descriptor["input"]) != iso_hash:
        raise PermissionError("another thesis guest is active or input ISO changed")
    if [(item["filename"], item["format"]) for item in backing(tools, descriptor["overlay"])] != [
        (descriptor["overlay"], "qcow2"), (descriptor["base"], "qcow2"),
    ]:
        raise PermissionError("private overlay backing does not match prepared base")
    xml = folder / "domain.xml"
    write_private(xml, render_domain(descriptor).encode())
    ledger.launch_once(consumed, descriptor, iso_hash)
    # Check actual live devices before any vCPU can run. The only resume is
    # initial activation of this freshly created paused domain.
    tools.vm("create", xml, "--paused")
    if tools.vm("domstate", descriptor["uuid"]).strip() != b"paused":
        raise PermissionError("expected a fresh paused domain")
    live = tools.vm("dumpxml", descriptor["uuid"])
    effective_domain(live, descriptor)
    write_private(folder / "effective-domain.xml", live)
    tools.vm("resume", descriptor["uuid"])


def harvest(ledger, consumed, descriptor, folder, config, schedule, reserve, tools):
    ledger.require_live(consumed, phase="launch")
    verify_shutdown(descriptor, tools)
    disk = safe_path(folder, descriptor["output"])
    image = ("--ro", "--format=raw", "-a", disk, "-m", "/dev/sda")
    if (set(tools.call("guestfish", *image, "ls", "/").splitlines()) != {b"result.json", b"lost+found"}
            or tools.call("guestfish", *image, "ls", "/lost+found").strip()
            or tools.call("guestfish", *image, "is-symlink", "/result.json").strip() != b"false"
            or tools.call("guestfish", *image, "is-file", "/result.json").strip() != b"true"):
        raise PermissionError("unsafe guest output inventory")
    with TemporaryDirectory(dir=folder) as work:
        staging = Path(work) / "seal"
        staging.mkdir(mode=0o700)
        download = Path(work) / "guest.raw"
        tools.call("guestfish", *image, "download", "/result.json", download)
        raw = regular_file(download.parent, download.name)
        validated = validate_trusted_result(raw, config, schedule, reserve, consumed)
        write_private(staging / "result.json", raw)
        write_private(staging / "sealed.json", canonical(validated.manifest))
        sync_directory(staging)
        sealed = Path(descriptor["sealed"])
        if sealed.exists():
            raise PermissionError("refuse replacement result")
        staging.rename(sealed)
        sync_directory(folder)
        ledger.seal_result(consumed, validated, validated.manifest)


def consume(root, fold, ledger, tools, mode):
    release = ledger.release_for(fold)
    request = release.request
    if mode != request.mode:
        raise PermissionError("explicit mode differs from the precommitted batch")
    config, runtime = runtime_config(root, mode)
    folder, _ = media_paths(root, fold)
    descriptor = record(folder, "descriptor.json")
    validate_descriptor(root, descriptor, request, config, runtime)
    schedule = load_schedule(config, regular_file(folder, "schedule.json"))
    if (schedule.outer.fold_id, schedule.fingerprint) != (request.fold, request.schedule):
        raise PermissionError("foreign precommitted schedule")
    if _active_thesis(tools):
        raise PermissionError("a thesis guest is already active")
    ledger.authorize(release)
    consumed = ledger.consume_once(release)
    try:
        reserve, iso_hash = attach(ledger, release, consumed, descriptor, folder, config, schedule, tools)
        validate_descriptor(root, descriptor, request, config, runtime, has_iso=True)
        launch(ledger, consumed, descriptor, folder, iso_hash, tools)
        verify_shutdown(descriptor, tools, seconds=7200)
        harvest(ledger, consumed, descriptor, folder, config, schedule, reserve, tools)
    except BaseException:
        ledger.quarantine(consumed.scope, "failed-execution")
        if ledger.launch_recorded(consumed.scope, descriptor):
            _stop_exact(tools, descriptor)
        raise


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path, required=True)
    cli.add_argument("--mode", choices=("synthetic-audit", "empirical-pilot"), required=True)
    verbs = cli.add_subparsers(dest="command", required=True)
    for name in ("prepare", "consume"):
        command = verbs.add_parser(name)
        command.add_argument("fold", type=int, choices=range(5))
        if name == "consume":
            for phase in ("attach", "launch", "harvest"):
                command.add_argument(phase, choices=(phase,))
    verbs.add_parser("precommit")
    abort = verbs.add_parser("abort", help="terminal STOP for the exact next unconsumed fold")
    abort.add_argument("fold", type=int, choices=range(5))
    abort.add_argument("--registry-sha256", type=require_hash, required=True)
    abort.add_argument("--scope-sha256", type=require_hash, required=True)
    verbs.add_parser("close")
    args = cli.parse_args()
    root = args.root
    os.umask(0o077)
    with TrustedLedger(root / "host.sqlite") as ledger:
        if args.command == "prepare":
            tools, _ = pinned_tools(root)
            prepare(root, args.fold, tools, args.mode)
            return
        registry = TrustedRegistry.from_mapping(record(root, "registry.json"))
        evidence = record(root, "approvals.json")
        if args.mode != registry.mode:
            raise PermissionError("mode differs from the precommitted batch")
        if args.command != "precommit":
            ledger.verify_precommit(registry, evidence)
        if args.command == "abort":
            ledger.abort_before_consume(args.fold, args.registry_sha256, args.scope_sha256)
            print("Exact fold stopped before consumption. Close the batch to review sealed results.")
            return
        if args.command == "close" and ledger.has_preconsume_abort():
            # No unfinished launch needs cleanup after this pre-consume stop.
            print(canonical(ledger.close_batch()).decode())
            return
        tools, platform_hash = pinned_tools(root)
        if evidence["target"]["platform"] != platform_hash:
            raise PermissionError("unqualified mode or host utility identity")
        if args.command == "precommit":
            config, runtime = runtime_config(root, args.mode)
            descriptors, universes = [], set()
            for request in registry.requests:
                folder, _ = media_paths(root, request.fold)
                descriptor = record(folder, "descriptor.json")
                validate_descriptor(root, descriptor, request, config, runtime)
                schedule = load_schedule(config, regular_file(folder, "schedule.json"))
                if schedule.outer.fold_id != request.fold or schedule.fingerprint != request.schedule:
                    raise PermissionError("precommit schedule does not match its fold")
                descriptors.append(descriptor)
                outer = schedule.outer
                universes.add(tuple(sorted(outer.residual + outer.tune + outer.test)))
            if len(universes) != 1:
                raise PermissionError("all local schedules must derive from the same authorized ID universe")
            if len({d["uuid"] for d in descriptors}) != 5:
                raise PermissionError("folds require five unique domain UUIDs")
            ledger.precommit(registry, evidence)
        else:
            if args.command == "consume":
                consume(root, args.fold, ledger, tools, args.mode)
                print("Local result sealed. Review remains embargoed until terminal closure.")
            else:
                active = _active_thesis(tools)
                for request in registry.requests:
                    folder, _ = media_paths(root, request.fold)
                    descriptor = record(folder, "descriptor.json")
                    if descriptor["name"] in active:
                        if (identity(descriptor) != request.descriptor
                                or not ledger.launch_recorded(request.scope, descriptor)):
                            raise PermissionError("active thesis guest has no exact launch in this study")
                        _stop_exact(tools, descriptor)
                if _active_thesis(tools):
                    raise PermissionError("an unrecognized thesis guest remains active")
                print(canonical(ledger.close_batch()).decode())


if __name__ == "__main__":
    main()
