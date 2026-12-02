"""Offline libvirt harness. Importable interfaces; no automatic host execution."""

from dataclasses import dataclass
from hashlib import file_digest
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import stat
import subprocess
import time
from uuid import UUID
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

from thesis_lab.s1_control import verify_receipt
from thesis_lab.s1_scope import (CertifiedReservePackage, canonical, identity, parse,
                                 regular_file, require_hash, sha)


def file_hash(path):
    with Path(path).open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def safe_path(root, filename, *, exists=True):
    path = Path(filename)
    root = Path(root)
    if (not root.is_absolute() or root.resolve() != root or root.stat().st_mode & 0o077
            or not path.is_absolute() or path.resolve() != path or root not in path.parents
            or not re.fullmatch(r"[a-zA-Z0-9_./-]+", str(path))):
        raise PermissionError("paths must be exact within the private control tree")
    if exists and not stat.S_ISREG(path.stat().st_mode):
        raise PermissionError("expected private regular disk file")
    return path


@dataclass(frozen=True)
class Binaries:
    virsh: str
    qemu_img: str
    mkfs_ext4: str
    guestfish: str
    xorriso: str

    def call(self, kind, *args):
        program = getattr(self, kind)
        if not Path(program).is_absolute():
            raise PermissionError("pinned absolute platform binary required")
        return subprocess.run((program, *map(str, args)), check=True, capture_output=True,
                              env={"PATH": "/usr/sbin:/usr/bin", "LC_ALL": "C"}).stdout

    def vm(self, *args):
        return self.call("virsh", "-c", "qemu:///system", *args)


def build_base_manifest(root, base, runtime, code):
    path = safe_path(root, base)
    if path.stat().st_mode & 0o222:
        raise PermissionError("base must be immutable under host write permissions")
    return {"schema": 1, "path": str(path), "sha256": file_hash(path),
            "runtime": require_hash(runtime), "code": require_hash(code)}


def verify_offline():
    for item in Path("/sys/class/net").iterdir():
        if item.name != "lo" and int((item / "flags").read_text().strip(), 16) & 1:
            raise PermissionError("host network interface remains administratively up")


def prepare_private_disks(descriptor, root, tools):
    base = safe_path(root, descriptor["base"])
    overlay = safe_path(root, descriptor["overlay"], exists=False)
    output = safe_path(root, descriptor["output"], exists=False)
    if (base.stat().st_mode & 0o222 or file_hash(base) != descriptor["base_hash"]
            or any(path.exists() for path in (overlay, output)) or type(descriptor["output_bytes"]) is not int
            or descriptor["output_bytes"] <= 0):
        raise PermissionError("refuse writable, altered or reused staged disks")
    base_chain = json.loads(tools.call("qemu_img", "info", "--output=json", "--backing-chain", str(base)))
    if len(base_chain) != 1 or base_chain[0]["format"] != "qcow2":
        raise PermissionError("unexpected base backing chain")
    tools.call("qemu_img", "create", "-f", "qcow2", "-F", "qcow2", "-b", base, overlay)
    overlay.chmod(0o600)
    with output.open("xb") as stream:
        stream.truncate(descriptor["output_bytes"])
    output.chmod(0o600)
    tools.call("mkfs_ext4", "-F", "-m", "0", "-E",
               f'root_owner={descriptor["uid"]}:{descriptor["gid"]}', output)


def validate_launch_descriptor(descriptor, root, request, base_manifest, *, prepared=True):
    fields = {"schema", "uuid", "name", "study", "fold", "stage", "run", "label_model", "label",
              "service_uid", "uid", "gid", "vcpus", "memory", "base", "base_hash", "overlay", "overlay_hash",
              "input", "input_hash", "output", "output_hash", "output_bytes", "serial", "runtime", "code",
              "config", "schedule", "domain_template", "native_hash", "policy"}
    if (set(descriptor) != fields or descriptor["schema"] != 1
            or descriptor["policy"] != "offline-kvm-readonly-iso-v1"
            or identity(descriptor) != request.descriptor):
        raise PermissionError("unapproved launch descriptor")
    for field in ("study", "fold", "stage", "run", "runtime", "code", "config", "schedule"):
        if descriptor[field] != getattr(request, field):
            raise PermissionError("launch descriptor and release differ")
    if (str(UUID(descriptor["uuid"])) != descriptor["uuid"]
            or descriptor["name"] != f's1-{request.study}-{request.run}'
            or descriptor["label_model"] not in {"selinux", "apparmor"}
            or re.fullmatch(r"[a-zA-Z0-9_:.\-,]+", descriptor["label"]) is None
            or any(type(descriptor[k]) is not int or descriptor[k] <= 0 for k in
                   ("service_uid", "uid", "gid", "memory", "vcpus", "output_bytes"))):
        raise PermissionError("invalid pinned VM identity, resources or confinement")
    if base_manifest != {
        "schema": 1, "path": descriptor["base"], "sha256": descriptor["base_hash"],
        "code": descriptor["code"], "runtime": descriptor["runtime"],
    }:
        raise PermissionError("base manifest differs from authorized descriptor")
    listed = [safe_path(root, descriptor[k], exists=k != "serial" and (k != "input" or prepared))
              for k in ("base", "overlay", "input", "output", "serial")]
    if len(set(listed)) != len(listed) or listed[-1].exists():
        raise PermissionError("shared or reused launch path")
    if not prepared and Path(descriptor["input"]).exists():
        raise PermissionError("input ISO may not predate a consumed release")
    for name in ("base", "input") if prepared else ("base",):
        if Path(descriptor[name]).stat().st_mode & 0o222:
            raise PermissionError("base and input must be read-only on the host")
    for name in ("overlay", "output"):
        info = Path(descriptor[name]).stat()
        if info.st_uid != descriptor["service_uid"] or info.st_mode & 0o077 or info.st_nlink != 1:
            raise PermissionError("writable disks must be private under the declared QEMU identity")

    if descriptor["input_hash"] != request.data:
        raise PermissionError("input descriptor must bind the precommitted certified payload")
    for field in ("base_hash", "overlay_hash", "output_hash", "input_hash", "domain_template", "native_hash"):
        require_hash(descriptor[field])



def precommit_study(ledger, requests, approval, descriptors, root, base_manifest):
    if len(descriptors) != 5 or len(requests) != 5:
        raise PermissionError("five exact precommitted domain descriptors required")
    durable = []
    for request, descriptor in zip(requests, descriptors):
        validate_launch_descriptor(descriptor, root, request, base_manifest, prepared=False)
        durable.extend(descriptor[name] for name in ("overlay", "input", "output", "serial"))
    if (len(set(durable)) != 20
            or any(len({descriptor[field] for descriptor in descriptors}) != 5
                   for field in ("uuid", "uid", "gid", "label"))):
        raise PermissionError("domain identities and fold-private paths must not be shared")
    ledger.precommit(requests, approval)

def render_domain(template, descriptor):
    raw = Path(template).read_bytes()
    if sha(raw) != descriptor["domain_template"]:
        raise PermissionError("unexpected domain template")
    xml = raw.decode("utf-8").format_map({key: escape(str(value), {'"': "&quot;"})
                                        for key, value in descriptor.items()})
    tree = ET.fromstring(xml)
    root_tags = [node.tag for node in tree]
    if (tree.attrib != {"type": "kvm"} or root_tags != [
        "name", "uuid", "memory", "currentMemory", "vcpu", "os", "cpu",
        "on_poweroff", "on_reboot", "on_crash", "seclabel", "devices",
    ]):
        raise PermissionError("unexpected libvirt domain capability")
    expected = ROOT_TEMPLATE.format_map({key: escape(str(value), {'"': "&quot;"})
                                         for key, value in descriptor.items()})
    if ET.tostring(tree) != ET.tostring(ET.fromstring(expected)):
        raise PermissionError("domain XML differs from the fixed interface")
    return xml



def prepare_input_iso(ledger, receipt, descriptor, root, tools, package, config, schedule):
    """Build the final exact ISO only after durable consume; receipt is on the ISO."""
    request = verify_receipt(receipt, ledger.trust)
    if request.descriptor != identity(descriptor) or descriptor["input_hash"] != request.data:
        raise PermissionError("unauthorized certified input destination")
    image = safe_path(root, descriptor["input"], exists=False)
    if image.exists():
        raise PermissionError("refuse existing input image")
    ledger.start_input(receipt, descriptor)
    try:
        reserve = CertifiedReservePackage.open(package, config, schedule, receipt, ledger.trust)
        with TemporaryDirectory(dir=root) as work:
            staging = Path(work)
            staged = staging / "package"
            staged.mkdir(mode=0o755)
            for path, raw in (
                (staged / "reserve.csv", reserve.rows_bytes),
                (staged / "endpoints.json", reserve.endpoints_bytes),
                (staged / "certificate.json", reserve.certificate),
                (staging / "schedule.json", canonical(schedule)),
                (staging / "consumed.json", canonical(receipt)),
            ):
                path.write_bytes(raw)
                path.chmod(0o444)
            # -file-mode/-dir-mode are written inside the ISO. Host access
            # remains restricted by the private parent and the final mode.
            tools.call("xorriso", "-as", "mkisofs", "-R", "-V", "S1_INPUT", "-uid", "0", "-gid", "0",
                       "-file-mode", "0444", "-dir-mode", "0555", "-o", image, staging)
        image.chmod(0o400)
        return ledger.seal_input(receipt, descriptor, file_hash(image))
    except BaseException:
        ledger.record_terminal(request, "STOP")
        raise


def launch_once(ledger, receipt, descriptor, base_manifest, root, template, tools, *, iso_seal,
                domain_file, verify_platform=verify_offline):
    request = verify_receipt(receipt, ledger.trust)
    validate_launch_descriptor(descriptor, root, request, base_manifest)
    domain_file = safe_path(root, domain_file, exists=False)
    verify_platform()
    if tools.vm("list", "--name").strip():
        raise PermissionError("only one active domain is allowed")
    for key in ("base", "overlay", "output"):
        if file_hash(descriptor[key]) != descriptor[f"{key}_hash"]:
            raise PermissionError("disk differs from approved launch")
    chain = json.loads(tools.call("qemu_img", "info", "--output=json", "--backing-chain", descriptor["overlay"]))
    if [(item["filename"], item["format"]) for item in chain] != [
        (descriptor["overlay"], "qcow2"), (descriptor["base"], "qcow2"),
    ]:
        raise PermissionError("unexpected overlay backing chain")
    xml = render_domain(template, descriptor)
    # Persist one-use launch state before reading the ISO or creating/attaching the domain.
    bound_iso = ledger.launch_once(receipt, descriptor, iso_seal)
    try:
        if file_hash(descriptor["input"]) != bound_iso:
            raise PermissionError("input ISO differs from signed descriptor")
        with domain_file.open("x", encoding="utf-8") as file:
            file.write(xml)
        native = tools.vm("domxml-to-native", "qemu-argv", domain_file)
        if sha(native) != descriptor["native_hash"] or re.search(rb"virtiofs|9pfs|guest.agent|-netdev\b|-virtfs\b|vfio|spicevmc|usb-host|vhost-user",
                     native, re.IGNORECASE):
            raise PermissionError("unexpected device in native QEMU configuration")
        tools.vm("create", domain_file)
        if descriptor["name"].encode() not in tools.vm("list", "--name").splitlines():
            raise PermissionError("unwitnessed domain launch")
    except BaseException:
        ledger.record_terminal(request, "STOP")
        raise


def verify_shutdown(descriptor, tools, seconds=0):
    deadline = time.monotonic() + seconds
    while descriptor["name"].encode() in tools.vm("list", "--all", "--name").splitlines():
        # A transient guest disappears only after shutdown and disk detachment.
        if time.monotonic() >= deadline:
            raise PermissionError("guest still exists; retain and quarantine its disks")
        time.sleep(1)



def shutdown_stopped_run(ledger, receipt, descriptor, tools):
    """Stop an exact witnessed failed transient VM and burn its run."""
    request = verify_receipt(receipt, ledger.trust)
    if request.descriptor != identity(descriptor) or request.scope not in ledger.reconcile():
        raise PermissionError("shutdown requires an exact incomplete consumed run")
    try:
        if descriptor["name"].encode() in tools.vm("list", "--name").splitlines():
            if tools.vm("domuuid", descriptor["name"]).strip() != descriptor["uuid"].encode():
                raise PermissionError("active domain identity is unexpected")
            tools.vm("destroy", descriptor["uuid"])
        verify_shutdown(descriptor, tools)
    finally:
        ledger.record_terminal(request, "STOP")

def harvest_sealed_output(ledger, receipt, descriptor, root, tools, sealed_dir):
    request = verify_receipt(receipt, ledger.trust)
    if request.descriptor != identity(descriptor):
        raise PermissionError("harvest descriptor does not match the consumed run")
    verify_shutdown(descriptor, tools)
    disk = safe_path(root, descriptor["output"])
    if Path(sealed_dir).stat().st_mode & 0o077:
        raise PermissionError("sealed result location must be private")
    output = safe_path(root, Path(sealed_dir) / "result.json", exists=False)
    guestfish = ("--ro", "--format=raw", "-a", disk, "-m", "/dev/sda")
    ledger.start_harvest(request)
    try:
        if set(tools.call("guestfish", *guestfish, "ls", "/").splitlines()) != {b"result.json", b"lost+found"}:
            raise PermissionError("unexpected guest output inventory")
        if tools.call("guestfish", *guestfish, "ls", "/lost+found").strip():
            raise PermissionError("unexpected files in guest filesystem recovery directory")
        if (tools.call("guestfish", *guestfish, "is-symlink", "/result.json").strip() != b"false"
                or tools.call("guestfish", *guestfish, "is-file", "/result.json").strip() != b"true"
                or output.exists()):
            raise PermissionError("unsafe sealed output member")
        tools.call("guestfish", *guestfish, "download", "/result.json", output)
        output.chmod(0o400)
        raw = output.read_bytes()
        result = parse(raw)
        if (set(result) != {"schema", "scope", "receipt", "scientific_hash", "science"}
                or result["schema"] != 1 or result["scope"] != request.scope
                or result["receipt"] != identity(receipt) or result["scientific_hash"] != identity(result["science"])):
            raise PermissionError("result seal or pilot lineage is invalid")
        manifest = ledger.signer.sign("S1-sealed-output", {"scope": request.scope,
                    "descriptor": request.descriptor, "result": sha(raw), "scientific": result["scientific_hash"]})
        path = safe_path(root, output.with_name("sealed.json"), exists=False)
        with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o400), "wb") as file:
            file.write(canonical(manifest))
            file.flush()
            os.fsync(file.fileno())
        ledger.record_terminal(request, "SEALED", identity(manifest))
        return manifest
    except BaseException:
        ledger.record_terminal(request, "STOP")
        raise


# Fixed code-side XML schema. An independently edited template cannot expand it.
ROOT_TEMPLATE = '''
<domain type="kvm">
  <name>{name}</name>
  <uuid>{uuid}</uuid>
  <memory unit="MiB">{memory}</memory>
  <currentMemory unit="MiB">{memory}</currentMemory>
  <vcpu placement="static">{vcpus}</vcpu>
  <os><type arch="x86_64" machine="q35">hvm</type><boot dev="hd"/></os>
  <cpu mode="host-passthrough"/>
  <on_poweroff>destroy</on_poweroff>
  <on_reboot>destroy</on_reboot>
  <on_crash>destroy</on_crash>
  <seclabel type="static" model="{label_model}" relabel="no"><label>{label}</label></seclabel>
  <devices>
    <disk type="file" device="disk">
      <driver name="qemu" type="qcow2" cache="none"/>
      <source file="{overlay}"/><target dev="vda" bus="virtio"/>
    </disk>
    <disk type="file" device="cdrom">
      <driver name="qemu" type="raw"/><source file="{input}"/><target dev="sda" bus="sata"/><readonly/>
    </disk>
    <disk type="file" device="disk">
      <driver name="qemu" type="raw" cache="none"/>
      <source file="{output}"/><target dev="vdb" bus="virtio"/>
    </disk>
    <controller type="usb" model="none"/>
    <serial type="file"><source path="{serial}"/><target port="0"/></serial>
    <memballoon model="none"/>
    <video><model type="none"/></video>
  </devices>
</domain>
'''
