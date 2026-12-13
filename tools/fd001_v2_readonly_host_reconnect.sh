#!/usr/bin/env bash
# Read-only FD001 V2 host reconnection snapshot. No protected files are opened.
set -Eeuo pipefail
export LC_ALL=C
printf 'schema=fd001-v2-host-reconnect-readonly-v1\n'
printf 'timestamp_utc=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
printf 'hostname=%s\n' "$(hostname)"
printf 'kernel=%s\n' "$(uname -sr)"
printf '\n[host_memory]\n'
grep -E '^(MemTotal|MemAvailable|MemFree|SwapTotal|SwapFree):' /proc/meminfo
printf '\n[active_guest_inventory]\n'
if command -v virsh >/dev/null 2>&1; then
  virsh list --all --name | sed '/^$/d' || true
  while IFS= read -r domain; do
    [[ -n "$domain" ]] || continue
    printf '\n[domain:%s]\n' "$domain"
    virsh domstate "$domain" 2>&1 || true
    xml="$(virsh dumpxml "$domain" 2>/dev/null || true)"
    if [[ -n "$xml" ]]; then
      DOMAIN_XML="$xml" python3 - <<'PY'
import os, xml.etree.ElementTree as ET
r=ET.fromstring(os.environ["DOMAIN_XML"])
for key in ("memory","currentMemory"):
    n=r.find(key)
    print(f"{key}={n.text if n is not None else 'MISSING'} {n.get('unit','KiB') if n is not None else ''}")
v=r.find("vcpu")
print(f"vcpu={v.text if v is not None else 'MISSING'}")
for d in r.findall("./devices/disk"):
    t=d.find("target")
    if t is not None:
        print(f"disk_target={t.get('dev','?')}")
PY
      while IFS= read -r target; do
        [[ -n "$target" ]] && virsh domblkinfo "$domain" "$target" 2>&1 || true
      done < <(DOMAIN_XML="$xml" python3 - <<'PY'
import os, xml.etree.ElementTree as ET
r=ET.fromstring(os.environ["DOMAIN_XML"])
for t in r.findall("./devices/disk/target"):
    if t.get("dev"): print(t.get("dev"))
PY
)
    else
      echo 'domain_xml=UNAVAILABLE'
    fi
  done < <(virsh list --all --name 2>/dev/null || true)
else
  echo 'virsh=UNAVAILABLE'
fi
printf '\n[qemu_processes]\n'
ps -eo pid=,rss=,comm= | awk '$3 ~ /^qemu-system/ {print}'
printf '\n[controller_processes]\n'
ps -eo pid=,rss=,comm=,args= | awk '$3 ~ /python/ && $0 ~ /s2_trusted_controller/ {print $1, $2, $3}'
printf '\n[worker_cgroup]\n'
for f in /sys/fs/cgroup/system.slice/s2-trusted.service/memory.current /sys/fs/cgroup/system.slice/s2-trusted.service/memory.peak /sys/fs/cgroup/system.slice/s2-trusted.service/memory.max /sys/fs/cgroup/system.slice/s2-trusted.service/memory.events; do
  if [[ -r "$f" ]]; then printf '%s=' "$f"; tr '\n' ' ' < "$f"; echo; else printf '%s=UNAVAILABLE\n' "$f"; fi
done
printf '\n[qemu_cgroups]\n'
for pid in $(pgrep -f '^qemu-system' || true); do
  printf 'pid=%s ' "$pid"
  cg="$(awk -F: '$1=="0" {print $3}' "/proc/$pid/cgroup" 2>/dev/null || true)"
  printf 'cgroup=%s\n' "${cg:-UNAVAILABLE}"
  if [[ -n "$cg" ]]; then
    for n in memory.current memory.peak memory.max memory.events; do
      f="/sys/fs/cgroup${cg}/$n"
      [[ -r "$f" ]] && { printf '%s=' "$n"; tr '\n' ' ' < "$f"; echo; }
    done
  fi
done
printf '\n[output_filesystem_metadata]\n'
if [[ -n "${V2_OUTPUT_FS:-}" ]]; then
  findmnt -T "$V2_OUTPUT_FS" -o TARGET,SOURCE,FSTYPE,OPTIONS
  df -B1 -T "$V2_OUTPUT_FS"
  stat -f -c 'block_size=%S blocks=%b blocks_free=%f blocks_available=%a' "$V2_OUTPUT_FS"
else
  echo 'V2_OUTPUT_FS=NOT_SUPPLIED; filesystem capacity not asserted'
fi
printf '\n[external_runner_config]\n'
if [[ -n "${V2_EXTERNAL_RUNNER_CONFIG:-}" && -f "$V2_EXTERNAL_RUNNER_CONFIG" ]]; then
  sha256sum "$V2_EXTERNAL_RUNNER_CONFIG"
  grep -Ein '2400|3600|timeout|retry|concurr|fold|watchdog' "$V2_EXTERNAL_RUNNER_CONFIG" || true
else
  echo 'V2_EXTERNAL_RUNNER_CONFIG=NOT_FOUND_OR_NOT_SUPPLIED'
fi
printf '\n[benign_cancellation_record]\n'
if [[ -n "${V2_WATCHDOG_CANCEL_RECORD:-}" && -f "$V2_WATCHDOG_CANCEL_RECORD" ]]; then
  sha256sum "$V2_WATCHDOG_CANCEL_RECORD"
  sed -n '1,160p' "$V2_WATCHDOG_CANCEL_RECORD"
else
  echo 'V2_WATCHDOG_CANCEL_RECORD=NOT_FOUND_OR_NOT_SUPPLIED'
fi
printf '\n[runner_service_candidates]\n'
for root in /etc/systemd/system /usr/lib/systemd/system /etc/cron.d; do
  [[ -d "$root" ]] || continue
  find "$root" -maxdepth 2 -type f \( -iname '*s2*' -o -iname '*fd001*' -o -iname '*fold*' -o -iname '*watchdog*' -o -iname '*runner*' \) -print 2>/dev/null
done
echo 'END_READ_ONLY_SNAPSHOT'
