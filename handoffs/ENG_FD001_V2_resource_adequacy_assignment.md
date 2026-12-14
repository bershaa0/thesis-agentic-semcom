# ENG — FD001 V2 resource adequacy and runner verification

**Branch:** `eng/fd001-v2-resource-adequacy`  
**Starting commit:** `3befba3fc72e301143efcd0346bcc7fbfb19b39a`  
**Integrated ENG evidence:** `3befba3fc72e301143efcd0346bcc7fbfb19b39a`  
**Q32 accepted generated qualification:** `115e3f457c9ec5f92ac71a738c9c1febb62e6054`  
**V2 authority candidate:** `1b8a134f15fca6d809aafeec3d7104abf633cbc9`

## Scope

FAST MODE. Documentary/development-derived resource assessment only. Minimum workload. No Q32 repetition, protected access, extraction, registry creation, deployment, SHIFT, TEST, V1 mutation or main merge.

Assess the current candidate tuple only:
- 32 GiB output allocation
- 12,288 MiB guest RAM
- 4 vCPU
- one active guest
- maximum 1,800 seconds per physical invocation
- sequential folds
- independently enforced 2,400-second outer watchdog per fold

## Reuse existing Q32 observations

The ENG integrated handoff records: 4,916,844,824 scientific bytes; 28,584,865,792 bytes free after execution; 8,026,198,016-byte cgroup peak; 8,327,053,312-byte guest MemTotal; zero OOM events. Reuse these as observations from the accepted generated qualification only. Do not reinterpret them as empirical worst-case bounds or repeat Q32.

## Required bounded analysis

1. **Storage:** From retained development/generated manifests and artifact inventories, calculate maximum per-fold serialized bytes, all simultaneous copies, diagnostic/log overhead, packaging/sealing copies, extraction temporaries, and cleanup timing. Show peak concurrent occupancy, not just final scientific payload. Compare against 32 GiB and retain at least 20% usable reserve (peak <=25.6 GiB). State source, commit, file identity and calculation.
2. **Worker/controller memory:** Establish maximum simultaneous worker, controller reconstruction, serialization/deserialization, artifact-copy and extraction memory from retained development-derived measurements or deterministic upper bounds. Separate guest and host-side memory. Do not infer this from Q32's single cgroup peak.
3. **Host headroom:** Verify actual host available/reserved memory at admission and throughout the maximum guest allocation. Identify concurrent workloads and the host-side allowance. No protected directories or artifacts may be inspected.
4. **Runtime:** Establish the 1,800-second invocation ceiling and the independent external 2,400-second watchdog for each sequential fold. Verify runner configuration and timeout behavior from the actual nonprotected runner. A document stating the requirement is not proof of enforcement.
5. **Effective allocation:** Trace the exact V2 protected descriptor, controller validation, guest memory/disk definitions and runtime launch binding. Confirm protected 12 GiB/32 GiB values are effective and nonprotected/generated ceilings remain unchanged (8 GiB/4 GiB). Check no hidden 3,600-second shared parent deadline or automatic retry.
6. **Decision:** PASS only if every required upper bound and effective binding is evidenced. Otherwise CONDITIONAL/HOLD and identify the smallest precise additional nonprotected measurement or configuration evidence needed. Never invent a bound.

## Output

Commit a concise handoff on this branch with:
- source identities and observed measurements;
- storage peak formula and reserve;
- worker/controller/host memory bound;
- effective resource binding evidence;
- external watchdog evidence;
- exact PASS/HOLD disposition and smallest closure action.

Do not claim acceptance from candidate code or Q32 alone. ENG acceptance remains separate from RES concurrence and researcher adoption.