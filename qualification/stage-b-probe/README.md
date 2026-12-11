# Disposable Stage B accounting probe

Prepared for focused ENG review against `eng/fd001-telemetry-lifecycle-resolution` commit `49f0c5fd36ccb6a99a8c4314564425172030320b`, disposition blob `a59b35c76790de1ae2520162fc079b5b7a66abab`. This is a standalone review bundle. The target host, accounting capability and cgroup lifecycle are unverified.

## Files and verification

- `stage_b_probe.py` is the unprivileged coordinator and direct parent of each fixture.
- `stage_b_collector.py` is the fixed temporary TASKSTATS listener. It accepts a single same-UID private endpoint and only nominations for exact children of its coordinator with the verified fixture inode.
- `stage_b_fixture.c` is the bounded two-thread workload and UAPI layout describer. `stage_b_fixture` is its x86-64 Linux ELF. The same binary is used for both cases.
- `review.example.json` is a template for an independently reviewed, separately hash-bound host input. Its placeholders fail preflight.
- `SHA256SUMS` pins all shipped components, including the native source, built ELF and both Python entrypoints. Compare the digest of `SHA256SUMS` with the one supplied outside the bundle, then run `sha256sum -c SHA256SUMS`. Do the checks before starting either process.

The prepared ELF was built on the coding workspace with Debian GCC 14.2.0 and local Linux UAPI headers:

```sh
LC_ALL=C cc -std=c11 -O2 -Wall -Wextra -Werror -pthread -static \
  -Wl,--build-id=none -o stage_b_fixture stage_b_fixture.c
```

A rebuilt or replaced executable requires new review and hash binding. Use the existing approved Linux host Python 3.10+ and its standard library. The probe checks the interpreter byte hash for both entrypoints and requires `-I -S`. The unprivileged native `--abi` mode reports the installed build's field offsets without starting a workload. The bundled header layout is version 14, size 432 bytes. The parser accepts separately reviewed version 12, 13 or 14 wire layouts of 400, 416 or 432 bytes with the same required prefix. The kernel release, build notes, wire version, boot ID and host namespace IDs must be bound in the operator review.

## Authority required on the target

The coordinator and both workloads run as the same ordinary account with no effective, permitted, inheritable or ambient capabilities. The fixture exec sets `no_new_privs`. Its pre-exec child is directly created inside the measured leaf with `clone3(CLONE_INTO_CGROUP)` and directly reaped with `wait4`.

The collector needs exactly `CAP_NET_ADMIN` in its **effective, permitted and bounding** sets in the initial host user namespace. Its inheritable and ambient sets may contain only that capability if the approved launcher needs them. It runs under the same ordinary UID with `no_new_privs=1`, in the pinned host user, PID, network and cgroup namespaces. The approved operator mechanism must allow `AF_NETLINK / NETLINK_GENERIC` and the private Unix socket, with any existing security policy permitting registration. The program checks its actual capability masks, initial UID mapping and namespace identities. The coordinator independently checks peer credentials, a pidfd, the fixed argv, and the witness the collector reports for its own program bytes. Review and pin the operator mechanism outside the probe. Same-UID peer credentials alone cannot attest the privileged launch. Use only a temporary authorization for the exact command below. The bundle contains no privilege grant, persistent change or login. If there is no approved narrow launcher that can provide this context, stop before a workload. Never attach a file capability to Python, use a broad administrative shell, grant additional capabilities, or run the coordinator or fixture as root.

The ordinary account also needs an existing, empty cgroup v2 delegation with CPU and memory controllers enabled for children. It needs permission to create/remove its own descendants and to write its fresh parent's `cgroup.subtree_control`, plus `clone3` placement permission including write access to the common ancestor's `cgroup.procs`. The coordinator sits outside the measured delegation, typically in a separate sibling leaf under a predelegated common ancestor. It needs read access to exact fixture `/proc` records and cgroup counters. The collector needs the exact fixture identity reads, online CPU list and its own netlink queue counters. Any missing kernel interface, credential, policy authorization or read access is a blocker. Preflight checks the available evidence and the exact registration ACK. A denied atomic clone stops without a workload. The program does not relocate a running process or request elevated cgroup authority.

This bundle uses the ENG direct retained-parent route. A fresh child cgroup receives every fixture task from clone, and the unprivileged Python process remains its wait4 parent. It does not create a systemd-managed child or rely on systemd unit, invocation or terminal journal evidence. A systemd comparison would require its own reviewed ownership and invocation bindings. This probe retains native stdout/stderr and the raw cgroup and netlink records directly. It makes no claim about systemd terminal counters.

## Execution procedure after independent review and separate authorization

1. Inspect both Python sources, the native source and ELF, and verify all supplied hashes. Prepare a real review JSON using only approved target facts and the independently reviewed installed kernel build and UAPI. Hash the exact review bytes and bind that digest in the authorized job. ENG should establish, from the exact installed kernel source or a separately authenticated equivalent, the TASKSTATS wire layout, whether `AGGR_TGID.hiwater_rss` is the final process-wide peak in both exit orders, and the accounting clocks/units. Record that review's SHA-256 in the input. Leave `rss_semantics` as `unresolved` when terminal semantics cannot be authenticated. This still permits evidence collection, with a HOLD disposition. The token `reviewed-terminal-group-rss` requires independent review. An observed numeric match alone cannot authorize it.
2. Use a single approved job with two fixed invocations. In the approved ordinary-account context, start the coordinator. Keep the bundle, interpreter and review paths fixed. The output path must be a **fresh** absolute private directory with a short socket pathname under an approved existing parent. Use a unique output basename such as `/tmp/stageb-REVIEWED-NONCE`.

   ```sh
   /absolute/pinned/python3 -I -S /absolute/bundle/stage_b_probe.py \
     APPROVED_SHA256SUMS_DIGEST APPROVED_REVIEW_JSON_DIGEST \
     /absolute/approved-review.json /tmp/stageb-REVIEWED-NONCE
   ```

3. Only on the coordinator's `READY …/collector.sock` line, use the authorized single-capability operator mechanism for this **exact** collector argv. Its same ordinary UID and reviewed capability/no-new-privs context must be applied by that existing mechanism. Start within the coordinator's 25-second rendezvous window.

   ```sh
   /absolute/pinned/python3 -I -S /absolute/bundle/stage_b_collector.py \
     /tmp/stageb-REVIEWED-NONCE/collector.sock
   ```

4. Retain the result and all evidence from the one job. Require both expected successful exits, both cases in `result.json`, `verdict=PASS`, and the verified cleanup records. Treat any missing file, timeout, nonzero exit, or HOLD as a stop. Do not retry or apply an alternate privilege route. Preserve the private evidence. An interrupted or uninterruptible run can leave an empty cgroup or the private socket pathname. Use only separately authorized cleanup of those exact disposable objects, and record any incomplete cleanup as HOLD. Stage C is outside this probe.

## Measured facts and acceptance checks

- The hard timer covers 120 seconds from coordinator entry. The normal work budget ends at 105 seconds and leaves 15 seconds for cleanup. The probe uses pidfds to observe exits, reaps its own child and only kills that exact unreaped child on failure. The child also sets a parent-death signal. No user-space deadline can guarantee a kernel call in uninterruptible sleep returns on time. Such a failure cannot produce PASS.
- Generic-netlink requests use distinct sequences 1 for family discovery, 2 for CPU-mask registration and 3 for deregistration. The collector retains correlated raw requests, family reply, ACKs including errno, online mask and its own socket queue counters. It rejects truncation, overrun, drops, a changing mask and loss of its peer. It retains only authorized nested PID/TGID records and the headers from their datagrams. Volatile candidate buffering is restricted to the nominated TGID. Acknowledged deregistration, absence of the exact netlink socket inode, and collector pidfd exit are required for orderly cleanup.
- There is one workload at a time. The native worker writes a nonzero byte to every system page of a guarded 32 MiB mapping and performs bounded thread-CPU work. In the leader-first case the leader calls `pthread_exit`. The coordinator confirms the leader's exit event and zombie identity while the known worker remains alive. That worker touches a second 32 MiB mapping and performs additional CPU work before release. The maximum explicit touched allocation is 64 MiB. The normal case reaps the worker thread before the leader exits. No fixture subprocess is created.
- Each live plateau is held until an independent reader validates the exact mapping ranges in `/proc/TID/smaps`, RSS, anonymous and private-dirty bytes, zero swap, and cgroup charge deltas. The probe retains raw smaps sections, rollups and task status. On leader-first it reads the surviving direct `/proc/TID` path. It observes RSS/charge reduction after unmap and verifies peak retention. Sampled resident memory and live `VmHWM` are useful coverage evidence. The terminal check uses only `wait4.ru_maxrss` and an authenticated final TASKSTATS TGID accounting field.
- CPU is recorded as raw wait4 user/system seconds and converted to microseconds, TASKSTATS user/system microseconds, and cgroup `usage_usec`, `user_usec`, and `system_usec`. The comparison allows two USER_HZ ticks, plus 2 μs for conversion, across kernel accounting paths. The controlled work exceeds that tolerance. Per-thread totals are checked separately from the TGID total. The terminal RSS comparison allows one system page against the independent wait4 value and verified resident floor. RSS from separate threads is never added. Zero or missing terminal group RSS, stale/ambiguous events, or unresolved installed-kernel RSS semantics give HOLD.
- The coordinator creates a fresh parent and child in each case and keeps the parent after child exit and removal. It records boot and namespace identity, cgroup mount ID and inodes, process start ticks, executable inode, exact membership, fresh CPU/memory baseline, live and released counters, empty terminal and retained counters, oom/max/high events, swap and applicable ancestor limits. Limits use kernel-native units and explicit `max`. The probe requires the retained CPU and peak to be stable after child removal and verifies the cgroups are removed before finishing. A cgroup memory peak counts the group's charges, which include more than process RSS.
- `evidence.jsonl` is append-only within the run and fsynced record by record. The coordinator uses exclusive files in a private directory. `result.json` binds the evidence and raw native stderr by SHA-256 and records the verdict, blockers and measured duration. Successful cleanup removes its own socket and cgroup descendants while preserving the original delegation and evidence directory.

Offline preparation checked the static build, Python syntax, native ABI layout, mocked TASKSTATS identity and correlated ACK/EPERM behavior, placeholder preflight rejection, and both native interactive handshakes with direct local wait4. These checks used no target server, capability registration, retained cgroup execution or real data. They establish the fixture protocol for review. Actual listener permission, wire semantics and retained cgroup measurements remain open until the separately approved execution.
