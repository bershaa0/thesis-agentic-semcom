# Stage B correction evidence

The parent publication is `0f125a45d5d79d010a1555156592311941dfd97f`. The updated ENG report was retrieved at commit `4db1c63b8b6b0c48042c333edcf11762409b9d58` and its blob was verified as `ad641e8f9a9ad37be075de2efc7eee92f1cfb02c`. [ENG report](https://github.com/bershaa0/thesis-agentic-semcom/blob/4db1c63b8b6b0c48042c333edcf11762409b9d58/handoffs/ENG_FD001_corrected_stage_B_probe_acceptance.md)

## Offline regression

```sh
python3 -B qualification/stage-b-probe/test_stage_b_corrections.py
```

The recorded run used workspace Python 3.12.14 and passed 14 tests in 0.012 seconds. The accompanying `corrections-offline.txt` is the run transcript. Its SHA-256 is `4d83bd5c3369d16c7b63a22e75844282b8687b9a2c707fce429130080f082088`.

| Finding | Passed | Evidence exercised |
| --- | ---: | --- |
| F01 | 5 | Fixed argv and required launch-policy fields, immutable path and byte-hash rejection, real unprivileged kernel Unix-socket credentials and wrong-sender rejection, exact capability masks, and the pre-registration gate with wrong namespace, wrong interpreter path and extra-capability cases. |
| F02 | 5 | Mocked TERM/KILL and both-child reap deadlines, an elapsed deadline after final fsync, injected fsync failure, rejection of missing cleanup or invalid evidence hashes, and refusal to remove an unbound or populated disposable group. Real temporary workspace files are used for persistence and evidence checks. |
| F03 | 4 | A covered consistent peak, a lower parent peak, missing live coverage, nonzero swap or memory events, foreign process/thread membership, unstable retained counters, a changed delegation identity and an unexpected descendant. |

The tests use synthetic counter records and simulated process state. The coding workspace test opened no TASKSTATS listener and ran neither native workload nor any target-host operation. No launcher authority, target capability, installed UAPI or F04 semantics were exercised.

## Identity checks

The prior native source and ELF match byte for byte. `BUILD_PROVENANCE.md`, `OFFLINE_TEST_EVIDENCE.md` and the two original offline preflight files also match the parent commit byte for byte. The original source structure of `DirectChild`, `decode_exit` and `expect_terminal` was verified by AST comparison. This covers the native clone/wait4 path, wire decoding, RSS and CPU comparisons and their tolerances.

All eight manifest members passed `sha256sum -c SHA256SUMS`. The nine archive files match the corresponding loose files byte for byte and have the expected modes, including the executable native fixture. The archive was repackaged from these files. The native executable was neither rebuilt nor executed.

| Artifact | SHA-256 |
| --- | --- |
| `stage_b_supervisor.py` | `10b8aedce628e808d0c0f134d1c1b6188af276cb51d8d8b62c468368c730273f` |
| `stage_b_probe.py` | `5958bde625104ef19e6658c551626ee55962ec1cb42edcb89001ec22ec3e6336` |
| `stage_b_collector.py` | `e63daff50d695840d9e3d56ac59f3d17a23bae71b47e68efe39945264240b8e6` |
| `stage_b_launch.py` | `04a41cb991f282150c8d1320b8cfc1c530152c58ee21bacbacf9d6cd0bffe5f1` |
| `stage_b_fixture` | `1e1ec42ab124a51cf294ba1867fc0e550607edb1b92d36b1d3c4d777d872f0db` |
| `SHA256SUMS` | `eb1d807bdca011db5c6dbc89a958a185470268361f95b74dec0a6c9b0428fc67` |
| `stage-b-probe.tar.gz` | `0f881671b29f862a0c81543a80ef3edc9ecd1965333dbc30cb830d536016bb91` |

`README.md` provides the exact candidate command and operator prerequisites. Execution remains on HOLD pending authenticated launcher/policy and host bindings, applicable custody and delegation permissions, independent ENG review including F04, and separate execution authorization.
