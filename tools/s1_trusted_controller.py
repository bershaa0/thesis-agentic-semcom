"""Fixed Architecture C host command; all execution phases share one process."""

import argparse
from dataclasses import dataclass
import errno
import grp
from io import BytesIO
import json
import os
import pwd
from pathlib import Path
import re
import stat
import subprocess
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
ACL_TOOLS = {"getfacl": "/usr/bin/getfacl", "setfacl": "/usr/bin/setfacl"}
EMULATOR = "/usr/bin/qemu-system-x86_64"
OPERATOR = (1000, 1000)
QEMU = (64055, 993)
MEDIA_ROLES = {
    "root": (0o700, "--x"), "fold": (0o700, "--x"),
    "base": (0o400, "r--"), "input": (0o400, "r--"),
    "overlay": (0o600, "rw-"), "output": (0o600, "rw-"),
}
MEDIA_NAMES = {"overlay.qcow2": "overlay", "output.raw": "output", "input.iso": "input"}
INTENT = "media-acl-intent.json"
RESTORED = "media-acl-restored.json"
CREATE = "media-create-attempt.json"
RETURNED = "media-create-returned.json"
PID = "media-pid.json"
PROCESS = "media-process.json"

SPEC = "schema study fold run mode uuid vcpus memory output_bytes data"
DESCRIPTOR = (SPEC + " name base base_hash overlay overlay_hash input output output_hash sealed "
              "code runtime config schedule template uid gid media_policy")


def record(directory, filename):
    return parse(regular_file(directory, filename))


@dataclass(frozen=True)
class MediaTools(Binaries):
    getfacl: str
    setfacl: str
    emulator_sha256: str

    def acl(self, path):
        return self.call("getfacl", "-cpnE", "--", path).decode()

    def set_acl(self, path, entries):
        self.call("setfacl", "--no-mask", "--set", ",".join(entries), "--", path)


def policy_record(root):
    raw = regular_file(root, "media-policy.json")
    policy = exact_fields(parse(raw), "schema root operator_uid operator_gid qemu_uid qemu_gid")
    if (policy["schema"] != "s1-c-media-policy-v1"
            or policy["root"] != str(root.with_name(root.name + "-media"))
            or any(type(policy[k]) is not int for k in ("operator_uid", "operator_gid", "qemu_uid", "qemu_gid"))
            or (policy["operator_uid"], policy["operator_gid"]) != OPERATOR
            or (policy["qemu_uid"], policy["qemu_gid"]) != QEMU):
        raise PermissionError("wrong canonical target media policy")
    return policy, sha(raw)


def platform_spec(raw, media_digest):
    settings = exact_fields(parse(raw), "schema tools versions")
    fields = (*TOOL_NAMES, *ACL_TOOLS)
    versions = settings["versions"]
    if (settings["schema"] != "s1-c-platform-v1" or type(versions) is not dict
            or versions.get("media_policy_sha256") != media_digest):
        raise PermissionError("platform must bind the exact canonical media policy")
    exact_fields(settings["tools"], " ".join(fields))
    programs = {}
    for kind in fields:
        item = exact_fields(settings["tools"][kind], "path sha256")
        path = Path(item["path"])
        if (not path.is_absolute() or (kind in ACL_TOOLS and str(path) != ACL_TOOLS[kind])
                or file_hash(path) != require_hash(item["sha256"])):
            raise PermissionError("missing or changed pinned local tool")
        programs[kind] = str(path)
    if file_hash(EMULATOR) != require_hash(versions.get("qemu_emulator_sha256")):
        raise PermissionError("missing or changed pinned emulator")
    return programs


def pinned_tools(root):
    raw = regular_file(root, "platform.json")
    _, digest = policy_record(root)
    programs = platform_spec(raw, digest)
    return MediaTools(**programs, emulator_sha256=parse(raw)["versions"]["qemu_emulator_sha256"]), sha(raw)


def runtime_config(root, mode):
    raw = regular_file(root, "runtime.json")
    runtime = guest_runtime(raw)
    source = Path(__file__).resolve().parents[1]
    verify_runtime(runtime, source, regular_file(root, "source.sha256"))
    return (PilotConfig(mode, runtime["code"], sha(raw),
                        regular_file(source / "configs", "s1_prospective_settings.json")), runtime)


def _private_directory(path):
    if (not path.is_absolute() or path.resolve() != path or not path.is_dir()
            or stat.S_IMODE(path.stat().st_mode) != 0o700):
        raise PermissionError("exact private control directory required")


def media_paths(root, fold):
    if type(fold) is not int or fold not in range(5):
        raise ValueError("invalid fold")
    folder = root / f"fold{fold}"
    _private_directory(root)
    _private_directory(folder)
    sibling = root.with_name(root.name + "-media")
    media = sibling / folder.name
    return folder, {"base": str(sibling / "base.qcow2"), "overlay": str(media / "overlay.qcow2"),
                    "input": str(media / "input.iso"), "output": str(media / "output.raw"),
                    "sealed": str(folder / "sealed")}


def _mountpoints():
    mounts = Path("/proc/self/mountinfo").read_text().splitlines()
    return {re.sub(r"\\([0-7]{3})", lambda match: chr(int(match[1], 8)), line.split()[4])
            for line in mounts}


def _ancestor_traversable(info):
    return bool(info.st_mode & stat.S_IXOTH)


def safe_media_path(sibling, path, *, directory=False, missing=False):
    """Check every component, without resolving or following a media symlink."""
    sibling, path = Path(sibling), Path(path)
    relative = path.relative_to(sibling)
    parts = relative.parts
    if (not sibling.is_absolute() or not re.fullmatch(r"[a-zA-Z0-9_./-]+", str(path))
            or ((not parts or len(parts) == 1 and parts[0] in {f"fold{i}" for i in range(5)}) != directory)
            or not directory and parts != ("base.qcow2",) and not (
                len(parts) == 2 and parts[0] in {f"fold{i}" for i in range(5)} and parts[1] in MEDIA_NAMES)):
        raise PermissionError("path is outside the exact sibling-media layout")
    # Ancestors above the sibling are verified, never changed. Reject bind
    # mounts at or below it, including same-filesystem substitutions.
    mounts = _mountpoints()
    chain = [*reversed(path.parents), path]
    parent_device = sibling.parent.lstat().st_dev
    for component in chain:
        try:
            info = component.lstat()
        except FileNotFoundError:
            if component == path and missing:
                return None
            raise
        is_dir = component != path or directory
        if not (stat.S_ISDIR(info.st_mode) if is_dir else stat.S_ISREG(info.st_mode) and info.st_nlink == 1):
            raise PermissionError("symlink, hardlink or non-regular media path")
        if component == sibling or sibling in component.parents:
            if str(component) in mounts or info.st_dev != parent_device:
                raise PermissionError("media mount substitution")
        elif not _ancestor_traversable(info):
            raise PermissionError("existing ancestor must allow QEMU traverse")
    return info


def acl_entries(role, *, active=False):
    mode, permission = MEDIA_ROLES[role]
    user = {0o700: "rwx", 0o600: "rw-", 0o400: "r--"}[mode]
    acl = [f"user::{user}"]
    if active:
        acl.append(f"user:{QEMU[0]}:{permission}")
    acl.append("group::---")
    if active:
        acl.append(f"mask::{permission}")
    return (*acl, "other::---")


def check_acl(info, acl, role, *, active=False, live=False):
    expected = acl_entries(role, active=active)
    entries = acl.strip().splitlines()
    mode, permission = MEDIA_ROLES[role]
    if active:
        mode |= {"--x": 0o010, "r--": 0o040, "rw-": 0o060}[permission]
    if ((info.st_uid, info.st_gid) != OPERATOR or stat.S_IMODE(info.st_mode) != mode
            or len(entries) != len(expected) or set(entries) != set(expected)):
        raise PermissionError(f"unapproved owner, mode or exact ACL on {role}")
    return list(expected)


def media_check(tools, sibling, path, role, *, active=False, live=False):
    info = safe_media_path(sibling, path, directory=role in {"root", "fold"})
    entries = check_acl(info, tools.acl(path), role, active=active, live=live)
    return info, entries


def media_inventory(root, tools, *, current=None, live=False, exclude=None):
    """Validate all known media names and capture sibling identity metadata only."""
    policy, _ = policy_record(root)
    sibling = Path(policy["root"])
    fold_names = {f"fold{k}" for k in range(5)}
    media_check(tools, sibling, sibling, "root", active=current is not None, live=live)
    if {entry.name for entry in sibling.iterdir()} != {"base.qcow2", *fold_names}:
        raise PermissionError("unexpected media root inventory")
    snapshot, inodes = {}, set()
    if exclude is None:
        exclude = current

    def observe(path, role, *, local=False, active=False):
        info, entries = media_check(tools, sibling, path, role, active=active, live=live)
        inode = info.st_dev, info.st_ino
        if inode in inodes:
            raise PermissionError("media paths share a filesystem identity")
        inodes.add(inode)
        if not local:
            snapshot[str(path)] = [*inode, info.st_size, info.st_mtime_ns, info.st_ctime_ns,
                                   info.st_uid, info.st_gid, entries]

    observe(sibling / "base.qcow2", "base", local=True, active=current is not None)
    for k in range(5):
        path = sibling / f"fold{k}"
        private = root / path.name
        _private_directory(private)
        if ((private.stat().st_uid, private.stat().st_gid) != OPERATOR
                or set(tools.acl(private).strip().splitlines()) != set(acl_entries("fold"))):
            raise PermissionError("private fold control must remain inaccessible to QEMU")
        observe(path, "fold", local=exclude == k, active=current == k)
        names = {entry.name for entry in path.iterdir()}
        if not names <= MEDIA_NAMES.keys():
            raise PermissionError("unexpected fold media inventory")
        for name in sorted(names):
            observe(path / name, MEDIA_NAMES[name], local=exclude == k, active=current == k)
    _private_directory(root)
    owner = root.stat()
    if (owner.st_uid, owner.st_gid) != OPERATOR or set(tools.acl(root).strip().splitlines()) != set(acl_entries("root")):
        raise PermissionError("private control root must remain inaccessible to QEMU")
    return snapshot


def check_spec(spec, *, output_cap=4*1024**3, memory_cap=8192):
    exact_fields(spec, SPEC)
    if (spec["schema"] != "s1-c-descriptor-v2" or spec["mode"] not in {"synthetic-audit", "empirical-pilot"}
            or str(UUID(spec["uuid"])) != spec["uuid"]
            or any(not isinstance(spec[key], str) or re.fullmatch(r"[A-Za-z0-9_-]{1,64}", spec[key]) is None
                   for key in ("study", "run"))
            or any(type(spec[key]) is not int or not 1 <= spec[key] <= cap
                   for key, cap in (("vcpus", 4), ("memory", memory_cap), ("output_bytes", output_cap)))):
        raise PermissionError("descriptor exceeds the approved target or identity scope")
    require_hash(spec["data"])


def backing(tools, path):
    return json.loads(tools.call("qemu_img", "info", "--output=json", "--backing-chain", path))


def exact_backing(tools, *paths):
    chain = backing(tools, paths[0])
    if ([(item["filename"], item["format"]) for item in chain] != [(str(path), "qcow2") for path in paths]
            or any({"data-file", "data-file-raw"} & item.get("format-specific", {}).get("data", {}).keys()
                   for item in chain)):
        raise PermissionError("qcow2 has foreign backing or external data")


def prepare_media(root, paths, output_bytes, runtime, tools):
    base = Path(paths["base"])
    exact_backing(tools, base)
    if (any(safe_media_path(base.parent, paths[key], missing=True) is not None
            for key in ("overlay", "output", "input"))
            or safe_path(root, paths["sealed"], exists=False).exists()):
        raise PermissionError("refuse reused fold path")
    tools.call("qemu_img", "create", "-f", "qcow2", "-F", "qcow2", "-b", base, paths["overlay"])
    Path(paths["overlay"]).chmod(0o600)
    with Path(paths["output"]).open("xb") as stream:
        stream.truncate(output_bytes)
    Path(paths["output"]).chmod(0o600)
    tools.call("mkfs_ext4", "-F", "-m", "0", "-L", "S1_OUTPUT", "-E",
               f'root_owner={runtime["uid"]}:{runtime["gid"]}', paths["output"])


def prepare(root, fold, tools, mode):
    folder, paths = media_paths(root, fold)
    ensure_uncommitted(root)
    media_inventory(root, tools)
    spec = record(folder, "prepare.json")
    check_spec(spec)
    if spec["fold"] != fold or spec["mode"] != mode:
        raise PermissionError("explicit preparation mode or fold differs")
    config, runtime = runtime_config(root, mode)
    schedule = load_schedule(config, regular_file(folder, "schedule.json"))
    if schedule.outer.fold_id != fold:
        raise PermissionError("wrong local schedule")
    prepare_media(root, paths, spec["output_bytes"], runtime, tools)
    descriptor = {**spec, **paths, "base_hash": file_hash(paths["base"]), "overlay_hash": file_hash(paths["overlay"]),
                  "output_hash": file_hash(paths["output"]), "name": f's1c-{spec["study"]}-{spec["run"]}',
                  "code": config.code, "runtime": config.runtime, "config": config.fingerprint,
                  "schedule": schedule.fingerprint, "template": file_hash(TEMPLATE),
                  "uid": runtime["uid"], "gid": runtime["gid"], "media_policy": policy_record(root)[1]}
    media_inventory(root, tools)
    write_private(folder / "descriptor.json", canonical(descriptor))
    sync_directory(folder)


def validate_descriptor(root, descriptor, request, config, runtime, tools, *, has_iso=False):
    exact_fields(descriptor, DESCRIPTOR)
    check_spec({name: descriptor[name] for name in SPEC.split()})
    if (identity(descriptor) != request.descriptor
            or any(descriptor[key] != getattr(request, key) for key in (
                "study", "fold", "run", "mode", "data", "config", "code", "runtime", "schedule",
            )) or (config.fingerprint, config.code, config.runtime) != (request.config, request.code, request.runtime)
            or (descriptor["uid"], descriptor["gid"]) != (runtime["uid"], runtime["gid"])
            or descriptor["name"] != f's1c-{request.study}-{request.run}'
            or descriptor["template"] != file_hash(TEMPLATE)
            or descriptor["media_policy"] != policy_record(root)[1]):
        raise PermissionError("descriptor differs from approved local request")
    folder, paths = media_paths(root, request.fold)
    if any(descriptor[name] != path for name, path in paths.items()):
        raise PermissionError("descriptor escapes the exact fold-specific paths")
    sibling = Path(descriptor["base"]).parent
    for name in ("base", "overlay", "output"):
        path = Path(descriptor[name])
        media_check(tools, sibling, path, name)
        if file_hash(path) != require_hash(descriptor[f"{name}_hash"]):
            raise PermissionError("base, overlay or initial output disk changed")
    if Path(descriptor["output"]).stat().st_size != descriptor["output_bytes"]:
        raise PermissionError("output disk differs from resource ceiling")
    iso = safe_media_path(sibling, descriptor["input"], missing=not has_iso)
    if ((iso is not None) != has_iso or safe_path(root, descriptor["sealed"], exists=False).exists()):
        raise PermissionError("stale or unexpected ISO or result location")
    if has_iso:
        media_check(tools, sibling, descriptor["input"], "input")
    return folder


def render_domain(descriptor):
    raw = TEMPLATE.read_bytes()
    if sha(raw) != descriptor["template"]:
        raise PermissionError("unexpected domain template")
    return raw.decode().format_map({key: escape(str(value), {'"': "&quot;"})
                                    for key, value in descriptor.items()})


def _xml_check(condition, detail):
    if not condition:
        raise PermissionError(f"unapproved effective XML: {detail}")


def _xml_children(node, required=(), optional=()):
    names = [child.tag for child in node]
    _xml_check(len(names) == len(set(names)) and set(required) <= set(names) <= set(required) | set(optional),
               getattr(node, "tag", "domain"))
    return {child.tag: child for child in node}


def _xml_leaf(node, attributes=None, text=None):
    if attributes is None:
        attributes = {}
    _xml_check(node.attrib == attributes and not len(node) and (node.text or "").strip() == (text or ""),
               node.tag)


def _decimal(value):
    return isinstance(value, str) and re.fullmatch(r"[1-9][0-9]*", value) is not None


def _unique(values, value, detail):
    _xml_check(value not in values, f"duplicate {detail}")
    values.add(value)


def effective_domain(raw, descriptor):
    """Closed q35 effective shape; UID/GID and enforcement also checked in /proc."""
    _xml_check(b"<!DOCTYPE" not in raw and b"<!ENTITY" not in raw and b"\0" not in raw, "XML declaration")
    parsed = ET.iterparse(BytesIO(raw), events=("start-ns", "comment", "pi"))
    _xml_check(not any(parsed), "namespace declaration or XML extension")
    tree = parsed.root
    _xml_check(tree.tag == "domain" and set(tree.attrib) in ({"type"}, {"type", "id"})
               and tree.get("type") == "kvm" and ("id" not in tree.attrib or _decimal(tree.get("id"))),
               "domain")
    _xml_check(all("}" not in n.tag and (not len(n) or not (n.text or "").strip())
                   and not (n.tail or "").strip() for n in tree.iter()), "namespace or mixed content")
    labels = [node for node in tree if node.tag == "seclabel"]
    elements = _xml_children([node for node in tree if node.tag != "seclabel"],
                             ("name", "uuid", "memory", "currentMemory", "vcpu", "os", "cpu",
                              "clock", "resource", "on_poweroff", "on_reboot", "on_crash", "devices"))
    for name in ("name", "uuid"):
        _xml_leaf(elements[name], text=descriptor[name])
    for name in ("on_poweroff", "on_reboot", "on_crash"):
        _xml_leaf(elements[name], text="destroy")
    for name in ("memory", "currentMemory"):
        memory = elements[name]
        units = {"KiB": 1024, "MiB": 1}
        _xml_check(memory.get("unit") in units, name)
        _xml_leaf(memory, {"unit": memory.get("unit")}, str(descriptor["memory"]*units[memory.get("unit")]))
    _xml_leaf(elements["vcpu"], {"placement": "static"}, str(descriptor["vcpus"]))
    os_node = elements["os"]
    _xml_check(not os_node.attrib, "os")
    boot = _xml_children(os_node, ("type", "boot"))
    _xml_leaf(boot["type"], {"arch": "x86_64", "machine": "pc-q35-noble"}, "hvm")
    _xml_leaf(boot["boot"], {"dev": "hd"})
    cpu = elements["cpu"]
    _xml_check(cpu.attrib.get("mode") == "host-passthrough"
               and all({"mode": "host-passthrough", "check": "none", "migratable": "on"}.get(k) == v
                       for k, v in cpu.attrib.items()), "cpu metadata")
    _xml_leaf(cpu, cpu.attrib)
    _xml_leaf(elements["clock"], {"offset": "utc"})
    resource = elements["resource"]
    _xml_check(not resource.attrib, "resource metadata")
    _xml_leaf(_xml_children(resource, ("partition",))["partition"], text="/machine")

    by_model = {}
    for label in labels:
        model = label.get("model")
        _xml_check(model in {"apparmor", "dac"} and model not in by_model
                   and label.attrib == {"type": "dynamic", "model": model, "relabel": "yes"},
                   "default AppArmor or DAC label")
        by_model[model] = label
    _xml_check("apparmor" in by_model, "missing AppArmor")
    for model, label in by_model.items():
        value = f'libvirt-{descriptor["uuid"]}' if model == "apparmor" else "+64055:+993"
        parts = (_xml_children(label, ("label", "imagelabel")) if model == "apparmor"
                 else _xml_children(label, ("label",), ("imagelabel",)))
        for part in parts.values():
            _xml_leaf(part, text=value)

    devices = elements["devices"]
    _xml_check(not devices.attrib, "devices attributes")
    groups = {tag: devices.findall(tag) for tag in (
        "disk", "controller", "input", "audio", "watchdog", "memballoon", "video", "emulator",
    )}
    _xml_check({d.tag for d in devices} == groups.keys()
               and tuple(map(len, groups.values())) == (3, 6, 2, 1, 1, 1, 1, 1), "device inventory")
    indices, aliases, addresses = set(), set(), set()

    def alias(node, name):
        _xml_leaf(node, {"name": name})
        _unique(aliases, name, "device alias")

    def address(node, *, drive=False, multifunction=False):
        if drive:
            _xml_leaf(node, {"type": "drive", "controller": "0", "bus": "0", "target": "0", "unit": "0"})
        else:
            attrs = dict(node.attrib)
            expected = {"type", "domain", "bus", "slot", "function"}
            on = attrs.pop("multifunction", None)
            _xml_check(set(attrs) == expected and attrs["type"] == "pci" and attrs["domain"] == "0x0000"
                       and re.fullmatch(r"0x[0-9a-f]{2}", attrs["bus"])
                       and re.fullmatch(r"0x[01][0-9a-f]", attrs["slot"])
                       and re.fullmatch(r"0x[0-7]", attrs["function"])
                       and (on is None or multifunction and on == "on"
                            and (attrs["bus"], attrs["slot"], attrs["function"]) == ("0x00", "0x01", "0x0")),
                       "PCI address")
            _xml_leaf(node, node.attrib)
        _unique(addresses, tuple(sorted((k, v) for k, v in node.attrib.items() if k != "multifunction")),
                "device address")

    def indexed(attributes, expected):
        attrs = dict(attributes)
        index = attrs.pop("index", None)
        _xml_check(attrs == expected, "source or backing attributes")
        if index is not None:
            _xml_check(_decimal(index), "source index")
            _unique(indices, index, "source index")

    def source(node, value):
        indexed(node.attrib, {"file": value})
        label = _xml_children(node, ("seclabel",))["seclabel"]
        _xml_leaf(label, {"model": "dac", "relabel": "no"})

    disks = {"vda": ("disk", "qcow2", "virtio", "overlay", "virtio-disk0"),
             "vdb": ("disk", "raw", "virtio", "output", "virtio-disk1"),
             "sda": ("cdrom", "raw", "sata", "input", "sata0-0-0")}
    seen_disks = set()
    for disk in groups["disk"]:
        parts = _xml_children(disk, ("driver", "source", "target"), ("readonly", "backingStore", "alias", "address"))
        dev = parts["target"].get("dev")
        _xml_check(dev in disks, "disk target")
        _unique(seen_disks, dev, "disk target")
        kind, fmt, bus, media, device_alias = disks[dev]
        _xml_check(disk.attrib == {"type": "file", "device": kind}
                   and ("readonly" in parts) == (kind == "cdrom"), "disk or readonly state")
        driver = {"name": "qemu", "type": fmt}
        if kind == "disk":
            driver["cache"] = "none"
        _xml_leaf(parts["driver"], driver)
        _xml_leaf(parts["target"], {"dev": dev, "bus": bus})
        source(parts["source"], descriptor[media])
        if "readonly" in parts:
            _xml_leaf(parts["readonly"])
        if dev == "vda":
            _xml_check("backingStore" in parts, "missing exact base backing")
            store = parts["backingStore"]
            indexed(store.attrib, {"type": "file"})
            prior = _xml_children(store, ("format", "source", "backingStore"))
            _xml_leaf(prior["format"], {"type": "qcow2"})
            source(prior["source"], descriptor["base"])
            _xml_leaf(prior["backingStore"])
        elif "backingStore" in parts:
            _xml_leaf(parts["backingStore"])
        if "alias" in parts:
            alias(parts["alias"], device_alias)
        if "address" in parts:
            address(parts["address"], drive=dev == "sda")

    controllers = {("usb", "0"): ("none", "usb"), ("sata", "0"): (None, "ide"),
                   ("pci", "0"): ("pcie-root", "pcie.0"), **{
                       ("pci", str(k)): ("pcie-root-port", f"pci.{k}") for k in range(1, 4)
                   }}
    seen = set()
    for node in groups["controller"]:
        key = node.get("type"), node.get("index")
        _xml_check(key in controllers, "controller identity")
        _unique(seen, key, "controller")
        model, label = controllers[key]
        attrs = {"type": key[0], "index": key[1]}
        if model is not None:
            attrs["model"] = model
        _xml_check(node.attrib == attrs, "controller attributes")
        port = model == "pcie-root-port"
        optional = ("alias", "address") if port or key[0] == "sata" else ("alias",)
        parts = _xml_children(node, ("model", "target") if port else (), optional)
        if port:
            _xml_leaf(parts["model"], {"name": "pcie-root-port"})
            _xml_leaf(parts["target"], {"chassis": key[1], "port": hex(7+int(key[1]))})
        if "alias" in parts:
            alias(parts["alias"], label)
        if "address" in parts:
            address(parts["address"], multifunction=key == ("pci", "1"))

    inputs = set()
    for node in groups["input"]:
        kind = node.get("type")
        _xml_check(kind in {"mouse", "keyboard"} and node.attrib == {"type": kind, "bus": "ps2"}, "PS/2 input")
        _unique(inputs, kind, "PS/2 input")
        parts = _xml_children(node, optional=("alias",))
        if "alias" in parts:
            alias(parts["alias"], "input0" if kind == "mouse" else "input1")
    _xml_leaf(groups["emulator"][0], text=EMULATOR)
    _xml_leaf(groups["audio"][0], {"id": "1", "type": "none"})
    for tag, attrs, label in (("watchdog", {"model": "itco", "action": "reset"}, "watchdog0"),
                              ("memballoon", {"model": "none"}, "balloon0"),
                              ("video", {}, "video0")):
        node = groups[tag][0]
        _xml_check(node.attrib == attrs, tag)
        parts = _xml_children(node, ("model",) if tag == "video" else (), ("alias",))
        if "model" in parts:
            _xml_leaf(parts["model"], {"type": "none"})
        if "alias" in parts:
            alias(parts["alias"], label)


def _proc_start(pid):
    fields = (Path("/proc") / str(pid) / "stat").read_text().rsplit(")", 1)[1].split()
    return int(fields[19])


def _domain_pid(descriptor):
    name = descriptor["name"]
    if re.fullmatch(r"s1c-[A-Za-z0-9_-]+", name) is None:
        raise PermissionError("invalid exact pid record name")
    path = Path("/run/libvirt/qemu") / f"{name}.pid"
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_uid not in (0, QEMU[0]) or info.st_mode & 0o022:
        raise PermissionError("untrusted libvirt pid record")
    value = regular_file(path.parent, path.name).decode().strip()
    if not _decimal(value):
        raise PermissionError("invalid libvirt pid")
    return int(value)


def _service_groups():
    account = pwd.getpwnam("libvirt-qemu")
    if (account.pw_uid, account.pw_gid) != QEMU:
        raise PermissionError("unexpected libvirt-qemu service account")
    forbidden = {OPERATOR[1]}
    for name in ("sudo", "docker", "libvirt"):
        try:
            forbidden.add(grp.getgrnam(name).gr_gid)
        except KeyError:
            pass
    return set(os.getgrouplist(account.pw_name, QEMU[1])) - forbidden


def verify_process(status, profile, cmdline, executable, descriptor, allowed_groups, *, method="kernel-exe"):
    status = {line.partition(":")[0]: line.partition(":")[2].split() for line in status.splitlines()}
    names = [cmdline[k+1].split(",", 1)[0] for k, arg in enumerate(cmdline[:-1]) if arg == "-name"]
    uuids = [cmdline[k+1] for k, arg in enumerate(cmdline[:-1]) if arg == "-uuid"]
    evidence = (method, executable) in {("kernel-exe", EMULATOR), ("permission-denied-argv0", None)}
    if (not evidence or not cmdline or cmdline[0] != EMULATOR
            or status.get("Uid") != [str(QEMU[0])]*4 or status.get("Gid") != [str(QEMU[1])]*4
            or "Groups" not in status or not set(map(int, status["Groups"])) <= allowed_groups
            or names != [f'guest={descriptor["name"]}'] or uuids != [descriptor["uuid"]]
            or profile != f'libvirt-{descriptor["uuid"]} (enforce)'):
        raise PermissionError("wrong standard QEMU process identity, groups or AppArmor enforcement")
    return list(map(int, status["Groups"]))


def process_binding(descriptor):
    pid = _domain_pid(descriptor)
    return {"pid": pid, "start": _proc_start(pid)}


def observe_process(descriptor, binding, live_xml, emulator_sha256):
    effective_domain(live_xml, descriptor)
    if process_binding(descriptor) != binding:
        raise PermissionError("QEMU process identity changed before inspection")
    pid = binding["pid"]
    path = Path("/proc") / str(pid)
    exe = path / "exe"
    expected = require_hash(emulator_sha256)
    if file_hash(EMULATOR) != expected:
        raise PermissionError("pinned emulator changed before observation")
    status = (path / "status").read_text()
    profile = (path / "attr/current").read_text().strip()
    raw_cmdline = (path / "cmdline").read_bytes()
    if not raw_cmdline.endswith(b"\0"):
        raise PermissionError("malformed QEMU cmdline")
    cmdline = raw_cmdline[:-1].decode().split("\0")
    try:
        executable = os.readlink(exe)
    except PermissionError as error:
        if error.errno not in (errno.EACCES, errno.EPERM):
            raise
        method = "permission-denied-argv0"
        executable = None
        link_evidence = {"readlink_errno": error.errno, "readlink_path": str(exe)}
    else:
        method = "kernel-exe"
        link_evidence = {"kernel_link": executable}
    groups = verify_process(status, profile, cmdline, executable, descriptor, _service_groups(), method=method)
    if file_hash(EMULATOR) != expected:
        raise PermissionError("pinned emulator changed during observation")
    if process_binding(descriptor) != binding:
        raise PermissionError("QEMU process identity changed during inspection")
    return {**binding, "profile": profile, "uid": QEMU[0], "gid": QEMU[1], "groups": groups,
            "argv0": cmdline[0], "emulator": EMULATOR, "emulator_sha256": expected,
            "method": method, **link_evidence}


def attach(ledger, release, consumed, descriptor, folder, config, schedule, tools):
    """Assemble local input only after durable consume; record exact ISO bytes."""
    consumed.verify_release(release)
    ledger.require_live(consumed, phase="consume")
    _policy_binding(folder.parent, descriptor)
    sibling = Path(descriptor["base"]).parent
    if safe_media_path(sibling, descriptor["input"], missing=True) is not None:
        raise PermissionError("refuse existing ISO")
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
    safe_media_path(sibling, image)
    image.chmod(0o400)
    media_check(tools, sibling, image, "input")
    iso_hash = file_hash(image)
    ledger.seal_input(consumed, iso_hash)
    return reserve, iso_hash


def _active_thesis(tools):
    return [name for name in tools.vm("list", "--name").decode().splitlines() if name.startswith("s1c-")]


def _optional_record(folder, name):
    try:
        return record(folder, name)
    except FileNotFoundError:
        return None


def _durable_record(folder, name, value):
    path = safe_path(folder, folder / name, exists=False)
    write_private(path, canonical(value))
    sync_directory(folder)


def pending_media(root):
    pending = []
    for k in range(5):
        folder = root / f"fold{k}"
        intent = _optional_record(folder, INTENT)
        restored = _optional_record(folder, RESTORED)
        if (intent is None and any(os.path.lexists(folder / name)
                                   for name in (RESTORED, CREATE, RETURNED, PID, PROCESS))
                or restored is not None and restored != {"intent": identity(intent)}):
            raise PermissionError("unreconciled media ACL records")
        if intent is not None and restored is None:
            pending.append(k)
    return pending


def _require_no_ledger(root):
    _private_directory(root)
    for name in ("host.sqlite", "host.sqlite-journal", "host.sqlite-wal", "host.sqlite-shm", "host.claims"):
        path = root / name
        if path.exists() or path.is_symlink():
            raise PermissionError("requires exact pre-precommit state; retain journal evidence")


def ensure_uncommitted(root):
    _require_no_ledger(root)
    if pending_media(root):
        raise PermissionError("unresolved ACL intent; preserve evidence")


def migration_check(root):
    """Check only the prior control tree's exact, non-payload paths."""
    _require_no_ledger(root)
    for fold in range(5):
        folder = root / f"fold{fold}"
        _private_directory(folder)
        for name in ("input.iso", "sealed", "domain.xml", "effective-domain.xml", INTENT, RESTORED,
                     CREATE, RETURNED, PID, PROCESS):
            path = folder / name
            if path.exists() or path.is_symlink():
                raise PermissionError("prior execution or uncertain migration state; retain old artifacts")


def _media_targets(descriptor, *, has_iso=True):
    base = Path(descriptor["base"])
    sibling = base.parent
    targets = {"root": sibling, "fold": Path(descriptor["overlay"]).parent, "base": base,
               "overlay": Path(descriptor["overlay"]), "output": Path(descriptor["output"])}
    if has_iso:
        targets["input"] = Path(descriptor["input"])
    return targets


def media_binding(descriptor, *, has_iso=True):
    targets = _media_targets(descriptor, has_iso=has_iso)
    sibling = targets["root"]
    result = {}
    for kind, path in targets.items():
        info = safe_media_path(sibling, path, directory=kind in {"root", "fold"})
        result[kind] = [info.st_dev, info.st_ino]
    return result


def _policy_binding(root, descriptor, *, schema="s1-c-descriptor-v2"):
    _, digest = policy_record(root)
    _, expected = media_paths(root, descriptor["fold"])
    if (descriptor.get("schema") != schema or descriptor.get("media_policy") != digest
            or any(descriptor.get(name) != path for name, path in expected.items())):
        raise PermissionError("descriptor media policy or exact private paths changed")


def _intent(folder, scope, descriptor):
    sealed = record(folder, INTENT)
    exact_fields(sealed, "payload sha256")
    value = exact_fields(sealed["payload"], "schema scope uuid descriptor policy paths inodes acl immutable siblings")
    if (identity(value) != sealed["sha256"]
            or (value["schema"], value["scope"], value["uuid"], value["descriptor"], value["policy"]) != (
                "s1-c-acl-intent-v1", scope, descriptor["uuid"], identity(descriptor), descriptor["media_policy"],
            )
            or value["paths"] != {role: str(path) for role, path in _media_targets(descriptor).items()}
            or value["acl"] != {role: list(acl_entries(role)) for role in MEDIA_ROLES}
            or set(value["immutable"]) != {"base", "input"}
            or value["immutable"]["base"] != descriptor["base_hash"]):
        raise PermissionError("ACL intent does not bind this exact journaled launch and baseline")
    return sealed, value


def _assert_binding(descriptor, intent):
    if media_binding(descriptor) != intent["inodes"]:
        raise PermissionError("media filesystem identity differs from ACL intent")
    if any(file_hash(descriptor[name]) != digest for name, digest in intent["immutable"].items()):
        raise PermissionError("immutable base or ISO bytes changed")


def grant_media(folder, scope, descriptor, iso_hash, ledger, tools, *, schema="s1-c-descriptor-v2"):
    if not ledger.launch_recorded(scope, descriptor):
        raise PermissionError("durable launch burn required before media ACL mutation")
    root, fold = folder.parent, descriptor["fold"]
    _policy_binding(root, descriptor, schema=schema)
    targets = _media_targets(descriptor)
    siblings = media_inventory(root, tools, exclude=fold)
    value = {"schema": "s1-c-acl-intent-v1", "scope": scope, "uuid": descriptor["uuid"],
             "descriptor": identity(descriptor), "policy": descriptor["media_policy"],
             "paths": {role: str(path) for role, path in targets.items()},
             "inodes": media_binding(descriptor), "acl": {role: list(acl_entries(role)) for role in targets},
             "immutable": {"base": descriptor["base_hash"], "input": iso_hash}, "siblings": siblings}
    _assert_binding(descriptor, value)
    _durable_record(folder, INTENT, {"payload": value, "sha256": identity(value)})
    for role, path in targets.items():
        if media_binding(descriptor) != value["inodes"]:
            raise PermissionError("media replaced before ACL grant")
        media_check(tools, targets["root"], path, role)
        tools.set_acl(path, acl_entries(role, active=True))
        media_check(tools, targets["root"], path, role, active=True)
    if media_inventory(root, tools, current=fold) != siblings:
        raise PermissionError("sibling media metadata or permissions changed")


def _domain_presence(tools, descriptor):
    names = tools.vm("list", "--all", "--name").decode().splitlines()
    uuids = tools.vm("list", "--all", "--uuid").decode().splitlines()
    by_name = descriptor["name"] in names
    by_uuid = descriptor["uuid"] in uuids
    if by_name != by_uuid or (by_name and (
        tools.vm("domuuid", descriptor["name"]).strip().decode() != descriptor["uuid"]
        or tools.vm("domname", descriptor["uuid"]).strip().decode() != descriptor["name"]
    )):
        raise PermissionError("ambiguous libvirt name or UUID; refuse cleanup")
    return by_name


def _assert_detached(folder, scope, descriptor, tools):
    if _domain_presence(tools, descriptor):
        raise PermissionError("domain still exists; retain media grants for safe recovery")
    creating = _optional_record(folder, CREATE)
    if creating is None:
        return  # the durable marker precedes any create invocation
    observed = _optional_record(folder, PID)
    returned = _optional_record(folder, RETURNED)
    if creating.get("scope") != scope or any(entry.get("scope") != scope
                                              for entry in (observed, returned) if entry is not None):
        raise PermissionError("create/process evidence differs from exact aborted scope")
    if observed is None and (returned is None or returned.get("status") != "failed"):
        raise PermissionError("uncertain create completion; cannot prove detached media")
    try:
        _domain_pid(descriptor)
    except FileNotFoundError:
        pass
    else:
        raise PermissionError("libvirt pid record still exists; refuse ACL cleanup")
    if observed is not None:
        pid, start = observed["pid"], observed["start"]
        try:
            if _proc_start(pid) == start:
                raise PermissionError("observed QEMU process still holds potential media handles")
        except FileNotFoundError:
            pass


def restore_media(folder, scope, descriptor, ledger, tools, *, stop=False, schema="s1-c-descriptor-v2"):
    """Reconcile only an anchored launch and its exact recorded media grants."""
    root = folder.parent
    _policy_binding(root, descriptor, schema=schema)
    if not ledger.launch_recorded(scope, descriptor):
        raise PermissionError("cleanup requires the exact recorded launch")
    sealed, value = _intent(folder, scope, descriptor)
    if stop and _domain_presence(tools, descriptor):
        if _optional_record(folder, CREATE) != {"scope": scope}:
            raise PermissionError("live domain has no exact create marker")
        if _optional_record(folder, PID) is None:
            try:
                _durable_record(folder, PID, {"scope": scope, **process_binding(descriptor)})
            except OSError:
                # The exact libvirt domain may be stopped even when process
                # evidence is unavailable. Do not then assume safe ACL revoke.
                tools.vm("destroy", descriptor["uuid"])
                raise
        tools.vm("destroy", descriptor["uuid"])
        verify_shutdown(descriptor, tools, seconds=20)
    _assert_detached(folder, scope, descriptor, tools)
    _assert_binding(descriptor, value)
    targets = _media_targets(descriptor)
    # Validate all six paths before the first revoke. Libvirt must already
    # have restored operator ownership; never chown or repair foreign ACLs.
    changed = []
    for role, path in targets.items():
        info = safe_media_path(targets["root"], path, directory=role in {"root", "fold"})
        acl = tools.acl(path)
        if set(acl.strip().splitlines()) == set(acl_entries(role, active=True)):
            check_acl(info, acl, role, active=True)
            changed.append(role)
        else:
            check_acl(info, acl, role)
    for role in reversed(changed):
        path = targets[role]
        _assert_detached(folder, scope, descriptor, tools)
        if media_binding(descriptor) != value["inodes"]:
            raise PermissionError("media replaced before ACL revoke")
        media_check(tools, targets["root"], path, role, active=True)
        tools.set_acl(path, value["acl"][role])
        media_check(tools, targets["root"], path, role)
    _assert_binding(descriptor, value)
    if media_inventory(root, tools, exclude=descriptor["fold"]) != value["siblings"]:
        raise PermissionError("unrelated fold media changed; preserve evidence")
    _durable_record(folder, RESTORED, {"intent": identity(sealed)})


def launch(ledger, consumed, descriptor, folder, iso_hash, tools, *, schema="s1-c-descriptor-v2"):
    ledger.require_live(consumed, phase="input-sealed")
    _policy_binding(folder.parent, descriptor, schema=schema)
    media_inventory(folder.parent, tools)
    if _active_thesis(tools) or _domain_presence(tools, descriptor) or file_hash(descriptor["input"]) != iso_hash:
        raise PermissionError("another thesis guest is active or input ISO changed")
    exact_backing(tools, descriptor["overlay"], descriptor["base"])
    xml = folder / "domain.xml"
    write_private(xml, render_domain(descriptor).encode())
    ledger.launch_once(consumed, descriptor, iso_hash)
    grant_media(folder, consumed.scope, descriptor, iso_hash, ledger, tools, schema=schema)
    if _domain_presence(tools, descriptor) or _active_thesis(tools):
        raise PermissionError("another thesis domain appeared before create")
    _durable_record(folder, CREATE, {"scope": consumed.scope})
    # Check actual live devices before any vCPU can run. The only resume is
    # initial activation of this freshly created paused domain.
    try:
        tools.vm("create", xml, "--paused")
    except subprocess.CalledProcessError as error:
        if error.returncode > 0:
            _durable_record(folder, RETURNED, {"scope": consumed.scope, "status": "failed"})
        raise
    _durable_record(folder, RETURNED, {"scope": consumed.scope, "status": "returned"})
    if not _domain_presence(tools, descriptor) or tools.vm("domstate", descriptor["uuid"]).strip() != b"paused":
        raise PermissionError("expected a fresh paused domain")
    live = tools.vm("dumpxml", descriptor["uuid"])
    write_private(folder / "effective-domain.xml", live)
    binding = process_binding(descriptor)
    _durable_record(folder, PID, {"scope": consumed.scope, **binding})
    process = observe_process(descriptor, binding, live, tools.emulator_sha256)
    _, intent = _intent(folder, consumed.scope, descriptor)
    _assert_binding(descriptor, intent)
    if media_inventory(folder.parent, tools, current=descriptor["fold"], live=True) != intent["siblings"]:
        raise PermissionError("sibling media changed at paused admission")
    if (not _domain_presence(tools, descriptor) or tools.vm("domstate", descriptor["uuid"]).strip() != b"paused"
            or process_binding(descriptor) != binding):
        raise PermissionError("exact paused domain or PID changed before initial activation")
    _durable_record(folder, PROCESS, {"scope": consumed.scope, **process})
    tools.vm("resume", descriptor["uuid"])


def harvest(ledger, consumed, descriptor, folder, config, schedule, reserve, tools):
    ledger.require_live(consumed, phase="launch")
    verify_shutdown(descriptor, tools)
    restore_media(folder, consumed.scope, descriptor, ledger, tools)
    disk = Path(descriptor["output"])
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
    validate_descriptor(root, descriptor, request, config, runtime, tools)
    media_inventory(root, tools)
    initial_media = media_binding(descriptor, has_iso=False)
    schedule = load_schedule(config, regular_file(folder, "schedule.json"))
    if (schedule.outer.fold_id, schedule.fingerprint) != (request.fold, request.schedule):
        raise PermissionError("foreign precommitted schedule")
    if _active_thesis(tools):
        raise PermissionError("a thesis guest is already active")
    ledger.authorize(release)
    consumed = ledger.consume_once(release)
    try:
        reserve, iso_hash = attach(ledger, release, consumed, descriptor, folder, config, schedule, tools)
        validate_descriptor(root, descriptor, request, config, runtime, tools, has_iso=True)
        if media_binding(descriptor, has_iso=False) != initial_media:
            raise PermissionError("media replaced between admission and ISO assembly")
        launch(ledger, consumed, descriptor, folder, iso_hash, tools)
        verify_shutdown(descriptor, tools, seconds=7200)
        harvest(ledger, consumed, descriptor, folder, config, schedule, reserve, tools)
    except BaseException:
        ledger.quarantine(consumed.scope, "failed-execution")
        if _optional_record(folder, INTENT) is not None and _optional_record(folder, RESTORED) is None:
            restore_media(folder, consumed.scope, descriptor, ledger, tools, stop=True)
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
    verbs.add_parser("migration-check", help="check the prior private tree before a generated offline refresh")
    abort = verbs.add_parser("abort", help="terminal STOP for the exact next unconsumed fold")
    abort.add_argument("fold", type=int, choices=range(5))
    abort.add_argument("--registry-sha256", type=require_hash, required=True)
    abort.add_argument("--scope-sha256", type=require_hash, required=True)
    verbs.add_parser("close")
    args = cli.parse_args()
    root = args.root
    os.umask(0o077)
    if args.command == "migration-check":
        if args.mode != "synthetic-audit":
            raise PermissionError("offline migration check is generated-only")
        migration_check(root)
        print("No precommit or execution markers at the checked paths; reconcile historical launch evidence separately.")
        return
    with TrustedLedger(root / "host.sqlite") as ledger:
        pending = pending_media(root)
        if pending and args.command != "close":
            raise PermissionError("unresolved media ACL cleanup blocks admission")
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
        if args.command == "close" and not pending and ledger.has_preconsume_abort():
            # No unfinished launch needs cleanup after this pre-consume stop.
            print(canonical(ledger.close_batch()).decode())
            return
        tools, platform_hash = pinned_tools(root)
        if evidence["target"]["platform"] != platform_hash:
            raise PermissionError("unqualified mode or host utility identity")
        if args.command == "precommit":
            media_inventory(root, tools)
            config, runtime = runtime_config(root, args.mode)
            descriptors, universes = [], set()
            for request in registry.requests:
                folder, _ = media_paths(root, request.fold)
                descriptor = record(folder, "descriptor.json")
                validate_descriptor(root, descriptor, request, config, runtime, tools)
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
                for fold in pending:
                    request = registry.requests[fold]
                    folder, _ = media_paths(root, fold)
                    descriptor = record(folder, "descriptor.json")
                    if identity(descriptor) != request.descriptor:
                        raise PermissionError("cleanup descriptor differs from the precommit")
                    restore_media(folder, request.scope, descriptor, ledger, tools, stop=True)
                if pending_media(root):
                    raise PermissionError("media ACL reconciliation remains outstanding")
                if _active_thesis(tools):
                    raise PermissionError("an unrecognized thesis guest remains active")
                media_inventory(root, tools)
                print(canonical(ledger.close_batch()).decode())


if __name__ == "__main__":
    main()
