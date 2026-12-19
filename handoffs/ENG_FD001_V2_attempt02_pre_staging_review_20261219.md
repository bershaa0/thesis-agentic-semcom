# ENG — FD001 V2 Attempt02 independent final pre-staging review

**Decision: PRE-STAGING ACCEPTANCE NOT ISSUED — two concrete remaining blockers.** Source/component progress accepted as scoped below. No staging, deployment, guest/appliance invocation, production or protected work performed by ENG. Do not stage or dispatch this exact candidate until corrected and independently accepted.

Pinned CDX candidate `f379881fdff3b44f88ee7ade77e6f8a24063d822`, PLNR register `ebae32aa1f086828fab120abe9020d62904b59b4`, detached correction `1dac295aba0edca4df7d046c23cf594e468baa96`, ENG terminal review `142431d28ceca0a4e3bb571eee7e6b9d489fb5a7`, spent evidence `19585766027c06903f96f7793a6f96291f8e2c17`. Prior owner grant remains consumed; no attempt02 authorization conveyed by this review.

## Accepted review scope

- Independently recomputed SHA-256 from the exact pinned file contents using local hashlib: all ten members of CDX attempt02 SHA256SUMS matched (README, bindings, seven code/test/shim files, targeted test receipt). Binding plan matches PLNR register. Actual staged manifest and actual rebuilt appliance hashes properly null/pending; no claim that unstaged bytes exist.
- Separate DEPLOY /opt/fd001-v2-generated-smoke-attempt02, control /home/iot/fd001-v2-physical-generated-smoke-attempt02, sibling -media, unit fd001-v2-generated-smoke-attempt02.service, claim smoke-attempt02.claim. Source stager requires absent roots and spent Attempt01 claim/status digests; only writes new scope. Common lock opens existing inode with O_NOFOLLOW, metadata check, nonblocking exclusive flock, lstat/fstat identity; stager insists inode 11/device 29; dispatcher binds it through actual manifest and candidate-binding. New claim uses O_EXCL|O_NOFOLLOW, file fsync and directory fsync. No old claim reset logic.
- Live read-only SentinelX at 2026-12-19T10:37:15.981771Z (exact host host_1681c0106c31b35e, rancher-server, same machine-id SHA, agent 0.23.60). All three new paths absent, Attempt01 retained unit failed/zero PID/empty cgroup, no active FD001 unit, only stopped Minikube. Attempt01 manifest, claim, status, cleanup, journal and fixture hashes unchanged; old private media size/mode retained. Common lock inode 11/device 29, root:1000 0660 single link zero bytes; exclusively acquired and released. Exact dispatcher absent-unit command `systemctl show fd001-v2-generated-smoke-attempt02.service -p LoadState --value` returned exit 0, stdout not-found, stderr empty; no absent-unit semantic blocker on this host. No host modifications.
- Detached component receipts: job_34ef13111b64 reproduced original command under iot/restricted environment on a fresh isolated overlay with supermin failing to read /boot/vmlinuz-7.0.0-44-generic (permission denied). This is a demonstrated reproduction, not retroactively recovered original stderr. job_a04b00645192 fixed-appliance actual detached wiring/readback and unchanged base, qemu-img check PASS; scratch removed. Accept component correction, not workload boot. Existing 15 component tests and seven source targeted tests carried forward, not repeated. The latter are mock tools and temporary-file tests, not live systemd execution.
- Host actual guestfish SHA 65739abd86dbf919cbdff5ef9bb144079bd0e97dc4c9023c9455d6b8538add8c, supermin a683ea949d30fce4d509ead38491ed8bcb831d7684f7d65adb007cd889770029, kernel b9bf9d1463a63a53512e473f3589e66097eb6d40981d6059af231b6ef251a3b9 match plan; selected module and supermin descriptor trees exist. New stager builds fixed appliance with root-only preparation, README.fixed, kernel/initrd/root and shim hash-bound; shim rejects unreadable, missing or symlinked members and invokes pinned binary with LIBGUESTFS_PATH. Actual outputs must be independently hash-bound after authorized staging, not assumed equal to detached receipt.
- Root mapping checks in wire_overlay require exact /dev/sda1 ext4 label cloudimg-rootfs, UUID 49f4dbbd-3903-43fd-a853-f3182dc12f52 and distinct /dev/sda16 ext4 BOOT, pinned worker SHA and real non-symlink unit/wants-dir, absent link even dangling, then writable overlay-only link/sync followed by fresh read-only target. Mock negative tests carried forward; exact extended mapping not yet exercised using actual rebuilt appliance. Required post-staging layer is read-only/authorized detached validation, not a workload launch. Runtime/source/dependency/Python identities remain the accepted prior values in plan; actual stager input no longer present (blocker 1).
- Runner adds bounded media subprocesses, phase records, failure receipts with capped stderr/stdout, telemetry and known/unknown preparation identity separation; avoids hashing sparse 32 GiB image during exception handling. Root watcher preserves 4/12/32, 1800/2400 s, 5 GiB controller, 400% CPU, 15 s stop grace, 20% host and output reserve, no retries. ExecStopPost bounded 12 s and independent cleanup readback. Ordinary/prelaunch containment evidence accepted previously; actual post-launch cleanup/timeout remains unqualified. Source dispatcher terminal decision is deficient (blocker 2).

## Concrete blockers

### 1. Required authenticated staging payload absent

Stager hardcodes STAGING=/tmp/fd001-v2-offline-runtime-gs778fr_. Live exact-path readback confirms all of the following absent: source/operational/s2/guest-runtime/verify_payload.py, payload/opt/s1/source, venv, runtime.json, source.sha256, dependencies.json. Thus the exact stager cannot pass its mandatory verification invocation or copy its runtime on the present host. Do not invoke it. CDX/PLNR must recover or regenerate from the already authenticated source/interpreter/wheel inputs under existing scoped offline authority (or obtain necessary staging-preparation authority), verify all 12991 payload entries and payload manifest SHA 8e8daeb48c1d3e527aa8900f65963debb1e1e30b6caf505ec1dee16d7f9199b3, exact runtime dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b, source 2e786fbd409fdd759e2d03cfda55c645d9f4f61d35d4926d7aa880c5bd6e3deb, dependency inventory 30868dbb9b137f3b7e4654406799789415a0f8c50d79eceeaecfb36a5447180c, Python c243a3ad6dc86fcde244245aca621adee9766759c7524ca89f1b3a44ff4fdc24, and lock 988aa2dab080afe68de76a0c79f063c9b3059717e2d3e7c423af9321ecfc94ba. Bind exact recovered location to reviewed stager, no copying unverified fallback from spent namespace. Publish receipt and no-creation proof for Attempt02 roots. If exact manifest cannot be reproduced, review new bytes rather than asserting old hash.

### 2. Dispatcher terminal-success predicate does not reconcile the terminal evidence it collects

In dispatch_fd001_attempt02.py, the final predicate checks only command return codes, lsof no handles and MainPID=0/ControlGroup= lines. It ignores Result/ActiveState/ExecMainStatus/ExecStopPost values and the cleanup JSON content. It also never directly verifies cgroup absence on filesystem or actual generated success receipt. A targeted new local mock probe using the exact pinned dispatcher (no server execution, no real systemd/guest) supplied successful transport return codes with (a) failed unit Result=exit-code, ActiveState=failed, ExecMainStatus=1, ExecStopPost status=1 and (b) cleanup JSON FAIL/pending=[0] with zero subprocess exit and failed ExecStopPost. Both returned dispatcher exit 0 and terminal exit 0. These intentionally contradictory receipts demonstrate a predicate gap, not an assertion that real systemd normally returns 0 on a failed service. Existing seven tests do not cover contradictory terminal evidence; their mock early-failure branch passes exit 1.

Correct the final terminal predicate to parse strictly and fail closed on missing, inconsistent, absent or failed unit and cleanup evidence; require actual successful Result/ExecMainStatus, successful ExecStopPost, terminal inactive and no live PID/cgroup, actual cleanup PASS with pending=[], no media handles, correct generated lifecycle PASS receipt and validated bindings. For a failed/ambiguous dispatch with possible active unit, explicitly reconcile bounded stop and cleanup before declaring lane clean; current stop only occurs for wrapper exit 124/125, not other ambiguous failures. Persist terminal failure and keep claim spent; do not mark unresolved cleanup as reusable lane. Add focused mock negative tests for false PASS cases and positive coherent terminal test, and review real systemctl query semantics read-only; no repeat of prior unrelated tests or launch. Source manifest must be updated for corrected dispatcher and tests.

## Remaining phase boundaries

Actual new deployment manifest, actual appliance output bytes and filesystem mapping readback, runtime verification, clean lane/unused Attempt02 claim after staging and fresh authorization are subsequent gates, not evidence already available at pre-staging. The original owner grant was spent. No duplicate approval requested now. Pre-staging acceptance must not be interpreted as permission to stage; separate staging clearance and later new owner-scoped single launch authorization plus exact ENG release remain distinct. HOLD01–HOLD04 CLOSED. No protected data access, SHIFT, TEST, production, resource expansion or max-envelope campaign. ENG will review only these concrete corrections and fresh staging prerequisites; no repeated physical invocation.

## Independent host receipt
```json
{
  "returncode": 0,
  "duration": 0.69,
  "observations": [
    {
      "time": "2026-12-19T10:37:15.981771+00:00"
    },
    {
      "identity": {
        "host": "rancher-server",
        "machine": "499c3dc2365ce33323100ab57b0e29acc5581ea8a3a2b49aea06b6722e0384f7"
      }
    },
    {
      "shared_lock": {
        "device": 29,
        "inode": 11,
        "exclusive_acquired": true
      }
    },
    {
      "absent_attempt02": {
        "/opt/fd001-v2-generated-smoke-attempt02": true,
        "/home/iot/fd001-v2-physical-generated-smoke-attempt02": true,
        "/home/iot/fd001-v2-physical-generated-smoke-attempt02-media": true
      }
    },
    {
      "exact_absent_unit_query": {
        "rc": 0,
        "out": "not-found\n",
        "err": ""
      }
    },
    {
      "absent_unit_state": {
        "rc": 0,
        "out": "LoadState=not-found\nActiveState=inactive\n",
        "err": ""
      }
    },
    {
      "attempt01_unit": {
        "rc": 0,
        "out": "MainPID=0\nResult=exit-code\nControlGroup=\nActiveState=failed\n",
        "err": ""
      }
    },
    {
      "attempt01_hashes": {
        "reviewed.sha256": "6e1593e91910128d8f278c4b81b65fcd235c85bcde0113e4107e5196c32d2366",
        "smoke-attempt.claim": "297e518360826c39d7688ea09482c64f8e6ba76903ba23fb6d7fb62801a415ec",
        "terminal-status.json": "8d4a0b135f6c17fe6159a2e46456ee8fe34a97f1a9b92990685fc17185d76ac6",
        "terminal-cleanup.json": "fdad719f8ceafea3f6e1bc7aefeb79855f56e19c55f4aa5524e9c5b56944938c",
        "terminal-journal.log": "b0f2569cfcfd1574a14521f160415dee6cf54fa51e1a62ca6b0c669bb161e6e3"
      }
    },
    {
      "attempt01_fixture_sha": "3febc7499666cc03202da66e536f9c05d9a2f99ece928060e05dff8986ca4ac3"
    },
    {
      "attempt01_retained_media": {
        "overlay.qcow2": {
          "bytes": 196664,
          "allocated": 200704,
          "mode": "0o600"
        },
        "output.raw": {
          "bytes": 34359738368,
          "allocated": 273055744,
          "mode": "0o600"
        }
      }
    },
    {
      "domains": {
        "rc": 0,
        "out": " Id   Name       State\n---------------------------\n -    minikube   shut off\n\n",
        "err": ""
      }
    },
    {
      "active_fd001": {
        "rc": 0,
        "out": "",
        "err": ""
      }
    },
    {
      "guestfish_inputs": {
        "/usr/bin/guestfish": "65739abd86dbf919cbdff5ef9bb144079bd0e97dc4c9023c9455d6b8538add8c",
        "/usr/bin/supermin": "a683ea949d30fce4d509ead38491ed8bcb831d7684f7d65adb007cd889770029",
        "/boot/vmlinuz-7.0.0-44-generic": "b9bf9d1463a63a53512e473f3589e66097eb6d40981d6059af231b6ef251a3b9"
      }
    },
    {
      "appliance_inputs_exist": {
        "/lib/modules/7.0.0-44-generic": true,
        "/usr/lib/x86_64-linux-gnu/guestfs/supermin.d": true
      }
    },
    {
      "staging_input_paths": {
        "/tmp/fd001-v2-offline-runtime-gs778fr_/source/operational/s2/guest-runtime/verify_payload.py": false,
        "/tmp/fd001-v2-offline-runtime-gs778fr_/payload/opt/s1/source": false,
        "/tmp/fd001-v2-offline-runtime-gs778fr_/payload/opt/s1/venv": false,
        "/tmp/fd001-v2-offline-runtime-gs778fr_/payload/opt/s1/runtime.json": false,
        "/tmp/fd001-v2-offline-runtime-gs778fr_/payload/opt/s1/source.sha256": false,
        "/tmp/fd001-v2-offline-runtime-gs778fr_/payload/opt/s1/dependencies.json": false
      }
    },
    {
      "staging_input_hashes": {}
    },
    {
      "lock_released": true
    }
  ]
}
```
