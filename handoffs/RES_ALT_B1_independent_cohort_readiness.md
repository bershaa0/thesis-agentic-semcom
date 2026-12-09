# RES — Alternative B1 Independent-Cohort Scientific Readiness

**Repository:** `bershaa0/thesis-agentic-semcom`  
**Readiness branch:** `res/alt-b1-independent-cohort-readiness`  
**Planning branch:** `exploration/alt-b1-closed-loop-plan`  
**PLNR reconciliation:** `d5f9acb5260069130d54dd46a763997f2414b463`  
**CDX implementation:** `88502c8456a531fa7c51033d8d59f40227e2af69`  
**CDX publication:** `1d0a169992d617c5b2223aa60941660296c7741c`  
**Accepted S2 implementation:** `b91283177a188a1e12e5006ca2a3eab635f8695b`  
**ENG technical acceptance:** `8d5f13a2cebbd6d35de526a932bbc2591310e5c4`  
**Previous RES results review:** `91963e79799c3b751d93b7bffc8687a47f2cb246`

**Final scientific verdict: BLOCKED — an admissible independent cohort is not established by the currently approved metadata and provenance.**

This is a documentary scientific-readiness review only. No predictor fitting, threshold retuning, replay, candidate construction, empirical execution, protected shift/test access, raw PRED reopening or official methodology modification occurred.

## 1. Executive decision

The proposed EXP-03b comparison is scientifically coherent and can be specified without changing any accepted method definition. EXP-03b is a reasonable primary candidate for an independent evaluation because the completed TUNE20 development replay found a more moderate warning/communication trade-off than EXP-02 and EXP-03c.

However, a scientifically coherent protocol is not sufficient: its evaluation cohort must be demonstrably independent of threshold selection, candidate selection and predictor development, and must be authorized for this exploratory purpose.

The approved S2 role allocation documents only four roles per fold:
- PRED: 40 engines, used for final predictor fitting and out-of-fold construction;
- SHIFT: 20 engines, protected;
- TUNE: 20 engines, used for threshold selection/freezing;
- TEST: 20 engines, protected.

The allocation totals 100 engines per fold. The only non-TUNE roles are therefore PRED, SHIFT and TEST. PRED is predictor-development data, not an untouched evaluation cohort. SHIFT and TEST are protected boundaries and cannot be used under this assignment. No additional non-TUNE20, non-PRED, non-protected cohort is identified in the approved metadata reviewed here.

Accordingly, the readiness requirement is not met. This does **not** prove that no other dataset could exist elsewhere; it means no admissible cohort is established by the permitted evidence. Do not proceed by relabelling PRED, opening protected payloads, or treating another fold/directory label as proof of independence.

## 2. Evidence reviewed and provenance pins

The review used only existing repository documentation and source metadata at the exact commits above.

### 2.1 Planning and prior scientific records

- PLNR readiness reconciliation, commit `d5f9acb5260069130d54dd46a763997f2414b463`, file blob `69f5cdcd3ed01496be7855cd60941a22e9103641`.
- CDX implementation, commit `88502c8456a531fa7c51033d8d59f40227e2af69`.
- CDX publication, commit `1d0a169992d617c5b2223aa60941660296c7741c`.
- Accepted S2 implementation, commit `b91283177a188a1e12e5006ca2a3eab635f8695b`.
- ENG terminal technical acceptance, commit `8d5f13a2cebbd6d35de526a932bbc2591310e5c4`.
- Prior RES scientific results assessment, commit `91963e79799c3b751d93b7bffc8687a47f2cb246`.

### 2.2 Exact source-level role evidence

The accepted implementation file `src/thesis_lab/s2_scope.py` has blob SHA `10bf011a33f7c2c59cf38eab15bea1b75e4bc838`.

It defines:
- `STAGES = {"S2-PRED": ("pred", "final-fit-oof-build"), "S2-TUNE": ("tune", "tune-freeze")}`;
- empirical-development role sources `pred: certified-reserve` and `tune: certified-tune`;
- PRED role membership as the 40-engine predictor reserve;
- TUNE role membership as 20 engines disjoint from the predictor reserve.

The same source pins the five historical fold manifests and their schedules. Each historical confirmation records role counts `pred=40`, `shift=20`, `tune=20`, `test=20`. The selected fold manifests bind the predictor, shift, tune and test allocations to the accepted schedule and membership records. The canonical schedule is the source of the disjoint role partition; role names alone are not being used as an independence argument.

The CDX input contract also binds the existing Alternative B1 run to role `tune`, study `empirical-s2-20261207-68d7372`, and the accepted S2 source/runtime. The completed run is therefore TUNE20 evidence, consistent with the previous RES and ENG assessments.

### 2.3 Limits of the metadata review

No raw PRED, SHIFT or TEST payload was opened, hashed, copied, staged or parsed. No new host inventory or filesystem search was performed for unapproved data. This report does not claim to have exhaustively searched every storage location or prove the nonexistence of an unrelated cohort. The conclusion is narrower and governance-relevant: the approved metadata and provenance currently presented for this study do not establish a permissible independent evaluation cohort.

## 3. Cohort independence assessment

| Cohort role | Documented purpose | Independent of TUNE threshold selection? | Admissible for this evaluation now? |
|---|---|---|---|
| TUNE (20/fold) | Threshold selection/freezing | No | No; this is the contaminated development cohort |
| PRED (40/fold) | Final predictor fitting and OOF construction | Role is separate from TUNE, but not independent of predictor development | No; not an untouched evaluation of the fitted pipeline |
| SHIFT (20/fold) | Protected shift evaluation | Not established for exploratory reuse | No; protected boundary |
| TEST (20/fold) | Protected test evaluation | Not established for exploratory reuse | No; protected boundary |
| Additional non-TUNE cohort | No such cohort identified in approved metadata reviewed | Unknown | No; independence and authorization unestablished |

### 3.1 Why PRED is not a valid substitute

The PRED role is explicitly `final-fit-oof-build`. Its 40 engines are the predictor reserve used in the S2-PRED stage. Even if some internal out-of-fold predictions were produced during predictor development, that does not make the entire PRED cohort an untouched independent evaluation cohort for the final fitted predictor and closed-loop pipeline. It would also risk evaluating the pipeline on observations already used in model-development decisions.

A new cohort must be independent of both the threshold-selection process and the predictor/estimator development that supplies the frozen replay inputs. PRED fails the latter condition.

### 3.2 Why SHIFT and TEST are unavailable

The PLNR reconciliation expressly requires a stop if the only candidate cohort is protected. No protected payload access is authorized by this RES assignment. The SHIFT/TEST roles therefore cannot be considered available merely because their role labels differ from TUNE.

### 3.3 Independence and admissibility conclusion

**BLOCKED.** No cohort is presently demonstrated to satisfy all of:
1. membership and provenance bound by approved metadata;
2. no use in threshold selection or candidate tuning;
3. no use in predictor fitting/OOF development for the frozen pipeline being evaluated;
4. non-protected status and existing authorization for this exploratory use;
5. compatible frozen predictor, estimator, threshold and risk-stream inputs.

The missing evidence is not something RES can repair by examining protected payloads. A separately governed data-availability decision is required if a new non-protected cohort is proposed.

## 4. Frozen candidate and comparator definitions

The comparison hierarchy is scientifically coherent:

| Role | Method | Purpose |
|---|---|---|
| Primary candidate | EXP-03b | Main candidate under evaluation |
| Primary comparator | EXP-00 / original B1 | Paired learned-policy comparator |
| Reference | Fixed-age | Non-learned reference |
| Secondary comparator | EXP-02 | High-improvement / high-premature-warning trade-off |
| Secondary comparator | EXP-03c | High-improvement / high-premature-warning trade-off |

EXP-02 and EXP-03c are secondary descriptive comparators, not co-primary candidates and not alternative routes for selecting a winner. Fixed-age remains a reference, not a substitute for the primary B1 comparison.

### 4.1 Exact authenticated screening predicates

The accepted CDX adapter `exploration/alt_b1/adapter.py` (blob `f89dc4ad23842f6fb49b27534e77c5f3b06e2838`) defines exact rational caps:
- EXP-01: 0;
- EXP-03a: 1/4;
- EXP-03b: 1/2;
- EXP-03c: 1.

For each estimator contrast, let (d_e) be the per-engine screening warning-loss difference, (n) the number of distinct contributing engines, (mu) the exact equal-engine average, and (W=\max_e d_e) the worst difference. Negative differences indicate improvement.

All arms require at least five distinct contributing engines. The exact predicates are:

| Method | Eligibility predicate |
|---|---|
| Original B1 / EXP-00 | Original `Contrast.eligible`, authenticated as (W<0) |
| EXP-02 | (mu<0) |
| EXP-03b | (mu<0\) and (W\leq 1/2) |
| EXP-03c | (mu<0\) and (W\leq 1) |

No equality relaxation, new support rule, changed cap, altered threshold, new estimator or candidate construction is proposed. EXP-03b's 1/2 cap applies to the screening contrast only; it is not an operational guarantee that every realized closed-loop engine loss difference is at most 1/2. In the TUNE20 closed-loop evaluation, the worst realized single engine-configuration deterioration for EXP-03b was +8 loss units. The future report must retain this distinction.

### 4.2 Frozen execution comparability

Any future separately approved evaluation must preserve, without adjustment:
- the accepted S2 predictor and estimator-family identities;
- the selected thresholds and their provenance;
- the exact EXP-00/02/03b/03c predicates and support floor;
- the accepted risk-sensitive streams and replay semantics;
- fixed-age and original B1 comparator definitions;
- timely window and profile-specific loss weights;
- token-bucket, packet serialization and actual application-byte accounting;
- fallback, feasibility and termination behavior.

If an independent cohort cannot be evaluated using exact compatible frozen inputs, the protocol is not ready for execution. RES does not authorize adapting or rebuilding those inputs.

## 5. Proposed outcome and reporting hierarchy

This section defines the protocol that should be used **if** a separately approved admissible cohort is established. It does not authorize a run.

### 5.1 Primary estimand

The primary comparison is the paired EXP-03b minus EXP-00 warning-loss difference on the same engine and the same profile/rate configuration.

For each independent engine (i), retain all repeated configuration-level paired differences and calculate the engine-level average across its predeclared configurations. The cohort-level primary estimand is the equal-engine average of these engine-level paired averages. This gives each independent engine equal weight and prevents engines with more repeated configurations from dominating.

Report both:
- the total and mean warning loss for each arm; and
- the paired per-engine loss-difference distribution, including median, quantiles, worst deterioration and number of engines improved/unchanged/worsened.

Do not rely on the overall mean alone. Report the maximum positive realized loss difference at both the engine-average level and individual engine-configuration level.

### 5.2 Four warning outcomes

Preserve the accepted classification exactly:
- **Timely:** warning lead 5–30 cycles inclusive;
- **Premature:** warning lead greater than 30 cycles;
- **Late:** warning lead 0–4 cycles;
- **Missed:** no warning.

Preserve the approved profile-specific loss vectors in premature/timely/late/missed order:
- Profile A: ((1,0,2,4));
- Profile B: ((1,0,4,8)).

Report outcome counts and rates by arm and in each fold/profile/rate stratum. Report premature-warning burden explicitly, including the fraction of engines with at least one premature warning and the number of premature warnings per engine/configuration. Do not change loss weights to make premature warnings more or less costly.

### 5.3 Communication expenditure

Report actual serialized application communication bytes, not estimated message counts or nominal payload sizes. Include:
- per-engine total bytes and paired byte differences;
- arm-level total and mean bytes;
- packet kind and direction accounting;
- fold/profile/rate breakdowns;
- byte savings alongside warning-loss and premature-warning changes.

A byte reduction is not an operational benefit by itself if it is obtained through an unacceptable warning pattern.

### 5.4 Mechanism and support diagnostics

Report separately:
- support availability and distinct-engine support;
- exact, pooled, no-feasible-deviation, reference-no-improvement and unsupported-reference-fallback lookup statuses;
- number of actual action changes versus B1;
- action-change counts by engine and configuration;
- warning outcome changes conditional on action changes;
- fallback and termination behavior.

Do not equate eligible contrasts with selected actions, changed actions, improved warning outcomes or net scientific benefit.

### 5.5 Required reporting table hierarchy

1. Overall arm totals and paired primary EXP-03b vs B1 estimand.
2. Per-engine paired loss and byte distributions, including worst deterioration.
3. Fold-level arm results and paired differences.
4. Profile A/B results.
5. Rate 80/160/320 results.
6. Fold × profile × rate interaction tables.
7. Four warning outcomes and premature-warning burden at every relevant level.
8. Support, fallback, lookup and actual action-change diagnostics.

The same hierarchy should be provided for the secondary EXP-02 and EXP-03c comparisons, with their status clearly marked secondary.

## 6. Statistical unit, repeated measures and uncertainty

### 6.1 Correct unit of analysis

The independent engine is the primary sampling unit. Multiple profile/rate observations from the same engine are repeated, correlated measurements, not independent replicates.

For an engine observed under two profiles and three rates, its six observations must remain together as one engine cluster. Pair candidate and comparator outcomes on the same engine/configuration before aggregation.

The 600 TUNE20 observations in the prior study represented 100 fold-specific engines × six configurations; they were not 600 independent engines. The same pseudoreplication must not recur.

### 6.2 Uncertainty reporting

If a future admissible cohort and its sampling design support population-oriented uncertainty estimates:
- use paired engine-cluster resampling, retaining every repeated profile/rate observation for each sampled engine;
- preserve any predeclared fold/stratum structure during resampling;
- calculate uncertainty for the equal-engine mean paired loss difference and byte difference;
- report the engine-level empirical distribution and worst observed deterioration alongside any interval.

If the cohort is a fixed finite set or the sampling design does not support population inference, report descriptive finite-cohort quantities and do not attach a population interpretation to a bootstrap interval.

Do not treat five folds as five independent trials. Do not use profile/rate cells as independent samples. Do not claim statistical significance from raw counts, mean differences or fold direction. Any interval is uncertainty under its stated resampling/sampling assumptions, not evidence of generalization to arbitrary engines or domains.

### 6.3 Generalization limits

Even a future independent cohort would support conclusions only for its documented population, operating conditions and data-generation process. It would not automatically establish deployment safety, domain-shift robustness, maintenance benefit or generalization to other fleets. TUNE20 results remain development evidence and must not be pooled with a genuinely independent cohort as though they were independent validation observations.

## 7. Remaining scientific and governance risks

1. **No eligible cohort established:** the decisive blocker.
2. **PRED contamination by predictor development:** its OOF role does not make the complete predictor-development cohort independent for final pipeline evaluation.
3. **Protected SHIFT/TEST:** cannot be accessed or repurposed under this assignment.
4. **Frozen-input compatibility not demonstrated for a new cohort:** no new cohort-specific predictor/risk-stream identity has been established. This is a further gate even if cohort provenance is later supplied.
5. **EXP-03b realized individual-engine harm:** screening (W\leq1/2) is not a closed-loop harm veto; the prior TUNE20 run included +8 worst realized deterioration.
6. **Premature-warning operational burden:** the prior evaluation added 14 premature warnings. Their acceptability is not established by the weighted loss alone.
7. **Selection-conditioning:** no future evaluation cohort may be used to retune thresholds, change candidate predicates, adjust loss weights, or select a new candidate after observing outcomes.

## 8. Conditions for reconsidering readiness

A future documentary readiness review may reconsider this BLOCKED verdict only after the researcher/governance owner identifies a candidate cohort and supplies already-approved provenance evidence that establishes:
1. exact cohort and membership identity;
2. source, study, role and split provenance;
3. no use in threshold selection or candidate selection/tuning;
4. no use in predictor/estimator fitting or development for the evaluated frozen pipeline;
5. non-protected status and explicit existing authority for exploratory use;
6. exact compatibility of the frozen predictor, estimator, threshold and risk-stream artifacts;
7. a valid paired engine/configuration mapping and a predeclared analysis/reporting plan.

This RES report does not request or authorize protected payload inspection to satisfy these conditions. If no such non-protected cohort exists, a separate governance decision is needed; no substitution is permitted.

## 9. Final RES disposition

**BLOCKED — independent cohort and scientific admissibility have not been established.**

- The EXP-03b evaluation direction is scientifically coherent.
- EXP-03b remains the primary proposed candidate; original B1 is the primary comparator; fixed-age is the reference; EXP-02 and EXP-03c remain secondary trade-off comparators.
- All eligibility predicates, thresholds, estimators, warning-loss weights and communication accounting remain frozen.
- The approved role metadata identifies TUNE as threshold-selection data, PRED as predictor-development data, and SHIFT/TEST as protected.
- No admissible independent non-TUNE20 evaluation cohort is currently established.
- No experiment, fitting, retuning, protected access or methodology adoption is authorized.
- Official project status remains HOLD.

**RES recommendation:** Do not prepare an execution approval or launch an EXP-03b replay until a non-protected, independently sourced cohort and its frozen-input compatibility are established through approved metadata and separate governance authorization.
