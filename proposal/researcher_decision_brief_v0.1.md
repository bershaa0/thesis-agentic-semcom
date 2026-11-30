# [RES] Researcher Decision Brief — Agent Decision Models v0.1

**Date:** 2026-11-30  
**Purpose:** Prepare explicit researcher decisions on proposed D-005 through D-015  
**Specification:** \`proposal/agent_decision_models_v0.2.1.md\`  
**ENG empirical audit:** \`handoffs/ENG_FD001_feasibility_preflight.md\` on branch \`eng/fd001-empirical-preflight\`  
**Historical baseline:** \`proposal/agent_decision_models_v0.2.md\` (preserved unchanged)  
**Status:** FOR RESEARCHER REVIEW — NO DECISIONS APPROVED BY RES

---

## 1. Executive summary

ENG has verified the actual FD001 files and reproduced the existing outer split. The training file contains **100 unique engines and 20,631 observations**, parses as 20,631 × 26 numeric values, and passes the reported integrity checks. The existing seed-42, five-fold split gives each fold:

\[
|D_{test}|=20,\quad |D_{tune}|=20,\quad
|D_{pred}|+|D_{shift}|=60.
\]

The raw-data and split-integrity questions are therefore resolved. The policy-dependent questions are not. The predictor, OOF streams and replay pipeline are still placeholders; state/action bins, reference-policy thresholds, support requirements and acceptance tolerances are not locked. Consequently, the audit does **not** report empirical action support, \(|\mathcal J|\), joint occupancy, backoff/fallback rates, four-outcome validation scores or bootstrap-gate precision. These quantities are unknown/not yet generated, not zero.

**Decisions requiring researcher attention:**

- D-005–D-012: approve, reject or amend the proposed operational/statistical conventions.
- D-013: retain only as a conditional, unapproved contingency; invoking it affects a frozen choice.
- D-014: decide the principle of independent \(D_{shift}\) validation and later approve a defensible \(D_{pred}/D_{shift}\) allocation. No numeric allocation is recommended here.
- D-015: decide whether to adopt reference-action-stratified simultaneous inference.

RES recommends accepting D-005–D-012 and D-015 in principle, subject to the numerical/protocol preregistration below; approving the principle of D-014 while deferring its numerical allocation; and keeping D-013 dormant unless the independent validation gate fails and the researcher separately authorises the frozen-choice change. These are recommendations only.

## 2. Verified empirical facts and limits

The ENG audit confirms:

- \`train_FD001.txt\`: 20,631 rows, 26 numeric columns, 100 engines, no reported missing/non-finite values, duplicate engine-cycle keys, duplicate full rows, cycle gaps or engines failing to start at cycle 1.
- The five outer folds reproduce the repository's seed-42 split. Each engine is assigned to an outer-test fold once.
- The residual 60-engine pool has the following row totals by fold: 12,475; 12,631; 11,761; 12,271; and 12,129. These row totals are descriptive only; engines, not cycles, are the independent units.
- The binary predictor target \(R\leq30\) is available offline: 3,100 positive-target rows and 17,531 negative-target rows. This is target-label support, not action/state support or calibration evidence.

The audit explicitly cannot calculate action support or policy-dependent gates without the approved role allocation, predictor and OOF risk streams, frozen state/action grid, reference policy, feasible-action signatures, \(n_{\min}\), and replay outputs. It also finds that the positive-weight engine-cluster bootstrap is computationally feasible in principle, but its inferential adequacy is not established.

Source: [ENG FD001 empirical feasibility preflight](https://github.com/bershaa0/thesis-agentic-semcom/blob/eng/fd001-empirical-preflight/handoffs/ENG_FD001_feasibility_preflight.md).

---

## 3. Decisions D-005 through D-012

All eight are proposals in v0.2.1. None is in the current decision log. The positions below are RES recommendations, not approvals.

### D-005 — Primary objective

**What is being decided.** Minimise expected four-outcome warning loss subject to one shared token-bucket rate/burst constraint. Do not add a separate byte-price term to the primary objective.

**Why it matters.** The budget is already represented by the monitor's balance, action feasibility and future communication opportunities. Adding a separate byte price risks counting communication cost twice and makes results depend on an arbitrary exchange rate between warning loss and bytes. Communication remains an important measured outcome, but is not a second scalar penalty in this proposed primary objective.

**RES recommendation.** Accept the constrained objective, provided the research question is explicitly framed as minimising warning loss under a declared communication envelope. Report actual bytes and budget use as secondary outcomes. If the intended scientific question instead requires an unconstrained warning-loss/byte-efficiency trade-off, that is a different objective and should be decided before preregistration—not introduced through an uncalibrated byte-price coefficient.

**If approved / rejected.** Approval makes the token bucket the communication constraint and removes the separate byte-price term. Rejection requires the researcher to specify and justify a scalarisation or alternative constrained objective before implementation; the provisional scalarised expression in the earlier architecture document must not silently override the decision.

**Numerical parameters still required.** Four-outcome loss weights and normalisation for profiles A and B; positive missed-warning penalty; warning-threshold convention; token refill rate and burst cap; packet costs. No separate byte-price coefficient is required if D-005 is approved.

### D-006 — Decision-value estimator

**What is being decided.** Estimate four-outcome distributions for WARN, WAIT and REQUEST under the fixed-age continuation. Generate REQUEST training targets and deploy REQUEST using the same fixed post-reply rule. Use monitor-observable semantic states and development-engine counterfactual replay only.

**Why it matters.** The estimator must value actions under the same continuation and post-reply semantics that deployment uses. Otherwise, estimated action values and actual policy execution would target different procedures. Keeping future RUL, failure time and future sensor values out of runtime state prevents information leakage.

**RES recommendation.** Accept. It provides a coherent, deployable one-step improvement rule relative to the fixed-age continuation. Describe it as repeated one-step improvement, not globally optimal POMDP control.

**If approved / rejected.** Approval fixes the branch-estimand and training/deployment consistency. Rejection requires a replacement definition of the action-value target, continuation and post-request behaviour; the current estimator cannot be implemented unambiguously.

**Numerical parameters still required.** Four-class loss weights; fixed-age warning and request-age thresholds; post-reply warning rule; state bins and support settings; branch construction details; estimator/tuning settings where applicable.

### D-007 — Redundant request rule

**What is being decided.** Mask REQUEST if a current-cycle sender push has already delivered the current risk value \(p_t\).

**Why it matters.** A request immediately after receipt of the same current-cycle information is redundant. Allowing it would spend request/reply bytes without adding a new information state and would distort request-value estimates.

**RES recommendation.** Accept. It is a clear event-level redundancy rule.

**If approved / rejected.** Approval prevents duplicate same-cycle communication and fixes a deterministic action mask. Rejection permits redundant requests and requires a defensible alternative definition of what new information the request obtains.

**Numerical parameters still required.** No scientific threshold is needed. The exact event order and the definition of a successful current-cycle push must be specified and tested.

### D-008 — Sender reference and estimand

**What is being decided.** A successful reply resets the sender's last-semantic-delivery reference. The comparison between fixed-age and decision-aware policies estimates the total interactive-system effect; changes in sender pushes are reported as mediators.

**Why it matters.** A reply is a successful delivery of fresh semantic information. Failing to reset the reference would cause the sender to behave as though that information had not arrived. Treating sender-push changes as mediators preserves the total policy effect rather than conditioning them away.

**RES recommendation.** Accept, provided the thesis clearly distinguishes the total interactive-system effect from the descriptive mediator analysis.

**If approved / rejected.** Approval makes reply-triggered sender-state reset explicit and includes induced push changes in the total policy effect. Rejection requires another reset convention and a revised estimand; it may change push frequency and byte use.

**Numerical parameters still required.** Edge-sender trigger parameters, any smoothing/bootstrap settings, and exact reset/event semantics. The event semantics themselves must be locked even where no numerical value is involved.

### D-009 — Alarm boundary

**What is being decided.** Send alarms to a common logical warning sink and include alarm bytes exactly once in the system-wide application-byte budget.

**Why it matters.** If alarm delivery is excluded or counted differently between policies, communication comparisons become inconsistent. A common sink also makes first-warning delivery observable under one rule.

**RES recommendation.** Accept. It provides a consistent accounting boundary across all policies.

**If approved / rejected.** Approval includes alarm delivery in the same budget and ledger while keeping the sink logical rather than modelling an unrequested physical network. Rejection requires an alternative common alarm boundary and an explicit explanation of which communication costs are excluded.

**Numerical parameters still required.** Alarm packet schema and actual serialized application-byte cost; sink/delivery success convention. The alarm cost must be counted once.

### D-010 — Token-bucket semantics

**What is being decided.** Interpret the nominal allowance \(G\) as a refill rate in bytes per 100 observed cycles, use burst cap \(K\), initialise every engine with a full bucket, and accrue fractional refill exactly.

**Why it matters.** A token bucket is a rate-plus-burst envelope, not a strict maximum of \(G\) bytes in every rolling 100-cycle window. A full initial bucket avoids an artificial startup disadvantage; exact fractional accrual avoids cumulative rounding bias.

**RES recommendation.** Accept if the intended constraint is a long-run communication rate with a burst allowance. The thesis must not describe it as a strict rolling-window cap. If a strict rolling 100-cycle cap is the intended research constraint, reject D-010 and redesign the budget mechanism before implementation.

**If approved / rejected.** Approval fixes the refill, cap, initial balance and per-engine reset semantics. Rejection requires a different budget mechanism and changes the simulation contract.

**Numerical parameters still required.** Allowance grid \(G\), burst cap \(K\), packet costs \(c_U,c_Q,c_R,c_A,c_C\), and verification that \(K\) can fund each enabled packet/atomic request-reply transaction. Exact fixed-point/rational accrual convention must be recorded.

### D-011 — Pending push

**What is being decided.** Coalesce repeated sender triggers into one pending push. A successful push or reply clears the pending flag. When a pending push becomes affordable, send the latest current risk value.

**Why it matters.** Coalescing avoids an unbounded queue of stale updates when the budget is exhausted. Sending the latest value preserves semantic freshness. Clearing after a successful reply prevents a redundant queued push after the monitor has just received current information.

**RES recommendation.** Accept. It is a deterministic and interpretable sender-side queue rule.

**If approved / rejected.** Approval fixes pending-trigger semantics and prevents stale-update backlogs. Rejection requires a specified queue discipline (for example, FIFO or latest-value replacement) and a new account of its byte and latency consequences.

**Numerical parameters still required.** Edge trigger thresholds/settings, pending-state transition conditions, event ordering and the exact definition of “latest current risk” when the push is committed.

### D-012 — Profiles and deterministic ties

**What is being decided.** Evaluate both urgency profiles on every held-out engine as paired replays and use a preregistered deterministic tie rule.

**Why it matters.** Paired evaluation controls for engine-level difficulty when comparing profiles. A deterministic tie rule ensures identical results are reproducible and prevents arbitrary action choice when estimated values are numerically equal.

**RES recommendation.** Accept. Both profiles should be evaluated on the same engine cohort and under the same predictor/packet/budget conventions.

**If approved / rejected.** Approval supports paired profile contrasts and reproducible action selection. Rejection risks confounding profile differences with different engine samples or making tie outcomes implementation-dependent.

**Numerical parameters still required.** Profile A/B loss weights and settings; numerical tie tolerance; action priority order; paired held-out reporting convention.

---

## 4. D-013 — Conditional predictor/value split fallback

**What is being decided.** If the independent predictor/state-shift validation gate fails, the researcher may consider a separate engine-disjoint predictor-fit/value-estimator-fit arrangement, with the resulting reduction in predictor-training engines documented.

**Why it matters.** It is a possible response to a failed predictor/state-shift validation design, but it changes which engines train the predictor and which engines support the value estimator. That changes the fitted predictor artifact and the statistical estimand's data flow.

**RES recommendation.** Keep D-013 dormant, conditional and unapproved. Do not select it pre-emptively and do not treat it as an automatic remedy for an inconclusive gate. First report the actual gate failure and its cause; then seek a separate explicit researcher decision.

**Frozen-choice impact.** **FROZEN CHOICE AFFECTED.** Invoking D-013 changes predictor fitting-engine allocation and the fitted predictor artifact. It therefore requires explicit researcher approval before the split or predictor is changed. It must not be activated by ENG or CDX alone.

**If approved / rejected.** Approval authorises a separately specified fallback design and requires new exact engine roles, predictor training counts, OOF mapping and validation plan. Rejection leaves the primary D-014 design in place; if its gate fails or is inconclusive, learned deviations do not proceed to \(D_{test}\). The fixed-age reference policy remains the safe fallback within the approved primary procedure.

**Numerical parameters still required.** Exact predictor-fit/value-estimator-fit engine allocation, OOF fold count/training sizes, support minimums and any revised validation requirements. None is selected now.

---

## 5. D-014 — Independent \(D_{shift}\) partition and allocation decision

### 5.1 What is being decided

Approve or reject the principle that, within each existing outer fold, the 60-engine residual pool is divided into two mutually exclusive roles:

- \(D_{pred}\): fit the fold's frozen predictor and generate engine-level OOF predictions/branch targets for value-estimator training.
- \(D_{shift}\): independent, one-time validation of predictor-output/state-occupancy shift and four-outcome value-estimator performance.

The existing roles remain \(D_{test}=20\) and \(D_{tune}=20\) engines per fold. The allocation must satisfy:

\[
|D_{pred}|+|D_{shift}|=60,\qquad
|D_{pred}|\geq1,\quad |D_{shift}|\geq1.
\]

The non-empty arithmetic bounds are not scientifically adequate minimums. No numeric allocation is proposed here.

### 5.2 Why the allocation matters

The two roles serve different statistical purposes and cannot substitute for each other:

- More \(D_{pred}\) engines improve the data available to fit \(f^{full}\), the inner OOF predictors and the four-outcome value estimator. More engines can improve predictor stability and the chance that state/action comparisons have support.
- More \(D_{shift}\) engines improve the independent validation sample. They can reduce uncertainty in occupancy distances, Brier differences, calibration summaries and fallback-rate estimates, and improve the chance that the simultaneous validation gate is informative rather than underpowered.
- Fewer engines in either role weaken that role. The trade-off is not resolved by the number of cycle rows: engines are the independent clusters.

If \(K_{inner}\) inner OOF folds are used with approximately balanced engine groups, each OOF predictor is trained on roughly:

\[
|D_{pred}|\left(1-\frac{1}{K_{inner}}\right)
\]

engines (the exact count depends on the deterministic fold assignment). The full predictor uses all \(D_{pred}\) engines. Therefore, a small \(D_{pred}\) reduces both the full predictor training sample and the still-smaller OOF training samples. The chosen \(p^{cf}\) mapping on \(D_{shift}\) must follow the same training-size convention as the OOF models.

Conversely, the simultaneous \(D_{shift}\) gate covers several metrics and policy/profile streams at once. A larger metric family and max-statistic correction can make the acceptance bounds wider. A small \(D_{shift}\) can therefore produce an inconclusive gate even if point estimates appear favourable.

### 5.3 Defensible allocation strategies — no numerical choice

| Strategy | Allocation principle | Main advantage | Main risk | When defensible |
|---|---|---|---|---|
| Predictor-priority | Give \(D_{pred}\) the larger share; retain only the \(D_{shift}\) size justified by a predeclared precision requirement | Stronger predictor/OOF/value-estimator training sample | Less independent validation precision; wider simultaneous bounds and greater chance of an inconclusive gate | Only if predictor adequacy is the binding concern and \(D_{shift}\) still meets its independently justified minimum |
| Validation-priority | Give \(D_{shift}\) the larger share; retain only the \(D_{pred}\) size justified by predictor/OOF adequacy | More independent clusters for the validation gate | Weaker predictor and OOF models; reduced value-estimator training data and potentially weaker state/action support | Only if predictor adequacy is already defensible at the smaller \(D_{pred}\) size |
| Balanced compromise | Choose an intermediate split after both minimum requirements are established | Avoids committing all available engines to one role | “Balanced” has no intrinsic statistical justification; can leave both roles underpowered | Only if both roles independently meet their predeclared minima and the compromise is justified by the study's priorities |

A split with an empty role is inadmissible. Reusing \(D_{tune}\) as \(D_{shift}\), using \(D_{test}\) for validation, merging \(D_{shift}\) into tuning after inspection, or counting cycle rows as independent units is not an acceptable way to increase apparent support.

### 5.4 Recommended decision rule

RES recommends approving the **independent-role principle** now, but deferring the numeric allocation until the researcher has specified and justified two requirements:

1. \(n_{pred,min}\): the minimum predictor-fit cohort that supports the chosen predictor and inner OOF training convention, with acceptable predictor performance/stability and adequate development branch data.
2. \(n_{shift,min}\): the minimum independent validation cohort needed for the preregistered simultaneous max-\(t\) gate to attain the required precision and avoid an underpowered/undefined result.

A candidate allocation \(x=|D_{pred}|\) is admissible only if:

\[
n_{pred,min}\leq x\leq60-n_{shift,min},
\qquad |D_{shift}|=60-x.
\]

This defines a feasible interval, not a chosen allocation. The audit does not provide either minimum and cannot establish the interval numerically. They must not be reverse-engineered from a desired passing result. If the interval is empty, the current four-role design cannot satisfy both requirements within the available 60 engines; return to the researcher rather than relaxing thresholds or changing the frozen split.

If multiple allocations satisfy both minima, the researcher should choose among them based on the declared priority between predictor/OOF adequacy and validation precision, document the rationale, and freeze the exact engine IDs per fold before generating \(D_{shift}\) outputs. \(D_{shift}\) is opened once and is never used for retuning.

### 5.5 Consequences and outstanding numerical parameters

**If approved.** The four-role data flow becomes binding, but the actual allocation remains unapproved until the minima and exact role manifests are justified. Predictor and validation results are reported separately.

**If rejected.** The v0.2.1 four-role independent validation design cannot proceed as specified. The researcher must explicitly choose another validation design; silently reusing tuning or test engines is not acceptable.

**Numerical parameters still required.** Per-fold \(D_{pred}/D_{shift}\) counts and exact engine IDs; \(K_{inner}\); exact OOF training-engine counts; \(n_{pred,min}\); \(n_{shift,min}\); the precision/confidence requirements used to justify \(n_{shift,min}\); and the deterministic role-manifest seed/procedure. No numerical allocation is recommended by this brief.

**Dependence caution.** Across the five outer folds, an engine may rotate roles. Five fold-specific samples must not be treated as five independent copies of the same engine. All pooled uncertainty must reuse one multiplier per persistent engine ID.

---

## 6. D-015 — Reference-action-stratified simultaneous inference

### 6.1 What is being decided

Approve paired candidate/reference comparisons indexed by:

\[
(k,\theta,c,r,a),
\]

where \(r\) is the actual fixed-age reference action on the exact monitor state and balance, and \(a\) is a feasible alternative. The exact feasible-action signature is preserved in each cell and backoff parent. Candidate actions within the same \((k,\theta,c,r)\) stratum use the same matched rows and engines. The complete finite family includes folds, urgency profiles, cells/unique parents, reference actions and candidate actions.

The simultaneous inference uses shared, strictly positive exponential engine-cluster multipliers, reused by persistent engine ID across the family. A candidate is eligible only when its simultaneous upper confidence bound for paired loss difference is below zero.

### 6.2 Why it matters

WARN, WAIT and REQUEST are not interchangeable baselines. A candidate action must be compared with the reference action that would actually have been selected at that exact state and budget. Pooling rows with different reference actions can compare a candidate against the wrong baseline. Pooling rows with different feasible-action sets can also compare actions on different populations.

Reference-action stratification therefore makes the counterfactual comparison interpretable and preserves candidate/reference pairing. The simultaneous family controls the family-wise selection problem created by searching many cells, parents, profiles, reference actions and alternatives.

### 6.3 Consequences of approval or rejection

**If approved.**
- Each candidate is compared only against the actual row-specific reference action.
- Candidates in a stratum share the same matched population.
- The exact feasibility signature is preserved through backoff.
- The multiplicity family is larger and support is divided across more strata. Some cells may not meet \(n_{\min}\); fewer learned deviations may qualify and the monitor may fall back to the fixed-age reference more often.
- Bounds remain conditional on frozen predictor/OOF artifacts, tuning, state grid, continuation, branch construction and family. They are not full-pipeline predictor-refitting uncertainty.

**If rejected.** The analysis would need another valid way to maintain the same comparator and feasible-action population. Simply pooling different reference actions or feasibility sets would undermine the paired action-value estimand and is not recommended.

**RES recommendation.** Accept D-015. The additional sparsity and conservative selection are preferable to reporting improvements against mismatched reference actions. The expected consequence is a more defensible, potentially more conservative policy—not a guarantee that any learned deviation will be supported.

**Numerical/protocol parameters still required.** \(n_{\min}\); complete finite grid and parent construction; action feasibility signature; \(B_{boot}\), \(\alpha\), RNG algorithm/version and seed; exponential multiplier convention; inverse-ECDF quantile; numerical precision; invalid-replicate rule; and the deterministic tie tolerance/priority. The finite family \(\mathcal J\) and its size remain unknown until the policy and state/replay pipeline exists.

---

## 7. Outstanding preregistration checklist

The current \`experiments/PREREG.md\` still contains blanks/placeholders for the alternative warning window, packet byte sizes, allowance grid, burst cap, urgency-profile settings, decision costs, seeds and bootstrap repetitions. The following checklist consolidates all v0.2.1 requirements. It is not a proposal to fill them with arbitrary values.

### A. Objective, outcomes and reference policy

- [ ] Approve/reject D-005; record the constrained warning-loss objective and confirm whether a separate byte-price term is excluded.
- [ ] Specify the four-outcome loss weights and normalisation for profiles A and B, including a positive missed-warning penalty.
- [ ] Decide whether the warning threshold is shared or profile-specific.
- [ ] Specify the fixed-age continuation \(\mu_\theta\): warning threshold, request-age threshold and post-reply warning rule.
- [ ] Confirm the primary warning window remains the frozen [5, 30] cycles; decide whether/how the alternative [10, 40] window is used as a sensitivity analysis.
- [ ] Define the counterfactual branch construction for WARN, WAIT and REQUEST, including the identical fixed post-reply rule and continuation.

### B. Roles, predictor and independent validation

- [ ] Approve/reject D-014's independent \(D_{shift}\) role.
- [ ] Establish and justify \(n_{pred,min}\) and \(n_{shift,min}\); do not infer them from a desired validation pass.
- [ ] Select \(D_{pred}/D_{shift}\) counts satisfying both minima within the 60-engine pool, if a feasible interval exists.
- [ ] Freeze exact engine IDs for \(D_{pred},D_{tune},D_{shift},D_{test}\) in every outer fold; verify within-fold disjointness and one outer-test assignment per engine.
- [ ] Specify the deterministic inner OOF fold count/assignment and exact training-engine count for every OOF predictor and \(f^{full}\).
- [ ] Record the predictor-to-\(p^{cf}\) mapping for \(D_{shift}\) and confirm its training-size convention matches the OOF models.
- [ ] Specify the predictor-output and joint-occupancy metrics: per-engine and aggregate TV/\(D^{max}\), marginal-risk differences and warning-threshold-crossing differences.
- [ ] Set practical acceptance tolerances for every shift metric before opening \(D_{shift}\).
- [ ] Specify the one-time validation rule: no fitting, tuning, bin changes, backoff changes, threshold changes or tolerance relaxation after \(D_{shift}\) is inspected.

### C. State grid, support, value estimator and fallback

- [ ] Define monitor-observable state variables, state-generation policy, finite grid and all bin boundaries.
- [ ] Define the exact feasible-action signature and ensure every parent preserves it.
- [ ] Approve/reject D-015's reference-action-stratified comparison and finite-family inference.
- [ ] Specify \(n_{\min}\) unique contributing engines and the minimum independent-engine support for every validation/bootstrap metric.
- [ ] Freeze the complete deterministic backoff hierarchy, parent-generation and deduplication rules.
- [ ] Define the exact/pooled lookup reporting and all mutually exclusive statuses: exact-deviation, pooled-deviation, reference-no-improvement, unsupported-reference-fallback and no-feasible-deviation.
- [ ] Set maximum acceptable exact/pooled/backoff reliance and overall/eligible-state unsupported-fallback rates.
- [ ] Specify the four-outcome value estimator and its training/tuning procedure.
- [ ] Freeze the \(D_{pred}\)-only action/profile climatology baseline.
- [ ] Specify fixed reliability bins, unique-engine support per bin and the minimum supported-bin mass.
- [ ] Set acceptance tolerances for action/profile Brier non-inferiority, each classwise calibration-in-the-large gap, classwise reliability gap and supported-bin mass.
- [ ] Specify how zero-decision-point engines, empty cells, unsupported branches and undefined metrics are reported; do not fabricate scores or drop invalid validation replicates.

### D. Bootstrap and statistical inference

- [ ] Specify the validation metric family and the simultaneous engine-clustered max-\(t\) procedure.
- [ ] Set the confidence level \((1-\alpha)\), validation bootstrap repetitions, standard-error convention, inverse-ECDF quantile convention and invalid-replicate/inconclusive-gate rule.
- [ ] Specify the complete action-value family \(\mathcal J\), including folds, profiles, cells/unique parents, actual reference actions and candidate actions.
- [ ] Specify the positive exponential multiplier generation convention, \(B_{boot}\), \(\alpha\), RNG algorithm/version, seed, numerical precision and invalid-bootstrap rule.
- [ ] Confirm one shared multiplier per persistent engine ID across all folds and comparisons; do not count repeated fold appearances or cycle rows as independent engines.
- [ ] Record the conditional inference scope and explicitly state that predictor refitting/retuning uncertainty is not included.

### E. Sender, packet and budget protocol

- [ ] Specify edge-sender parameters and any bootstrap/reporting convention.
- [ ] Lock pending-trigger coalescing, successful push/reply reset semantics and event order.
- [ ] Define the packet schema and actual serialized application-byte costs for risk update, request, reply, alarm and configuration packets.
- [ ] Specify the nominal token-rate/allowance grid \(G\), burst cap \(K\), full initial balance, exact fractional accrual and per-engine reset.
- [ ] Confirm \(K\) can fund every enabled packet and the atomic request/reply transaction.
- [ ] Specify the bootstrap packet convention and policy-specific startup cost.
- [ ] Confirm the common logical alarm sink and that alarm bytes are included exactly once in the system-wide application-byte budget.
- [ ] Lock the same-cycle push/request mask and exact event sequence.

### F. Evaluation, diagnostics and version control

- [ ] Specify deterministic tie tolerance and action-priority order.
- [ ] Confirm both urgency profiles are evaluated as paired replays on every held-out engine.
- [ ] Define the request-effect diagnostic denominator and same-post-transaction-budget counterfactual.
- [ ] Preserve engine ID/cycle index as grouping and replay coordinates only; only monitor-observable information age enters the primary value-estimator time state.
- [ ] Record every post-lock deviation with its reason, date and version history.
- [ ] Confirm the existing frozen choices remain unchanged unless a separately approved decision explicitly changes one.

**Existing settings that should not be mistaken for outstanding choices:** seed 42, five outer folds, tune fraction 0.25, the [5, 30] primary window, the 30-cycle predictor target, engine-level split-before-windowing, application-level byte accounting and common packet encoding are already specified/frozen in the current repository. The alternative window and the numerical packet/budget/profile settings remain placeholders. The inner OOF fold count is not yet specified.

---

## 8. Approval record for researcher completion

No decision is approved by this brief. The researcher should record an explicit disposition for each proposal in the decision log only after review.

| Decision | RES recommendation | Researcher disposition |
|---|---|---|
| D-005 | Accept constrained warning-loss objective; no separate byte price | Pending |
| D-006 | Accept four-outcome branch estimator under fixed continuation | Pending |
| D-007 | Accept same-cycle redundant-request mask | Pending |
| D-008 | Accept reply reset and total interactive-system estimand | Pending |
| D-009 | Accept common alarm sink and once-only budget accounting | Pending |
| D-010 | Accept rate-plus-burst token bucket, not rolling-window cap | Pending |
| D-011 | Accept coalesced pending push/latest-risk semantics | Pending |
| D-012 | Accept paired profile evaluation and deterministic ties | Pending |
| D-013 | Keep conditional, dormant and unapproved; frozen choice affected if invoked | Pending |
| D-014 | Approve independent validation principle; defer numeric allocation until minima justified | Pending |
| D-015 | Accept reference-action-stratified simultaneous inference | Pending |

## 9. Final RES position

The raw FD001 audit supports proceeding to researcher-level design decisions: the data are valid and the 20/20/60 split arithmetic is verified. It does **not** establish that the learned decision-aware policy has adequate state/action support or that the independent validation gate can pass.

The most consequential immediate decision is D-014. The researcher should approve the need for a distinct \(D_{shift}\) role only together with a defensible process for setting \(n_{pred,min}\) and \(n_{shift,min}\). No numerical allocation can be scientifically selected from the current audit alone.

D-015 is recommended because it ensures that each candidate is evaluated against the actual reference action on the same feasible matched population. Its cost is lower support per stratum and potentially more fallback to the fixed-age policy.

D-013 must remain a separate, conditional contingency. If invoked, **FROZEN CHOICE AFFECTED** and explicit researcher approval are mandatory.

**This brief prepares decisions; it does not approve them.** No decision-log or preregistration file has been modified. The v0.2.1 specification is preserved. No agents are implemented and CDX remains blocked pending researcher decisions, completed preregistration, generated policy-dependent evidence and the required ENG confirmation.
