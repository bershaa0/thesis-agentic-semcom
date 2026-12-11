# Stage B probe build provenance

This publication copies the existing standalone probe from the Codex coding workspace. The branch starts from `main` at `d2ca864696590882ebb86d5fd4e9ee71f5bf4074`. The branch adds only files in this directory.

The exact ENG disposition reviewed during preparation was commit `49f0c5fd36ccb6a99a8c4314564425172030320b`, blob `a59b35c76790de1ae2520162fc079b5b7a66abab`. [ENG disposition](https://github.com/bershaa0/thesis-agentic-semcom/blob/49f0c5fd36ccb6a99a8c4314564425172030320b/handoffs/ENG_FD001_telemetry_stage_B_disposition.md)

## Original build record

- Compiler banner recorded during preparation was `cc (Debian 14.2.0-19) 14.2.0`.
- Build inputs were `stage_b_fixture.c` and the coding workspace's installed C toolchain and Linux UAPI headers.
- The resulting file was identified in preparation as a statically linked x86-64 Linux ELF. The fixture reported TASKSTATS layout version 14, 432 bytes.
- The Python sources use the standard library. The preparation workspace reported Python 3.12.14. Target interpreter identity is a separate reviewed input.
- The original preparation compared a second local build byte-for-byte with the shipped executable. The comparison succeeded. This publication copied the existing executable.

Original build command, retained as provenance:

```sh
LC_ALL=C cc -std=c11 -O2 -Wall -Wextra -Werror -pthread -static \
  -Wl,--build-id=none -o stage_b_fixture stage_b_fixture.c
```

| Published artifact | SHA-256 |
| --- | --- |
| `stage_b_probe.py` | `274e35bbb2101e7ae14789cfe6c78d7bd070c802300bb3b9e89226d49fbb6655` |
| `stage_b_collector.py` | `ab54b35554dad99d55e561df6900495f99c7409f4b1b7d6ebbd16db84a46a328` |
| `stage_b_fixture` | `1e1ec42ab124a51cf294ba1867fc0e550607edb1b92d36b1d3c4d777d872f0db` |
| `SHA256SUMS` | `682e2ffc9ca0a7a8306e2d33ad87c4d1a5aa77fdb22d5a344aba6503a25c65c2` |
| `stage-b-probe.tar.gz` | `333e76c484a68f70ea07d3959fca4646685ea33eb01c1f7c20b24c05a70655ee` |

The archive is the original prepared archive. Its seven file members match the corresponding loose files. The original `SHA256SUMS` covers the six probe components. This provenance note and the offline evidence are separate from that original manifest and archive.
