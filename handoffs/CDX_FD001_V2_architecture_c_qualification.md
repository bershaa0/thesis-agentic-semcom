# FD001 V2 Architecture C qualification

Authenticated source transfer to `rancher-server` passed. The host received an archive from the authenticated GitHub checkout through SentinelX's private staging upload endpoint. The receiver checked the archive SHA-256, Git commit object, each selected Git blob and its SHA-256, and the bundle's exact 45-member controller manifest. Host GitHub credentials were unnecessary. The source commit was `19130d85134b546e5ec27daa047c35b4ac9fc472`; the underlying admission implementation was already tested at `0202dc91d51a081215c9566d5c612e3dd7bc78f5`. The transfer contains a selective Git proof and 112 code, configuration, test and manifest members. It excludes datasets and historical payloads.

| Identity | Value |
| --- | --- |
| Transfer archive SHA-256 | `f34a7f180bb4dc38fdeeec8ba275738f556d5854b630febc07402f92512add8a` |
| Transfer member manifest SHA-256 | `60b35035c07e79cb458717f1d353236cef97261aa8e9b979cace23e7f819645c` |
| Bundle source manifest SHA-256 | `40c6d3f5b2e1fafbd6a8fe43e179f668bc8f8b2f5432af0125fcb4461b6488e3` |
| Resource policy SHA-256 | `b16bed93a01dbf5db0a6e55490f389dfc55764a3ff8df27dd8890f2306cfcc3a` |

The verifier used host Python 3.12.3 with executable SHA-256 `6aadb2fdb67d93edade833a074619e6be6b060d25ef47b0cebb6f0aa952bd410`. It found no NumPy, pandas, scikit-learn or pytest in that interpreter. The local generated execution used Python 3.13.5, NumPy 2.5.5, pandas 3.1.1 and scikit-learn 1.9.1. The runtime receipts record executable and distribution metadata hashes. The local environment supports the generated tests. Neither observed environment is approved for the physical guest.

## Resource qualification

The generated cap workloads executed from the authenticated starting commit, sequentially in the Cloud checkout. The receipts preserve raw monotonic samples and phase boundaries for allocated and logical bytes, filesystem free space, worker and controller CPU and RSS, cgroup memory, copy coexistence, and cleanup. The same workloads reduced synthetic failure cases through the existing ENOSPC, memory-limit and deadline paths and verified recovery. They used local media adapters without attaching a physical guest.

| Local measurement | Validation cap carrier | Final cap carrier |
| --- | ---: | ---: |
| Wall duration | 31.315 s | 25.006 s |
| Serialized output | 324,364,544 B | 191,308,544 B |
| Worker peak RSS | 727,793,664 B | 484,057,088 B |
| Worker CPU | 11.373 s | 8.407 s |
| Controller peak RSS | 1,252,282,368 B | 822,411,264 B |
| Maximum sampled workspace cgroup charge | 2,125,463,552 B | 1,445,666,816 B |
| Minimum available local filesystem bytes | 6,547,914,752 B | 6,812,930,048 B |

The cgroup measurements include the shared workspace. The receipts identify the worker and controller observations separately. Scratch removal was verified for each run. Available filesystem space for the validation carrier returned to its prior observation. The final carrier ended 450,560 B below its prior observation on the shared executor filesystem.

The source-bound calculation still charges full 32-GiB media allocation and per-filesystem coexistence. At the validation maximum it requires 153,099,796,480 B initial free space for a shared host filesystem and 26,765,810,176 B live host memory headroom. It calculates 31,351,013,376 B guest-usable free space against a 6,871,949,312 B floor after 4-KiB rounding. The 1,800-second inner deadline and independent 2,400-second outer deadline stay fixed. These calculations are conditional. The existing [resource derivation](CDX_FD001_V2_prospective_implementation.md) and the raw phased receipts document the assumptions and allowances.

## Host disposition

SentinelX observed 16 logical CPUs, 61,157,076,992 B available RAM, 684,905,721,856 B available root filesystem space, and the KVM device. It found virsh, QEMU, guestfish, xorriso and mkfs.ext4. The staging execution identity could not read and write the KVM device. The SentinelX command policy rejected the requested read-only pool listing. The watchdog deployment paths and `/etc/libvirt/storage` were absent. The verified bundle marks the approved host and pool, exact image path and SHA-256, guest storage and output paths, controller runtime and dependency lock, and ENG and PLNR approval hashes unresolved.

Physical Architecture C qualification is **BLOCKED**. An approved capable runner and exact pool, media/output filesystem, image, controller and guest runtime bindings are still required. There is no physical receipt for the effective 4-vCPU, 12-GiB guest, co-timed QEMU/controller/worker charges, ext4 reserve under load, or five sequential physical invocations. The **4-vCPU / 12-GiB / 32-GiB tuple is NOT ACCEPTED**. ENG independently accepts the final bounds after those measurements.

The production watchdog stayed inactive. The transfer and disabled bundle verification used staging only. No protected scientific payloads, outcomes, production deployment, SHIFT or TEST were executed. HOLD01–HOLD04 remain CLOSED.

## Reproduction

From an authenticated checkout, recreate and verify the selective transfer archive using the following commands. The receiving verifier checks its input hash before opening the Git pack. The authenticated channel for the host copy was the SentinelX staging upload. This step requires no repository credentials on the host.

```sh
commit=19130d85134b546e5ec27daa047c35b4ac9fc472
mkdir -p work
python operational/s2/qualification/source_transfer.py create "$commit" work/source-proof.zip
python operational/s2/qualification/source_transfer.py verify "$commit" work/source-proof.zip \
  --sha256 f34a7f180bb4dc38fdeeec8ba275738f556d5854b630febc07402f92512add8a --dest work/verified-source
(cd work/verified-source && python operational/s2/host-watchdog/bundle.py dry-run)
```

The measured local carrier runtime and exact test dependencies are listed under `evidence/cdx/fd001-v2-architecture-qualification/`. Use the source-pinned Python, NumPy, pandas and scikit-learn versions, an isolated scratch directory and the original `generated_maximum.py` entry point. The `shift` and `test` arguments select generated byte profiles.

```sh
export PYTHONPATH=src:tools OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p work/generated-receipts
for role in shift test; do
  python -B operational/s2/resource-admission/generated_maximum.py "$role" \
    --scratch "$(pwd)/work/generated-receipts" > "work/generated-receipts/$role.json"
done
```

## Recovery02 regression

The five-fold regression now creates the exact Recovery02 sibling and the paired stage and smoke directories in its temporary sandbox. It generates a closed predecessor journal, an exact failed-launch record, a restored-media intent and a code-only smoke receipt from synthetic inputs. The existing namespace, journal, custody, source-transition and smoke validators all run. The test substitutes synthetic identity pins at the fixture boundary. The release guard, scientific sources and controller code are unchanged.

The independent negative test rejects a plain control directory, an alias of the predecessor and a cascading recovery path. The local positive and negative runs passed under the pinned interpreter. The positive test verifies all five successor folds and the full synthetic reporting and replay inventories. No retained generated archive is required for this regression.

## Local test record

The pinned-runtime regression ran 116 tests and 58 subtests successfully. Its only deselection was the full five-fold Recovery02 test, which passed in the separate two-test run alongside its negative gate check. Both raw outputs and JUnit reports are preserved with CPU, elapsed time, memory, filesystem counters and executable/dependency provenance. The source verifier also reproduced the transfer archive byte-for-byte and refused a one-byte modification before creating any destination files.

```sh
export PYTHONPATH=src:tools OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -B -m pytest -q operational/s2/resource-admission/test_admission.py \
  operational/s2/preexecution-evidence tests/test_s2_v2_output_reserve.py \
  tests/test_s2_empirical_custody.py tests/test_s2_protected_controller.py \
  tests/test_s2_controller.py tests/test_s2_trusted.py \
  -k 'not test_five_fold_dispatch_and_terminal_inventory'
python -B -m pytest -q \
  tests/test_s2_protected_controller.py::test_five_fold_dispatch_and_terminal_inventory \
  tests/test_s2_protected_controller.py::test_recovery02_rejects_plain_cascaded_and_aliased_namespaces
```

PLNR's dependency register independently records the same unresolved approval categories. Its current host binding does not authorize running the physical fixture. [PLNR deployment dependency register](https://github.com/bershaa0/thesis-agentic-semcom/blob/c10050288fc5c914de15bfec8cd40567748cbb16/evidence/plnr/fd001-v2-deployment-dependency-register.json)

The expanded CI initially failed to locate CPython 3.13.5 on the default Ubuntu 26.04 image. Ubuntu 24.04 provided the pinned interpreter. The next run reached the full tests and exposed four generated custody assertions coupled to the caller's umask. The fixture now creates its own private files and replaces its immutable synthetic files for the tampering checks. All four checks then passed locally under umask 022. The production ownership checks are unchanged.

## CI disposition

The final CI matrix passed at code commit `9f21c5bf8185be496d6daa012350b6003ac1b0b0`. The generated job passed 78 tests, 58 subtests and 14 watchdog tests. The broader controller job passed 38 tests, and the standalone Recovery02 job passed both tests. The Recovery02 negative check runs in both the generated and Recovery02 jobs. CI also passed masked installation, verification and rollback and a generated systemd timeout with cgroup cleanup and lock recovery. The watchdog bundle PASS is limited to this disabled candidate qualification. [CI run 49865225413](https://github.com/bershaa0/thesis-agentic-semcom/actions/runs/49865225413)

## Authenticated host-only run

Both exact-cap carriers also completed on `rancher-server` from the verified starting commit in the SentinelX staging workspace. The first dependency installation timed out before either workload began. A second isolated environment received the same public hash-pinned wheels with a longer download deadline. The workload caps stayed fixed. The successful run used host Python 3.12.3, which is recorded separately from the pinned local controller-test runtime. Its raw receipt and each wheel lock, installed-package inventory, and transferred receipt digest are preserved. All seven artifact byte counts and SHA-256 hashes for each profile matched those from the local authenticated checkout.

| Host-only measurement | Validation cap carrier | Final cap carrier |
| --- | ---: | ---: |
| Wall duration | 12.581 s | 11.049 s |
| Worker CPU | 3.889 s | 3.633 s |
| Controller CPU | 8.020 s | 6.932 s |
| Worker peak RSS | 728,354,816 B | 484,532,224 B |
| Controller peak RSS | 1,252,302,848 B | 822,059,008 B |
| Maximum sampled staging cgroup charge | 2,617,237,504 B | 1,971,687,424 B |
| Peak scratch allocation | 684,412,928 B | 418,304,000 B |
| Minimum available staging filesystem bytes | 683,716,747,264 B | 683,982,532,608 B |

SentinelX job `job_6f878da2844b` captured both profiles sequentially. The staging cgroup can include unrelated work. The native host filesystem observations describe scratch copies and cleanup. These measurements exercise the same local adapters without QEMU, guest ext4, or an approved pool. They do not establish physical acceptance, even though authenticated execution on the intended host now works.

For a reproducible host-only check, use a temporary Python 3.12.3 venv, install from `host-carrier-requirements.txt` with `pip --require-hashes --only-binary=:all:`, run `pip check`, and record `pip freeze --all`. Execute the same carrier commands above from the verified source with the temporary venv interpreter. All temporary source, venv, cache and scratch directories used in the successful staging run were removed. The raw receipts and runtime inventory were preserved.
