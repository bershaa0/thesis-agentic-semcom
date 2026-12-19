# FD001 V2 Attempt02 terminal result

**FAIL at read-only harvest after workload guest launch and shutdown.** The exact ENG-released invocation ran once on rancher-server under ENG `82f0792ace05852e09c562aa514657ea2ff19f7a` and PLNR `f24ab2b671e83936cace5028a9cb2538b36900a6`. Fresh admission verified the boot, reviewed shared lane, 11,079 manifest members, 1,047 internal links, unused claim, capacity and clean lane. The wrapper bound the one-use claim to manifest `37d74217ce52560e5f73f2ea956e1adc9c69b68fdf9edf008df87f2e1b66bcec`. SentinelX job `job_60643a7e9ef3` returned exit 1. No retry.

Overlay worker wiring verification passed and the workload guest launched under UUID `f85bbe44-842b-49c3-8e5f-cf290282499a`. The matching QEMU log records shutdown and the actual emulator arguments `-smp 4` and `-m size=12582912k`. The runner then rejected the detached output inventory with `PermissionError: missing or extra stage output`. Read-only debugfs showed only lost+found. Both the probe and worker telemetry were absent. The reason for missing worker output is unresolved. The host runtime and descriptor bound SHA-256 `dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b`. Guest-visible RAM, worker execution, runtime ABI readback and worker metrics were not validated.

| Observed measurement | Result |
| --- | --- |
| Controller cgroup memory peak | 5,368,709,120 B, equal to the 5 GiB limit |
| Controller CPU usage | 43.315562 s |
| Controller process RSS high-water | 207,335,424 B |
| Sampled QEMU process RSS peak | 1,153,576,960 B |
| Interface sample count | 1,427 co-timed samples |
| Minimum sampled host MemAvailable | 59,710,468,096 B |
| Output | 34,359,738,368 B logical; 273,055,744 B allocated |
| Detached ext4 filesystem | Clean, 8,179,134 free of 8,388,608 blocks, 4,096 B blocks, zero reserved blocks |
| Host root space after attempt | 674,768,465,920 of 982,240,026,624 B available |
| Wrapper elapsed | Approximately 91 s, including reconciliation |

The unit reported exit-code with ExecMainStatus 1. ExecStopPost exited 0, the bounded stop exited 0, and the independent cleanup receipt returned PASS with no pending grants. ACL restoration was recorded. Post-run readback found no cgroup or media handles and reacquired the same shared lock. Original, master and both base image hashes, the reviewed manifest, and Attempt01's spent claim and receipts matched. The Attempt02 claim and private failed media remain preserved.

Independent ENG review is pending. No protected data access, SHIFT, TEST, production activation, resource expansion or Minikube modification occurred. HOLD01–HOLD04 remain CLOSED.
