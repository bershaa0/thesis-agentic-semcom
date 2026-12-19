# FD001 V2 Attempt02 no-launch staging

The reviewed stager for commit `02534d74bfaf4458bf416ee113c9eac68024ca68` completed on rancher-server. ENG restored-lane clearance `5a41a9f7b2afc4156a2c280b75ff74ac8b7e5aca` and PLNR register `9cf8cfb4b4d000c4248d085fe40f6346340ebc9e` were verified before dispatch. SentinelX job `job_7c2ec9f95002` verified the six transferred source files, checked the cleared boot, acquired the existing lock through the reviewed stager, and completed its no-launch preflight as iot.

The actual deployment manifest SHA-256 is `37d74217ce52560e5f73f2ea956e1adc9c69b68fdf9edf008df87f2e1b66bcec`. The unmodified host manifest is included in gzip form. To reproduce the digest, decompress `reviewed.sha256.gz` and hash the decompressed bytes. A separate readback reacquired the same lock (inode 11 / device 29), verified all 11,079 listed file hashes and 1,047 internal symlinks, and read back the root-owned, read-only fixed appliance members.

| Identity | SHA-256 |
| --- | --- |
| Runtime | `dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b` |
| Controller source manifest | `2e786fbd409fdd759e2d03cfda55c645d9f4f61d35d4926d7aa880c5bd6e3deb` |
| Interpreter | `c243a3ad6dc86fcde244245aca621adee9766759c7524ca89f1b3a44ff4fdc24` |
| Dependency inventory | `30868dbb9b137f3b7e4654406799789415a0f8c50d79eceeaecfb36a5447180c` |
| Platform | `b623f51d41145721f2b3d3d27c9d701c1049268c1b31991a7dacc1eb19d95616` |
| Fixed appliance kernel | `b9bf9d1463a63a53512e473f3589e66097eb6d40981d6059af231b6ef251a3b9` |
| Fixed appliance initrd | `c440d415205f72114a2fe8ee0dae2e09fb70ee23b571cfc68eec892d3e8c78d1` |
| Fixed appliance root | `16546b0b997a366ef8674e9ce0108508e7c583b8f2169c5363c3b1591c24d3db` |
| Fixed appliance marker | `b597f7227c2b77bc4baa4206bdeb593c22c5db2d57781d433d1e62d7f2723af0` |

Host available capacity was 675,060,289,536 B out of 982,240,026,624 B at readback. The 38 GiB prospective charge leaves a margin of 437,810,094,899 B above the 20% host floor. The Attempt02 base is a separate immutable copy with the accepted master's digest. The reviewed 4 vCPU, 12 GiB guest RAM, 32 GiB output, both 20% reserve floors and 1800/2400 s deadlines remain bound by the exact source. The output volume and its usable reserve were not exercised in no-launch staging.

All ten fold directories were empty. The Attempt02 claim and terminal artifact were absent, and the unit and cgroup were absent. Attempt01's spent claim and retained receipts matched before and after staging, and the original, master and both base image hashes were verified. The fixed appliance was built and its bytes verified; no appliance or workload guest was launched in this staging operation.

Independent ENG review of these live identities and a separate launch release remain pending. No new claim was consumed. HOLD01–HOLD04 remain CLOSED. No protected access, SHIFT, TEST, production activation or resource expansion occurred.
