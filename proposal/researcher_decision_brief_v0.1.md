# [RES] Researcher Decision Brief — Agent Decision Models

**Date:** 2026-11-30  
**Current specification:** \`proposal/agent_decision_models_v0.2.3.md\`  
**Historical specifications:** v0.1, v0.2, v0.2.1 and v0.2.2 are preserved unchanged.  
**ENG evidence:** \`handoffs/ENG_FD001_feasibility_preflight.md\` on \`eng/fd001-empirical-preflight\`  
**Disposition:** D-005–D-012 and D-015 approved; D-014 principle approved and allocation deferred; D-013 dormant and unapproved.

## 1. Executive summary

The researcher has approved the methodological principles D-005–D-012 and D-015. D-009 was approved previously; its existing decision-log entry is retained. D-014 is approved only as a design principle: each outer fold must contain a distinct engine-disjoint \(D_{shift}\) role for one-time independent validation. No numerical \(D_{pred}/D_{shift}\) allocation or engine IDs have been approved. D-013 remains dormant and unapproved.

ENG's raw-data preflight verified **100 unique FD001 training engines and 20,631 rows**. Under the existing five-fold arrangement, each outer fold retains 20 test engines and 20 tune engines, leaving 60 engines for \(D_{pred}+D_{shift}\). The policy-dependent action support, comparison-family size, occupancy, backoff/fallback rates and independent-validation precision have not yet been established. These quantities remain unknown, not zero.

This is approval of methodological principles only. It is not approval of numerical calibration, a locked preregistration, final held-out evaluation or software implementation.

## 2. Researcher decisions

| Decision | Researcher disposition | Binding methodological meaning |
|---|---|---|
| **D-005** | **APPROVED** | Minimise expected premature/timely/late/missed warning loss subject to one shared system-wide communication budget. No separate byte-price penalty or coefficient. |
| **D-006** | **APPROVED** | Four-outcome decision-value estimator uses monitor-observable information and the fixed post-reply continuation. It is downstream of, and must not replace/retrain/recalibrate, the frozen sensor predictor. |
| **D-007** | **APPROVED** | Mask REQUEST after a successful current-cycle push has delivered the current \(p_t\). |
| **D-008** | **APPROVED** | A successful reply resets the sender's semantic-delivery reference. The fixed-age versus decision-aware contrast estimates the total interactive-system effect; sender-push changes are reported as mediators. |
| **D-009** | **APPROVED PREVIOUSLY** | Preserve the existing log entry: common logical warning sink, once-only alarm charge, separate alarm-byte reporting. Alarm packet schema/size remain open. |
| **D-010** | **APPROVED** | Rate-plus-burst token bucket; full initial balance per engine; exact fractional accrual. Not a strict rolling-window cap. |
| **D-011** | **APPROVED** | Coalesce pending pushes; successful push or reply clears the flag; transmit the latest current risk when affordable. |
| **D-012** | **APPROVED** | Run both urgency profiles as paired replays on every held-out engine and use deterministic tie-breaking. |
| **D-013** | **NOT ACTIVATED — DORMANT / UNAPPROVED** | Conditional fallback remains inactive. Any future activation needs separate researcher approval and an explicit **FROZEN CHOICE AFFECTED** assessment. |
| **D-014** | **PRINCIPLE APPROVED; ALLOCATION DEFERRED** | A distinct engine-disjoint \(D_{shift}\) is required for one-time independent validation. Preserve 20 test and 20 tune engines per fold; determine the remaining allocation from evidence, not an arbitrary split. |
| **D-015** | **APPROVED** | Reference-action-stratified paired comparisons indexed by \((k,\theta,c,r,a)\), exact feasible-action signatures, common matched rows, complete finite family and shared positive engine-cluster multipliers with simultaneous max-statistic inference. |

## 3. D-013 — dormant fallback

D-013 is **not activated** and remains unapproved. A failed or inconclusive primary validation gate does not activate it automatically. ENG and CDX cannot activate it. If future evidence suggests this fallback, stop and return to the researcher for a separate decision. It changes predictor-fit engine allocation and the fitted predictor artifact; therefore the approval request must explicitly state **FROZEN CHOICE AFFECTED** and provide a new allocation, OOF mapping, training counts and validation plan.

## 4. D-014 — approved validation principle, no numerical allocation

Within every outer fold:

- \(D_{test}=20\) remains the held-out evaluation role.
- \(D_{tune}=20\) remains the tuning role.
- The remaining 60 engines are divided between \(D_{pred}\) and \(D_{shift}\).
- \(D_{pred}\) fits the frozen sensor predictor and supplies engine-level OOF predictions/branch targets for the decision-value estimator.
- \(D_{shift}\) is distinct and engine-disjoint from \(D_{pred}\) and \(D_{tune}\); it is used once for independent predictor/state-occupancy and four-outcome value-estimator validation. It is not used for fitting, tuning, bin/backoff selection or tolerance selection.

The two minima must be justified before the final \(D_{shift}\) validation is opened:

1. **Predictor minimum \(n_{pred,min}\):** derive from development-only learning curves for the unchanged frozen predictor. Use engine-grouped evaluation across candidate training-engine counts and assess predictor/OOF adequacy, stability and branch-support implications. Do not use outer-test outcomes.
2. **Validation minimum \(n_{shift,min}\):** derive from an independent-validation precision analysis for the preregistered validation metrics and simultaneous gate. Account for independent engine clusters, the simultaneous metric family and the intended confidence/precision targets. Use development-only pilot variance/covariance evidence or conservative design calculations; do not use final \(D_{shift}\) outcomes or \(D_{test}\) outcomes to choose the minimum.

An allocation \(x=|D_{pred}|\) is admissible only if:

\[
n_{pred,min}\leq x\leq 60-n_{shift,min},
\qquad |D_{shift}|=60-x.
\]

No value of either minimum, no \(x\), and no engine ID allocation is approved. After the development-only analyses, return an evidence-based allocation proposal for researcher confirmation. If no integer allocation meets both minima within the 60-engine pool, report **infeasibility**. Do not invent a split, weaken tolerances, borrow tune/test engines or treat cycles as independent samples.

## 5. D-015 — approved paired simultaneous inference

For each candidate action \(a\), compare against the actual row-specific fixed-age reference action \(r\), preserving the exact feasible-action signature. The comparison index is \((k,\theta,c,r,a)\). All candidates within a given reference-action stratum use the same matched rows and engines. Enumerate the finite family across folds, profiles, cells/parents, reference actions and candidate actions. Use one shared positive engine-cluster multiplier per persistent engine ID and a simultaneous max-statistic upper bound.

Inference remains conditional on frozen predictor/OOF artifacts, state grid, tuning and continuation choices. It is not full-pipeline predictor-refitting or retuning uncertainty. Smaller strata may reduce support and increase fallback; do not pool across different reference actions or feasibility signatures to manufacture support.

## 6. Numerical parameters still open

No numerical values are selected or locked for:

- Four-outcome loss weights and profile settings.
- \(n_{pred,min}\), \(n_{shift,min}\), and the \(D_{pred}/D_{shift}\) allocation or engine IDs.
- State bins, boundaries, unique-engine support thresholds and backoff/fallback limits.
- Predictor-shift, Brier/calibration, reliability and other validation tolerances.
- Validation/bootstrap repetitions, confidence levels, seeds, RNG conventions, quantiles and numerical precision.
- Packet schemas and sizes, including the D-009 alarm packet size.
- Token allowance/refill grid and burst cap.
- Sender thresholds, maximum silence and request-age settings.
- Numerical tie tolerance.

D-005 expressly excludes a separate byte-price coefficient. The existing frozen choices and role counts—20 test and 20 tune engines per fold—are not reopened by this approval.

## 7. Preregistration and implementation status

\`experiments/PREREG.md\` is being aligned as an **unlocked working draft**. Lock date and hash remain blank. No final held-out run is authorised by this decision. D-013 remains dormant; D-014 allocation and all numerical calibration remain open.

No frozen choice is changed. No architecture redesign or Python implementation is authorised. **CDX remains blocked** pending ENG consistency verification, the development-only D-014 evidence, confirmation of an admissible allocation (or a report of infeasibility), numerical calibration and final researcher approval of the preregistration.

## 8. Required ENG verification

ENG is asked to verify that:

1. D-005's constrained warning-loss objective supersedes any provisional separate byte-price term.
2. D-006's downstream decision-value estimator does not replace or alter the frozen sensor predictor.
3. D-007, D-008 and D-011 are consistent with the same-cycle event order, reply-reset semantics and pending-push state transitions.
4. D-009 alarm delivery remains charged once and reported separately.
5. D-010 is a rate-plus-burst token bucket with full initial balance and exact accrual, not a rolling-window cap.
6. D-012 paired-profile evaluation and deterministic tie-breaking are consistently represented, with numerical settings left open.
7. D-014 preserves the 20/20/60 structure and uses development-only learning curves and independent-validation precision analysis; no arbitrary allocation or test/validation leakage is introduced.
8. D-015 uses the actual reference action, exact feasibility signatures, matched rows and engine-clustered simultaneous inference.
9. D-013 is dormant and unapproved, and D-001–D-004 and all frozen choices remain unchanged.
10. The specification, append-only decision log and unlocked PREREG.md are mutually consistent.

ENG's task is consistency verification and identification of any implementation-blocking ambiguity—not parameter selection, implementation or CDX authorisation.
