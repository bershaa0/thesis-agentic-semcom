set -Eeuo pipefail
export LC_ALL=C
umask 077
pool=/var/lib/libvirt/images/fd001-v2-architecture-c
base=$pool/ubuntu-24.04-server-cloudimg-amd64.img
dest=$pool/fd001-v2-worker-candidate.qcow2
stage=/tmp/fd001-v2-offline-runtime-gs778fr_
payload=$stage/payload
original=ce8aacfc51dca2628edf87901336f21d0443bb9961d8523e727f33d76c2c77e2
manifest=8e8daeb48c1d3e527aa8900f65963debb1e1e30b6caf505ec1dee16d7f9199b3
run=$(mktemp -d /var/tmp/fd001-v2-customization.XXXXXXXX)
echo "receipt_directory=$run"
exec > >(tee -a "$run/receipt.log") 2>&1
root=$run/root
mkdir "$root"
attached=0
dev=
cleanup() {
  result=$?
  trap - EXIT
  if mountpoint -q "$root"; then umount "$root" || result=1; fi
  if ((attached)) && ! mountpoint -q "$root"; then
    qemu-nbd --disconnect "$dev" || result=1
    udevadm settle || result=1
    [[ $(blockdev --getsize64 "$dev") == 0 && ! -e /sys/class/block/${dev##*/}/pid ]] || result=1
  fi
  if mountpoint -q "$root"; then result=1; else rmdir "$root" || result=1; fi
  echo "terminal_exit=$result"
  exit "$result"
}
trap cleanup EXIT
trap 'echo "error_line=$LINENO command=$BASH_COMMAND"' ERR
trap 'exit 143' TERM
exec 9>/run/lock/fd001-v2-offline.lock
flock -n 9
reserve() {
  read -r total avail < <(df -B1 --output=size,avail / | tail -1)
  echo "host_total=$total host_available=$avail required_margin=$1"
  ((avail - $1 >= (total + 4) / 5))
  [[ $(findmnt -n -o SOURCE,FSTYPE -T "$pool") == '/dev/nvme0n1p2 ext4' ]]
}
geometry() {
  qemu-img info --output=json --backing-chain "$1" | tee "$run/$2.json"
  python3 - "$run/$2.json" <<'PY'
import json,sys
chain=json.load(open(sys.argv[1]))
assert len(chain)==1
i=chain[0]
d=i["format-specific"]["data"]
assert i["format"]=="qcow2" and i["virtual-size"]==3758096384 and i["actual-size"]<=2**32
assert not any("backing" in key for key in i)
assert "data-file" not in d and not d.get("corrupt")
PY
}
date -u +%FT%TZ
[[ $(virsh -c qemu:///system pool-uuid fd001-v2-architecture-c) == 1026e6e6-8374-48db-8783-ebca11bc410d ]]
[[ $(realpath "$base") == "$base" && $(stat -c '%u:%g:%a:%h' "$base") == 0:0:444:1 ]]
printf '%s  %s\n' "$original" "$base" | sha256sum -c
geometry "$base" original
[[ -f $dest && ! -L $dest && $(stat -c '%i:%u:%g:%a:%h' "$dest") == 27792257:0:0:600:1 ]]
printf '%s  %s\n' 638951a6f2ff6c17bd3d5181f7effc1b2ccb6e94a836544c536468b5c88b9896 "$dest" | sha256sum -c
reserve 4294967296
for tool in qemu-img qemu-nbd systemd-sysusers systemctl mount umount; do sha256sum "$(command -v "$tool")"; done
runuser -u sentinelx -- python3 -B "$stage/source/operational/s2/guest-runtime/verify_payload.py" "$payload" "$manifest"
for candidate in /dev/nbd{15..0}; do
  [[ -b $candidate && ! -e /sys/class/block/${candidate##*/}/pid && $(blockdev --getsize64 "$candidate") == 0 ]] || continue
  dev=$candidate
  break
done
[[ -n $dev ]]
geometry "$dest" converted
reserve 1073741824
qemu-nbd --format=qcow2 --connect="$dev" "$dest"
attached=1
for attempt in {1..20}; do
  [[ $(blockdev --getsize64 "$dev") == 3758096384 ]] && break
  sleep 1
done
[[ $(blockdev --getsize64 "$dev") == 3758096384 ]]
blockdev --rereadpt "$dev"
udevadm settle
for attempt in {1..15}; do
  lsblk -lnpo FSTYPE "$dev" | grep -qx ext4 && break
  sleep 1
done
lsblk -b -o PATH,TYPE,SIZE,FSTYPE,LABEL,PARTUUID "$dev"
mapfile -t roots < <(lsblk -lnpo PATH,FSTYPE,LABEL "$dev" | awk '$2=="ext4" && $3=="cloudimg-rootfs"{print $1}')
[[ ${#roots[@]} == 1 && ${roots[0]} == "$dev"p* ]]
part=${roots[0]}
mount -t ext4 -o ro,noload,nodev,nosuid,noexec "$part" "$root"
python3 - "$root" "$payload" <<'PY'
import json,os,shutil,sys
from pathlib import Path
r,p=map(Path,sys.argv[1:])
def inside(name):
    t=r/name
    assert t.resolve().is_relative_to(r),name
    return t
def regular(name):
    t=inside(name)
    assert t.is_file(),name
    return t.read_text()
release=regular("usr/lib/os-release")
assert 'ID=ubuntu' in release.splitlines() and 'VERSION_ID="24.04"' in release.splitlines()
status=regular("var/lib/dpkg/status")
libc=next(s for s in status.split("\n\n") if s.startswith("Package: libc6\n"))
assert "Architecture: amd64" in libc and "Version: 2.39-" in libc
print("Ubuntu 24.04", [x for x in libc.splitlines() if x.startswith(("Architecture:","Version:"))])
for name in ("etc/passwd","etc/group"):
    assert not any(row.split(":")[0]=="s1-worker" or row.split(":")[2]=="2111" for row in regular(name).splitlines() if row)
for name in ("opt/s1","var/lib/s1-worker"):
    assert inside(name).parent.resolve()==inside(name).parent and not os.path.lexists(r/name)
for name in ("etc","opt","var/lib"):
    assert inside(name).resolve()==r/name
lines=[s.split() for s in regular("etc/fstab").splitlines() if s.strip() and not s.lstrip().startswith("#")]
for line in lines:
    assert not set(line[:2]) & {"LABEL=S1_RESERVE","LABEL=S1_OUTPUT","/run/s1/input","/run/s1/output"}
for entry in json.loads((p/"payload.json").read_bytes()):
    name=entry["path"]
    if not name.startswith("etc/"):
        continue
    t=inside(name)
    assert t.parent.resolve()==t.parent
    if "sha256" in entry:
        assert not os.path.lexists(t),name
    elif os.path.lexists(t):
        assert t.is_dir() and not t.is_symlink(),name
assert shutil.disk_usage(r).free >= 433214615
PY
readelf -h "$root/usr/lib/x86_64-linux-gnu/libc.so.6" | grep -E 'Class:|Machine:'
df -B1 "$root"
findmnt -n "$root"
for unit in ssh.service ssh.socket sshd.service getty@.service serial-getty@.service; do
  for path in etc/systemd/system usr/lib/systemd/system; do
    if [[ -L $root/$path/$unit ]]; then printf '%s -> %s\n' "$path/$unit" "$(readlink "$root/$path/$unit")"; fi
  done
  [[ ! -e $root/etc/systemd/system/$unit && ! -L $root/etc/systemd/system/$unit ]]
done
umount "$root"
mount -t ext4 -o rw,nodev,nosuid,noexec "$part" "$root"
cp -a --no-preserve=ownership "$payload/opt/s1" "$root/opt/s1"
python3 - "$root" "$payload" <<'PY'
import json,shutil,sys
from pathlib import Path
r,p=map(Path,sys.argv[1:])
for entry in json.loads((p/"payload.json").read_bytes()):
    name=entry["path"]
    if name.startswith("etc/"):
        t=r/name
        if "sha256" in entry:
            shutil.copy2(p/name,t)
        elif not t.exists():
            t.mkdir(mode=int(entry["mode"],8))
            t.chmod(int(entry["mode"],8))
PY
systemd-sysusers --root="$root" fd001-v2.conf
awk -F: '$3==2111 && $4==2111 && $7~/\/nologin$/ {print; found++} END{exit found!=1}' "$root/etc/passwd"
awk -F: '$3==2111 {print; found++} END{exit found!=1}' "$root/etc/group"
install -d -m0700 -o2111 -g2111 "$root/var/lib/s1-worker"
printf '\n' >> "$root/etc/fstab"
cat "$payload/etc/fd001-v2-fstab.fragment" >> "$root/etc/fstab"
for unit in ssh.service ssh.socket sshd.service getty@.service serial-getty@.service; do
  systemctl --root="$root" mask "$unit"
  [[ $(readlink "$root/etc/systemd/system/$unit") == /dev/null ]]
done
state=$(systemctl --root="$root" is-enabled s2-trusted.service || :)
[[ $state == disabled ]]
echo "worker_unit_state=$state"
[[ -z $(find "$root/etc/systemd/system" -path '*/s2-trusted.service' -type l -print) ]]
stat -c '%a %u %g %n' "$root/var/lib/s1-worker"
[[ $(stat -c '%a:%u:%g' "$root/var/lib/s1-worker") == 700:2111:2111 ]]
tail -n2 "$root/etc/fstab" | tee "$run/fstab"
cmp "$run/fstab" "$payload/etc/fd001-v2-fstab.fragment"
cat "$root/etc/systemd/system/s2-trusted.service.d/10-fd001-v2-deadline.conf"
python3 - "$root" "$payload" <<'PY'
import hashlib,json,os,stat,sys
from pathlib import Path
r,p=map(Path,sys.argv[1:])
entries=json.loads((p/"payload.json").read_bytes())
expected={e["path"] for e in entries if e["path"].startswith("opt/s1/")}
assert expected=={f.relative_to(r).as_posix() for f in (r/"opt/s1").rglob("*")}
for e in entries:
    path=e["path"]
    f=r/path
    s=f.lstat()
    if path.startswith("etc") and "sha256" not in e:
        assert stat.S_ISDIR(s.st_mode)
        continue
    assert (s.st_uid,s.st_gid)==(0,0),path
    assert f"{stat.S_IMODE(s.st_mode):04o}"==e["mode"],path
    if "link" in e:
        assert os.readlink(f)==e["link"],path
    elif "sha256" in e:
        with f.open("rb") as stream:
            assert hashlib.file_digest(stream,"sha256").hexdigest()==e["sha256"],path
    else:
        assert stat.S_ISDIR(s.st_mode),path
print("verified_payload_entries",len(entries))
PY
sha256sum "$root/opt/s1/runtime.json" "$root/opt/s1/source.sha256" "$root/opt/s1/venv/bin/python3.13"
df -B1 "$root"
sync -f "$root"
umount "$root"
tune2fs -l "$part" | grep -E 'Filesystem state:|Block count:|Block size:|Free blocks:|Reserved block count:|Filesystem UUID:'
qemu-nbd --disconnect "$dev"
udevadm settle
[[ $(blockdev --getsize64 "$dev") == 0 && ! -e /sys/class/block/${dev##*/}/pid ]]
attached=0
! mountpoint -q "$root"
echo "cleanup_verified device=$dev detached=true unmounted=true"
chmod 0400 "$dest"
qemu-img check "$dest"
geometry "$dest" final
stat -c 'mode=%a owner=%u:%g size=%s block_count=%b block_unit=%B %n' "$base" "$dest"
reserve 0
printf '%s  %s\n' "$original" "$base" | sha256sum -c
sha256sum "$dest"
date -u +%FT%TZ
