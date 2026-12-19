# FD001 V2 single authorized physical smoke terminal evidence

**FAIL before workload guest launch.** CDX invoked the exact reviewed watchdog command once under ENG release `ba5a4571816ebb0a61e136bbf06d6779dc5e71b7` and PLNR register `ed6fd3a71cd347056dbc1a1331cf17761d08c6bf`. The lane, image hashes, reviewed manifest and unused launch claim passed preflight. The wrapper consumed the durable claim. SentinelX job `job_38caa2fdf390` and the wrapper both returned exit 1.

The transient service prepared the overlay and formatted the output. The pinned `guestfish` call returned exit 1 while creating the worker symlink in the overlay. The helper captured stderr without printing it, so the underlying diagnostic is unavailable. The workload launch and ACL grant steps were never reached. Effective guest vCPU/RAM, worker counters, co-timed QEMU/guest memory, and runtime output are unmeasured.

| Observed | Result |
| --- | --- |
| Transient controller memory peak | 237,285,376 bytes |
| Transient controller CPU use | 10,033,990,000 ns |
| Unit start to failed state | Approximately 8.74 s, including post-stop cleanup |
| Prepared output | 34,359,738,368 B logical; 273,055,744 B allocated |
| Prepared ext4 free space | 8,179,134 blocks × 4,096 B; zero reserved blocks, clean, about 97.5% free |
| Overlay allocation | 200,704 B, detached |
| Host reserve after attempt | 678,893,658,112 of 982,240,026,624 B available, about 69.1% |

Both watchdog cleanup checks reported PASS with no pending media. The transient cgroup was absent and the same global lock was reacquired. The only listed domain remained stopped Minikube. The pristine original, customized master and independent base retained their pinned hashes. The claim, failed unit status and private disposable artifacts remain as failure evidence. There was no retry, resource expansion or rollback mutation of either immutable image.

Independent ENG review is pending. No protected data access, SHIFT, TEST, production activation or Minikube modification. HOLD01–HOLD04 remain CLOSED.
