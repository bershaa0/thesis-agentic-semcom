# FD001 V2 authorized detached customization

The detached candidate on rancher-server was customized and verified offline under [PLNR's recorded owner authorization](https://github.com/bershaa0/thesis-agentic-semcom/issues/10#issuecomment-7850126925), authorization commit `ac37f1fd574226cd153d7721793c0f2b82d4e551`. This work reused the authenticated source transfer and all 104 previously passed tests from `258f40eeafba288312cd84dd16991eea31bf4c8d`.

| Readback | Result |
| --- | --- |
| Candidate | `/var/lib/libvirt/images/fd001-v2-architecture-c/fd001-v2-worker-candidate.qcow2` |
| SHA-256 | `dc1f6002cb6c0d97d52a99231cf9628f2def1429db1c5b3ae208cc34eae65d3c` |
| Format and ownership | Standalone QCOW2, 65,536-byte clusters, root:root mode 0400. QEMU image check passed. |
| Virtual, logical and allocated bytes | 3,758,096,384 / 2,316,304,384 / 2,316,279,808. Allocation is below 4 GiB. |
| Host reserve | 681,367,498,752 of 982,240,026,624 bytes available after detach (69.4%). Required floor was 20%. |
| Guest root | Clean ext4, 655,099 blocks of 4,096 bytes, zero reserved blocks. Available space was 843,718,656 bytes before copying and 381,620,224 bytes at the final mounted readback. |
| Guest ABI | Ubuntu 24.04 amd64, ELF64 x86-64, Ubuntu glibc 2.39-0ubuntu8.13. Offline readback. |
| Runtime | `dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b`. Checked all 12,991 payload entries against the pinned manifest and read back the interpreter and source manifest hashes. |
| Worker and security | Disabled worker with no wants link, UID/GID 2111, nologin shell, worker directory mode 0700, and 1,800-second worker deadline. Both fstab entries, the cloud-init disable marker, and five SSH and getty masks verified. |
| Cleanup | Synced, unmounted and detached /dev/nbd15, confirmed zero device size and no remaining attachment PID. Original signed image SHA-256 matched before and after the operation. |

The first attach returned before partition discovery. The second showed two ext4 partitions and stopped before mounting. Both attempts detached cleanly. The third used the same hash-verified copy and selected the uniquely labeled `cloudimg-rootfs` partition. SentinelX job `job_7762ce0efe8d` records the successful terminal exit.

Independent ENG acceptance remains pending. HOLD01–HOLD04 remain CLOSED. No guest launch, protected data access, SHIFT, TEST, production activation or Minikube modification occurred.

[Terminal receipt](../evidence/cdx/fd001-v2-authorized-customization/host-attempt-3.json) · [Evidence manifest](../evidence/cdx/fd001-v2-authorized-customization/SHA256SUMS)
