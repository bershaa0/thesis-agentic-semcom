#!/usr/bin/env bash
# Root-operated transient watchdog. No installed unit, enablement, or restart.
set -euo pipefail
umask 077
export PATH=/usr/sbin:/usr/bin
export LC_ALL=C
[[ $EUID = 0 && $# = 2 ]]
deployment=$1
reviewed_sha=$2
[[ $deployment = /opt/fd001-v2-generated-smoke ]]
[[ $reviewed_sha =~ ^[0-9a-f]{64}$ ]]
cd "$deployment"
[[ $(stat -c '%u:%g:%a' .) = 0:0:755 ]]
[[ $(stat -c '%u:%g:%a:%h' reviewed.sha256) = 0:0:444:1 ]]
printf '%s  reviewed.sha256\n' "$reviewed_sha" | sha256sum --check
sha256sum --strict --check reviewed.sha256
root=/home/iot/fd001-v2-physical-generated-smoke
python=$deployment/venv/bin/python3.13
runner=$deployment/run_fd001_v2_generated_lifecycle.py
lock=/run/lock/fd001-v2-protected-lane.lock
[[ ! -L $lock && $(stat -c '%u:%g:%a:%h' "$lock") = 0:1000:660:1 ]]
exec 9<>"$lock"
flock -n 9
args=("$python" -IB "$runner" --root "$root" --code-root "$deployment/source" --python "$python")
runuser -u iot -- "${args[@]}" --preflight-only
# A durable one-use marker prevents relaunch after failure, including watchdog timeout.
claim=$deployment/smoke-attempt.claim
( set -o noclobber; printf '%s %s\n' "$(date -u +%FT%TZ)" "$reviewed_sha" > "$claim" )
sync -f "$claim"
status=0
systemd-run --quiet --wait --unit=fd001-v2-generated-smoke-once \
  --property=User=iot --property=Group=iot --property=Slice=system.slice \
  --property=Type=exec --property=Restart=no --property=RuntimeMaxSec=2400s \
  --property=TimeoutStopSec=15s --property=KillMode=control-group \
  --property=MemoryMax=5G --property=CPUQuota=400% --property=OOMPolicy=kill \
  --property="ExecStopPost=${args[*]} --cleanup-only" \
  "${args[@]}" --run-once || status=$?
journalctl --sync
journalctl -u fd001-v2-generated-smoke-once.service --no-pager -o short-iso-precise > "$deployment/terminal-journal.log"
runuser -u iot -- "${args[@]}" --cleanup-only > "$deployment/terminal-cleanup.json" || status=1
printf '{"exit_code":%d,"reviewed_manifest_sha256":"%s"}\n' "$status" "$reviewed_sha" > "$deployment/terminal-status.json"
sync -f "$deployment"
exit "$status"
