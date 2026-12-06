# S1 empirical results — terminal scientific review draft
2026-12-06. First observed S1 developmental pilot, RES-only scientific assessment. **All results provisional pending independent ENG terminal acceptance and researcher disposition.** Supersedes blank result cells for the executed S1 scope only; earlier template at 18e1b2a7e6aa8dc3505baf1194243e52b8659090, thesis/S1_results_table_templates.md, remains unchanged on its branch. Central base does not contain that template; this populated companion preserves its table groups. No protected row keys, IDs, labels, raw forecasts or payloads reproduced.

## Evidence binding
Study empirical-s1-20261206-89e1567fa446; normative 09f81a6b2ad320ec99b3a8c07246a579554eb4c7; approved settings 5c3c0111bc9f7f826cff660151eba4dcbbce5622; production 9203be771fcfbb067b578882e0aa7be88ae0018d; central status fb079ff1eaf5d26526a4f165a7e5c50ab60d032a; Decision B RES acceptance e58d0b9dc7edc994934aa942151821f127661f86. Registry 798e6aa0ab6d4d785e24add1b350546cb6252333df6b48ca19659ad8bbd49ede; terminal verification a15f8f413184d3ef569fe0650e519eb2e894a608ce69caff5abab41fa26c3554; immutable ledger 171f30a806712a23f4b82f2732991e829ec8cd660bb151d9bdd32fc398508606. Analysis: RES read-only script_job_a36d71bea7474ddf9b820be51a1e1e38, exit0, exact paired Brier arithmetic from sealed rows and training counts, structural branch and support checks and descriptive summaries. Companion handoff RES_S1_empirical_scientific_assessment.md documents scope and limitations. No refit or new replay.

| Fold | Sealed result SHA256 |
|---|---|
|0|a2e5bb2289a1ed1f3c0a233177d259791c2961c79e4a11f43e8e1e0372a493f4|
|1|d627314d023221b1214e35615fa2efe60befe58722b42f35c229b895ac38805a|
|2|5601e985b69537185d6d27a86ca9e1523a03c9163a4960e15b66d9fac2907bb3|
|3|93c1c7086df9c95bd6ff128ef8179881d52356c7f478e5a29c77e6afbb6f7b8b|
|4|e37d42a28cba8bb377dccc52adca088bb0543ca0cf408758d8331d4c799603c6|

## Table 1 — Candidate feasibility
| Fold | p | Planned shift | Planned influence | A1a | Local prospective path | Disposition |
|---|---|---|---|---|---|---|
| 0 | 40 | 20 | 1/10 | PASS | PASS (conditional) | FIRST_ADMISSIBLE |
| 0 | 42 | 18 | 1/9 | NOT_EVALUATED | NOT_EVALUATED | NOT_RUN_FIRST_ADMISSIBLE |
| 0 | 44 | 16 | 1/8 | NOT_EVALUATED | NOT_EVALUATED | NOT_RUN_FIRST_ADMISSIBLE |
| 1 | 40 | 20 | 1/10 | PASS | PASS (conditional) | FIRST_ADMISSIBLE |
| 1 | 42 | 18 | 1/9 | NOT_EVALUATED | NOT_EVALUATED | NOT_RUN_FIRST_ADMISSIBLE |
| 1 | 44 | 16 | 1/8 | NOT_EVALUATED | NOT_EVALUATED | NOT_RUN_FIRST_ADMISSIBLE |
| 2 | 40 | 20 | 1/10 | PASS | PASS (conditional) | FIRST_ADMISSIBLE |
| 2 | 42 | 18 | 1/9 | NOT_EVALUATED | NOT_EVALUATED | NOT_RUN_FIRST_ADMISSIBLE |
| 2 | 44 | 16 | 1/8 | NOT_EVALUATED | NOT_EVALUATED | NOT_RUN_FIRST_ADMISSIBLE |
| 3 | 40 | 20 | 1/10 | PASS | PASS (conditional) | FIRST_ADMISSIBLE |
| 3 | 42 | 18 | 1/9 | NOT_EVALUATED | NOT_EVALUATED | NOT_RUN_FIRST_ADMISSIBLE |
| 3 | 44 | 16 | 1/8 | NOT_EVALUATED | NOT_EVALUATED | NOT_RUN_FIRST_ADMISSIBLE |
| 4 | 40 | 20 | 1/10 | PASS | PASS (conditional) | FIRST_ADMISSIBLE |
| 4 | 42 | 18 | 1/9 | NOT_EVALUATED | NOT_EVALUATED | NOT_RUN_FIRST_ADMISSIBLE |
| 4 | 44 | 16 | 1/8 | NOT_EVALUATED | NOT_EVALUATED | NOT_RUN_FIRST_ADMISSIBLE |

No inference about the unexecuted alternatives. Planned shift count is not actual shift class coverage.

## Table 2 — Actual paired Brier contrasts
| Fold | Fit | Model | Climatology | Delta | Dispersion (stored variance) | A1a |
|---|---|---|---|---|---|---|
| 0 | 0 | 0.03016671 | 0.12162113 | -0.09145441 | 0.00066256 | PASS |
| 0 | 1 | 0.03246500 | 0.12169118 | -0.08922617 | 0.00069256 | PASS |
| 1 | 0 | 0.03911317 | 0.12958805 | -0.09047488 | 0.00067800 | PASS |
| 1 | 1 | 0.03235418 | 0.12964467 | -0.09729049 | 0.00059106 | PASS |
| 2 | 0 | 0.03197510 | 0.13415904 | -0.10218393 | 0.00037915 | PASS |
| 2 | 1 | 0.02942267 | 0.13424772 | -0.10482505 | 0.00046275 | PASS |
| 3 | 0 | 0.02683751 | 0.13523712 | -0.10839961 | 0.00065327 | PASS |
| 3 | 1 | 0.02699934 | 0.13506830 | -0.10806896 | 0.00086891 | PASS |
| 4 | 0 | 0.03840138 | 0.12990892 | -0.09150754 | 0.00096458 | PASS |
| 4 | 1 | 0.03939892 | 0.12992306 | -0.09052414 | 0.00108676 | PASS |

All ten exact mean contrasts independently recomputed negative. Values displayed to eight decimal places, not used as acceptance thresholds. Every engine weighted equally; no pooled inference. Fit contrast ranges by fold 0–4: 0.00222824, 0.00681561, 0.00264112, 0.00033065, 0.00098339.

### Table 2b — Stored descriptive probability diagnostics
| Fold | Fit | Log loss | Signed CIL | Abs CIL | Weighted AP | Weighted prevalence | Missing rows |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0.10094048 | 0.00462824 | 0.00462824 | 0.94506726 | 0.14135182 | 0 |
| 0 | 1 | 0.10945105 | 0.00846393 | 0.00846393 | 0.93619553 | 0.14135182 | 0 |
| 1 | 0 | 0.13304231 | 0.01217940 | 0.01217940 | 0.91883972 | 0.15297865 | 0 |
| 1 | 1 | 0.11014317 | 0.01185198 | 0.01185198 | 0.94460366 | 0.15297865 | 0 |
| 2 | 0 | 0.10802274 | -0.01980415 | 0.01980415 | 0.95622734 | 0.15963775 | 0 |
| 2 | 1 | 0.10486862 | -0.01665078 | 0.01665078 | 0.96049471 | 0.15963775 | 0 |
| 3 | 0 | 0.09836717 | -0.01210800 | 0.01210800 | 0.96369820 | 0.16083899 | 0 |
| 3 | 1 | 0.09530166 | 0.00059542 | 0.00059542 | 0.96220387 | 0.16083899 | 0 |
| 4 | 0 | 0.13312209 | -0.00442244 | 0.00442244 | 0.91814918 | 0.15337897 | 0 |
| 4 | 1 | 0.13637624 | 0.00554399 | 0.00554399 | 0.92269578 | 0.15337897 | 0 |

Diagnostic values are extracted from sealed evidence, not all independently recomputed. No new calibration or effect gate.

## Table 3 — Actual class coverage
| Fold | Fit | Train m | Train class0 | Train class1 | Train breadth0/1 | H m | H class0 | H class1 | H breadth0/1 | H total | Coverage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 20 | 3553 | 620 | 20/20 | 15 | 2990 | 465 | 15/15 | 3455 | PASS |
| 0 | 1 | 20 | 3531 | 620 | 20/20 | 15 | 2990 | 465 | 15/15 | 3455 | PASS |
| 1 | 0 | 20 | 3433 | 620 | 20/20 | 15 | 2773 | 465 | 15/15 | 3238 | PASS |
| 1 | 1 | 20 | 3324 | 620 | 20/20 | 15 | 2773 | 465 | 15/15 | 3238 | PASS |
| 2 | 0 | 20 | 3380 | 620 | 20/20 | 15 | 2546 | 465 | 15/15 | 3011 | PASS |
| 2 | 1 | 20 | 3188 | 620 | 20/20 | 15 | 2546 | 465 | 15/15 | 3011 | PASS |
| 3 | 0 | 20 | 3850 | 620 | 20/20 | 15 | 2550 | 465 | 15/15 | 3015 | PASS |
| 3 | 1 | 20 | 3670 | 620 | 20/20 | 15 | 2550 | 465 | 15/15 | 3015 | PASS |
| 4 | 0 | 20 | 3377 | 620 | 20/20 | 15 | 2761 | 465 | 15/15 | 3226 | PASS |
| 4 | 1 | 20 | 3396 | 620 | 20/20 | 15 | 2761 | 465 | 15/15 | 3226 | PASS |

All H class counts and distinct-engine breadth independently derived from sealed paired labels, exact eligible consecutive cycles and engine membership. Thresholds >=30 total, >=15 each class, >=8 engines each class met. Training both classes available. H influence exactly 2/15, eta 2/15; selected planned shift 20, influence 1/10 <=1/8. Actual shift coverage NOT_EVALUATED. Repeated H within fold is not independent replication.

## Table 4 — Prospective support and reliability
| Fold | Fit | Profile | Engines | Decision rows | Feasible request branches | Supported comparison entries | Coverage |
|---|---|---|---|---|---|---|---|
| 0 | 0 | A | 15 | 3230 | 90 | 123 | PASS |
| 0 | 0 | B | 15 | 3090 | 90 | 111 | PASS |
| 0 | 1 | A | 15 | 3170 | 90 | 114 | PASS |
| 0 | 1 | B | 15 | 3060 | 90 | 107 | PASS |
| 1 | 0 | A | 15 | 2980 | 90 | 124 | PASS |
| 1 | 0 | B | 15 | 2880 | 90 | 116 | PASS |
| 1 | 1 | A | 15 | 2990 | 90 | 123 | PASS |
| 1 | 1 | B | 15 | 2910 | 90 | 121 | PASS |
| 2 | 0 | A | 15 | 2819 | 90 | 111 | PASS |
| 2 | 0 | B | 15 | 2799 | 90 | 111 | PASS |
| 2 | 1 | A | 15 | 2800 | 90 | 116 | PASS |
| 2 | 1 | B | 15 | 2740 | 90 | 117 | PASS |
| 3 | 0 | A | 15 | 2770 | 90 | 110 | PASS |
| 3 | 0 | B | 15 | 2760 | 90 | 110 | PASS |
| 3 | 1 | A | 15 | 2720 | 90 | 107 | PASS |
| 3 | 1 | B | 15 | 2700 | 90 | 107 | PASS |
| 4 | 0 | A | 15 | 3040 | 90 | 122 | PASS |
| 4 | 0 | B | 15 | 2950 | 90 | 111 | PASS |
| 4 | 1 | A | 15 | 3000 | 90 | 122 | PASS |
| 4 | 1 | B | 15 | 2870 | 90 | 115 | PASS |

All profiles have complete reference decision/branch coverage; stored support entry counts and distinct-engine membership consistency checked; five-engine support rule verified. Counts include hierarchical matched entries, not independent families or B1 eligible deviations. Exact support construction and complete replay rebuild remain ENG's independent terminal acceptance responsibility.

### Table 4b — Reliability support (number of five bins meeting five-engine breadth)
| Fold | Fit | Class0 supported bins /5 | Class1 supported bins /5 |
|---|---|---|---|
| 0 | 0 | 5 | 5 |
| 0 | 1 | 5 | 5 |
| 1 | 0 | 5 | 5 |
| 1 | 1 | 5 | 4 |
| 2 | 0 | 3 | 5 |
| 2 | 1 | 2 | 5 |
| 3 | 0 | 2 | 5 |
| 3 | 1 | 4 | 5 |
| 4 | 0 | 3 | 5 |
| 4 | 1 | 3 | 5 |

Some class0 bins and one class1 bin below support threshold; legitimate sparse diagnostics, not failed A1a or a new gate. No four-outcome forecast calibration.

### Table 4c — Reference outcomes and byte accounting
| Fold | Fit | Profile | P | T | L | M | Mean loss | Risk incl bootstrap B | Request B | Reply B | Alarm B | Total B | Active cycles | Full cycles | Mean B/100 full cycles | Paid-minus-free loss sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | A | 0 | 15 | 0 | 0 | 0.00000000 | 5024 | 240 | 480 | 120 | 5864 | 3230 | 3455 | 171.18208799 | 0 |
| 0 | 0 | B | 5 | 10 | 0 | 0 | 0.33333333 | 4800 | 240 | 480 | 120 | 5640 | 3090 | 3455 | 164.45260273 | 0 |
| 0 | 1 | A | 2 | 13 | 0 | 0 | 0.13333333 | 4928 | 240 | 480 | 120 | 5768 | 3170 | 3455 | 168.27008649 | 0 |
| 0 | 1 | B | 7 | 8 | 0 | 0 | 0.46666667 | 4752 | 240 | 480 | 120 | 5592 | 3060 | 3455 | 163.26875615 | -4 |
| 1 | 0 | A | 1 | 11 | 3 | 0 | 0.46666667 | 4624 | 240 | 480 | 120 | 5464 | 2980 | 3238 | 170.74451040 | 0 |
| 1 | 0 | B | 5 | 9 | 1 | 0 | 0.60000000 | 4464 | 240 | 480 | 120 | 5304 | 2880 | 3238 | 166.01593327 | -7 |
| 1 | 1 | A | 1 | 12 | 2 | 0 | 0.33333333 | 4640 | 240 | 480 | 120 | 5480 | 2990 | 3238 | 171.02033588 | 0 |
| 1 | 1 | B | 3 | 11 | 1 | 0 | 0.46666667 | 4512 | 240 | 480 | 120 | 5352 | 2910 | 3238 | 166.91792986 | -2 |
| 2 | 0 | A | 1 | 13 | 0 | 1 | 0.33333333 | 4368 | 240 | 480 | 112 | 5200 | 2819 | 3011 | 173.33552738 | 0 |
| 2 | 0 | B | 1 | 13 | 0 | 1 | 0.60000000 | 4336 | 240 | 480 | 112 | 5168 | 2799 | 3011 | 172.03503709 | -6 |
| 2 | 1 | A | 1 | 14 | 0 | 0 | 0.06666667 | 4336 | 240 | 480 | 120 | 5176 | 2800 | 3011 | 172.47862084 | 0 |
| 2 | 1 | B | 1 | 14 | 0 | 0 | 0.06666667 | 4240 | 240 | 480 | 120 | 5080 | 2740 | 3011 | 169.11189342 | 0 |
| 3 | 0 | A | 1 | 13 | 1 | 0 | 0.20000000 | 4288 | 240 | 480 | 120 | 5128 | 2770 | 3015 | 171.46740650 | 0 |
| 3 | 0 | B | 2 | 12 | 1 | 0 | 0.40000000 | 4272 | 240 | 480 | 120 | 5112 | 2760 | 3015 | 170.90003061 | -4 |
| 3 | 1 | A | 2 | 13 | 0 | 0 | 0.13333333 | 4208 | 240 | 480 | 120 | 5048 | 2720 | 3015 | 168.51707524 | 0 |
| 3 | 1 | B | 2 | 13 | 0 | 0 | 0.13333333 | 4176 | 240 | 480 | 120 | 5016 | 2700 | 3015 | 167.35345041 | -4 |
| 4 | 0 | A | 2 | 10 | 3 | 0 | 0.53333333 | 4720 | 240 | 480 | 120 | 5560 | 3040 | 3226 | 174.08661705 | 0 |
| 4 | 0 | B | 3 | 10 | 2 | 0 | 0.73333333 | 4576 | 240 | 480 | 120 | 5416 | 2950 | 3226 | 169.01117444 | -2 |
| 4 | 1 | A | 3 | 10 | 2 | 0 | 0.46666667 | 4656 | 240 | 480 | 120 | 5496 | 3000 | 3226 | 171.80883746 | 0 |
| 4 | 1 | B | 4 | 11 | 0 | 0 | 0.26666667 | 4448 | 240 | 480 | 120 | 5288 | 2870 | 3226 | 165.74839419 | 0 |

Config bytes zero throughout. Per-engine actual byte rates verified against full trajectory denominator, then equal-engine mean; no rolling-cap claim. Direction bytes edge->monitor=risk+reply, monitor->edge=request, monitor->warning_sink=alarm. 90 feasible request branches per configuration, 30 actual request transactions (240/8) and 30 actual replies (480/16). These raw paid/free loss sums are descriptive branch differences, not forecast-based R3 quantities. Negative values are allowed; no clip. Profiles have different loss vectors. Not an optimized policy comparison.

## Table 5 — Terminal disposition
| Fold | Selected p | Attempt history | Worker S_plan | Terminal scope | RES scientific assessment | ENG terminal acceptance |
|---|---|---|---|---|---|---|
| 0 | 40 | 40 PASS; 42/44 NOT_RUN | PASS | SEALED | PASS conditional | PENDING |
| 1 | 40 | 40 PASS; 42/44 NOT_RUN | PASS | SEALED | PASS conditional | PENDING |
| 2 | 40 | 40 PASS; 42/44 NOT_RUN | PASS | SEALED | PASS conditional | PENDING |
| 3 | 40 | 40 PASS; 42/44 NOT_RUN | PASS | SEALED | PASS conditional | PENDING |
| 4 | 40 | 40 PASS; 42/44 NOT_RUN | PASS | SEALED | PASS conditional | PENDING |

Batch CLOSED; all five consumed, no rerun. No actual failed candidate in sealed executed scope; no inference for unexecuted candidates. Overall S1 feasibility PASS conditional on independent ENG terminal acceptance. A1c, actual shift class coverage, learned B1 eligibility/deployment, R3 forecast values, four-outcome calibration/CE/mass, learned fallback, paired full/inner shift diagnostics, final baselines and test comparison NOT_EVALUATED (not applicable in S1). Optional intervals not proposed. No Phase 3B authorization.
