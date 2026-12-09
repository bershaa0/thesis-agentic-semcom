# PLNR — Alternative B1 independent-cohort value assessment

**Date:** 2026-12-09  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Planning branch:** `exploration/alt-b1-closed-loop-plan`  
**Base HEAD:** `0a5f7874f183d6e543f6e254c77b145e9e36a7da`  
**Assessment:** Read-only; no experiment, fitting, payload access, implementation change, methodology adoption or status change.  
**Recommendation: NO-GO FOR NOW for adding an independent cohort to the current MSc work. Complete the original FD001 thesis scope first; retain Alternative B1 findings as explicitly exploratory development evidence. Reconsider cross-subset validation as a separately scoped follow-on or publication study.**

## 1. Executive recommendation

The Alternative B1 results are scientifically interesting, but they do not yet justify adding the time and complexity of a new cohort to the current MSc thesis.

- The closed-loop results are technically accepted and scientifically reconstructed for the TUNE20 development cohort.
- EXP-03b gives a modest weighted-loss/byte improvement, but it does **not** improve the proposal's primary timely-warning count, is better in only three of five folds, and is worse at rates 160 and 320.
- EXP-02 and EXP-03c have much larger weighted-loss reductions, but this is accompanied by 217 additional premature warnings and a striking rate-80 behavior: all 200 observations are premature, with mean communication expenditure of 24 bytes. The project has not measured the operational cost of this alarm burden.
- The original MSc proposal is explicitly FD001-scoped and lists other C-MAPSS subsets as out of scope. A cross-subset study would strengthen robustness claims, but is not required by the proposal's stated scope.
- FD002/FD003/FD004 files exist on the host, but no approved project cohort role, independence record, candidate-specific frozen predictor/risk stream/family/reference artifacts or compatible end-to-end loader exists. This is not a ready-to-run extension.

The most efficient scientifically defensible path is therefore **Option 2: complete the existing FD001 thesis first**, subject to the researcher/supervisor's normal academic requirements and a separate decision resolving the project's current official HOLD. Report EXP-00–EXP-03c as exploratory development-only results, do not adopt a replacement for B1, and make no unseen-engine or cross-dataset generalization claim.

This is not a recommendation to abandon independent evaluation permanently. It is a recommendation not to let an unapproved, technically non-ready cross-subset extension delay the MSc.

## 2. Evidence reviewed and verification strength

| Evidence | Exact identity | What it establishes / limitation |
|---|---|---|
| Original proposal | `proposal/proposal.md`, blob `7900afb93649e53265b4653a47833f0294e9e750`, main | Original RQs, FD001 scope, metrics and out-of-scope declaration. |
| Screening source recovery | `0a5f7874f183d6e543f6e254c77b145e9e36a7da` reconciliation; source-recovery report blob `89fde8303f54bfd02225bd9617f8105b1f8e55e5` | Exact predicates and researcher-supplied screening command/result copies; ten fold seal/family input hashes matched. Historical original script path/commit/first execution transcript remain unavailable; RES did not rerun or independently recreate the screening calculation. |
| CDX implementation/publication | `88502c8456a531fa7c51033d8d59f40227e2af69` / `1d0a169992d617c5b2223aa60941660296c7741c` | Eligibility-only adapter over accepted S2 replay; no predictor or estimator refit. |
| Actual closed-loop run | Job `job_11e33f6aeb76`; study `empirical-s2-20261207-68d7372`; role `tune` | Five folds, seven arms, 4,200 engine records, 4,200 traces, 210 summaries. |
| ENG terminal acceptance | `8d5f13a2cebbd6d35de526a932bbc2591310e5c4`, report blob `3ee4a2e55e903d3c235143b0ae83301599f27f2b` | PASS: 4/4 output hashes, 40/40 input hashes, all 4,200 records and 210 summaries independently reconstructed, no fitting/path violations, one launch/no retry. |
| RES terminal scientific review | `91963e79799c3b751d93b7bffc8687a47f2cb246`, report blob `297eefa1d01e8c37f3294a5287e9b6b90ae233a8` | Descriptive development-only interpretation, fold/profile/rate and engine-level analysis; no method adopted. |
| ENG cohort readiness | `65ef4814271055b32d6a7ea1ed95cf4653d88d21`, report blob `a1397722bb2b47acade6799dba5c9558a797f922` | BLOCKED: no approved independent cohort or compatible candidate-specific artifacts. |
| RES cohort readiness | `d74848fbdac3b8ce453ee0bae95071bde435eef6`, report blob `2ca50a5b83efda268da7b73d3d1f68644a385a8a` | BLOCKED: no scientifically admissible independent cohort established. |
| Accepted S2 role/settings source | `b91283177a188a1e12e5006ca2a3eab635f8695b`, `src/thesis_lab/s2_scope.py`, blob `10bf011a33f7c2c59cf38eab15bea1b75e4bc838`; RES contract `93d557feee7030af8004ab01f3ede606e14b0e82); tuning addendum `d96a3e26e7ad6638e3933ecff6f291201901fef1` | Frozen role split, settings identity and warning-loss profiles. |

### Verification qualification

The closed-loop outputs have strong independent technical and scientific acceptance. The exact retained output identities are:

- `manifest.json`: `d14576722b525de3e14c194eed74b32778900fccfb1e23e3d8c0f0afbbdda8b0`
- `engines.jsonl`: `70f0b41eb14728c94419c360e6deb599f7d227a98a371a83021b192b2a01bd0f`
- `traces.jsonl`: `6ecb77dea2807af08b65e9247ef61b54f4a357b47f66eb9bfd013bb7bd1b61ed`
- `summaries.jsonl`: `ebd197d77cb747e83d7997416e64984b1d9328a3692a1c51279f6514aa401578`

The run is TUNE20 development evidence: the same TUNE20 cohort was used for threshold selection. The 600 records per arm are 100 fold-specific engines observed under six repeated profile/rate configurations, not 600 independent engines. Five folds are not five independent external replications.

The screening summary is less strongly authenticated than the closed-loop result. PLNR recorded researcher-supplied command-copy SHA `4dbab8fd37a7dcad0c5640bd2004461e44a7af0a80bd8dd6a628edc681084ad6`, output-copy SHA `3efb7bb7e0513fbba7ad64eb094868556bed18f3b39b94f630d6d2a9d4495dde`, and canonical parsed-result SHA `c222e9cd2d75bc02e61d9157e8e8e8fd0784f8f18f19d4a4b90ac6afeb301fdf`. All ten referenced fold seal/family file hashes matched. However, the command's historical original Git path/commit and first execution transcript are unknown, and RES did not rerun or independently recreate the 4,498-contrast calculation. Treat screening figures as corroborated researcher-supplied development evidence with this provenance limitation—not as a fresh independent computation.

The connected SentinelX host was offline during this PLNR assessment, so I did not freshly reread the 663 MB trace file or rehash the host outputs. I rely on the exact committed ENG/RES terminal acceptance and its independently reconstructed hashes/results; no new host or empirical operation was attempted.

## 3. What the empirical results actually show

### 3.1 Screening evidence — eligibility, not performance

The supplied screening result reports 4,498 supported contrasts across five folds (940, 870, 895, 854 and 939), with a common minimum support of five distinct engines.

| Method | Eligible | Rate | Mean eligible-contrast difference | Max observed W | Eligible contrasts with ≥1 harmed engine |
|---|---:|---:|---:|---:|---:|
| Original B1 / EXP-00 | 0 | 0.00% | — | — | 0 |
| EXP-01 | 60 | 1.33% | -0.076007 | 0 | 0/60 |
| EXP-02 | 854 | 18.99% | -1.338671 | 2.00 | 794/854 (92.97%) |
| EXP-03a | 78 | 1.73% | -0.313584 | 0.20 | 18/78 (23.08%) |
| EXP-03b | 112 | 2.49% | -1.002868 | 0.50 | 52/112 (46.43%) |
| EXP-03c | 844 | 18.76% | -1.353940 | 1.00 | 784/844 (92.89%) |

The exact predicates are `EXP-00: W<0`; `EXP-01: mean<0 and W≤0`; `EXP-02: mean<0`; and `EXP-03a/b/c: mean<0 and W≤0.25/0.50/1.00`. EXP-02 is **not** a separate ELM objective; its executable rule is mean-only improvement plus the shared five-engine support floor.

This evidence shows that the strict B1 veto is highly conservative and that relaxing it yields more eligible contrasts. It does not show runtime warning benefit, byte savings or acceptable operational harm. The 4,498 contrasts are structured, overlapping development evidence, not independent population samples. A negative mean does not limit how many engines can be harmed.

### 3.2 Closed-loop results — stronger evidence, but still development-only

| Arm | Mean warning loss | Mean application bytes | Timely | Premature | Late | Missed |
|---|---:|---:|---:|---:|---:|---:|
| Fixed-age | 0.9033 | 407.68 | 435 | 58 | 35 | 72 |
| Original B1 / EXP-00 | 0.9033 | 407.68 | 435 | 58 | 35 | 72 |
| EXP-01 | 0.9533 | 403.84 | 429 | 58 | 37 | 76 |
| EXP-02 | 0.5350 | 334.68 | 310 | 275 | 9 | 6 |
| EXP-03a | 0.9117 | 400.12 | 432 | 61 | 36 | 71 |
| EXP-03b | 0.8267 | 399.29 | 433 | 72 | 34 | 61 |
| EXP-03c | 0.5250 | 335.16 | 312 | 275 | 8 | 5 |

Each arm has 600 paired engine-configuration observations. Lower loss and bytes are better, but the proposal's primary outcome is the proportion of engines receiving a timely warning. Timely counts are therefore essential, not a secondary detail.

| Candidate | Mean loss change vs B1 | Mean byte change vs B1 | Timely-warning change | Paired observations better / same / worse | Engines with ≥1 worsened configuration |
|---|---:|---:|---:|---:|---:|
| EXP-01 | +5.5% worse | -0.94% | -6 | 1 / 592 / 7 | 4/100 |
| EXP-02 | -40.8% | -17.90% | -125 | 99 / 363 / 138 | 69/100 |
| EXP-03a | +0.9% worse | -1.86% | -3 | 4 / 589 / 7 | 6/100 |
| EXP-03b | -8.5% | -2.06% | -2 | 16 / 566 / 18 | 14/100 |
| EXP-03c | -41.9% | -17.79% | -123 | 99 / 365 / 136 | 68/100 |

B1's 435/600 timely warnings are 72.5%. EXP-03b has 433/600 (72.17%); EXP-02 has 310/600 (51.67%); EXP-03c has 312/600 (52.0%). **No alternative improves the proposal's primary timely-warning count in this replay.** EXP-03b's benefit is a reduction in the approved weighted loss and bytes, not an increase in timely warnings.

### 3.3 Candidate comparison and ranking

- **EXP-03b is the best-balanced candidate, not the strongest raw performer.** It lowers mean loss 8.5% and bytes 2.1%, adds 14 premature warnings and reduces missed warnings by 11. It is better than B1 in three folds and worse in two. At rates 160 and 320 its aggregate warning loss is slightly worse. The screening cap (W≤0.5) is not a closed-loop harm guarantee: the realized worst paired configuration deterioration is +8; 14/100 engines have at least one worsened configuration and 12/100 are net-worsened after aggregating six configurations.
- **EXP-03c is the strongest weighted-loss result.** It has the lowest mean loss (0.525) and approximately 17.8% fewer bytes, but its 275 premature warnings include all 200 rate-80 observations. It affects 68/100 engines with at least one worsened configuration and has 48/100 net-worsened engines. Its screening cap is more defensible than EXP-02's unbounded mean-only rule, but (W≤1) is not a safety certification.
- **EXP-02 is not preferable to EXP-03c on the observed trade-off.** It has marginally fewer bytes (334.68 vs 335.16) but slightly worse mean loss (0.535 vs 0.525), two fewer timely warnings, one more late and one more missed outcome, and no finite worst-engine screening cap. EXP-03c is the more defensible high-gain boundary comparator.
- **EXP-01 and EXP-03a do not justify an independent run on current evidence.** Their closed-loop mean loss is slightly worse than B1 and their timely-warning counts are lower.

The reason EXP-03b was previously prioritized is understandable: its premature-warning increase and engine-harm incidence are much smaller than EXP-02/03c. But that is a risk-balancing judgment, not proof that EXP-03b is best for the thesis. The original primary metric does not improve, and the weighted-loss/byte gain is modest. If a future independent evaluation is separately funded, EXP-03b is the conservative primary candidate and EXP-03c a useful high-gain boundary comparator; EXP-02 adds little beyond EXP-03c and carries an unbounded screening harm rule.

### 3.4 Why the weighted-loss gains may not equal practical gains

The approved loss profiles, in premature/timely/late/missed order, are A=(1,0,2,4) and B=(1,0,4,8). They are simulated decision-cost profiles, not costs elicited from operators or measured maintenance outcomes. A missed warning therefore costs four or eight times a premature warning. The large EXP-02/03c reductions result partly from replacing missed/late outcomes with premature warnings. The study does not measure inspection cost, alarm fatigue, unnecessary maintenance, or the operational value of a 200/200 premature-warning pattern at rate 80.

Thus the weighted-loss reduction is real under the frozen mathematical objective, but practical desirability is unresolved. The result should not be presented as a 41% real-world maintenance improvement.

## 4. Does another dataset materially strengthen the thesis?

### 4.1 Original proposal and research questions

The original proposal (`proposal/proposal.md`) defines the main question as: **when does it pay for a remote monitor to ask an engine for fresh information before issuing a degradation warning?** It holds the predictor fixed so differences are attributable to communication policy.

Its supporting questions are:
- RQ1: timely-warning performance available from simple senders (periodic, one-way event reporting, edge-issued alarm).
- RQ2: whether decision-aware requests outperform fixed-age requests at equal byte cost.
- RQ3: whether dialogue helps when the monitor has a different warning-urgency objective.
- RQ4: what fraction of requests actually change the monitor's immediate decision.

The proposal's primary metric is the proportion of engines warned in time at each byte allowance, with premature, late and missed counts alongside; it also requires paired engine-level uncertainty and request-decision diagnostics. It explicitly states the scope is **FD001** and lists **other C-MAPSS subsets as out of scope**.

Alternative B1 is a secondary investigation into the eligibility/veto rule for a learned decision-aware policy. It does not replace the original policy-baseline suite and, in the current replay, B1 and fixed-age have identical action/outcome/byte traces. The alternatives reduce weighted loss but none increases timely-warning count. These results can be reported honestly as an exploratory extension and a useful negative/qualified result; they do not by themselves answer all four original RQs.

**MSc completion:** Based on the submitted proposal, a second C-MAPSS subset is not a stated requirement. A rigorous FD001 thesis can be completed without adding FD002/003/004 if the final claims remain scoped to FD001, the approved FD001 protocol/results are fully reported, limitations are explicit, and the supervisor/programme confirms that no additional dataset requirement applies. The current official repository status is nevertheless HOLD; this assessment does not clear that governance state or authorize resuming a cancelled freeze/PREREG/Phase 3B path.

**Journal/publication ambition:** A second cohort could strengthen a robustness or cross-subset claim. FD002/003/004 are still subsets of the same NASA C-MAPSS benchmark, not a truly independent data source or real-world fleet. A genuinely external dataset would provide stronger external validity but require substantially more domain adaptation and interface work. Do not claim cross-domain generalization from a second C-MAPSS subset alone.

## 5. Independent dataset feasibility

ENG observed the following training-subset directory entries by name/type/size only; it did not read or hash payload contents:

| Candidate | File size | Documented trajectories | Conditions | Fault modes | Main compatibility concern |
|---|---:|---:|---:|---:|---|
| FD002 | 9,082,480 bytes | 260 | 6 | 1 | Same one fault mode as FD001, but six operating conditions; predictor/risk calibration transfer unproven. |
| FD003 | 4,213,862 bytes | 100 | 1 | 2 | Same one operating condition and trajectory count as FD001, but a second fault mode; predictor transfer unproven. |
| FD004 | 10,350,705 bytes | 248 | 6 | 2 | Differs in both operating-condition and fault-mode complexity; highest expected compatibility burden. |

For all three, project study ID, approved fold/membership plan, role assignment, full prior-use provenance, explicit non-protected classification and researcher approval are **not established**. File presence and public benchmark status do not grant project authority.

Existing S2 roles are TUNE (threshold selection), PRED (predictor fitting/OOF construction), and protected SHIFT/TEST. TUNE is selection-conditioned; PRED is predictor-development data and is not an untouched evaluation cohort for the fitted pipeline; SHIFT/TEST remain unavailable. No relabelling is permissible.

No candidate-specific frozen predictor transfer record, risk streams/endpoints, estimator families, reference plans, threshold bindings or cohort-aware loader/runner were found. Existing TUNE20 families are tied to TUNE membership and cannot simply be relabelled for different engines/domains. The accepted CDX policy logic may be reusable after compatible cohort-specific inputs exist, but its end-to-end loader/runner is hard-bound to S2-TUNE/TUNE20 and cannot be reused unchanged.

If a candidate were later considered, FD003 is closest to FD001 on operating-condition count, while FD002 preserves the single fault-mode count but introduces six operating conditions. Neither is an obvious drop-in. FD004 changes both. This assessment does not select one.

## 6. Minimum work and realistic time estimate

The following are PLNR planning estimates, not measured execution durations. They assume one C-MAPSS subset, existing local file availability, timely researcher/supervisor approval, and no protected-data access.

| Workstream | Minimum realistic work | Can existing evidence be reused? |
|---|---|---|
| Governance and provenance | 2–5 working days if approval is straightforward; otherwise an unbounded external critical path | Reuse current custody/role schemas, but create a new approved cohort identity, membership/provenance and protection decision. |
| Scientific compatibility | 2–4 days | Reuse frozen loss definitions, warning window, candidate predicates and reporting hierarchy; define an engine-level calibration/evaluation separation before outcomes. |
| Predictor compatibility/risk streams | 3–7 days if the FD001 predictor transfers unchanged and only inference/stream creation is needed; 2–4 weeks if retraining/calibration/domain adaptation is necessary | Predictor code may be reusable; no candidate-specific model/risk-stream identity is currently accepted. Do not assume the FD001 predictor transfers. |
| Estimator/reference/policy artifacts | 4–8 days after a valid development/calibration split is fixed | Reuse algorithms and serialization validators; regenerate cohort-specific families, support, references and threshold bindings. Existing TUNE20 artifacts are not compatible by identity. |
| Technical replay preparation | 3–5 days | Reuse decision/policy logic and byte-accounting code; create/review cohort-aware input role, loader, allowlist, inventory and tests. |
| Evaluation and reporting | 1–2 days once all gates pass | Reuse deterministic runner/report schema, but new risk streams and cohort inventory change the run. |
| Independent ENG acceptance | 2–3 days | Reuse unchanged acceptance evidence; verify new inputs, code, output hashes and reconstructed results. |
| Independent RES acceptance | 2–3 days | Reuse the frozen scientific contract; assess the new cohort, paired analysis and scope-specific conclusions. |

**Overall estimate:** approximately **3–6 weeks** after a dataset and role are approved if the frozen predictor is transferable; **6–10+ weeks** if predictor retraining/calibration or substantial interface redesign is required. Approval waiting time and thesis writing are excluded. These ranges are deliberately broad because no compatible cohort artifacts or measured new-cohort runtime exist.

A genuinely external dataset from a different source would likely require more extensive sensor/schema mapping, predictor redevelopment and new scientific validation; it is not covered by the estimate above.

## 7. Three strategic options

| Option | Scientific value | Time/risk | PLNR assessment |
|---|---|---|---|
| **1. Independent evaluation now** | Adds cross-subset robustness evidence if the cohort and frozen pipeline are genuinely independent. | Highest near-term cost; no approved cohort, no compatible artifacts, possible predictor adaptation. | **Do not start now.** Current evidence does not justify the scope expansion before MSc completion. |
| **2. Complete existing thesis first** | Answers the proposal within its stated FD001 scope; EXP results remain transparent exploratory evidence. | Lowest additional engineering cost; requires careful limitation language and normal thesis completion work. | **Recommended.** Do not claim independent validation or adopt an alternative. |
| **3. Limited intermediate approach** | Determines whether a low-cost route exists before committing to a new experiment. | This has already been completed through the ENG/RES cohort-readiness reviews and this PLNR value assessment. | **Closed for now.** No additional general investigation cycle is warranted without new approved cohort evidence. |

## 8. Decision framework

| Dimension | Assessment |
|---|---|
| Scientific contribution of another C-MAPSS subset | **Medium** — useful cross-subset robustness, but not a new data source. |
| Practical performance improvement established | **Low / uncertain** — EXP-03b's timely-warning count does not improve; high-gain arms create a major premature-warning burden. |
| Evidence robustness | **Medium within TUNE20; low for generalization** — strong technical reconstruction, selection-conditioned cohort, correlated repeated observations and screening provenance limitation. |
| Generalization importance | **Medium–High** for stronger publication claims; not required by the stated FD001 proposal. |
| Dataset availability | **Files present; project authorization and admissible cohort status unconfirmed.** |
| Technical feasibility | **Low–Medium** — policy logic reusable, but cohort-specific predictor/risk/family/reference and loader bindings are absent. |
| Additional engineering effort | **3–6 weeks best realistic case; 6–10+ weeks if predictor adaptation is required.** |
| MSc completion impact | **Negative if pursued now** due to delay and scope expansion; neutral if deferred. |
| Publication value | **Medium** for another C-MAPSS subset; stronger only with a genuinely external dataset and appropriate transfer protocol. |

No numerical probability or weighted score is assigned: the available evidence does not support one, and operational costs for premature warnings have not been measured.

## 9. Explicit answers and final decision

1. **Are the EXP results genuinely promising?** Yes as development evidence that the strict B1 veto is conservative and alternative eligibility changes closed-loop behavior. The strongest aggregate weighted-loss gains are not unqualified operational improvements.
2. **Is EXP-03b strong enough to justify another dataset now?** No. Its 8.5% loss and 2.1% byte improvements are modest, timely warnings fall by two, and performance is mixed across folds/rates.
3. **Would EXP-02 or EXP-03c be more valuable?** They are stronger on weighted loss and bytes. EXP-03c is the more defensible of the two because it has a finite screening cap and slightly better observed loss/outcomes than EXP-02, but both produce 200/200 premature warnings at rate 80. Neither is ready for adoption.
4. **How much scientific value would an independent cohort add?** Moderate cross-subset robustness value, provided predictor/estimator construction is separated from the evaluation cohort. It would not automatically establish real-world generalization.
5. **Is it necessary before MSc completion?** Not according to the original FD001-scoped proposal. Formal programme/supervisor requirements remain to be confirmed.
6. **Can the thesis continue without it?** Yes, academically within the original scope, with claims restricted to FD001 and exploratory TUNE20 findings clearly labelled. Official project progression remains HOLD until the researcher resolves the separate governance/status decision.
7. **Minimum work if proceeding later?** Approve one cohort and engine-level role/split; prove predictor transfer or develop it using separate calibration data; generate new risk streams; create compatible estimator/reference/threshold artifacts without evaluation leakage; review a cohort-aware loader; then run one frozen paired evaluation and obtain ENG/RES acceptance.
8. **What is best for efficient, defensible MSc completion?** Finish the original FD001 study and thesis first. Preserve EXP-03b as exploratory evidence; do not expand the dataset or adopt B1 alternatives now. Revisit cross-subset evaluation only if the supervisor requires it or as a separately funded publication extension.

### Final PLNR recommendation

**NO-GO FOR NOW — do not add FD002, FD003 or FD004 to the current MSc execution roadmap.** The additional cohort is not necessary under the original proposal, the most balanced candidate has only a modest and non-uniform development benefit, and the high-gain candidates expose unresolved warning-burden trade-offs. The expected engineering/governance effort is disproportionate to the current thesis value.

This is a prioritization recommendation, not a finding that independent validation has no scientific value. A future researcher decision may reopen the path after a specific cohort, provenance, governance and frozen-input compatibility are established.

### Remaining researcher decisions

1. Confirm with the supervisor/programme whether the original FD001-only scope is sufficient for MSc submission.
2. Decide whether to proceed with thesis completion under the existing FD001 scope, keeping EXP results explicitly exploratory.
3. If a journal-oriented cross-subset study is desired later, identify one candidate dataset and request a separate governance/compatibility assessment. This report does not authorize dataset payload access, role assignment, fitting or execution.
4. Resolve the existing official HOLD/cancelled-freeze disposition separately; this assessment does not change project status.

## 10. Non-authorization and stop

This report is read-only. No experiment, payload access, dataset download, source/configuration change, fitting, methodology adoption, PREREG lock, protected access, Phase 3B or official project status change occurred. Existing evidence is preserved.

**PLNR STOP after verified publication.**
