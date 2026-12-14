# PLNR — FD001 V2 minimum implementation update

Candidate branch: `plnr/fd001-v2-minimum-implementation`
Candidate head: `dbc8c8a2046637e951abe2c165592c6ec0224f8b`
Draft PR: #11, targeting `cdx/fd001-v2-generated-integration`.

Implemented a concrete omission in the CDX generated-only audit runner: its protected path list did not include the V2 root-owned decision store `/etc/thesis-s2-protected-v2`. The updated guard checks both normalized lexical and resolved real paths, includes V1 and V2 decision stores, preserves the S2 stage/control prefix, and uses component-aware matching for exact roots.

Added regression test `test_generated_runner_guard_blocks_v2_authority_and_symlink_aliases` covering V2 decision path, V2 control path, V1 empirical path, safe sibling paths and symlink resolution.

Commits:
- `acf29b4869cfe6f92df2353af7827d4f69523b30`
- `eba8693af248b4c9b34316f1193164c807f44941`
- `243859daa7984aaa335bcf5224ada8061f988cdb`
- report commit `dbc8c8a2046637e951abe2c165592c6ec0224f8b`

Disposition: IMPLEMENTED / NOT EXECUTED / NOT ACCEPTED. The targeted pytest, compileall and diff-check have not run in this session because no repository execution runner is available. The existing workflow triggers only on pushes to the CDX branch; this isolated PLNR branch does not trigger it. Do not report PASS until verified in the generated-only runner.

No V1/science changes, no Q32 rerun, no server access, no protected access, no deployment, no registry, no SHIFT, no TEST and no main merge. Resource adequacy and factual custody remain on HOLD independently of this guard correction.