#!/usr/bin/env bash
# Execute only inside the separately authorized, still code-only Ubuntu guest.
set -euo pipefail
test "${1:-}" = --authorized-s2-code-only-guest
source_root=${2:?exact allowlisted source export}
source_manifest=${3:?approved GNU SHA-256 manifest}
wheel_zip=${4:?approved CP313 wheel ZIP}
python_artifact=${5:?preinstalled authenticated CPython 3.13.5 binary}
python_sha=${6:?SHA-256 of exact interpreter executable}
test "$(id -u)" = 0
systemd-detect-virt --vm --quiet
test "$(uname -m)" = x86_64
. /etc/os-release
test "$ID:$VERSION_ID" = ubuntu:24.04
test ! -e /opt/s1
test "$("$python_artifact" -c 'import platform; print(platform.python_version())')" = 3.13.5
test "$(sha256sum "$(readlink -f "$python_artifact")" | cut -d ' ' -f1)" = "$python_sha"
test "$(sha256sum "$wheel_zip" | cut -d ' ' -f1)" = 8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105

work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
# Validate path inventory before opening any member. The exact approved export
# is the only package copied into the code-only guest tree.
"$python_artifact" - "$source_root" "$source_manifest" "$work" <<'PY'
from hashlib import sha256
from pathlib import Path
import re, shutil, sys

root, manifest, work = map(Path, sys.argv[1:])
root = root.resolve()
stage = work / "source"
names = set()
single = {"pyproject.toml", "configs/s1_prospective_settings.json",
          "handoffs/CDX_phase_2_correction_constraints.txt", "tools/run_s1_pilot.py",
          "tools/run_s1_trusted.py", "tools/s1_controller.py", "tools/s1_trusted_controller.py",
          "configs/s2_prospective_settings.json", "tools/run_s2_trusted.py", "tools/s2_trusted_controller.py"}
for line in manifest.read_text().splitlines():
    digest, name = line.split("  ", 1)
    item = root / name
    controls = {"README.md", "build_guest_base.sh", "domain.xml", "s1-trusted.service"}
    allowed = (name in single or re.fullmatch(r"src/thesis_lab/[a-zA-Z0-9_]+\.py", name)
               or name in {"operational/s1/architecture_c/" + filename for filename in controls}
               or name in {"operational/s2/architecture_c/" + filename for filename in
                           ("README.md", "build_guest_base.sh", "s2-trusted.service")})
    if (not allowed or name in names or item.resolve() != item or root not in item.parents
            or not item.is_file() or sha256(item.read_bytes()).hexdigest() != digest):
        raise SystemExit("unsafe or changed code export member")
    dest = stage / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(item, dest)
    names.add(name)
if len(names) != 45 or not single <= names or not {"operational/s1/architecture_c/domain.xml", "operational/s2/architecture_c/s2-trusted.service"} <= names:
    raise SystemExit("incomplete Architecture C code export")
PY
unzip -q "$wheel_zip" -d "$work/deps"
wheels="$work/deps/wheels"
install -d -m 0755 /opt/s1
cp -R "$work/source" /opt/s1/source
install -m 0444 "$source_manifest" /opt/s1/source.sha256
"$python_artifact" -m venv --without-pip /opt/s1/venv
export PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
runner=/opt/s1/venv/bin/python
PYTHONPATH="$wheels/pip-25.0.1-py3-none-any.whl" "$runner" -m pip --no-cache-dir install \
    --find-links "$wheels" pip==25.0.1 setuptools==80.9.0 wheel==0.45.1
(cd /opt/s1/source && "$runner" -m pip --no-cache-dir install --find-links "$wheels" --no-build-isolation \
    -c handoffs/CDX_phase_2_correction_constraints.txt -e .)
"$runner" -m pip --no-cache-dir check
"$runner" -m pip --no-cache-dir list --format=freeze > /opt/s1/dependencies.txt
groupadd --gid 2111 s1-worker
useradd --uid 2111 --gid 2111 --home-dir /var/lib/s1-worker --shell /usr/sbin/nologin s1-worker
install -d -m 0700 -o 2111 -g 2111 /var/lib/s1-worker
install -d -m 0755 /run/s1/input /run/s1/output
cat > /etc/tmpfiles.d/s2-trusted.conf <<'EOF'
d /run/s1/input 0755 root root -
d /run/s1/output - - - -
EOF
cat >> /etc/fstab <<'EOF'
LABEL=S1_RESERVE /run/s1/input iso9660 ro,nodev,nosuid,noexec,nofail 0 0
LABEL=S1_OUTPUT /run/s1/output ext4 rw,nodev,nosuid,noexec,nofail 0 0
EOF
install -m 0644 /opt/s1/source/operational/s2/architecture_c/s2-trusted.service \
    /etc/systemd/system/s2-trusted.service
# This is the build guest only. Suppress interactive access in the frozen base.
systemctl --root=/ mask getty@.service serial-getty@.service ssh.service ssh.socket
systemctl --root=/ enable s2-trusted.service
"$runner" - <<'PY'
from hashlib import sha256
from importlib.metadata import distributions
from pathlib import Path
from thesis_lab.s1_scope import canonical
from thesis_lab.s2_scope import Settings

target = Path("/opt/s1")
config = target / "source/configs"
settings = Settings((config / "s2_prospective_settings.json").read_bytes(), (config / "s1_prospective_settings.json").read_bytes())
deps = canonical(sorted((d.metadata["Name"].casefold(), d.version) for d in distributions()))
runtime = {
    "schema": "s2-c-runtime-v1", "code": sha256((target / "source.sha256").read_bytes()).hexdigest(),
    "settings": settings.fingerprint, "python": "3.13.5", "dependencies": sha256(deps).hexdigest(),
    "wheels": "8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105",
    "uid": 2111, "gid": 2111, "os": "ubuntu-24.04-amd64", "mounts": "fixed-iso9660-ro-ext4-rw",
}
(target / "runtime.json").write_bytes(canonical(runtime))
PY
chmod -R a-w /opt/s1/source
chmod 0444 /opt/s1/runtime.json /opt/s1/dependencies.txt
