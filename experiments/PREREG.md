# Preregistration — UNLOCKED WORKING DRAFT

**Specification:** proposal/agent_decision_models_v0.3.0.md  
**Status:** A1+B1 ADOPTED; NUMERICAL SETTINGS OPEN; UNLOCKED; EXECUTION NOT AUTHORIZED  
**Lock date:** ____________________  
**Lock commit/hash:** ____________________  
**Preregistration tag:** NOT CREATED

This file aligns the preregistration with the researcher's approved methodological decisions. Blank fields are intentionally unresolved. This draft is not final preregistration approval and does not authorise held-out evaluation or implementation.

## 1. Approved methodological principles

| Decision | Approved principle / status |
|---|---|
| D-005 | Minimise expected four-outcome warning loss subject to one shared system-wide communication budget. No separate byte-price penalty. |
| D-006 | Four-outcome decision-value estimator uses monitor-observable information and the fixed post-reply continuation. It does not replace or alter the frozen sensor predictor. |
| D-007 | Mask REQUEST after a successful current-cycle push has delivered current \(p_t\). |
| D-008 | Successful reply resets the sender's semantic-delivery reference. Primary fixed-age versus decision-aware contrast is the total interactive-system effect. |
| D-009 | Common logical warning sink; alarm delivery charged once and reported separately. Alarm schema and size remain open. |
| D-010 | Rate-plus-burst token bucket; full initial balance per engine; exact fractional accrual; not a rolling-window cap. |
| D-011 | Coalesce pending pushes; successful push/reply clears pending flag; send latest current risk when affordable. |
| D-012 | Both urgency profiles are paired on every held-out engine; deterministic tie-breaking. |
| D-013 | DORMANT / NOT APPROVED. No automatic activation. Separate researcher approval and FROZEN CHOICE AFFECTED assessment required for any future activation. |
| D-014 | Distinct engine-disjoint D_shift; staged finite-cohort support/influence and actual direct-size evidence, immutable exact manifest confirmation, one-time all-five observed full-fit skill and structural/reporting acceptance under normative v0.3.0 Sections 4.7.6 and 14. Counts and settings require separate justification and approval. |
| D-015 | Reference-action-stratified matched comparisons, original unique-engine support, complete fold-local family, strict W_i<0 eligibility, mean ranking, deterministic ties and feasible reference fallback under normative v0.3.0 Section 4.8. No deployed statistical familywise inference or cross-fold outcome-derived threshold. |

## 2. Inherited frozen choices — do not reopen

- Dataset: NASA C-MAPSS FD001 training trajectories for primary development/evaluation; test file remains secondary only and is not scored as missed.
- One frozen gradient-boosted sensor predictor with the existing failure-within-30-cycles target.
- Primary first-warning outcome window: [5, 30] cycles. Any alternative sensitivity window remains to be specified before results.
- Engine-level partitioning before feature/window generation.
- Application-level serialized-byte accounting and common packet encoding across policies.
- Existing outer-fold structure: five engine-grouped folds; existing fold seed/configuration remains unchanged.
- Existing per-fold roles retained: 20 \(D_{test}\), 20 \(D_{tune}\), and 60 residual development engines to be allocated between \(D_{pred}\) and \(D_{shift}\).
- True RUL/failure cycle and future sensor values are offline labels/scoring information only, never runtime inputs.

The existing split/frozen settings are inherited from the project baseline; this document does not modify them.

## 3. Objective and four-outcome loss — D-005

**Approved objective:** minimise expected premature/timely/late/missed warning loss subject to the one shared system-wide communication budget and action-feasibility rules.

\[
\min_{\pi\in\Pi_{\mathrm{feasible}}}\mathbb E[\ell_\theta(Y^\pi)].
\]

There is **no separate byte-price coefficient**. Communication bytes and budget use are reported separately and are not added as a second price penalty.

- Premature loss weight: **TBD — unlocked**.
- Timely loss weight/reference normalisation: **TBD — unlocked**.
- Late loss weight: **TBD — unlocked**.
- Missed loss weight (must be positive): **TBD — unlocked**.
- Profile A relative weights/settings: **TBD — unlocked**.
- Profile B relative weights/settings: **TBD — unlocked**.
- Warning threshold: shared or profile-specific: **TBD — unlocked**.

The four-outcome probabilities are estimated first; profile-specific expected loss is derived from those probabilities and the preregistered weights.

## 4. Decision-value estimator and action protocol — D-006 to D-008

### 4.1 D-006 — downstream decision-value estimator

- Estimate the four terminal outcome probabilities for feasible WARN, WAIT and REQUEST branches.
- Use only monitor-observable semantic history, message age, profile and budget/action-feasibility state.
- Use the fixed-age continuation for branch targets.
- Use exactly the same fixed post-reply warning rule for REQUEST training targets and deployment.
- No raw sensor measurements, untransmitted edge risks, true RUL, future sensor values or absolute engine-lifetime features enter the runtime estimator.
- The frozen sensor predictor remains the sole raw-sensor prognostic predictor. The decision-value estimator is downstream and must not replace, retrain, recalibrate or alter it.

Numerical state bins, boundaries, support requirements, estimator settings and tuning choices: **TBD — unlocked**.

### 4.2 D-007 — same-cycle request mask

If a successful current-cycle push has already delivered the current \(p_t\), mask REQUEST for that decision. Preserve the deterministic event order and successful-delivery definition in the specification.

### 4.3 D-008 — reply reset and estimand

A successful reply resets the last-semantic-delivery reference and clears the pending push. The fixed-age versus decision-aware comparison estimates the total interactive-system effect, including reply-mediated changes in subsequent pushes. Report push changes as mediators; do not condition the primary contrast on them.

### 4.4 Fixed continuation and branch generation

- Fixed-age continuation \(\mu_\theta\): warning threshold, request-age threshold and post-reply rule: **TBD — unlocked**.
- Counterfactual branch generation for WARN, WAIT and REQUEST: follow normative v0.3.0; infeasible branches are masked, not assigned fictitious outcomes.
- The request-effect diagnostic uses the same post-transaction budget and the predeclared completed-transaction denominator.
- Use the support-aware V0 and term-specific diagnostic-only IB/OC/NV definitions in normative v0.3.0 Sections 6 and 13; require common matched rows, actual reference stratum and exact feasibility signature at one support-qualified exact/parent level. Partial V0 labelled subset only; unsupported estimates undefined; direct NV may be defined without free branch when V0/paid supported; signed OC, algebraic identity only on common population. Section 13 diagnostic recomputes feasible no-request choices and reference stratum at same post-transaction budget; both supported lower loss, one supported partial, none supported fixed-threshold/no-message/affordability fallback, unavailable instrumentation distinct. Full rate denominator all completed transactions, unresolved if any required diagnostic action unavailable, N/A if none; report coverage/transitions. Deployment follows B1; no extra NV gate.

## 5. Engine roles and D-014 staged finite-benchmark allocation

Within each outer fold preserve:
\[
|D_{test}|=20,\quad |D_{tune}|=20,\quad |D_{pred}|+|D_{shift}|=60.
\]
Roles are engine-disjoint within fold; persistent IDs are retained. D_shift is distinct engine-disjoint one-time validation of actual frozen full-fit binary skill and structural protocol, with mandatory diagnostics; never used for fit, tuning, selection or retry. D_pred fits the frozen predictor and generates OOF branch targets. Exact engine IDs/counts and inner OOF assignment remain TBD — not approved. D_test remains sealed; the separate NASA test file is secondary only and never scored as missed.

### 5.1 A1a — direct-size development evidence

For every predeclared actual required inner-OOF training size in every fold/candidate schedule and every required fit/evaluation instance, score the corresponding fitted predictor on its authorized unseen development cohort. Use identical eligible rows and the frozen split-training-only equal-engine binary event-frequency climatology. Target \(y_{e,t}=1\{F_e-t\leq30\}\); compute per-engine Brier difference \(D_e=B_e-B_{0,e}\) and its equal-engine mean. Require complete valid pairing and a strictly negative observed mean at every required actual size/instance. Zero or positive fails that screen. No missing-engine deletion, interpolation, extrapolation, monotone-size assumption or inference from repeated fits/cycles. Report every attempted size/instance, counts, support, absolute Brier/comparator, paired engine dispersion, stability, log loss, signed/absolute CIL, weighted AP/prevalence, missingness and failures. This evidence is provisional and makes no population, practical-adequacy or full-fit claim. No simultaneous UCB or population precision requirement.

### 5.2 A1b — prospective cohort support and influence

For every required pilot cohort and final D_shift cohort, predeclare meaningful coverage and bounded single-engine influence. With \(m\) distinct complete paired engine scores in \([-1,1]\), replacing one score changes the equal-engine mean by at most \(2/m\). Justify a cohort-purpose-specific \(\eta\in(0,2)\) and require \(2/m\leq\eta\), hence \(m\geq\lceil2/\eta\rceil\). This is fixed-score arithmetic sensitivity, not a CI, power, refit/OOF stability or observed margin. Justify \(\eta\) by the maximum change in Brier contrast interpretable for this benchmark, not available capacity or desired pass. Define cohort coverage using distinct trajectories, eligible rows, target/class representation, fit/branch support and diagnostic applicability. No arbitrary minima or one-engine cohort.

For D-015 retain original \(n_{min}\), prospectively justified by meaningful distinct-engine representation of matched state/branch strata, single-engine weight and vulnerability to accidental unanimity. Preserve exact reference-action matching and feasibility signatures. No numerical \(\eta\), \(n_{min}\), coverage threshold or allocation is activated.

### 5.3 S_plan and allocation admissibility

S_plan is PASS only if prospective cohort influence/coverage requirements are justified and met in planned counts; actual A1a pilot evidence and fit feasibility are established; original support rules and diagnostic plan are specified; legal reserve/roles and fold-local B1 construction path are verified. Preserve exact 20/20/60 roles, persistent IDs, mutually exclusive within-fold roles, reserve/exclusion ledger and protected IDs. Predeclare fold-local reserve, legal candidate manifests/schedules and deterministic order/stop before pilot access. All inspected development engines must remain on the authorized predictor side of the final manifest; no validation engine may be inspected.

For each fold \(p_k+m_k=60\). Necessary minima alone do not establish admissibility. For a common untouched holdout \(H\), \(q\) nonempty inner groups and smallest group \(g\), where largest required fit \(p-g\) must be evidenced inside reserve \(\leq p\), require \(H\leq g\leq\lfloor p/q\rfloor\); \(qH+m\leq60\) is necessary for that schedule only. Repeats do not increase independent support. Select the first admissible candidate in precommitted order independently per fold; no global empirical ranking. A terminal aggregate stop may prevent the study but never cause reassignment. Restricted search failure/missing rationale is INCONCLUSIVE. INFEASIBLE only for a necessary contradiction or certified exclusion of all lawful candidates under justified requirements.

ENG verifies evidence; the researcher confirms exact counts, IDs, reserve/exclusions and manifest hash irreversibly before final fitting or any D_shift access. No allocation or IDs are selected here. No post-outcome relaxation or reassignment.

## 6. A1c independent validation, J2 structural gates and mandatory diagnostics

The one-time D_shift essential skill family consists of exactly five distinct fold predictor contrasts, one for each \(k=1,\ldots,5\), not duplicated by policy/profile. For every manifest D_shift engine, score the actual frozen full-fit predictor and the D_pred-only frozen equal-engine binary climatology on identical eligible rows for \(y_{e,t}=1\{F_e-t\leq30\}\). Use complete finite valid probabilities and nonzero denominators. Let \(\widehat\Delta_k\) be the equal-engine mean of paired per-engine Brier differences. PASS requires every one of the five \(\widehat\Delta_k<0\), plus all structural and mandatory-reporting requirements. Any valid zero or positive mean fails directional skill; no significance test, tolerance or minimum practical margin. Missing/invalid essential score, pairing, support or artifact means no PASS (structural FAIL or INCONCLUSIVE as appropriate). Report all five means/signs, magnitudes, cohort counts, absolute scores, engine dispersion and comparator. Small negative may pass. No population inference or pooled substitute. D_test remains sealed.

### J2 structural checks

Predeclare every required replay, policy/profile/stream/configuration, engine cohort and component applicability before access. No metric, denominator, cohort, bin, support or gate scope changes after outcomes. Structural checks are mandatory: exact approved immutable manifest and protected role isolation; lawful fold-local access/release and no feedback; provenance/hash binding of data, causal feature/target definitions, fit/OOF/full artifacts, frozen comparator and configurations; complete aligned required streams and finite valid essential scores; nonzero decision points in every required replay; correct branch/estimator/instrumentation, fixed continuation and post-reply rule; valid feasible signatures and matched rows, complete supported B1 family and valid B1 construction/deployment/fallback; deterministic event order, four-outcome scorer, shared application-byte encoding/accounting, exact budget and feasible actions; mandatory measurement attempts and truthful availability/support reporting; immutable one-time access/run ledger. Missing essential instrumentation, malformed/corrupt data, leakage, failed required replay, invalid predictor/comparator/essential score, incorrect bytes/feasibility or invalid B1 execution are structural failures/unresolved validity, not legitimate diagnostic missingness. Stop before final evaluation; no reference-only bypass. Not every state/branch must be supported and at least one B1 deviation need not pass.

### Mandatory descriptive measurements and R4/R5 consequences

Retain all original Section 4.7.3–4.7.5 measurements/applicability: per-engine paired TV/max-cell and aggregate TV/max; designated marginal-risk and warning-threshold differences; KS/Wasserstein/received-risk-change; four-outcome paired/absolute Brier; four classwise CIL; CE and supported-bin mass; overall/eligible-only unsupported fallback; exact/pooled/backoff/five statuses; maximum-engine summaries; support/counts/rows/reasons; R3 IB/OC/NV and decision-change diagnostics; paired p_cf/p_full lineage; original reporting strata; all warning outcomes/loss/bytes. No hard tolerance applies to these demoted quantities or optional maximum backoff/fallback gate. Report valid values even if unfavorable. Point estimates, counts and honest availability are mandatory. Optional intervals only under separately justified target/scope/multiplicity; they are not an essential simultaneous family. A constant valid statistic may have no interval.

R4: retain E_req/E_score/E_zero, original-sample class-bin unique-engine support and entry counting, no support reclassification, CE undefined when supported family is empty, zero-score reasons and no fabricated ratio. A genuinely infeasible required branch or unsupported forecast with zero scored entries makes that diagnostic unavailable/inconclusive; report scored-only mass descriptively if defined, plus counts/coverage/reason. Empty scored cohort is undefined. No silent deletion or invented scores. This diagnostic unavailability does not independently fail the essential gate if structural integrity and mandatory reporting pass. Broken instrumentation, corrupt/invalid forecasts/data, leakage or failed required replay remains a structural stop.

R5: a legitimately undefined score/denominator, inadequate support, zero/undefined scale, invalid replicate or unjustified uncertainty law makes optional diagnostic uncertainty unavailable/inconclusive; retain valid point value and report reason/coverage. No dropping components/replicates, clipping, fabricated intervals or epsilon scale. A valid descriptive constant score need not receive an interval. Optional R5 intervals require separate justification and retain the adopted fixed-scale/original-minus-replicate sign and all validity stops. No population/familywise claim is created.

Reference-only boundary: a legitimately empty/unsupported B1 family or no eligible deviation may use the existing feasible actual reference action and be reported as a valid reference-only/null policy. It may proceed to final paired evaluation only after A1c essential and structural PASS and separate ENG/researcher final clearance. No forced deviation or learned-agent advantage claim. Failed/invalid B1 construction, missing required family or unresolved structural validity is not a legitimate empty family. Failed/inconclusive A1c or structural gate cannot be bypassed.

## 7. D-015 — B1 fold-local empirical robustness

For each fold \(k\), construct the complete supported family \(\mathcal J_k\) from \(D_{pred,k}\) OOF branch rows only. \(D_{tune,k}\) is for permitted calibration/tuning only; \(D_{shift,k}\) is reserved for one-time independent validation; \(D_{test,k}\) remains sealed until separate final clearance.

Include every exact grid cell and every intermediate parent under the deterministic backoff hierarchy: remove received-risk-change first; then adjacent information-age bins one at a time (nearest first, lower-index first on ties); then adjacent received-risk bins; then adjacent budget bins, only within the same exact feasible-action signature. Preserve urgency profile, no-message indicator, last-delivery type and exact feasible-action signature in every parent. Deduplicate identical parent sets by sorted exact-cell IDs while retaining each root's ordered lookup path. For each fold/profile/cell-or-parent/actual reference action \(r\), include every feasible alternative \(a\in\mathcal F(c)\setminus\{r\}\) with matched rows and at least original \(n_{min}\) unique contributing engines.

Family membership depends only on the preregistered grid/backoff hierarchy, local D_pred state rows, actual reference actions, exact feasible-action signatures and original-sample unique-engine support. It must not depend on observed loss differences, candidate ranking or eligibility. Unsupported comparisons are not inserted. The union across folds is reporting scope only, never a deployment input. A legitimately empty \(\mathcal J_k\) means no learned deviation is supported and the feasible actual reference is used; this is valid reference-only operation, not a structural failure.

For each supported matched comparison \(i\in\mathcal J_k\):
\[
W_i=\max_{e\in E_i}D_{e,i}.
\]
A learned deviation is eligible iff:
\[
\boxed{W_i<0.}
\]
Because the supremum of \(\sum_e w_eD_{e,i}\) over all nonnegative weights summing to one equals \(\max_eD_{e,i}\), this guarantees a strictly negative matched branch-loss difference under every reweighting of the observed contributing engines. This is an exact arithmetic property of observed contrasts. It is not a confidence bound, bootstrap, statistical familywise guarantee, or claim about unseen engines/cycles, refitted artifacts or closed-loop outcomes; it is not equivalent to the former UCB rule.

Every contributing engine's finite paired contrast is required. Any positive, zero or signed-zero value vetoes the deviation, even if its equal-engine mean is negative. No rounding/ranking tolerance may turn a nonnegative or unresolved sign into an improvement. Arithmetic must be reproducible; unresolved sign cannot qualify and invalid required arithmetic is a structural stop. Do not delete outliers/engines or make family membership loss-dependent. Unsupported comparisons are not assigned W=0, infinity or invented loss. Broken matching, missing required feasible branch/engine, invalid loss, malformed family/signature is structural invalidity.

At runtime use the exact actual reference action, exact cell and deterministic parent path. Consider only comparisons in the same actual reference-action stratum, same matched rows and exact feasibility signature. At the first lookup level with eligible candidates, choose the most negative equal-engine mean \(\widehat\Delta_i\), not the smallest \(W_i\). Apply existing immediate-byte/action-priority deterministic ranking ties; ranking tolerance never affects strict sign eligibility. Do not rank across parents or reference strata. If no candidate qualifies at exact cell, follow the frozen parent sequence. If no exact/parent candidate qualifies, execute the feasible actual reference, including REQUEST where it is the feasible reference.

Distinguish no-feasible-deviation, unsupported-reference-fallback and reference-no-improvement. Retain the five mutually exclusive lookup statuses including exact-deviation and pooled-deviation with parent level. Report family/support counts, matched/omitted rows, parent identity, actual reference, candidate, mean, W, negative/zero/positive engine counts, eligibility, selected action and fallback reason. No deployed bootstrap weights, alpha, quantiles, critical values or inferential eligibility parameters. No smoothing creates support.

## 8. Communication accounting and budget — D-009/D-010

### 8.1 D-009 approved accounting boundary

One shared system-wide application-byte budget includes edge-monitor push/update, request, reply, alarm delivery to the common logical warning sink, and declared configuration messages. Each successful alarm delivery is charged exactly once. Report alarm bytes separately from push/update, request and reply bytes, as well as in the total.

This is serialized application-byte accounting only. It is not physical network traffic, routing/hop overhead, latency, packet loss, scheduling, energy or power. Alarm packet schema and byte size remain **TBD — unlocked**.

### 8.2 D-010 approved token-bucket semantics

\[
B_t^{pre}=\min(K,B_{t-1}+\rho),\qquad \rho=G/100.
\]

Use a full initial balance \(B_0=K\) for each engine and exact fractional accrual. \(G\) is the rate/refill allowance; \(K\) permits bursts. This is not a strict rolling 100-cycle cap. The request/reply transaction is charged atomically; each committed packet is recorded once. Check that the selected burst cap can fund every enabled packet/transaction.

- Allowance/refill grid \(G\): **TBD — unlocked**.
- Burst cap \(K\): **TBD — unlocked**.
- Packet sizes \(c_U,c_Q,c_R,c_A,c_C\): **TBD — unlocked**.
- Per-engine reset and exact fixed-point/rational representation: preserve v0.2.3; implementation details to be verified by ENG.
- Report total system-wide bytes and push/update, request, reply, alarm and configuration bytes separately, including actual bytes per 100 observed cycles.

## 9. Sender, profiles and tie-breaking — D-011/D-012

- D-011 pending-trigger coalescing and latest-current-risk semantics are approved.
- D-008 reply reset and total-effect interpretation are approved.
- D-012 paired profile evaluation and deterministic tie-breaking are approved.
- Edge delta threshold, maximum silence, initial report, request-age threshold and other sender settings: **TBD — unlocked**.
- Profile A/B settings and warning thresholds: **TBD — unlocked**.
- Numerical tie tolerance: **TBD — unlocked**. Retain the deterministic tie procedure in v0.2.3; no byte-price penalty is introduced.

Both profiles must be evaluated on every held-out engine as paired replays. Report paired per-engine finite-benchmark differences. Engine-clustered resampling is optional only for separately justified diagnostic intervals; it is not an essential A1/B1 inference procedure.

## 10. D-013 contingency

D-013 is **DORMANT / NOT APPROVED**. It is not activated by a failed or inconclusive \(D_{shift}\) gate. Any future proposal to activate it requires separate researcher approval, a documented **FROZEN CHOICE AFFECTED** assessment, and a new engine allocation/OOF/validation plan. No fallback allocation is specified here.

## 11. Reproducibility, deviations and lock conditions

- Record exact engine IDs and role membership for every outer fold.
- Record all predictor/OOF training-engine counts and fold mappings.
- Record the complete state grid, feasible-action signatures, lookup/backoff hierarchy and comparison-family manifest.
- Record all seeds and software/RNG versions relevant to the final runs, deterministic sign arithmetic and ranking conventions; no mandatory deployed bootstrap seed. If optional separately justified intervals are used, record their relevant RNG/seed and reproducibility metadata.
- Record all metric definitions, applicability, justified cohort support/influence and original support settings, structural/essential acceptance and invalid-run rules. No mandatory deployed bootstrap confidence/precision targets or demoted diagnostic acceptance tolerances. For optional separately justified intervals record target, law, multiplicity, confidence and applicable scale/quantile/replicate validity conventions as C.
- Record every post-lock deviation with reason, impact and version history.

**This file remains UNLOCKED.** Lock date/hash/tag remain blank. Before separate lock approval, justify/approve all required settings; establish A1a/S_plan evidence; obtain ENG verification; obtain researcher confirmation of exact immutable manifest counts/IDs/hash; freeze predictor/comparator/OOF, estimator, calibration, policy, state grid, B1 family, packet/budget, diagnostics, reporting and invalid-run rules; complete the access/noninterference audit. Only after separate researcher lock approval and ENG clearance may D_shift be opened once. D_shift must never be used for tuning, retry, refitting, reallocation, rebinning or tolerance/support changes. D_test remains sealed until A1c and structural/mandatory-reporting PASS and separate ENG/researcher final clearance. Record immutable manifest hash, approval, role ledger, fit/comparator/policy hashes, essential five contrasts, diagnostic register and all justified settings. No lock or release is authorized by this draft.

### D — protected flow and irreversible order
Each fold artifact, local candidate order/selection, manifest inputs, fits, comparator, state tuning, supported family, eligibility, hashes and replay decisions must be functions only of its authorized local streams and precommitted outcome-free constants. No foreign summaries/counts/thresholds/PASS bits or human-mediated feedback, even if hidden behind custodian. Seal role-specific access, reserve membership, local evidence and one-way terminal release; record lineage, permissions, immutable hashes and audit logs. Terminal aggregate stop only suppresses study, never alters any local fit/count/decision or permits retry. No global selection based on foreign outcomes. Distinguish local independence of access from probabilistic independence.
Remaining sequence after J4 adoption: separate settings/technical authority; ENG synthetic-only verification and operational custodian audit; separate lawful pilot release; A1a/S_plan evidence; ENG verifies; researcher immutable exact manifest confirmation; separately authorized final fit on D_pred, OOF branch construction and permitted D_tune calibration; freeze all artifacts/comparators/policies/estimator/rules/settings/reporting family; ENG clearance and separate PREREG lock; one authorized D_shift opening; valid essential/structural PASS plus separate ENG/researcher D_test clearance; frozen paired final evaluation. Invalid accessed run or failed/inconclusive essential/structural gate stops before test; no refit/retune/rebin/reallocation/alternative search/reopening/retry/scope/support/tolerance changes or validation tuning. Final outcomes four categories, loss and bytes for every prespecified baseline/learned policy, both profiles and budgets, equality and unfavorable results; one held-out contribution per persistent ID per configuration. No cherry-picked best profile/budget.


Precedence: authoritative normative specification v0.3.0 supersedes conflicting earlier P2/P4 and planning/release checklist references to population inference, precision, critical values, deployed bootstrap eligibility or original all-pass demoted thresholds for this adopted procedure only. Unaffected requirements remain binding. No data or implementation release is authorized.
