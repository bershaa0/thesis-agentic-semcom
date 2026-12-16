# STATE — live project status

**Updated:** 2026-12-16  
**Active project:** TH11x FD001 V2 — Agentic Semantic Communication for Early Degradation Warnings in IIoT.  
**Coordination branch:** `plnr/fd001-v2-roadmap-reconciliation` (not merged to main).  
**Master roadmap:** [ROADMAP.md](../ROADMAP.md), Section 8 — TH11x FD001 V2 active deployment-qualification roadmap.

## Current status

- **HOLD01–HOLD04:** CLOSED BY PROJECT OWNER. These administrative closures do not replace independent ENG technical acceptance, RES formal concurrence, or deployment qualification.
- **CDX source transfer:** PASS at `19130d85134b546e5ec27daa047c35b4ac9fc472`; rancher-server verified 112 transferred source members and 45 controller-manifest members.
- **Generated maximum-cap carrier runs:** PASS, generated-only, host-only; two runs completed in 12.581 s and 11.049 s with artifact hashes matching local runs. No VM was used.
- **CI:** PASS at [run 49865225413](https://github.com/bershaa0/thesis-agentic-semcom/actions/runs/49865225413); focused tests, full controller regression, Recovery02 and generated watchdog tests passed at their recorded scope.
- **Watchdog bundle:** PASS only for disabled installation, rollback and generated timeout/cgroup cleanup. Production service is not installed or activated; actual upstream production scheduler enforcement is not accepted.
- **Host KVM preflight:** PASS as host-feasibility evidence only. rancher-server is Ubuntu 24.04.5 LTS with QEMU 8.2.2; virt-host-validate passed KVM, cgroup and IOMMU checks as root. Secure-guest capability was WARN/unknown.
- **Architecture C physical qualification:** BLOCKED / NOT RUN. No configured libvirt storage pool, approved base-image digest/build recipe, media/output filesystem, guest path, or approved guest/controller runtime binding is established.
- **Resource tuple 4 vCPU / 12 GiB / 32 GiB:** NOT ACCEPTED; candidate only.
- **ENG final acceptance:** PENDING.
- **RES cap-contract admissibility ruling / formal concurrence:** PENDING.
- **PREREG lock:** PENDING and separately gated.
- **SHIFT / TEST:** NOT AUTHORIZED.

## Live host observations

Latest privileged read-only SentinelX inspection:
- Host: `rancher-server`, ID `host_1681c0106c31b35e`, SentinelX agent 0.23.60.
- No configured libvirt storage pools.
- `/var/lib/libvirt/images` exists but had no regular image files.
- Existing `minikube` domain is shut off; `default` and `mk-minikube` networks are active.
- `libvirtd` and `virtlogd` active; `virtqemud` inactive.
- No production FD001 watchdog deployment paths were present at the inspected locations.

**Non-destructive boundary:** do not alter or repurpose Minikube or its networks. Do not create a pool, download/build an image, or install/activate production services until exact identities, ownership and change authority are recorded.

## Next milestone

Prepare and qualify a dedicated Architecture C guest using the ordered work in ROADMAP.md Section 8:
1. Bind approved host role, named deployment administrator and change record.
2. Approve a dedicated libvirt storage pool and exact filesystem/path/reserve.
3. Select/build and SHA-256 pin the guest base image.
4. Bind media/output paths and guest disk reserve.
5. Bind Python/runtime, dependency lock, controller source root and manifest.
6. Obtain ENG resource-contract and watchdog review plus RES cap-policy admissibility ruling.
7. Qualify disabled/non-startable deployment and rollback.
8. Execute generated-only physical maximum-envelope qualification and obtain independent ENG acceptance.
9. Reconcile all remaining prerequisites before any separate PREREG lock decision.

No protected payloads/outcomes, SHIFT, TEST, registry lock, custody release, production service activation, or main merge is authorized by this status update.


## Infrastructure readiness readback — 2026-12-16 19:36Z

Fresh privileged read-only SentinelX inspection:
- Host `rancher-server`, ID `host_1681c0106c31b35e`; Ubuntu 24.04.5 LTS; QEMU 8.2.2.
- Host account `iot` UID/GID 1000 belongs to sudo and libvirt; `sudo -l -U iot` reports full sudo command authorization. Amir previously declared operating this account. No independent change record or pool/image provisioning approval is recorded.
- Root ext4 `/dev/nvme0n1p2`: 684,850,950,144 bytes available.
- Zero libvirt storage pools.
- `/dev/sda2` and `/dev/sda3` are unmounted NTFS partitions; do not touch.
- Existing Minikube domain and networks remain unrelated; do not modify.
- Proposed logical directory pool: `fd001-v2-architecture-c` at `/var/lib/libvirt/images/fd001-v2-architecture-c` on root ext4. Not approved or created.
- Canonical Ubuntu 24.04 LTS amd64 cloud image release 20261213 identified as candidate; exact snapshot digest/signature not verified and no image downloaded.
- Existing S1/S2 templates suggest CPython 3.13.5 and a pinned wheel archive, but FD001 V2 runtime provenance/lock remains unverified.

**Decision:** Host and account privilege readiness PASS. Storage-pool approval, base-image hash/signature, guest runtime binding and change record remain OPEN. Physical Architecture C remains BLOCKED / NOT RUN. No infrastructure changes performed.


### Guest image provenance update — 2026-12-16 19:40Z

Canonical Ubuntu 24.04 LTS amd64 candidate image SHA256SUMS and detached signature were fetched in memory and verified using the host's Ubuntu cloud-image keyring. gpgv returned exit 0 / GOOD_SIGNATURE from UEC Image Automatic Signing Key, fingerprint `D2EB44626FDDC30B513D5BB71A5D6C4C7DB87C81`. Candidate artifact `ubuntu-24.04-server-cloudimg-amd64.img`, SHA-256 `ce8aacfc51dca2628edf87901336f21d0443bb9961d8523e727f33d76c2c77e2`. Image itself not downloaded; still not deployment-approved. Storage pool remains not approved/not created; runtime remains unresolved; physical qualification remains blocked.
