set -euo pipefail
export LC_ALL=C
r=$1
src=/home/iot/fd001-v2-physical-generated-smoke-media/base.qcow2
fixture=$r/fixture
mkdir -m 0700 "$fixture"
chown iot:iot "$fixture"
chmod 0755 "$r"
python3 -B - "$r" <<'PY'
import runpy,sys
from pathlib import Path
root=Path(sys.argv[1])
code=runpy.run_path(str(root/'stage_fd001_v2_generated_smoke.py'))
code["build_guestfish_appliance"](root, root/'shim-source.sh')
PY
printf 'Component tooling and fixed appliance bytes\n'
sha256sum /usr/bin/guestfish /usr/bin/supermin "$r"/guestfish-appliance/{kernel,initrd,root} "$r/fd001_v2_generated_guestfish.sh"
runuser -u iot -- env -i PATH=/usr/sbin:/usr/bin LC_ALL=C bash -s -- "$r" "$src" <<'SH'
set -euo pipefail
r=$1
source=$2
cd "$r/fixture"
cp --reflink=auto --sparse=always "$source" base.qcow2
chmod 0400 base.qcow2
base=$PWD/base.qcow2
overlay=$PWD/overlay.qcow2
expected=dc1f6002cb6c0d97d52a99231cf9628f2def1429db1c5b3ae208cc34eae65d3c
printf '%s  %s\n' "$expected" "$base" | sha256sum -c
qemu-img create -f qcow2 -F qcow2 -b "$base" "$overlay"
qemu-img info --output=json --backing-chain "$overlay" | python3 -c 'import json,sys;c=json.load(sys.stdin);assert len(c)==2 and c[0]["full-backing-filename"]==sys.argv[1] and c[1]["filename"]==sys.argv[1]; print("backing chain verified")' "$base"
shim=$r/fd001_v2_generated_guestfish.sh
unit=/etc/systemd/system/s2-trusted.service
link=/etc/systemd/system/multi-user.target.wants/s2-trusted.service
"$shim" --ro --format=qcow2 -a "$overlay" -m /dev/sda1 is-file "$unit" | grep -Fx true
"$shim" --ro --format=qcow2 -a "$overlay" -m /dev/sda1 is-symlink "$link" | grep -Fx false
"$shim" --rw --format=qcow2 -a "$overlay" -m /dev/sda1 ln-s "$unit" "$link" : sync
"$shim" --ro --format=qcow2 -a "$overlay" -m /dev/sda1 readlink "$link" | grep -Fx "$unit"
"$shim" --ro --format=qcow2 -a "$base" -m /dev/sda1 is-symlink "$link" | grep -Fx false
printf '%s  %s\n' "$expected" "$base" | sha256sum -c
qemu-img check "$overlay"
echo component_checks=PASS
SH
