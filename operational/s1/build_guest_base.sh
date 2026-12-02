#!/usr/bin/env bash
# Run only in an authorized detached guest image build environment.
set -euo pipefail
test "${1:-}" = --authorized-detached-build
src=${2:?verified allowlisted source directory}
wheels=${3:?verified CP313 wheel directory}
manifest=${4:?verified source SHA-256 manifest}
wheelmanifest=${5:?verified CP313 wheel SHA-256 manifest}
python=${6:?CPython 3.13.5 executable}
test "$("$python" -c 'import platform; print(platform.python_version())')" = 3.13.5
(cd "$src" && sha256sum --quiet -c "$manifest")
(cd "$wheels"/.. && sha256sum --quiet -c "$wheelmanifest")
test ! -e /opt/s1
install -d -m 0755 /opt/s1/source
# Copy names from the validated manifests, never a parent workspace directory.
(cd "$src" && awk '{print $2}' "$manifest" | tar -cf - -T -) |
    tar --no-same-owner -xf - -C /opt/s1/source
"$python" -m venv --without-pip /opt/s1/venv
export PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
runner=/opt/s1/venv/bin/python
PYTHONPATH="$wheels/pip-25.0.1-py3-none-any.whl" "$runner" -m pip --no-cache-dir install \
    --find-links "$wheels" pip==25.0.1 setuptools==80.9.0 wheel==0.45.1
(cd /opt/s1/source && "$runner" -m pip --no-cache-dir install --find-links "$wheels" --no-build-isolation \
    -c handoffs/CDX_phase_2_correction_constraints.txt -e '.[dev]')
"$runner" -m pip check
"$runner" -m pip list --format=freeze > /opt/s1/dependencies.txt
install -m 0644 "$src/operational/s1/s1-worker.service" /etc/systemd/system/s1-worker.service
install -d -m 0755 /run/s1/input /run/s1/output
# The custodian provisions the fixed worker, mounts and public trust separately.
# It is unsafe to enable the unit before those exact settings and identities are audited.
find /opt/s1/source -type f -print0 | sort -z | xargs -0 sha256sum > /opt/s1/installed-code.sha256
chmod -R a-w /opt/s1/source
