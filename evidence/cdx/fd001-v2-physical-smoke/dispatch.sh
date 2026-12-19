set -euo pipefail
export LC_ALL=C
d=/opt/fd001-v2-generated-smoke
r=/home/iot/fd001-v2-physical-generated-smoke
p=/var/lib/libvirt/images/fd001-v2-architecture-c
lock=/run/lock/fd001-v2-protected-lane.lock
[[ $(hostname) = rancher-server ]]
[[ ! -L $lock && $(stat -c '%u:%g:%a:%h:%s:%i:%d' "$lock") = 0:1000:660:1:0:11:29 ]]
exec 9<"$lock"
flock -n 9
[[ $(stat -Lc '%i:%d' /proc/$$/fd/9) = 11:29 ]]
for name in smoke-attempt.claim terminal-journal.log terminal-status.json terminal-cleanup.json; do
  [[ ! -e $d/$name && ! -L $d/$name ]]
done
for dir in "$r" "$r-media"; do
  [[ $(realpath "$dir") = "$dir" && $(stat -c '%u:%g:%a' "$dir") = 1000:1000:700 ]]
  for k in {0..4}; do
    f=$dir/fold$k
    [[ $(realpath "$f") = "$f" && $(stat -c '%u:%g:%a' "$f") = 1000:1000:700 && -z $(ls -A "$f") ]]
  done
done
printf '%s\n' \
 '499c3dc2365ce33323100ab57b0e29acc5581ea8a3a2b49aea06b6722e0384f7  /etc/machine-id' \
 "ce8aacfc51dca2628edf87901336f21d0443bb9961d8523e727f33d76c2c77e2  $p/ubuntu-24.04-server-cloudimg-amd64.img" \
 "dc1f6002cb6c0d97d52a99231cf9628f2def1429db1c5b3ae208cc34eae65d3c  $p/fd001-v2-worker-candidate.qcow2" \
 "6e1593e91910128d8f278c4b81b65fcd235c85bcde0113e4107e5196c32d2366  $d/reviewed.sha256" | sha256sum -c
sha256sum --strict --quiet -c "$d/reviewed.sha256"
[[ $(virsh -c qemu:///system list --all | awk 'NR>2 && NF{$1=$1;print}') = '- minikube shut off' ]]
[[ $(virsh -c qemu:///system net-list --all | awk 'NR>2 && NF{$1=$1;print}') = $'default active yes yes\nmk-minikube active yes yes' ]]
[[ $(systemctl show fd001-v2-generated-smoke-once.service -p LoadState -p ActiveState) = $'LoadState=not-found\nActiveState=inactive' ]]
[[ -z $(systemctl list-units 'fd001-v2-*' --type=service --state=active --no-legend) ]]
for path in /opt/fd001-v2-watchdog /etc/fd001-v2-watchdog; do [[ ! -e $path && ! -L $path ]]; done
runuser -u iot -- "$d/venv/bin/python3.13" -IB "$d/run_fd001_v2_generated_lifecycle.py" --root "$r" --code-root "$d/source" --python "$d/venv/bin/python3.13" --preflight-only
echo "preflight_pass lock=11:29 claim_unused=true all_ten_folds_empty=true manifest_verified=true"
date -u +%FT%TZ
flock -u 9
exec 9<&-
status=0
sudo /opt/fd001-v2-generated-smoke/run_fd001_v2_generated_watchdog.sh /opt/fd001-v2-generated-smoke 6e1593e91910128d8f278c4b81b65fcd235c85bcde0113e4107e5196c32d2366 || status=$?
echo "wrapper_terminal_exit=$status"
exit "$status"
