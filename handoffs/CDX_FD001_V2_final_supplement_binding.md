# CDX FD001 V2 final supplement binding

Branch `cdx/fd001-v2-generated-integration` from `1743894820d296299bb3e22d584c06327cde622a`. Review the commit introducing this handoff. Only this file, `src/thesis_lab/s2_trusted.py` and `tests/test_s2_empirical_custody.py` changed.

## Documentary identity

| Field | Verified Git object |
| --- | --- |
| supplement_candidate | `7d7f5427f9aa8bedc0ce2adbedb8b426be1694fa` |
| supplement_commit | `a0ec954e41c73cb8e7deab2608fe41eb74881284` |
| supplement_blob | `ad99f34b6bb0c145cfa9e1453b571ee91339c08d` |

The supplied 39-character spelling with `c0e2` does not resolve. The unchanged historical pin with `c0ce2` introduced this path with blob `4f926eb0f74d34304f7e3cf34f83c04aaa3f1ba9`. Ancestry passed. Final tree entry and independently rehashed file bytes agree on the final blob.

```sh
p=handoffs/RES_FD001_prospective_V2_registration_supplement.md
c=a0ec954e41c73cb8e7deab2608fe41eb74881284
git merge-base --is-ancestor 7d7f5427f9aa8bedc0ce2adbedb8b426be1694fa "$c"
git ls-tree "$c" -- "$p"
git show "$c:$p" | git hash-object --stdin
```

Both final fields are mandatory in replacement.json and lock-decision.json. The replacement predicate pins each value and requires decision equality. All three prerequisite review subjects include the full predecessor and supplement tuple. Candidate-only references expire. The full replacement digest enters the draft, whose digest enters the decision. The lock binds the whole decision via researcher_approval. The independent document check still requires SHA-256 of PREREG.md.

## Generated verification

Cloud Linux e986342cf4b4, Python 3.12.14, pytest 9.2.0. Temporary synthetic fixture with in-memory attestation lookup. No factual approvals. Final selection collected 15, passed 15, skipped 0, failed 0, exit 0. Compileall and diff checks exited 0.

```sh
export PATH=/tmp/pt/bin:$PATH PYTHONPATH=$PWD/src:/tmp/pt PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 OMP_NUM_THREADS=1
unset PYTEST_PLUGINS PYTEST_ADDOPTS
f=tests/test_s2_empirical_custody.py
pytest -p no:cacheprovider -v "$f"::test_supplement_digest_chain "$f"::test_supplement_exact_identity "$f"::test_supplement_rejects_candidate_only_reviews "$f"::test_supplement_adoption "$f"::test_supplement_separate_document --tb=short
python -m compileall src/thesis_lab tools tests
git diff --check
git diff --cached --check
```

Coverage includes correct authority and digest chain, omitted and unexpected fields, wrong, malformed, abbreviated, uppercase, stale and swapped identities, candidate-only reviews, recomputed decision commitments with mismatched adoption or stale draft, changed PREREG bytes and blob substitution. No full suite or qualification rerun.

## Disposition

CDX generated checks pass. HOLD for new independent ENG and RES verdicts on this commit through issue #10. RES checklist baa01f500cad8379cffce8fd73cb85f440712547 and prior reviews provide no acceptance of this delta. Factual custody and exposure remain on hold. No supplement or frozen science edits, V1 changes, protected access, extraction, deployment, registry creation, adoption, lock, SHIFT, TEST or merge.

## Master readiness integration

The original authority source at `c8560ed6db06e3dc48cd68feabce23469cf8d025` was independently exercised with 17 selected metadata checks (15 supplement and 2 exact resource/single-guest checks). All passed in 1.77 s. No files, decisions or registry were written outside the temporary synthetic fixture. The guard recorded zero predictor fits and zero protected opens.

The V2 reserve correction `fa62f141e340fb7653b10b38d980e43a5784a47d` was integrated at `6053fa57d07795268aaf0fccfb59dd2ec2bd728b`. An import-list conflict was resolved by retaining both the existing exact-allocation predicate and the new usable-reserve predicate. Compileall and the diff check passed. The combined run reconfirmed both sets of checks on the resulting source.

```sh
export PYTHONPATH="$PWD/src:/tmp/fd001-v2-pytest" PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -B -m pytest -p no:cacheprovider -v -s \
  tests/test_s2_empirical_custody.py tests/test_s2_v2_output_reserve.py \
  -k 'test_supplement_ or test_final_v2_exact_resources or test_final_single_guest or test_s2_v2_output_reserve'
```

Python 3.12.14 and pytest 9.0.2 collected 88, selected 30 and passed all 30 in 4.10 s with 58 deselected. The transcript records zero fits and zero protected opens. SHA-256 of transcript `2fa47ff7e52597155137c248434e1c4cd31c476ab2b62ed732caf401b87664a7`. [Integrated generated transcript](../evidence/cdx/fd001-v2-integrated-generated-tests-2026-12-14.txt)

The candidate retains exact supplement and separate PREREG digest binding, the exact 4-vCPU/12-GiB/32-GiB/one-guest authority tuple and the new reserve gate. Final source/runtime/media/platform approval, factual attestations, deployed watchdog and complete resource bounds remain separate HOLDs. CI auto-dispatch was skipped to avoid running the broader inherited workflow. No empirical execution, host changes, registry, precommit, adoption, lock, SHIFT, TEST or deployment took place.
