"""Fixed batch entry point for the installed offline guest."""

from pathlib import Path
import os
import platform

from thesis_lab.s1_control import Trust, verify_receipt
from thesis_lab.s1_pilot import run_pilot
from thesis_lab.s1_scope import CertifiedReservePackage, PilotConfig, load_schedule, parse, regular_file

INPUT = Path("/run/s1/input")
OUTPUT = Path("/run/s1/output")
INSTALL = Path("/opt/s1")


def verify_mounts():
    expected = {str(INPUT): ("iso9660", "ro"), str(OUTPUT): ("ext4", "rw")}
    mounted = {}
    for entry in Path("/proc/self/mountinfo").read_text().splitlines():
        details, filesystem = entry.split(" - ", 1)
        fields = details.split()
        if fields[4] in expected:
            kind, write = expected[fields[4]]
            options = set(fields[5].split(","))
            if (filesystem.split()[0] != kind or not {write, "nodev", "nosuid", "noexec"} <= options
                    or fields[4] in mounted):
                raise PermissionError("worker disk does not match fixed filesystem and mount policy")
            mounted[fields[4]] = kind
    if mounted.keys() != expected.keys():
        raise PermissionError("fixed input and output mounts are required")


def main():
    if os.getuid() == 0:
        raise PermissionError("guest worker must be nonroot")
    verify_mounts()
    local = parse(regular_file(INSTALL, "runtime.json"))
    if any(Path(item[3]).name != item[3] or not item[3].endswith(".pem") for item in local["trust"]):
        raise PermissionError("trust must refer to exact local public key files")
    trust = Trust(tuple(local["openssl"]), tuple((mode, role, digest, INSTALL / name)
                  for mode, role, digest, name in local["trust"]))
    receipt = parse(regular_file(INPUT, "consumed.json"))
    request = verify_receipt(receipt, trust)
    if os.getuid() != local["uid"] or os.getgid() != local["gid"]:
        raise PermissionError("guest worker identity differs from bound runtime")
    config = PilotConfig(request.mode, local["code"], local["runtime"],
                         regular_file(INSTALL / "source/configs", "s1_prospective_settings.json"))
    if platform.python_version() != config.settings["python"]:
        raise RuntimeError("guest Python version differs from pinned runtime")
    schedule = load_schedule(config, regular_file(INPUT, "schedule.json"))
    reserve = CertifiedReservePackage.open(INPUT / "package", config, schedule, receipt, trust)
    result = run_pilot(config, schedule, reserve, receipt, trust)
    with os.fdopen(os.open(OUTPUT / "result.json", os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_WRONLY,
                           0o400), "wb") as stream:
        stream.write(result)
        stream.flush()
        os.fsync(stream.fileno())


if __name__ == "__main__":
    main()
