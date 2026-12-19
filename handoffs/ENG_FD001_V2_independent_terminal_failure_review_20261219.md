# ENG — FD001 V2 independent terminal failure review

## Decision

**TERMINAL FAIL — pre-workload overlay wiring; independent terminal containment PASS for the observed failure path; smoke physical acceptance NOT ISSUED; authorization CONSUMED, NO RETRY.** No new execution is released. The failed integration attempt does not reopen administratively closed HOLD01–HOLD04. The corrected candidate requires a new exact review and prospective separate launch authorization; the spent claim and evidence must remain intact.

Pinned evidence: CDX terminal `19585766027c06903f96f7793a6f96291f8e2c17`; PLNR register `59432e6dbedc647933b8cbd3210c5edb2ea55f5a`; ENG single-use RELEASE `ba5a4571816ebb0a61e136bbf06d6779dc5e71b7`; prior live preflight `978deae314ef9dab22cf1925f920b26188f7e66c`; owner grant `039aa19899d35799e69bc5f67b868d02ae0d9178`. Reviewed manifest `6e1593e91910128d8f278c4b81b65fcd235c85bcde0113e4107e5196c32d2366`. CDX runner source `1cf568962c2b3fca450492e5ef7ff54c4b9b2f6b`.

## Failure mechanism and terminal reconciliation

SentinelX job job_38caa2fdf390, exact host host_1681c0106c31b35e, started 10:17:10.148265Z and finished 10:17:32.238779Z on 2026-12-19, 22.09 s, exit 1. Dispatch preflight and wrapper manifest check passed, lock inode 11:29 observed, durable marker created at 10:17:21Z. Journal timestamps are +03:30 and reconcile with the UTC receipt: unit start 10:17:21.129308Z; main process traced failure 10:17:27.509154Z; post-stop cleanup PASS at 10:17:29.774328Z; failed state 10:17:29.871242Z. Unit start-to-failed approximately 8.74 s, not watchdog timeout, not OOM and not output exhaustion.

Exact failing call at runner line 367: pinned /usr/bin/guestfish, --rw --format=qcow2 -a disposable overlay.qcow2 -m /dev/sda1 ln-s /etc/systemd/system/s2-trusted.service /etc/systemd/system/multi-user.target.wants/s2-trusted.service : sync; CalledProcessError return 1. The source helper tools/s1_controller.py line 52 uses check=True, capture_output=True and returns stdout; no stderr from that failed command was persisted in journal. The immediate mechanism is established, **underlying cause remains undetermined**. Hard-coded device, missing directory or unit, libguestfs backend/appliance or permissions are hypotheses only. Do not equate any with proven cause. This does not assert that a libguestfs appliance never started; the *workload guest* launch was not reached. Runner source orders overlay wiring/readlink before descriptor/ISO, token/ACL grant and observed_launch. Retained inventory has only generated PRED fixture, overlay and output, no challenge ISO, launch intent, sidecar or final lifecycle result. Thus no workload boot or worker results.

The independent live readback hashed the claim, terminal status, cleanup, terminal journal and generated fixture against CDX SHA256SUMS: all five matched. The remaining CDX repository receipt/summary files were reviewed at pinned commit; independent live hashes do not authenticate the complete original SentinelX job output (repository contains excerpt) or recover omitted stderr. No repeat of prior tests.

## Watchdog, cleanup, concurrency and immutable media

SentinelX state at 2026-12-19T10:23:15.856157Z: rancher-server, same kernel and host identity. Independent read-only exec at 10:23:59.611284Z, exit 0, 3.23 s. Confirmed root:root 0600 single-link 86-byte consumed claim, manifest binding and timestamp exactly as CDX; original global lock regular, root:1000 0660 single link zero bytes, inode 11/device 29; acquired exclusive nonblocking flock, held during readback, released. No retry; no active FD001 V2 service, failed transient unit intentionally retained, cgroup absent, main PID zero, only stopped Minikube, unchanged networks, lsof no open handles on retained output/overlay/base. Both cleanup receipts PASS, pending empty; actual ExecStopPost exit 0. Unit properties live: Restart=no, RuntimeMaxUSec=40min, TimeoutStopUSec=15s, KillMode=control-group, OOMPolicy=kill, MemoryMax=5368709120, CPUQuotaPerSecUSec=4s. Acceptance **only of ordinary failure propagation, no restart and terminal cleanup for the observed pre-launch failure**. No actual 2400 s deadline kill, guest stop, ACL grant/reversal, post-launch crash, inner watchdog enforcement or cleanup after QEMU admission was exercised by this invocation. Existing dry-run evidence remains in its accepted scope. The prepared media remain detached/private failure evidence, not a clean reusable namespace. All three immutable image SHA-256 values match, root original 0444, root master 0400 and iot independent base 0400. No alteration of claim, images, lock or artifacts by ENG. Qcow2 overlay clean metadata and correct backing; ext4 output clean label S1_OUTPUT; no named media ACL; fold1–4 empty. Lock availability does not confer new launch authority.

## Resource scope and measurements

- Generated separate controller-side PRED fixture: 40 engines × 34 cycles, fit/rebuild identical, fit 0.655648 s, rebuild/verify 0.062161 s, process ru_maxrss 206798848 B, output 174802 B. This is not a five-fold or maximum-envelope workload.
- Transient controller cgroup MemoryPeak 237285376 B = 226.29 MiB (4.42% of 5 GiB cap); CPUUsageNSec 10033990000 = 10.034 CPU s; wall ~8.74 s including cleanup. These measurements cover reached preparation/failing path, not a successful controller workload, guest or coupled QEMU/worker peak. Journal memory swap peak 0.
- Prepared output is exactly 34359738368 B logical (32 GiB), 273055744 B allocated (~260.41 MiB); overlay allocation 200704 B. Clean ext4 8179134 free blocks × 4096 = 33501732864 B, zero reserved blocks, 97.5029% free of 8388608 blocks. Initial/prepared disk only; not worker-observed reserve, high-water, sealing or final harvest.
- Fresh root filesystem 678893494272/982240026624 B available (~69.1169%), above 20%; no host-wide lifecycle high-water conclusion. No effective guest 4 vCPU/12288 MiB runtime or guest ABI, worker max RSS/OOM, co-timed QEMU/controller/host memory, guest cgroup, worker counters/outputs, full disk lifecycle, actual guest deadline/cleanup or maximum-envelope proof. No inference that 4/12/32 is empirically sufficient; existing RES numerical/issuer gates remain separate.

## Corrected CDX candidate acceptance requirements (no new launch authority)

1. Preserve spent claim, failed unit receipt, exact hashes and private failed media; do not reset, reuse, patch or delete failed namespace. Diagnose using separately named detached generated-only scratch copy/overlay under scoped offline authority, no workload domain launch or protected inputs. Reproduce the failing *wiring operation only* under the same iot UID/GID, pinned libguestfs tools/backend/environment and overlay backing; capture bounded stdout/stderr, exact argv, exit and timings. If root cause cannot be reproduced, document why and demonstrate the corrected deterministic offline path. Identify filesystem by verified label/inspection or reviewed explicit mapping (prior customization used cloudimg-rootfs), check expected unique root and unit file/parent directory, reject mismatch/ambiguous partitions, use bounded overlay-only write, sync/detach and independent read-only verification of symlink target, unit enabled only on overlay and master/base hashes unchanged. Do not claim hardcoded sda1 is the cause without evidence. If offline operation would itself require a guest/appliance beyond existing authority, obtain scoped authorization first.
2. Correct error propagation: on all failed commands retain safe generated-only diagnostic details and phase, return code, output/media hashes and timing; fail closed on missing diagnostic or incorrect binding. Persist phase/telemetry and terminal state even when token/descriptor is not created; current sampler results are only persisted on the success path. Ensure bounded deadlines apply to preparation, guestfish, launch, harvest and cleanup; retain outer transient guard. No unbounded retries. Verify no open media handles and no pending grants after early failure; test targeted failure injection for changed wiring/deadline/cleanup paths using offline fixtures/mock tools; no unnecessary repetition of accepted suites.
3. New immutable candidate binding: code diff, reviewed runner/wrapper hashes, source/runtime/platform/dependency/guest image identity, exact staging manifest and fresh independent private control/media/attempt namespace. Preserve the old spent marker; new claim bound to new authorized candidate, never reset existing claim. Same global lane lock, inode-safe open/validation and exclusive hold across preflight, durable one-use consume and terminal cleanup; no replaced or per-attempt substitute global lock. Demonstrate lock contention fails closed and no second dispatch. Verify retained failure evidence and old lane inactive. No production installation or alteration of Minikube.
4. PLNR reconcile exact corrected evidence and owner-scoped fresh authorization for a different single generated-only invocation; previous grant is spent. ENG fresh independent release check of corrected manifest, images, root capacity, clean isolated namespace, new unused candidate claim and common lock. Do not launch the replacement until explicit new RELEASE. The corrected candidate remains 4 vCPU / 12288 MiB / 32 GiB, 1800/2400 s, 5 GiB controller, 20% host and worker usable reserve, one lane, zero retries and no protected inputs or resource expansion.
5. For **post-smoke** acceptance, obtain complete successful challenge/worker output identity, effective guest allocation and runtime ABI, worker/guest/cgroup/OOM metrics, co-timed controller/QEMU/host memory, full output lifecycle including both reserve floors, deadlines, terminal receipts and actual detach/ACL rollback; independent evidence hash verification. Smoke integration still cannot qualify numerical maximum-envelope; separate complete-input envelope/source bounds, both role maxima, prospective authenticated issuer/consume integration, RES and amendment/adoption gates remain unresolved.

HOLD01–HOLD04 CLOSED; no protected access, SHIFT, TEST, production, custody release, PREREG locking, guest launch or repeat physical invocation by ENG.

## Independent host receipt (read-only)
```json
{
  "returncode": 0,
  "duration": 3.23,
  "observations": [
    {
      "observed_utc": "2026-12-19T10:23:59.611284+00:00"
    },
    {
      "lock_acquired": {
        "uid": 0,
        "gid": 1000,
        "mode": "0o660",
        "links": 1,
        "bytes": 0,
        "allocated": 0,
        "inode": 11,
        "device": 29
      }
    },
    {
      "terminal_file": {
        "name": "smoke-attempt.claim",
        "sha256": "297e518360826c39d7688ea09482c64f8e6ba76903ba23fb6d7fb62801a415ec",
        "metadata": {
          "uid": 0,
          "gid": 0,
          "mode": "0o600",
          "links": 1,
          "bytes": 86,
          "allocated": 4096,
          "inode": 58473411,
          "device": 66306
        },
        "matches_cdx": true
      }
    },
    {
      "terminal_file": {
        "name": "terminal-status.json",
        "sha256": "8d4a0b135f6c17fe6159a2e46456ee8fe34a97f1a9b92990685fc17185d76ac6",
        "metadata": {
          "uid": 0,
          "gid": 0,
          "mode": "0o600",
          "links": 1,
          "bytes": 110,
          "allocated": 4096,
          "inode": 58473414,
          "device": 66306
        },
        "matches_cdx": true
      }
    },
    {
      "terminal_file": {
        "name": "terminal-cleanup.json",
        "sha256": "fdad719f8ceafea3f6e1bc7aefeb79855f56e19c55f4aa5524e9c5b56944938c",
        "metadata": {
          "uid": 0,
          "gid": 0,
          "mode": "0o600",
          "links": 1,
          "bytes": 35,
          "allocated": 4096,
          "inode": 58473413,
          "device": 66306
        },
        "matches_cdx": true
      }
    },
    {
      "terminal_file": {
        "name": "terminal-journal.log",
        "sha256": "b0f2569cfcfd1574a14521f160415dee6cf54fa51e1a62ca6b0c669bb161e6e3",
        "metadata": {
          "uid": 0,
          "gid": 0,
          "mode": "0o600",
          "links": 1,
          "bytes": 4115,
          "allocated": 8192,
          "inode": 58473412,
          "device": 66306
        },
        "matches_cdx": true
      }
    },
    {
      "terminal_file": {
        "name": "development-pred-fixture.json",
        "sha256": "3febc7499666cc03202da66e536f9c05d9a2f99ece928060e05dff8986ca4ac3",
        "metadata": {
          "uid": 1000,
          "gid": 1000,
          "mode": "0o400",
          "links": 1,
          "bytes": 1349,
          "allocated": 4096,
          "inode": 12583215,
          "device": 66306
        },
        "matches_cdx": true
      }
    },
    {
      "terminal_status": {
        "exit_code": 1,
        "reviewed_manifest_sha256": "6e1593e91910128d8f278c4b81b65fcd235c85bcde0113e4107e5196c32d2366"
      }
    },
    {
      "cleanup_receipt": {
        "cleanup": "PASS",
        "pending": []
      }
    },
    {
      "manifest_sha": "6e1593e91910128d8f278c4b81b65fcd235c85bcde0113e4107e5196c32d2366"
    },
    {
      "unit": "Restart=no\nTimeoutStopUSec=15s\nRuntimeMaxUSec=40min\nMainPID=0\nResult=exit-code\nOOMPolicy=kill\nExecMainStartTimestamp=Sat 2026-12-19 13:47:21 +0330\nExecMainExitTimestamp=Sat 2026-12-19 13:47:27 +0330\nExecMainStatus=1\nExecStopPost={ path=/opt/fd001-v2-generated-smoke/venv/bin/python3.13 ; argv[]=/opt/fd001-v2-generated-smoke/venv/bin/python3.13 -IB /opt/fd001-v2-generated-smoke/run_fd001_v2_generated_lifecycle.py --root /home/iot/fd001-v2-physical-generated-smoke --code-root /opt/fd001-v2-generated-smoke/source --python /opt/fd001-v2-generated-smoke/venv/bin/python3.13 --cleanup-only ; ignore_errors=no ; start_time=[Sat 2026-12-19 13:47:27 +0330] ; stop_time=[Sat 2026-12-19 13:47:29 +0330] ; pid=25549 ; code=exited ; status=0 }\nControlGroup=\nMemoryPeak=237285376\nCPUUsageNSec=10033990000\nCPUQuotaPerSecUSec=4s\nMemoryMax=5368709120\nKillMode=control-group\nLoadState=loaded\nActiveState=failed\nSubState=failed"
    },
    {
      "cgroup_present": false
    },
    {
      "active_fd001": ""
    },
    {
      "domains": "Id   Name       State\n---------------------------\n -    minikube   shut off"
    },
    {
      "networks": "Name          State    Autostart   Persistent\n------------------------------------------------\n default       active   yes         yes\n mk-minikube   active   yes         yes"
    },
    {
      "immutable_image": {
        "path": "/var/lib/libvirt/images/fd001-v2-architecture-c/fd001-v2-worker-candidate.qcow2",
        "sha256": "dc1f6002cb6c0d97d52a99231cf9628f2def1429db1c5b3ae208cc34eae65d3c",
        "metadata": {
          "uid": 0,
          "gid": 0,
          "mode": "0o400",
          "links": 1,
          "bytes": 2316304384,
          "allocated": 2316279808,
          "inode": 27792257,
          "device": 66306
        }
      }
    },
    {
      "immutable_image": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke-media/base.qcow2",
        "sha256": "dc1f6002cb6c0d97d52a99231cf9628f2def1429db1c5b3ae208cc34eae65d3c",
        "metadata": {
          "uid": 1000,
          "gid": 1000,
          "mode": "0o400",
          "links": 1,
          "bytes": 2316304384,
          "allocated": 2316308480,
          "inode": 12583554,
          "device": 66306
        }
      }
    },
    {
      "immutable_image": {
        "path": "/var/lib/libvirt/images/fd001-v2-architecture-c/ubuntu-24.04-server-cloudimg-amd64.img",
        "sha256": "ce8aacfc51dca2628edf87901336f21d0443bb9961d8523e727f33d76c2c77e2",
        "metadata": {
          "uid": 0,
          "gid": 0,
          "mode": "0o444",
          "links": 1,
          "bytes": 607870464,
          "allocated": 607875072,
          "inode": 27792250,
          "device": 66306
        }
      }
    },
    {
      "fold_inventory": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke/fold0",
        "entries": [
          "development-pred-fixture.json"
        ]
      }
    },
    {
      "fold_inventory": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke/fold1",
        "entries": []
      }
    },
    {
      "fold_inventory": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke/fold2",
        "entries": []
      }
    },
    {
      "fold_inventory": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke/fold3",
        "entries": []
      }
    },
    {
      "fold_inventory": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke/fold4",
        "entries": []
      }
    },
    {
      "fold_inventory": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke-media/fold0",
        "entries": [
          "output.raw",
          "overlay.qcow2"
        ]
      }
    },
    {
      "fold_inventory": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke-media/fold1",
        "entries": []
      }
    },
    {
      "fold_inventory": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke-media/fold2",
        "entries": []
      }
    },
    {
      "fold_inventory": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke-media/fold3",
        "entries": []
      }
    },
    {
      "fold_inventory": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke-media/fold4",
        "entries": []
      }
    },
    {
      "retained_media": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke-media/fold0/output.raw",
        "metadata": {
          "uid": 1000,
          "gid": 1000,
          "mode": "0o600",
          "links": 1,
          "bytes": 34359738368,
          "allocated": 273055744,
          "inode": 12583472,
          "device": 66306
        }
      }
    },
    {
      "retained_media": {
        "path": "/home/iot/fd001-v2-physical-generated-smoke-media/fold0/overlay.qcow2",
        "metadata": {
          "uid": 1000,
          "gid": 1000,
          "mode": "0o600",
          "links": 1,
          "bytes": 196664,
          "allocated": 200704,
          "inode": 12583285,
          "device": 66306
        }
      }
    },
    {
      "private_acls": "user::rwx\ngroup::---\nother::---\n\nuser::rwx\ngroup::---\nother::---\n\nuser::r--\ngroup::---\nother::---\n\nuser::rw-\ngroup::---\nother::---\n\nuser::rw-\ngroup::---\nother::---"
    },
    {
      "overlay_info": {
        "virtual": 3758096384,
        "backing": "/home/iot/fd001-v2-physical-generated-smoke-media/base.qcow2",
        "dirty": false,
        "corrupt": false
      }
    },
    {
      "output_ext4": {
        "Filesystem volume name": "S1_OUTPUT",
        "Filesystem state": "clean",
        "Block count": "8388608",
        "Reserved block count": "0",
        "Free blocks": "8179134",
        "Block size": "4096"
      }
    },
    {
      "media_open_pids": {
        "rc": 1,
        "stdout": "",
        "stderr": ""
      }
    },
    {
      "host_capacity": {
        "available": 678893494272,
        "total": 982240026624
      }
    },
    {
      "lock_released": true
    },
    {
      "terminal_readback": "PASS"
    }
  ]
}
```
