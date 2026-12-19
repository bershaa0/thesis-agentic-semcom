# Attempt02 source-only memory correction and worker-forensics status

Reviewed terminal evidence `b6750dcb5aaae629d18d61ca14d4f245445c59b2`, PLNR `8924075922a94f22d1be63fff662b2327d9eca5c`, and independent ENG review `291cfe10b3ac83cc89ba27842cf418b191c52f10`.

## Guest worker root cause remains open

The retained QEMU log establishes a guest-reported shutdown. The output superblock records one mount, with last mount at 20:51:58 +0330, in the workload interval. The detached output inventory contains only `lost+found`. The output mount observed by ext4 does not establish that the worker's private mount namespace saw both mounts, the expected flags or the correct output ownership. The controller's wired-overlay readback confirmed the intended worker wants symlink before launch, and the smoke challenge came from the pinned runtime and descriptor. Neither observation establishes that the guest read the challenge or launched the interpreter successfully.

The installed unit requests both mounts before its Python command, requests poweroff through `ExecStartPost` on success and through `OnFailure=poweroff.target` on failure. The QEMU shutdown reason alone cannot distinguish those paths or identify a failing command. No probe, worker telemetry or independently reviewed guest journal is available in the published evidence. A concrete worker patch would be speculative.

SentinelX returned `agent_offline` on three requests to inspect the retained generated-only overlay. No remote command ran. Forensics can resume without any boot by reading the detached overlay and backing chain into sparse scratch copies, extracting the ext4 root and reading any retained journal, unit/links, runtime and challenge metadata. The distinguishing evidence is the precise mount unit result, worker ExecStart/exit, and poweroff trigger. If the journal was volatile, record its absence and separately review a generated-only diagnostic candidate. Both claims, the failed media and retained evidence were left untouched.

## Memory amplification and correction

The controller's first observed 5 GiB peak was after overlay wiring verification and before challenge creation or QEMU launch. In that interval, the descriptor builder hashes the standalone backing, overlay and 32 GiB sparse initial output using buffered file reads. The controller's measured process high-water was 207,335,424 B. No retained phase sample contains memory.stat charge breakdown or OOM event counters. This sequence implicates the preparation path. It does not prove a specific historical charge composition or an OOM kill.

On a local generated 256 MiB sparse ext4-compatible fixture with 4 KiB allocated, the original full buffered hash made 268,435,456 bytes resident by mincore. The extent-aware hash left 12,288 bytes resident and produced the identical SHA-256. This directly reproduces the cache amplification mechanism in isolation. The numbers are local file-cache residency, not historical host cgroup readings.

The generated runner now hashes the same logical byte stream using SEEK_DATA/SEEK_HOLE and bounded zero chunks for holes. Data extents still contribute every byte. It advises release of scanned data pages and refuses a changed file or an unsupported extent query. It records file/anon/kernel/shmem accounting and memory.events alongside existing counters, with read failures represented explicitly. The source change leaves the controller limit, guest tuple and watchdog unchanged. Four focused fixture cases passed for empty, all-hole, mixed and unsupported-extent outputs. Independent physical resource acceptance remains pending.

No staging, new guest/appliance boot, physical invocation, retry, resource expansion, protected access, SHIFT, TEST, production activation or Minikube modification. HOLD01–HOLD04 remain CLOSED.
