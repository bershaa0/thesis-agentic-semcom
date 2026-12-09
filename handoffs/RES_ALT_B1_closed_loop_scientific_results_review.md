# RES — Alternative B1 EXP-00–EXP-03c Independent Scientific Results Assessment

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT — NASA C-MAPSS FD001  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Review branch:** `res/alt-b1-closed-loop-scientific-results-review`  
**Implementation:** `88502c8456a531fa7c51033d8d59f40227e2af69`  
**CDX publication:** `1d0a169992d617c5b2223aa60941660296c7741c`  
**Accepted S2 implementation:** `b91283177a188a1e12e5006ca2a3eab635f8695b`  
**Study:** `empirical-s2-20261207-68d7372`  
**Execution job:** `job_11e33f6aeb76`  
**Evidence role/cohort:** TUNE20 development cohort  
**Verdict:** Descriptive development-only scientific assessment; no method adopted.

## Executive scientific conclusion

The retained evaluation supports three different conclusions:

1. **EXP-02 and EXP-03c produce large reductions in the approved weighted warning loss and large communication-byte savings in this TUNE20 replay.** They reduce mean warning loss by 40.8% and 41.9%, respectively, relative to original B1/fixed-age, and reduce mean bytes by approximately 17.9%. However, they increase premature warnings from 58 to 275 of 600 observations and reduce timely warnings from 435 to 310/312. At rate 80, every one of their 200 observations is premature, with no timely warning. Their apparent weighted-loss advantage is therefore a strong and highly consequential change in the warning trade-off, not an unqualified improvement in warning quality.

2. **EXP-03b is the most balanced candidate in this particular development replay.** It improves mean weighted loss by 8.5%, reduces bytes by 2.1%, adds 14 premature warnings, and reduces missed warnings by 11. It is better than B1 in three folds and worse in two, and its rate-160 and rate-320 aggregate warning losses are slightly worse. It merits further independent evaluation as a moderate-tolerance candidate, not selection.

3. **EXP-01 and EXP-03a do not demonstrate aggregate warning-loss improvement.** EXP-01 has slightly worse warning loss despite a small byte reduction. EXP-03a is near-neutral in warning loss and saves a modest number of bytes, but it is also worse in the highest-rate aggregate. Neither provides a compelling operational result here.

The study is based on the same TUNE20 development cohort used in threshold selection. These results are not independent validation, unseen-engine generalization, population inference, or evidence for official methodology adoption.

## 1. Evidence, provenance and independent reconstruction

### 1.1 Retained output location

`/home/iot/alt-b1-exploration/run-exp-00-through-exp-03c-01`

The four retained artifacts were read on the connected research host. Their full SHA256 identities and sizes are:

| Artifact | Bytes | SHA256 |
|---|---:|---|
| `manifest.json` | 18,810 | `d14576722b525de3e14c194eed74b32778900fccfb1e23e3d8c0f0afbbdda8b0` |
| `engines.jsonl` | 3,003,448 | `70f0b41eb14728c94419c360e6deb599f7d227a98a371a83021b192b2a01bd0f` |
| `traces.jsonl` | 663,121,894 | `6ecb77dea2807af08b65e9247ef61b54f4a357b47f66eb9bfd013bb7bd1b61ed` |
| `summaries.jsonl` | 778,751 | `ebd197d77cb747e83d7997416e64984b1d9328a3692a1c51279f6514aa401578` |

The manifest independently records:
- schema `alt-b1-results-v1`, study `empirical-s2-20261207-68d7372`, role `tune`, status `PASS`;
- 4,200 engine rows and 4,200 trace rows, with 210 summary rows;
- five folds, 20 engines per fold, two profiles and three rates;
- zero fitting attempts, zero path violations and `candidate_selected=false`;
- input preservation verified by SHA256 and file-size matching;
- publication commit `1d0a169992d617c5b2223aa60941660296c7741c`;
- source digest `fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30`;
- runtime digest `93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289`;
- approval digest `754eae8617061ce68b8f2fe1408fe20b292318d41e33dd1d537cb042edd79635`;
- input-pin digest `adc7d2e58aab4ab72176ca5b058f06e4bdfc658cb9426865a7a389a65c30167db1`.

The manifest's embedded output identities match the separately read output files. RES reconstructed the aggregate table, fold summaries, profile/rate summaries and paired engine-level deltas from `summaries.jsonl`; selected row counts and per-engine records were cross-checked against `engines.jsonl`. The supplied preliminary PLNR aggregate table is reproduced exactly.

The manifest does not itself record the execution job ID; `job_11e33f6aeb76` is retained as supplied in the review assignment.

### 1.2 Scope limits

This review was read-only. No predictor fitting, threshold retuning, replay, additional empirical execution, protected shift/test access, raw PRED reopening, or candidate construction was performed. The 600 observations per arm are 100 fold-specific engines each observed under six profile/rate configurations, not 600 independent engines.

## 2. Exact methodology authentication against implementation

The implementation was inspected at commit `88502c8456a531fa7c51033d8d59f40227e2af69`, particularly:
- `exploration/alt_b1/adapter.py` (blob `f89dc4ad23842f6fb49b27534e77c5f3b06e2838`);
- `exploration/alt_b1/evidence.py` (blob `0d8594fa3bf0c13ac263dbff45088b1ce8563d77`);
- `exploration/alt_b1/reporting.py` (blob `ab233eec93b4e967314b568a66f2901587d40eb7`);
- `exploration/alt_b1/run.py` (blob `f718e91330426c55a58ce3f94d30b7478d30f6a1`);
- `exploration/alt_b1/test_alt_b1.py` (blob `87f2198405875b13a28b2e47d88b5c36b34a6974`).

The adapter uses exact `Fraction` values. For each contrast it first enforces at least five distinct contributing engines. EXP-00 uses the original contrast's `eligible` flag. The alternatives use a strict negative equal-engine average and the exact worst-difference caps below.

Let (d_e) be the paired screening warning-loss difference for contributing engine (e), (n) the number of distinct contributing engines, (mu=n^{-1}\sum_e d_e), and (W=\max_e d_e). Negative values represent improvement; positive values represent deterioration.

| Arm | Exact implementation rule | Additional common support |
|---|---|---|
| EXP-00 | Original B1 `contrast.eligible` (strict (W<0)) | (n\geq5) |
| EXP-01 | (mu<0\) and (W\leq0) | (n\geq5) |
| EXP-02 | (mu<0) | (n\geq5) |
| EXP-03a | (mu<0\) and (W\leq1/4) | (n\geq5) |
| EXP-03b | (mu<0\) and (W\leq1/2) | (n\geq5) |
| EXP-03c | (mu<0\) and (W\leq1) | (n\geq5) |

The predicates are nested:
[
EXP\text{-}00\subseteq EXP\text{-}01\subseteq EXP\text{-}03a\subseteq EXP\text{-}03b\subseteq EXP\text{-}03c\subseteq EXP\text{-}02.
]

The replay adapter explicitly says it changes only the eligible flag in an immutable view of the accepted B1 lookup/family. It reuses the original accepted policy and fixed-age policy, sealed family, and S2 replay. It does not retrain or substitute estimators. EXP-00 is the original decision-aware arm; fixed-age is the non-learned comparator.

**Terminology correction:** EXP-02 is called “Support-Constrained ELM” in the assignment, but the actual executable rule implements mean-only improvement plus the common five-engine support floor. It does not implement a separate ELM objective or individual-engine harm constraint. This is the same terminology limitation identified in the earlier RES preflight. The EXP-02 identifier is retained, but its executable meaning must govern interpretation.

### 2.1 Warning outcome and loss definition

The reporting code derives the warning outcome from the actual first-warning cycle and approved timely window. The four classes are:
- premature (P): lead greater than 30 cycles;
- timely (T): lead 5–30 cycles inclusive;
- late (L): lead 0–4 cycles;
- missed (M): no warning.

The existing S2 loss profiles, in P/T/L/M order, are:
[
A=(1,0,2,4),\qquad B=(1,0,4,8).
]
The reporting implementation obtains the weights from the frozen profile settings; it does not introduce a new weighting.

The reported warning loss is the mean of the actual profile-specific categorical loss across the 600 engine-configuration observations. These weights make premature warnings nonzero-cost events, but a missed warning costs four times a premature warning under A and eight times under B. The reduction in missed/late outcomes can therefore lower the approved weighted loss despite a large increase in premature warnings. This is a property of the already-approved simulated loss function, not a proof that the premature alarms are operationally acceptable.

### 2.2 Important separation: screening eligibility versus realized outcome

The eligibility predicate is applied to the development-derived estimator contrast at lookup/family construction. It is **not** a hard guarantee on the later realized closed-loop per-engine outcome difference.

This distinction is visible in the retained replay: some candidates satisfy their screening cap but have realized paired closed-loop deterioration as large as +8 loss units on an individual engine-configuration observation. The cap must not be misreported as a post-replay safety guarantee.

## 3. Reconstructed aggregate results

All values below were recomputed from the 210 summary rows. Each arm has 600 paired engine-configuration observations.

| Arm | Mean warning loss | Mean bytes | Timely | Premature | Late | Missed |
|---|---:|---:|---:|---:|---:|---:|
| Fixed-age | 0.9033 | 407.68 | 435 | 58 | 35 | 72 |
| EXP-00 / original B1 | 0.9033 | 407.68 | 435 | 58 | 35 | 72 |
| EXP-01 | 0.9533 | 403.84 | 429 | 58 | 37 | 76 |
| EXP-02 | 0.5350 | 334.68 | 310 | 275 | 9 | 6 |
| EXP-03a | 0.9117 | 400.12 | 432 | 61 | 36 | 71 |
| EXP-03b | 0.8267 | 399.29 | 433 | 72 | 34 | 61 |
| EXP-03c | 0.5250 | 335.16 | 312 | 275 | 8 | 5 |

Original B1 and fixed-age are identical in all reported aggregate outcomes and bytes in this study. The comparison against either therefore gives the same aggregate differences.

### 3.1 Paired changes versus original B1

| Candidate | Mean loss change | Relative loss change | Mean byte change | Relative byte change | Paired observations: better / same / worse |
|---|---:|---:|---:|---:|---:|
| EXP-01 | +0.0500 | +5.5% worse | -3.84 | -0.94% | 1 / 592 / 7 |
| EXP-02 | -0.3683 | -40.8% | -73.00 | -17.90% | 99 / 363 / 138 |
| EXP-03a | +0.0083 | +0.9% worse | -7.56 | -1.86% | 4 / 589 / 7 |
| EXP-03b | -0.0767 | -8.5% | -8.39 | -2.06% | 16 / 566 / 18 |
| EXP-03c | -0.3783 | -41.9% | -72.52 | -17.79% | 99 / 365 / 136 |

Total byte differences across 600 paired observations are respectively -2,304, -43,800, -4,536, -5,032 and -43,512 bytes.

The weighted-loss reduction is not the same as more timely warnings. EXP-02/03c have fewer timely outcomes and far more premature outcomes than B1. Their advantage comes from reducing the much more heavily penalized missed and late outcomes under the approved profiles. EXP-03b has a smaller but more balanced movement: +14 premature, -2 timely, -1 late and -11 missed.

## 4. Fold consistency

Each fold contains 120 engine-configuration observations (20 engines × two profiles × three rates). The table shows mean loss and mean bytes for each arm within each fold.

| Fold | B1 loss / bytes | EXP-01 loss / bytes | EXP-02 loss / bytes | EXP-03a loss / bytes | EXP-03b loss / bytes | EXP-03c loss / bytes |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 0.7917 / 409.40 | 0.7917 / 407.93 | 0.4833 / 343.53 | 0.7917 / 407.93 | 0.7500 / 406.47 | 0.4833 / 343.53 |
| 1 | 1.2083 / 404.47 | 1.4500 / 406.33 | 0.6333 / 318.93 | 1.2417 / 387.73 | 0.9417 / 387.07 | 0.5833 / 321.33 |
| 2 | 0.9583 / 413.00 | 0.9667 / 394.20 | 0.5500 / 327.93 | 0.9667 / 394.20 | 0.9667 / 394.20 | 0.5500 / 327.93 |
| 3 | 0.8500 / 395.47 | 0.8500 / 394.67 | 0.5250 / 331.40 | 0.8500 / 394.67 | 0.7500 / 393.33 | 0.5250 / 331.40 |
| 4 | 0.7083 / 416.07 | 0.7083 / 416.07 | 0.4833 / 351.60 | 0.7083 / 416.07 | 0.7250 / 415.40 | 0.4833 / 351.60 |

Interpretation:
- EXP-02 and EXP-03c reduce mean warning loss in all five folds. Their large reductions are not confined to one fold.
- EXP-03b improves in folds 0, 1 and 3, but is slightly worse in folds 2 and 4. Its benefit is not uniformly consistent.
- EXP-03a is unchanged or slightly worse in every fold.
- EXP-01 is unchanged in three folds and worse in folds 1 and 2.
- EXP-02/03c reduce bytes in every fold. EXP-03b and EXP-03a also save bytes in every fold, although the savings are small. EXP-01 has a small byte increase in fold 1, savings in folds 0–3, and no change in fold 4.

These are fold-specific descriptive summaries, not independent replication or a significance test.

## 5. Profile and operating-rate breakdown

### 5.1 Profile A and B

| Arm | Profile A loss / bytes | Profile B loss / bytes |
|---|---:|---:|
| B1 / fixed-age | 0.8300 / 411.71 | 0.9767 / 403.65 |
| EXP-01 | 0.8633 / 411.23 | 1.0433 / 396.45 |
| EXP-02 | 0.5400 / 344.77 | 0.5300 / 324.59 |
| EXP-03a | 0.8100 / 411.17 | 1.0133 / 389.07 |
| EXP-03b | 0.7333 / 410.69 | 0.9200 / 387.89 |
| EXP-03c | 0.5200 / 345.73 | 0.5300 / 324.59 |

EXP-02 and EXP-03c improve weighted loss in both profiles. EXP-03b improves in both profiles, while EXP-01 is worse in both and EXP-03a improves slightly in A but is worse in B. The large-arm reductions are therefore not solely caused by profile B's larger late/missed penalties, although profile B contributes materially to the weighting.

### 5.2 Communication rates

Each rate column represents 200 observations across the five folds and two profiles.

| Arm | Rate 80 loss / bytes | Rate 160 loss / bytes | Rate 320 loss / bytes |
|---|---:|---:|---:|
| B1 / fixed-age | 2.095 / 208.92 | 0.435 / 360.20 | 0.180 / 653.92 |
| EXP-01 | 2.095 / 208.92 | 0.435 / 360.20 | 0.330 / 642.40 |
| EXP-02 | 1.000 / 24.00 | 0.320 / 352.68 | 0.285 / 627.36 |
| EXP-03a | 2.015 / 208.84 | 0.435 / 360.20 | 0.285 / 631.32 |
| EXP-03b | 1.745 / 207.08 | 0.450 / 359.48 | 0.285 / 631.32 |
| EXP-03c | 1.000 / 24.00 | 0.320 / 352.68 | 0.255 / 628.80 |

This is a major qualification:
- At rate 80, EXP-02 and EXP-03c generate 200 premature warnings out of 200 observations and zero timely, late or missed outcomes. Mean bytes fall to 24. This is an extreme policy behavior, not a conventional balanced improvement.
- At rate 160, EXP-02 and EXP-03c improve weighted loss and bytes modestly.
- At rate 320, EXP-02, EXP-03b and EXP-03c have higher mean warning loss than B1 despite somewhat lower bytes. EXP-01 and EXP-03a also have higher loss at rate 320.
- EXP-03b's rate-80 loss improves, but its rate-160 and rate-320 loss is slightly worse than B1.

The overall reductions for EXP-02/03c are driven predominantly by the very large change at rate 80, with smaller benefits at rate 160, while rate 320 moves in the opposite direction for warning loss. A single overall mean conceals this operating-condition dependence.

## 6. Warning-outcome trade-off

Compared with B1, the outcome-count changes are:

| Arm | Timely change | Premature change | Late change | Missed change |
|---|---:|---:|---:|---:|
| EXP-01 | -6 | 0 | +2 | +4 |
| EXP-02 | -125 | +217 | -26 | -66 |
| EXP-03a | -3 | +3 | +1 | -1 |
| EXP-03b | -2 | +14 | -1 | -11 |
| EXP-03c | -123 | +217 | -27 | -67 |

The two large-gain arms reduce the number of missed outcomes from 72 to 6/5 and late outcomes from 35 to 9/8. But they also reduce timely warnings by about 28% relative to B1 and increase premature warnings by 217 observations. At rate 80, all observations become premature. Under the frozen loss scale, missed and late events carry much larger penalties than premature events, so the mean loss decreases. Whether that trade-off is operationally desirable depends on whether such early warnings are useful or impose unacceptable maintenance, inspection or alarm burden. This evaluation does not model those downstream operational costs beyond the fixed approved warning-loss weights.

EXP-03b provides a smaller reduction in missed outcomes without the same dramatic warning displacement. It adds 14 premature events, while missed outcomes fall by 11 and late by one. Its 8.5% mean-loss improvement is therefore more moderate but operationally less extreme than EXP-02/03c. Its mixed fold/rate behavior still prevents a strong claim of robustness.

## 7. Individual-engine deterioration and concentration

### 7.1 Paired observation counts

The retained paired engine-configuration comparisons against B1 are:

| Candidate | Improved | Unchanged | Worsened | Worst realized single-observation loss difference |
|---|---:|---:|---:|---:|
| EXP-01 | 1 | 592 | 7 | +8 |
| EXP-02 | 99 | 363 | 138 | +4 |
| EXP-03a | 4 | 589 | 7 | +8 |
| EXP-03b | 16 | 566 | 18 | +8 |
| EXP-03c | 99 | 365 | 136 | +4 |

The worst +8 observations for EXP-01/03a/03b occur at fold 1, engine 98, profile B, rate 320. EXP-02 and EXP-03c have worst observed deterioration +4 (fold 3, engine 92, profile B, rate 320). The most improved single-observation differences reach -8 for EXP-02/03c.

These are realized paired replay loss differences, not the screening-stage (W) caps. The fact that realized deterioration exceeds the screening cap is not an implementation contradiction: the cap governs estimator contrast eligibility, not a hard guarantee on downstream realized closed-loop loss.

### 7.2 Engines with at least one worsened configuration

Across 100 fold-specific engine identities (fold + engine ID), the number with at least one worsened configuration is:
- EXP-01: 4/100;
- EXP-02: 69/100;
- EXP-03a: 6/100;
- EXP-03b: 14/100;
- EXP-03c: 68/100.

The 4 engine identities worsened under every alternative are:
- fold 1: engines 33, 90 and 98;
- fold 2: engine 48.

This indicates a persistent subset of difficult engine/configuration cases. The more permissive EXP-02/03c arms extend deterioration across a much broader set of engines. EXP-03a/b limit the number of affected engines but do not eliminate deterioration.

### 7.3 Net direction after aggregating six configurations per engine

For each fold-specific engine, the six paired configuration differences (two profiles × three rates) were summed. The net direction across 100 fold-specific engines is:

| Candidate | Net improved engines | Net unchanged engines | Net worsened engines |
|---|---:|---:|---:|
| EXP-01 | 1 | 95 | 4 |
| EXP-02 | 50 | 2 | 48 |
| EXP-03a | 4 | 91 | 5 |
| EXP-03b | 11 | 77 | 12 |
| EXP-03c | 51 | 1 | 48 |

This engine-level aggregation is descriptive; it does not turn the six repeated configuration observations into independent evidence. EXP-02/03c distribute both gains and losses across many engines. EXP-01/03a are mostly unchanged, with a small set of recurring harms. EXP-03b affects fewer engines and produces more net-improved than net-worsened engines, but its individual deterioration can still be as large as +8 in one configuration.

### 7.4 Concentration of gains

The aggregate gains for EXP-02/03c are not uniformly distributed as modest improvements across all engines. They involve many engine-level changes, and the low-rate configurations produce particularly large warning/byte shifts. In contrast, EXP-01 and EXP-03a change few engine outcomes. The engine-level tables and retained traces should be treated as the authoritative basis for any later engine-specific investigation; this report does not infer a physical cause for engine IDs.

## 8. Communication expenditure

Mean actual serialized application bytes, including both directions, are lower for every alternative in the overall aggregate:

| Candidate | Mean bytes | Difference vs B1 | Relative change |
|---|---:|---:|---:|
| EXP-01 | 403.84 | -3.84 | -0.94% |
| EXP-02 | 334.68 | -73.00 | -17.90% |
| EXP-03a | 400.12 | -7.56 | -1.86% |
| EXP-03b | 399.29 | -8.39 | -2.06% |
| EXP-03c | 335.16 | -72.52 | -17.79% |

EXP-02/03c savings are large and persist in all five folds. EXP-03a/b also have lower mean bytes in every fold, though savings are modest. EXP-01 has a small increase in fold 1, while its overall mean bytes are slightly lower.

However, byte savings cannot be considered independently of the warning outcomes. At rate 80, EXP-02/03c use only 24 mean bytes while producing 100% premature warnings. This is a very low-communication, all-premature operating point. At rate 320, the alternatives save some bytes but have higher mean warning loss for EXP-02/03a/03b/03c compared with B1. A complete operational decision would need a predeclared acceptable warning/byte trade-off; this review does not create one.

## 9. Eligibility versus actual operational success

The run's lookup diagnostics distinguish exact-deviation, pooled-deviation, reference-no-improvement, unsupported-reference-fallback and no-feasible-deviation states. Summed across the 30 summary scopes, the candidate exact-deviation lookup counts are 61 (EXP-01), 614 (EXP-02), 57 (EXP-03a), 85 (EXP-03b) and 522 (EXP-03c). These lookup counts are not equivalent to the number of engine trajectories whose action sequence changed.

The engine-level action-difference records show the following number of engine-configuration observations with at least one actual action difference from B1:
- EXP-01: 73/600;
- EXP-02: 373/600;
- EXP-03a: 77/600;
- EXP-03b: 112/600;
- EXP-03c: 373/600.

This is a more direct measure of how often the replay policy actually changed its decisions. EXP-02 and EXP-03c affect substantially more replay instances, which is consistent with their larger warning and byte shifts. EXP-01/03a alter relatively few outcomes. Even an actual action difference does not necessarily imply an improved warning outcome: the paired outcome table records worsened observations for every alternative.

The scientific chain must remain explicit:

[
\text{eligible contrast}\ne\text{selected learned action}\ne\text{improved warning outcome}\ne\text{acceptable communication/safety trade-off}.
]

## 10. Candidate verdicts

These verdicts answer whether the candidate merits further independent investigation based on this development replay. They do not select an official method.

| Candidate | Scientific verdict | Basis |
|---|---|---|
| EXP-01 | **Not promising** | No aggregate warning-loss benefit; 5.5% worse mean loss, only 0.94% byte saving, six fewer timely outcomes and seven worsened observations. |
| EXP-02 | **Scientifically promising, with major warning-behavior caveat** | Large 40.8% weighted-loss and 17.9% byte reductions in all folds, but 217 additional premature warnings, 125 fewer timely warnings, 69 engines with at least one worsened configuration and 100% premature outcomes at rate 80. |
| EXP-03a | **Inconclusive** | Nearly B1-like warning loss (0.9% worse) and modest byte savings; small number of changed outcomes but individual realized deterioration up to +8. No convincing aggregate benefit. |
| EXP-03b | **Scientifically promising** | Most balanced observed trade-off: 8.5% lower mean loss, 2.1% fewer bytes, 11 fewer missed outcomes and 14 additional premature outcomes. However, only three folds improve, and rate 160/320 loss is slightly worse. |
| EXP-03c | **Scientifically promising, with major warning-behavior caveat** | Largest mean-loss reduction (41.9%) and 17.8% byte reduction across all folds, but 217 additional premature warnings, 123 fewer timely warnings, 68 engines with at least one worsened configuration and 100% premature outcomes at rate 80. |

### Recommended next scientific attention

1. **EXP-03b** merits follow-up as the moderate-tolerance compromise, because its gains are smaller but its realized warning distribution is substantially less extreme than EXP-02/03c.
2. **EXP-02 and EXP-03c** merit follow-up only if the research question explicitly evaluates the large reduction in missed/late outcomes against the extreme increase in premature warnings and the rate-80 all-premature behavior. They must not be described as unconditionally superior.
3. **EXP-03a** may remain a reference comparison, but this run does not demonstrate a persuasive net warning-loss improvement.
4. **EXP-01** does not merit priority follow-up on the basis of these closed-loop results.

Any subsequent independent evaluation must use a cohort not used in threshold selection and must be separately authorized. It must preserve the frozen loss definition, candidate predicates, predictor/estimator identities, support, comparators, budgets and byte accounting. No tuning or threshold selection may be repeated based on these results.

## 11. Statistical limitations

- The 600 observations per arm are repeated engine-configuration observations from 100 fold-specific engines, not 600 independent engines.
- The same engine appears across six profile/rate settings; the settings are paired and correlated.
- The five folds are structured components of the same development study, not five independent external replications.
- TUNE20 participated in threshold selection. The results are selection-conditioned development evidence and may be optimistic.
- No confidence intervals, p-values, hypothesis tests or population-significance claims are made.
- Fold, profile and rate differences are descriptive. The results do not establish robustness under unseen engines, domain shift or real IIoT operating conditions.
- The loss weights are fixed simulated utility choices; no independent industrial validation of premature-warning burden is available here.
- The screening (W) limit does not guarantee the same bound for realized closed-loop warning outcomes.
- No inference is made about maintenance cost, operator response, alarm fatigue or downstream intervention effectiveness because those outcomes are not measured.

## 12. Final RES disposition

**Scientific results review: COMPLETE — descriptive development-only assessment.**

- EXP-01: Not promising.
- EXP-02: Scientifically promising but strongly caveated.
- EXP-03a: Inconclusive.
- EXP-03b: Scientifically promising as the most balanced exploratory candidate.
- EXP-03c: Scientifically promising but strongly caveated.
- Original B1 and fixed-age remain the unchanged comparators.
- No candidate is selected or adopted.
- No official methodology, PREREG, protected-data or Phase 3B status is changed.

**RES recommendation:** PLNR may use this report to inform the next research decision. If the researcher elects to continue, prioritize an independently authorized evaluation of EXP-03b while retaining EXP-02/03c as explicit high-premature-warning trade-off comparators. The next cohort must be independent of TUNE20 and must not be used to retroactively tune these candidates.

**Official project status remains HOLD.**
