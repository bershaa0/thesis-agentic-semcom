# Stage B offline preparation evidence

These observations are from the prior preparation turn in the coding workspace. Publication used read-only integrity checks. No test or workload was rerun for publication.

| Original preparation check | Observed result |
| --- | --- |
| Native build and `--abi` | Build succeeded. Reported compiled Linux TASKSTATS header layout version 14, size 432 bytes. |
| Python syntax | Both Python components parsed. |
| Normal native fixture handshake and direct `wait4` | Passed. Peak RSS was 33,488 KiB. |
| Leader-first native fixture handshake and direct `wait4` | Passed. Peak RSS was 66,256 KiB. The local check observed the leader in zombie state and read the surviving worker's `smaps_rollup` before the second allocation. |
| Synthetic TASKSTATS parser | Decoded the expected identity, microsecond CPU values and KiB RSS. Rejected a foreign TGID and wrong ABI version. |
| Mocked generic-netlink protocol | Correlated family reply and discovery ACK. A sequence-2 EPERM ACK failed registration. |
| Placeholder preflight | Exited 1 with HOLD before listener or workload. The retained evidence shows zero cases. |
| Existing file checks | Component hashes matched, the second local build matched by byte comparison, and the original archive passed extraction and manifest readback. |

Retained raw placeholder-preflight records:

- [Result](offline-preflight-result.json)
- [Evidence journal](offline-preflight-evidence.jsonl)

The raw test record points to manifest digest `c082cd80d0026b35782c1b7bc799ae06836954b4f447542881d693f2acbacf2f`. That test ran before the final README was amended to list the preparation checks. The recorded executable hashes and template hash match the published bytes. The result binds the raw evidence journal at SHA-256 `12ecec70d3cc9c54567fb759530972e747851f2c595b73b9b851089fae95dd8e`.

The fixture and protocol outcomes above are transcribed from the original Codex tool output. The two linked placeholder records are original files. The target host, collector privilege route, installed terminal TASKSTATS semantics and cgroup retention remain unverified. ENG review and separate execution authorization are still required.
