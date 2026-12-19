# Attempt02 focused pre-staging corrections

Reviewed ENG `8e40e11d2eb6adbb843f8eccbd1750f1253228fe` and PLNR `f15163611fd6158194ff7dd8b11754d975fec969`. This candidate addresses A02-B01 and A02-B02 only. The previous Attempt02 staging procedure and fixed-appliance component evidence remain applicable, with the durable runtime path and updated dispatch checks below.

## A02-B01 — authenticated runtime recovered

SentinelX job `job_547f32fc0675` reverified the authenticated 128-member selective Git proof and reproduced the payload with the exact CPython archive and 20 locked wheels from build evidence `234e6196e19f3dd6391e3d8fe8f4cdd018118e47`. Each publisher artifact matched its pinned size and SHA-256. The payload verifier checked all 12,991 entries, the real controller accepted the runtime, and the staged worker reported disabled. Preparation was built unprivileged, then promoted to root:root mode 0700 under `/var/lib/fd001-v2-runtime-preparation/verified-37d4c15`. A separate post-promotion readback from that exact path repeated the full payload verification and confirmed every pinned identity and the unchanged spent claim. The corrected stager requires the durable root-owned path, pinned verifier, exact inventory, and exact file hashes before creating any Attempt02 path. It has no temporary-path fallback.

| Identity | SHA-256 |
| --- | --- |
| Payload manifest | `8e8daeb48c1d3e527aa8900f65963debb1e1e30b6caf505ec1dee16d7f9199b3` |
| Runtime | `dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b` |
| Controller source manifest | `2e786fbd409fdd759e2d03cfda55c645d9f4f61d35d4926d7aa880c5bd6e3deb` |
| Interpreter | `c243a3ad6dc86fcde244245aca621adee9766759c7524ca89f1b3a44ff4fdc24` |
| Dependency inventory | `30868dbb9b137f3b7e4654406799789415a0f8c50d79eceeaecfb36a5447180c` |
| Requirements lock | `988aa2dab080afe68de76a0c79f063c9b3059717e2d3e7c423af9321ecfc94ba` |

The recovery script records the exact reconstruction used. It is an evidence artifact and targets a new preparation directory, so the existing verified tree is read back rather than rebuilt.

## A02-B02 — fail-closed terminal decision

Dispatcher success requires coherent initial and final unit status, successful ExecMain and the exact successful bounded ExecStopPost, exact cleanup JSON, the verified lifecycle PASS/claim/descriptor/ACL records, no cgroup on the filesystem, and all expected media present with no lsof handles. The lifecycle receipt binds the runner to the exact candidate, transient unit and reviewed manifest passed to it by the watchdog. A missing unit record (including transient-unit collection), missing result, duplicate field, or mismatched identity fails closed.

A failed or ambiguous unit wait or state triggers bounded stop and independent cleanup while the shared lock is held. The original ambiguity remains a failure even after a later clean readback. The claim stays consumed. The root terminal receipt records the attempts and the final observations. The tests use fixtures for the host's recorded systemctl field format and generated lifecycle evidence. No live successful service terminal query or post-workload rollback was exercised by this change.

Attempt02 deployment, control and media paths remained absent. No launch, protected access, SHIFT, TEST, production activation, resource expansion or Minikube modification. HOLD01–HOLD04 remain CLOSED.

## A02-B02 residual — initial cgroup readback

ENG `4160c3d56470b79a0ed5b8ed4a7fab506091e561` and PLNR `fdc0cbb78f7791939a0827cfce233f28530f33af` identify a false PASS when the initial service fields indicate success but the cgroup still exists on disk. The dispatcher now records initial absence before reconciliation and requires that observation for PASS. Any recorded stop prevents PASS regardless of its exit code. The receipt preserves the stop status, final observations, and consumed claim.

Exactly three focused dispatcher cases ran with temporary fixtures and mocked commands. Initial cgroup present with successful stop and later cleanup returned FAIL. Initial cgroup present with failed stop and later cleanup returned FAIL. A coherent execution without recovery returned PASS. These are local results. B01 remains closed. No runtime rebuild, staging or launch occurred.
