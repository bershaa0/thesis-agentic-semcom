# FD001 V2 Round 02 — ENG-R01-01 closure

**CDX PASS for the focused correction. Overall resource adequacy remains HOLD.** Review basis: prior CDX `26a9441cbb4e1293a2d1f19b64ba45fb51401c89`, integrated candidate `6053fa57d07795268aaf0fccfb59dd2ec2bd728b`, ENG Round 01 `6994b2978ea384d3bb28435f3852f88b52686e4d`. [PLNR assignment](https://github.com/bershaa0/thesis-agentic-semcom/issues/13#issuecomment-7734191807)

Independently parsed the literal `HISTORICAL_MODELS` from `src/thesis_lab/s2_protected.py`. The candidate and ENG trees carry the same blob `6015300a3751723331b994912d67e8c291ddae0f`, SHA-256 `9256619fa96214a16b35d0904151d7afd96066ad68ed26db0d89d4b4d343fdac`. These are exact source sizes:

| Fold | Full | Inner 0 | Inner 1 |
| --- | ---: | ---: | ---: |
| 0 | 22124 | 22189 | 22181 |
| 1 | 22096 | 22091 | 21995 |
| 2 | 22220 | 22025 | 22242 |
| 3 | 21959 | 22156 | 21776 |
| 4 | 22128 | 21886 | 22250 |

The assignment and ENG report list 22,063 B for Fold 3 Inner 1 and 21,776 B for Fold 4 Full. The validator uses the literal source values above. ENG should reconcile those two transcription differences during review.

The digest-pinned source register now includes the 15 exact model sizes and SHA-256 identities. The bounds validator checks each declared upper byte ceiling against its fold's mandatory model size after verifying the candidate, ordered opaque fold commitments and attestation subject. There is no model payload read. Exact sizes and larger ceilings are accepted, while smaller ceilings fail closed. Candidate revision, original source inventory digest, fold commitments and input schema are unchanged. The worksheet now explains the joint trajectory envelope and issuer-side normalization of independently loose bounds.

## Actual verification

```sh
python3 -B -m unittest discover -s operational/s2/preexecution-evidence -p test_validate.py -k BoundsTests -v
git diff --check
```

Nine focused tests passed in 0.183 s. The new test checked equality, one byte above and one byte below for each of the 15 fold/model pairs. It re-derived each modified synthetic attestation subject so rejection exercised the size floor itself. Existing candidate/fold binding negatives and recalculated memory and staging expectations also passed. [Actual transcript](../evidence/cdx/fd001-v2-round02-tests.txt)

## Worker integration and rebind instructions

The already reviewed worker delta is isolated to `tools/run_s2_trusted.py` in the previous CDX publication. On a future isolated integration checkout at the exact accepted candidate, extract and apply only that file's patch:

```sh
git diff --binary 26a9441cbb4e1293a2d1f19b64ba45fb51401c89^ 26a9441cbb4e1293a2d1f19b64ba45fb51401c89 -- tools/run_s2_trusted.py > worker.patch
git apply --check worker.patch
git apply worker.patch
git hash-object tools/run_s2_trusted.py
```

CDX verified this patch in a disposable copy of the exact candidate worker. Patch SHA-256 is `20131cf0495f70e9bea581aceeaee53fbdeaf667abe4115058359d735e491097`. Expected worker blob transition is `e00a7190ab315d3f7aba7d337df4b26bbcdb9b1b` to `d06544d9c4f4bf72d966a7a98a4e7618961520c0`. Post-patch worker SHA-256 is `aa910833a11a64134e99951923bf8f2d93670332e1ce517cb13392a61000c316`. No integration commit was made in Round 02.

After recording the new integrated source commit, reconstruct every ordered `candidate_sources` row from that exact Git tree, including commit, path, byte count, blob and SHA-256. Recompute `source_inventory_sha256` over the ordered array's compact sorted-key UTF-8 JSON with no trailing newline. Recheck `HISTORICAL_FOLDS` and `HISTORICAL_MODELS` against the pinned source. Update the integrated-candidate pin, the candidate/source constants in both schemas where applicable, the exact schema digests and `PINS_SHA256` in the validator. Re-run the focused pin and worker checks on the assembled candidate. Obtain newly authenticated aggregate evidence binding the new candidate/source/runtime/platform/base identities and independently reviewed media identities. Recompute fold subjects from those new inputs. Keep the prior receipts tied to their original source. No deployment or runtime acceptance follows from applying this patch.

## Independent review and remaining dependencies

ENG should verify the source table and the boundary tests on this exact Round 02 commit, then review the worker patch identity and the final integrated rebind separately. No other concrete defect was identified in this focused change. Authenticated five-fold aggregate bounds, the maximum physical resource envelope and deployed watchdog evidence remain HOLD. PR #12 was left alone. No protected data, prior qualifications, V1 changes, server execution, deployment or main merge occurred.
