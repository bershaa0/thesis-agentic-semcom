# FD001 V2 guest runtime preparation

The offline guest profile is ready for independent review. Two unprivileged builds of the staged runtime, using umasks 0077 and 0022, produced the same 12,991-entry file manifest. The CPython executable and installed wheel inventory were measured after installation. After relocation, the worker's real S2 validator accepted the 45-member code and active interpreter. The staged guest worker reports disabled. Nothing was copied into the provisioned image, no guest was launched, and the production watchdog stayed uninstalled.

## Infrastructure readback

PLNR provisioned `fd001-v2-architecture-c` on `rancher-server` at `/var/lib/libvirt/images/fd001-v2-architecture-c`. Pool UUID `1026e6e6-8374-48db-8783-ebca11bc410d` is persistent and active with autostart disabled. The pool uses the host's root ext4 filesystem. The existing Canonical image job returned exit 0. Its standalone QCOW2 has no backing file, 3.5 GiB virtual size and 607,875,072 B allocated. Actual SHA-256 `ce8aacfc51dca2628edf87901336f21d0443bb9961d8523e727f33d76c2c77e2` matches the signed manifest. The underlying release URL moves, so future checks bind the fetched bytes and recorded signature rather than treating the URL as immutable. [PLNR assignment](https://github.com/bershaa0/thesis-agentic-semcom/issues/10#issuecomment-7842225230)

## Runtime identity and compatibility

| Candidate identity | SHA-256 |
| --- | --- |
| CPython 3.13.5 amd64 GNU archive, Astral release 20250712 | `e42827755c227d3ea31b0c887230db1cd411e8bddf84f16341a989de2d352c51` |
| Measured CPython executable | `c243a3ad6dc86fcde244245aca621adee9766759c7524ca89f1b3a44ff4fdc24` |
| Exact wheel lock, 20 runtime packages including transitive dependencies | `988aa2dab080afe68de76a0c79f063c9b3059717e2d3e7c423af9321ecfc94ba` |
| Installed inventory | `30868dbb9b137f3b7e4654406799789415a0f8c50d79eceeaecfb36a5447180c` |
| Exact 45-member controller source manifest | `2e786fbd409fdd759e2d03cfda55c645d9f4f61d35d4926d7aa880c5bd6e3deb` |
| Canonical staged runtime record | `dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b` |
| Reproduced staged payload file manifest | `8e8daeb48c1d3e527aa8900f65963debb1e1e30b6caf505ec1dee16d7f9199b3` |

The isolated wheel installation used only published SHA-256-pinned binaries and checked the installed dependency graph. The Python archive hash was checked against the public release asset digest. Static inspection covered 293 amd64 ELF objects. The highest required GLIBC symbol version was 2.27. The external loader and soname requirements are recorded in the evidence directory. Execution and relocation were verified on the staging Linux system. Actual boot compatibility, library availability and worker startup on the detached Ubuntu candidate image remain to be verified.

The new S2 runtime schema binds the executable, lock and installed inventory. The historical S2/S1 schema retains its original wheel ZIP check, and the Recovery02 transition code stays unchanged. The controller's new source identity requires review. The previous authenticated source-transfer result and full CI run remain evidence for the earlier code. This round ran only focused runtime-preparation checks. [Earlier CI](https://github.com/bershaa0/thesis-agentic-semcom/actions/runs/49865225413)

The proposed controller interpreter target is `/opt/fd001-v2-python/3.13.5-20250712/bin/python3.13`, with the watchdog's existing `/opt/fd001-v2-watchdog/venv/bin/python` entrypoint. This path was neither created nor approved on the host. The refreshed watchdog package hash-binds the new profile and still verifies its masked templates, exact timeout and cleanup settings, locks, terminal receipts and rollback metadata in dry-run. No live installation was performed.

## Storage layout and reserve

The enabled pool can hold the immutable download and a later detached customized master. Existing controller checks require each role's actual overlay, ISO and raw output at its own canonical private sibling paths under `/home/iot`. Future role bases are independent copies of the customized master. Symlink, hardlink and bind-mount approaches would violate those path guards. The proposed output remains a 32-GiB raw ext4 volume with `S1_OUTPUT` and worker UID/GID 2111. Input remains an ISO with `S1_RESERVE`. The candidate stays at four vCPUs, 12 GiB guest RAM, one concurrent fold, a 1,800-second inner deadline and independent 2,400-second watchdog deadline. The watchdog's 15-second stop grace and no-retry behavior remain scoped as in the earlier candidate.

The successful image readback reported root `df` size 982,240,026,624 B and available space 684,307,226,624 B after acquisition. The host-wide 20% floor rounds up to 196,448,005,325 B. The plan charges five validation and five final slots at their full worst-phase bounds plus three base copies, an additional offline build copy, and runtime staging. It leaves 251,131,338,752 B after those charges, a margin of 54,683,333,427 B above the host floor. The already measured upstream download sits in the baseline. This is a conservative capacity projection, with no sparse-allocation or pool-availability credit. The separate guest worker-usable 20% output reserve still requires physical readback. A later operator must measure host-wide free space again, validate all placements are on the same backing filesystem, and independently check each declared allocation before allocation or launch.

## Evidence and handoff

The report, build-input and storage manifests, wheel lock, source and payload file manifests, measured staging receipts, focused tests and watchdog dry-run are committed to the existing branch. ENG can now review the exact locked binary, decoder changes, host controller identity, ABI, phase charges and disabled watchdog bundle. PLNR's pool and original image are observed, while the approved offline customization steps, actual customized image SHA-256 and allocation, guest media/platform readback, controller runtime deployment identity, production policy binding and independent acceptance are still open. Explicit guest launch authorization is also open. The 4-vCPU, 12-GiB, 32-GiB tuple remains **not accepted**.

No data or outcomes were accessed. No SHIFT, TEST, production activation or Minikube modification occurred. HOLD01–HOLD04 remain CLOSED.
