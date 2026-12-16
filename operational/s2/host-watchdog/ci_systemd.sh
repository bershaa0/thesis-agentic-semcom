#!/usr/bin/env bash
# Disposable GitHub Actions VM only. Uses one shortened, generated process-group fixture.
set -euo pipefail
test "${GITHUB_ACTIONS:-}" = true
test "$(ps -p 1 -o comm=)" = systemd
root=$(mktemp -d /run/fd001-ci.XXXXXXXX)
prefix="fd001-ci-${root##*.}"
fold="$prefix-fold.service"
cleanup="$prefix-cleanup.service"
finish() {
    systemctl stop "$fold" "$cleanup" || true
    systemctl reset-failed "$fold" "$cleanup" || true
    rm -f "/run/systemd/system/$fold" "/run/systemd/system/$cleanup"
    systemctl daemon-reload
    rm -rf "$root"
}
trap finish EXIT
systemd-analyze verify operational/s2/host-watchdog/fd001-v2-{fold,cleanup}@.service
cat > "$root/worker" <<'PY'
import os
import signal
import subprocess
import sys
import time
from pathlib import Path
base = Path(sys.argv[1])
signal.signal(signal.SIGTERM, signal.SIG_IGN)
child = subprocess.Popen([sys.executable, "-c", "import signal,time; signal.signal(signal.SIGTERM, signal.SIG_IGN); time.sleep(120)"])
(base / "pids").write_text(f"{os.getpid()} {child.pid}\n")
time.sleep(120)
PY
cat > "$root/cleanup" <<'SH2'
#!/bin/bash
set -euo pipefail
folder=$1
unit=$2
test "$(systemctl show "$unit" -p Result --value)" = timeout
if test -e "/sys/fs/cgroup/system.slice/$unit/cgroup.events"; then
    grep -qx 'populated 0' "/sys/fs/cgroup/system.slice/$unit/cgroup.events"
fi
flock -xn "$folder/lane.lock" /usr/bin/true
printf '%s\n' 'timeout cgroup_empty lock_reacquired' > "$folder/cleanup.receipt"
sync -f "$folder/cleanup.receipt"
SH2
cat > "/run/systemd/system/$fold" <<UNIT
[Unit]
OnFailure=$cleanup
[Service]
Type=exec
ExecStart=/usr/bin/flock -x $root/lane.lock /usr/bin/python3 $root/worker $root
RuntimeMaxSec=3s
TimeoutStopSec=1s
KillMode=control-group
SendSIGKILL=yes
Restart=no
UNIT
cat > "/run/systemd/system/$cleanup" <<UNIT
[Unit]
After=$fold
[Service]
Type=oneshot
ExecStart=/bin/bash $root/cleanup $root $fold
TimeoutStartSec=10s
Restart=no
UNIT
systemctl daemon-reload
systemctl start --no-block "$fold"
for _ in {1..100}; do test ! -s "$root/pids" || break; sleep .03; done
test -s "$root/pids"
if flock -xn "$root/lane.lock" /usr/bin/true; then exit 1; fi
for _ in {1..150}; do test ! -s "$root/cleanup.receipt" || break; sleep .05; done
grep -qx 'timeout cgroup_empty lock_reacquired' "$root/cleanup.receipt"
read -r parent child < "$root/pids"
test ! -e "/proc/$parent"
test ! -e "/proc/$child"
test "$(systemctl show "$fold" -p NRestarts --value)" = 0
echo "Generated systemd timeout, cgroup cleanup, durable receipt, and lock recovery passed."
