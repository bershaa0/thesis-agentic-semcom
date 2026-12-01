# CDX Phase 2 development report

Date: 2026-12-01

Branch: `cdx/phase-2-development`

Base: `1d570d72ef4ba9dc4ad4a653dde1940949a6473f`

Status: Implementation and fixture tests complete. ENG technical review and exit sign-off pending.

The research baseline is [RES v0.2.4 with the v0.2.5 erratum](https://github.com/bershaa0/thesis-agentic-semcom/tree/f1d529ae8b603e0c5ae5e6d4a5c83d57eeff8e30/proposal). The [ENG roadmap and handoffs](https://github.com/bershaa0/thesis-agentic-semcom/tree/a6d2a9ec8079de8d5e8203efafec25832bf61dad) pin the implementation contract, ENG-001/002 dispositions, and researcher authorisation. The base branch roadmap predates that authorisation. PR #2 and PR #8 were kept separate.

## Implementation

| Area | Engineering evidence |
|---|---|
| Data and roles | `data.py` checks the native 26-column schema, finite values, integer keys, and unique consecutive cycles. The original outer/tune split exposes residual engines. `RoleManifest` validates supplied disjoint roles and inner assignments, with a deterministic manifest hash. |
| Predictor | `predictor.py` uses current values, trailing means, and slopes from the 21 sensors. Labels use the frozen 30-cycle horizon offline. Full fit and OOF fitting require exactly the supplied `D_pred` engines. Each OOF model excludes its predicted engines. The lineage records outer/inner fold, training and predicted IDs, count, and artifact hash. |
| Accounting | `messages.py` provides a common explicit codec and a central full-start bucket with exact rational refill. Actual encoded lengths drive debits. Request/reply commits both events together, and a successful alarm is charged once to the logical sink. Refill and packet events reconcile the balance and totals by packet kind and direction. |
| Agents and replay | `replay.py` implements the counted first push, latest-risk coalescing, fresh-push request mask, fixed-age continuation and one post-reply warning check using the post-transaction balance. The terminal cycle is observable and first delivered warning is absorbing. The OOF branch entry checks manifest, fold and excluded-engine lineage before replay. |
| Diagnostics | `diagnostics.py` matches feasible counterfactual labels by profile, fold, cell or parent, and actual reference action. It reports action support and fallback status. `stats.py` uses shared positive weights per persistent engine and the v0.2.5 original-minus-replicate maximum for offline bounds. The supplied cell/parent grid and bootstrap settings remain explicit configuration inputs. |

## Reproduce the checks

From the repository root with Python 3.10 or newer:

```bash
python3 -m venv ../thesis-phase2-venv
source ../thesis-phase2-venv/bin/activate
python -m pip install -e '.[dev]'
python -m pip check
PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 python -m pytest -p no:cacheprovider -q
```

Verified on Python 3.12.14 with NumPy 2.5.5, pandas 3.1.1, scikit-learn 1.9.1 and pytest 9.2.0. `pip check` found no broken requirements. **26 passed.** Coverage includes prefix causality and manifest isolation, deterministic model lineage, OOF-to-replay integration, transaction rollback, once-only alarms, terminal ordering, pending push and reply semantics, matched branch support, and the erratum sign.

For a metadata-only data check:

```bash
for path in data/train_FD001.txt data/test_FD001.txt data/RUL_FD001.txt; do
  test -r "$path" && stat -c '%n %s bytes' "$path" || exit 1
done
```

| Repository path | Readable | Size |
|---|---|---:|
| `data/train_FD001.txt` | Yes | 3,515,356 bytes |
| `data/test_FD001.txt` | Yes | 2,228,855 bytes |
| `data/RUL_FD001.txt` | Yes | 429 bytes |

`configs/default.yaml` still references `data/raw/train_FD001.txt`. For subsequently authorised input, pass the actual training path explicitly. This phase verified access with metadata only and used artificial rows, assignments and packet layouts for tests. Real outcomes and empirical feasibility remain untested.

## Review boundaries

- The parser checks trajectory structure. Whether an input file represents complete run-to-failure trajectories is a provenance requirement for offline labels and scoring.
- The first semantic report needs a risk on the first observed cycle. The implementation uses available-prefix mean and slope, with zero slope for a single observation. ENG should check that convention and the intended feature-window configuration before real fitting.
- Packet layouts are explicit fixture inputs here. A schema must retain the supplied risk exactly so a reply carries the already-computed current risk. ENG should review the eventual preregistered wire representation. Replay exposes active communication cycles and complete trajectory cycles separately; the final reporting convention can reference the approved denominator.
- ENG-003 still gates request-value and learned decision selection. The implementation generates feasible branch outcomes and offline support diagnostics under the fixed continuation. ENG-004 gates independent-validation acceptance, and ENG-005 gates D-014 allocation and precision. The separate Section 4.7.6 gate remains outside ENG-001 clearance.
- D-013 remains dormant. No actual D-014 allocation, numerical research settings, preregistration lock, independent validation, outer-test evaluation, or experimental findings were produced.

Next owner: ENG reviews the implementation and records Phase 2 acceptance or findings.
