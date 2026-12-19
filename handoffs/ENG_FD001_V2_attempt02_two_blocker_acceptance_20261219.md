# ENG — FD001 V2 focused two-blocker acceptance

**Decision: A02-B01 PASS/CLOSED; A02-B02 PARTIAL CORRECTION PASS, ONE RESIDUAL FAIL-CLOSED DEFECT OPEN; PRE-STAGING ACCEPTANCE NOT ISSUED.** Do not stage or launch the exact candidate yet.

CDX corrected commit `09ace2ba4adb2dbca49aaf83461cb036f573d1ff`; PLNR register `de90ce11028a95734b9b54d5c3e23df3f75e04f5`; prior ENG two-blocker review `8e40e11d2eb6adbb843f8eccbd1750f1253228fe`. All previous accepted checks carry forward in their stated scopes. Independently recomputed all ten entries of corrected CDX evidence SHA256SUMS from pinned file bytes: 10/10 PASS.

## A02-B01 — PASS, closed

CDX recovery job job_547f32fc0675, exit 0, authenticated 128-member selective source proof bound to 37d4c15396efd3f6564c2915af40b8413a01f637; reconstructed exact CPython archive and 20 locked wheels, 12991-member payload with disabled worker and verified runtime. PLNR durable readback agrees with CDX. Corrected stager binds /var/lib/fd001-v2-runtime-preparation/verified-37d4c15, root:root 0700 parent and target, pinned verifier, exact payload count/hash and five runtime pins before any Attempt02 path creation; no temporary fallback.

Independent read-only host check rancher-server host_1681c0106c31b35e at 2026-12-19T11:40:00.874858Z, same audited machine ID. Exec exit 0, duration 1.14 s. Verified parent and target canonical, UID/GID 0:0, mode 0700, device 66306, target inode 27918360. Independently parsed authenticated manifest and compared exact inventory, modes, every root-owned regular file SHA-256, every symlink target/internal resolution and every directory: 11059 regular files + 885 directories + 1047 symlinks = 12991 entries, not including manifest itself. Exact payload SHA 8e8daeb48c1d3e527aa8900f65963debb1e1e30b6caf505ec1dee16d7f9199b3, verifier ae16741e48b44db8599bd81befb0fba52b6a51d7d1203303d4c6a18c569dba9d, all runtime/source/dependency/lock/Python hashes match. All Attempt02 roots absent and spent claim unchanged. No rebuild or host writes. No outstanding B01 correction.

## A02-B02 — prior contradictions corrected; one residual terminal ambiguity gap

Source review confirms strict parsing of unit properties and exact successful ExecStopPost argv/status, duplicate/missing-key rejection, strict cleanup JSON PASS/pending empty, final cgroup absence and no handles, lifecycle/claim/descriptor/binding and ACL restoration receipt reconciliation, bounded stop and cleanup. CDX targeted 18 pass, 6 deselected (mock/temp fixtures), carried forward; no unrelated suite repeated. Exact corrected candidate independent small local mock probes verify previous failed-unit and cleanup FAIL contradictions now exit 1, coherent success exits 0. No real systemd, host execution or guest action was used for these tests.

One concrete residual defect is in dispatch_fd001_attempt02.py: the reconciliation branch calls bounded systemctl stop if `not absent(CGROUP)` initially, but does not record initial cgroup absence in the terminal predicate, nor require stop not to have been necessary or even require stop exit 0. `terminal_success()` requires only *final* cgroup absence and initial/final unit_success flags. Therefore if initial systemctl properties report coherent success and empty ControlGroup but the corresponding cgroup still exists on the filesystem, the dispatcher invokes stop yet may publish PASS after final readback becomes clean, even when stop failed. This contradicts CDX README: original ambiguity remains a failure after later clean readback. This is a new focused residual branch of the same B02 blocker, not a new unrelated gate. Mock inputs intentionally create contradictory state; no claim that a real live unit exhibited this inconsistency.

Exact pinned dispatcher tested with temporary paths, mocked command responses and lifecycle validation result, common lock context mocked, real O_EXCL claim creation in temporary local directory; no live systemd calls. Results:
```text
coherent dispatch 0 terminal 0 stop None claim True
failed_unit dispatch 1 terminal 1 stop 0 claim True
bad_cleanup dispatch 1 terminal 1 stop None claim True
initial_cgroup_present_stop_failed dispatch 0 terminal 0 stop 1 claim True
initial_cgroup_present_stop_succeeded dispatch 0 terminal 0 stop 0 claim True
```
For the final two cases, initial unit fields coherent, initial cgroup existence returned true (absence false), then stop returned 1 or 0, final unit fields coherent, final cgroup absent, cleanup and validated lifecycle receipt mocked PASS, no open handles. Both incorrectly return 0 and terminal exit 0. Claim remains consumed in all scenarios. The stop failure case is especially concrete: terminal status says success while retained stop exit says failure.

**Only remaining correction:** record initial cgroup absence before any stop, fail closed for an initially contradictory or ambiguous cgroup/unit state even if later cleanup succeeds. Require no stop/recovery was needed for terminal PASS (or explicitly prove coherent initial state and reject any recovery/stop branch); record bounded reconciliation outcome without converting the original failure to success, including nonzero stop status. Add the two narrow regression cases (initial cgroup present, stop succeeds/fails, later clean) and a coherent control; both ambiguous cases must return nonzero with claim spent, and coherent all-pass case remains successful. Update corrected manifest and publish exact commit. No B01 rebuild, no rerun of already accepted unrelated tests. This review does not assert live successful transient-unit retention or physical/empirical acceptance.

## Independent host receipt
```json
{
  "returncode": 0,
  "duration": 1.14,
  "observations": [
    {
      "time": "2026-12-19T11:40:00.874858+00:00"
    },
    {
      "durable_path": {
        "path": "/var/lib/fd001-v2-runtime-preparation",
        "uid": 0,
        "gid": 0,
        "mode": "0o700",
        "inode": 27918359,
        "device": 66306
      }
    },
    {
      "durable_path": {
        "path": "/var/lib/fd001-v2-runtime-preparation/verified-37d4c15",
        "uid": 0,
        "gid": 0,
        "mode": "0o700",
        "inode": 27918360,
        "device": 66306
      }
    },
    {
      "payload_verified": {
        "manifest": "8e8daeb48c1d3e527aa8900f65963debb1e1e30b6caf505ec1dee16d7f9199b3",
        "entries": 12991,
        "counts": {
          "regular": 11059,
          "directory": 885,
          "symlink": 1047
        }
      }
    },
    {
      "runtime_pins": {
        "runtime.json": "dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b",
        "source.sha256": "2e786fbd409fdd759e2d03cfda55c645d9f4f61d35d4926d7aa880c5bd6e3deb",
        "dependencies.json": "30868dbb9b137f3b7e4654406799789415a0f8c50d79eceeaecfb36a5447180c",
        "requirements.lock": "988aa2dab080afe68de76a0c79f063c9b3059717e2d3e7c423af9321ecfc94ba",
        "venv/bin/python3.13": "c243a3ad6dc86fcde244245aca621adee9766759c7524ca89f1b3a44ff4fdc24"
      }
    },
    {
      "verifier_sha256": "ae16741e48b44db8599bd81befb0fba52b6a51d7d1203303d4c6a18c569dba9d"
    },
    {
      "attempt02_absent": {
        "/opt/fd001-v2-generated-smoke-attempt02": true,
        "/home/iot/fd001-v2-physical-generated-smoke-attempt02": true,
        "/home/iot/fd001-v2-physical-generated-smoke-attempt02-media": true
      }
    },
    {
      "old_claim": "297e518360826c39d7688ea09482c64f8e6ba76903ba23fb6d7fb62801a415ec"
    },
    {
      "decision": "PASS"
    }
  ]
}
```

HOLD01–HOLD04 remain CLOSED. No staging, guest/appliance launch, retry, protected access, SHIFT, TEST, production, custody release, PREREG locking or resource expansion. Previous launch grant consumed; separate staging clearance and subsequent new single-launch authorization/ENG release remain distinct. No owner confirmation requested.
