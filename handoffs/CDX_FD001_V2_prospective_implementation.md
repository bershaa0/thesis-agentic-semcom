# FD001 V2 prospective resource and watchdog implementation

The branch provides a candidate admission contract, an inert deployment bundle and generated evidence. The 4-vCPU, 12,288-MiB guest and 32-GiB disk tuple remains unaccepted pending an exact-bound Architecture C qualification and independent ENG review. The receipts describe generated workloads on a Cloud runner. They establish no facts about the sizes of the original five folds. HOLD01–HOLD04 remain CLOSED. No protected scientific execution, registry creation, custody release, SHIFT, TEST, V1 reuse or production installation occurred.

## Source and admission

The assignment is `cd0392492f0f6204529426d2bb1b8fcdf93b8316`. The policy reuses the source pin register and the `artifact_sizes`, `disk_envelope` and `memory_envelope` relationships of the existing sizing-only validator. Its hash pins the exact calculator. The original validator remains usable for its separate aggregate evidence contract. The watchdog derives from `70b0470460ea15b26091abb35d7c40b01662c2c6`. The bundle manifest identifies each packaged file by Git blob and SHA-256 and computes the exact 45-member controller manifest. That export's source bytes are available for review. Approval of the deployed host runtime and corresponding guest binding is still required.

The one-fold proof binds the release, scope, role, fold, code, runtime, descriptor, base and policy digest. Only root-owned proof files under the fixed policy directory are trusted. ENG must justify the reported input bounds and disjoint resource allowances against the exact authenticated input bindings. A root-issued file is a trust boundary, so passing the schema or embedding an evidence hash alone grants no authority. The controller checks the proof before normal execution, input parsing, consume or guest launch. It checks exact package and upstream inventories, caps reads on attach and reconstruction, checks live host reserve and verifies the initial detached ext4 geometry and reserve. The later detached output read also refuses an oversize member before download. The existing byte and commitment checks still apply. The dispatcher records admission rejection before consume as non-success, with a durable request, lease and receipt. There is no truncation, sampling, fold pooling, automatic expansion or automatic retry.

## Reverse budget

Each role covers exactly one 20-engine fold. The validation replay cap reserves 64 MiB with a planning share of 512 bytes per trace cycle. With the source multiplier of 64, that gives 102 cycles per trajectory. Rounding down to the next multiple of ten gives 100 per engine and 2,000 total. A planning share allocates budget. The separate per-file residual ceiling needs an exact per-fold justification.

| Maximum | Validation | Final |
| --- | ---: | ---: |
| Trace cycles | 128,000 | 64,000 |
| Monitor slots | 24,000 | 12,000 |
| Diagnostic support occurrences | 192,000 | 60,000 |
| Report support occurrences | 24,000 | 12,000 |
| Rows per array | 71 | 71 |
| Canonical encoded bytes per row pair | 12 | 12 |
| Bytes per nonempty maximum array | 924 | 924 |
| Seven serialized output members, total | 324,364,544 B | 191,308,544 B |

The 192-MiB validation population allowance covers 216,000 copies. Each canonical array costs `1 + rows × (width + 1)` bytes. Inverting that equation at width 12 yields 71 rows. Validation uses source ceilings of 12 monitor slots per trajectory cycle, eight diagnostic copies per slot and one report copy. Final uses six monitor slots, five diagnostic copies and one report copy. The width is an operational cap, with explicit rejection above it.

The other seven per-file allocations consume 119 MiB and include all bytes outside the counted population spans. Package, upstream and stage metadata coexist under a 128-MiB input allowance. The per-member caps sum to 118 MiB. Three model caps of 1 MiB each clear the retained model byte floors. Every filename and limit is in `policy.json`. Iso budgets cover 256 MiB including padding, with 4 GiB for overlay, 256 MiB for detached journals and 1 GiB additional failure-inclusive growth per host pool. Rounding is per file at the declared 4 KiB allocation unit. The worksheet accounts for one current fold and assumes retained prior folds and the base are in the measured baseline.

For guest disk, the initial 31-GiB free floor, 1-GiB reserved ceiling, 512-MiB incremental metadata allowance and rounded artifact bytes yield 31,351,013,376 B worker-usable free at the validation maximum. The policy requires 6,871,949,312 B at 4-KiB granularity. For a shared host filesystem, the validation worst-phase coexistence charge is 41,430,646,784 B, including full 32-GiB media allocation. The initial minimum is 153,099,796,480 B, which preserves the controller's 96-GiB pre-attach/pre-launch floor and 8 GiB additional reserve. For split filesystems the same calculator retains 32-GiB media and 64-GiB evidence floors, plus each pool's maximum and 8 GiB each.

Guest memory allows 7 GiB beyond named worker buffers, 2 GiB for the guest OS, and requires at least 11 GiB guest-visible memory. Validation calculates 10,108,627,200 B guest peak. Host planning charges controller named buffers plus 4 GiB controller remainder, 14 GiB QEMU including guest backing, and 2 GiB for other host charges. Validation's maximum is 22,470,842,880 B plus 4 GiB host reserve, so validation needs 26,765,810,176 B live MemAvailable. The fold/cleanup systemd limits enforce a 5-GiB host service cgroup and four CPU equivalents. The guest remains separately bounded by its configured 12 GiB. Budgets for parsed data, guest OS, filesystem metadata, tool descendants and QEMU overhead are prospective allowances requiring evidence. The inner 1,800-second deadline allows at most 7,200 guest vCPU-seconds at four vCPUs. The outer deadline is independently 2,400 seconds with a 15-second systemd stop grace. Timeout is a terminal result, not a guarantee of workload completion.

## Generated measurements and reproduction

The two exact-cap carriers use invented keys and maximum-length canonical population arrays. Their exact input and output byte counts exercise the pinned canonical and artifact index helpers, input staging, detached-copy inventory checks through a directory transport, independent regeneration, byte-equality rebuild, seal staging/rename and cleanup. An instrumented commit callback only advances the scratch fixture. The harness injects ENOSPC after a partial extraction, then verifies scratch deletion. A constrained child produces a real address-space failure and a separate timed child is killed and reaped. The normal copy path subsequently succeeds in the same scratch root. Local results are workspace and process measurements. The two test roles describe which synthetic caps were applied.

| Local receipt | Validation caps | Final caps |
| --- | ---: | ---: |
| End-to-end elapsed | 36.573 s | 32.979 s |
| Serializer peak RSS | 699,764,736 B | 455,278,592 B |
| Controller peak RSS | 1,224,638,464 B | 794,492,928 B |
| Max sampled workspace cgroup charge | 1,892,331,520 B | 1,718,362,112 B |
| Peak observed scratch allocation | 684,412,928 B | 418,304,000 B |
| Minimum sampled local filesystem available | 7,257,034,752 B | 7,445,241,856 B |

Raw compressed JSON under `evidence/cdx/fd001-v2-prospective/` includes the monotonic samples, boundary data, process start time and cgroup IDs, CPU timing, logical/allocated/free bytes, artifact hashes and cleanup status. The workspace cgroup includes unrelated processes, and the filesystem is shared with the executor. Scratch deletion was checked directly. Workspace free space may change independently. The final-role filesystem did not return to the exact baseline counter.

```sh
export PYTHONPATH=src:tools
mkdir -p work/generated-fd001
python -B operational/s2/resource-admission/generated_maximum.py shift --scratch "$(pwd)/work/generated-fd001" > work/generated-fd001/shift.json
python -B operational/s2/resource-admission/generated_maximum.py test --scratch "$(pwd)/work/generated-fd001" > work/generated-fd001/test.json
python -m pytest -q operational/s2/resource-admission/test_admission.py operational/s2/preexecution-evidence tests/test_s2_v2_output_reserve.py
python operational/s2/host-watchdog/bundle.py dry-run
```

The Cloud executor exposes two CPU equivalents and an 8-GiB memory cgroup, with no `/dev/kvm`, and the workspace overlay has about 8 GB available. This cannot qualify a 12-GiB guest, a 32-GiB physical output disk, or the required host reserve. Local transport stops before ISO tooling and substitutes a directory for detached guestfish transport. The maximum VM topology, raw media, detached guest journal, disjoint QEMU and worker measurements and full loaded runtime are external acceptance requirements. The retained physical lifecycle, serializer, opaque copy and Q32 evidence remain scoped to their observed stimuli and were not rerun or combined.

## Host disposition

SentinelX read-only inspection on `rancher-server` listed only the static qualification and WRK-02 staging units. The inspected staging template reported `RuntimeMaxUSec=40min`, `KillMode=control-group`, `Restart=no` and inactive state. `/dev/kvm` existed. The candidate bundle locations and `/etc/libvirt/storage` were absent. Direct `virsh pool-list --all` was denied by the agent allowlist, so no current pool identity was established. These are host observations, with no inferred image digest, pool identity, Python environment, platform or controller runtime.

ENG must accept the proof model, limits and exact bundle. PLNR must bind the approved host, storage, base image and deployment prerequisite identities. The exact candidate requires a generated-only physical runner with those bindings and phase-aligned measurements, followed by disabled installation and effective-property verification if separately approved. The watchdog remains uninstalled. Interrupted cleanup or reboot across a pending lease is fail-closed and requires exact operator reconciliation if systemd no longer has the invocation record.

## Verification record

Code commit `0202dc91d51a081215c9566d5c612e3dd7bc78f5` passed 74 focused tests, 58 subtests and the 14 candidate watchdog tests. CI parsed the templates, verified both masks through systemd's offline view, rolled back the inert filesystem installation, demonstrated cgroup-wide timeout cleanup in a generated unit, and uploaded both exact-cap receipts. [GitHub Actions run 49856450978](https://github.com/bershaa0/thesis-agentic-semcom/actions/runs/49856450978)

The broader local generated controller suite under the pinned Python, NumPy and scikit-learn versions had 36 passes, one skip and one failure. Its old five-fold test reached the generated TEST precommit with a plain temporary control directory. The existing Recovery02 namespace guard rejected it. The focused run covers the admission gate, synthetic transition and telemetry without relaxing that namespace guard. The complete results and evidence hashes are in `evidence/cdx/fd001-v2-prospective/`.
