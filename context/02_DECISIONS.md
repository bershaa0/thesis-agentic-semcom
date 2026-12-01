# DECISION LOG (append-only; newest last). Format: ID, date, decision, why, who decides.
# Frozen choices live in configs/default.yaml and change ONLY via an entry here.

## D-001 | 2026-11-30 | Evaluate on FD001 train file with engine-grouped CV
Why: only complete run-to-failure trajectories expose the 5-30 cycle window. Test file = secondary check.

## D-002 | 2026-11-30 | Predictor frozen across all policies
Why: differences must be attributable to the communication policy, not prediction quality.

## D-003 | 2026-11-30 | Bytes = application-level serialized bytes (placeholder sizes)
Why: simple, inspectable; thesis states explicitly it is not network traffic.

## D-004 | 2026-11-30 | Agentic AI means autonomous multi-agent systems
Why: supervisor clarified that agentic refers to autonomous multi-agent systems. The thesis therefore specifies two goal-directed software agents with distinct local observations, internal states, objectives, action sets and autonomous decision policies. An LLM planner is not required and remains out of scope.
Scope: conceptual clarification only. No change to the frozen predictor, outcome windows, engine-level splitting, application-byte accounting or common packet-encoding principle.
Who decides: Researcher, following supervisor clarification.

## D-009 | 2026-11-30 | Include warning-alarm delivery in the shared system-wide application-byte budget
Decision: APPROVED by the researcher.
Scope: Include edge-monitor messages and warning-alarm delivery to a common logical warning sink in one shared system-wide application-byte budget. Charge each successful alarm delivery exactly once; report alarm bytes separately from push/update, request and reply bytes. Application-byte accounting measures serialized application messages only and is not a measure of physical network traffic, latency or energy consumption.
Why: Ensures consistent system-wide communication accounting across monitor-led and edge-alarm policies without double-counting the alarm or implying a physical route.
Numerical boundary: Alarm packet schema and serialized byte size remain to be preregistered; this approval does not lock numerical packet costs or other communication parameters.
Who decides: Researcher.

## D-005 | 2026-11-30 | Constrained four-outcome warning-loss minimisation
Decision: APPROVED by the researcher.
Scope: Minimise expected four-outcome warning loss subject to one shared system-wide communication budget and its token-bucket/action-feasibility rules. Do not include a separate byte-price penalty or byte-price coefficient. Application-byte use remains a reported communication outcome.
Why: The shared budget already constrains feasible communication; a separate byte-price coefficient would introduce an additional exchange-rate assumption.
Numerical boundary: Four-outcome loss weights and all budget/packet values remain open for preregistration.
Who decides: Researcher.

## D-006 | 2026-11-30 | Four-outcome decision-value estimator
Decision: APPROVED by the researcher.
Scope: Estimate terminal premature/timely/late/missed outcome distributions for feasible WARN/WAIT/REQUEST actions using monitor-observable information and the fixed post-reply continuation. Use the same fixed post-reply rule for REQUEST branch targets and deployment. This is a downstream decision-value estimator; it must not replace, retrain, recalibrate or alter the frozen sensor-based predictor.
Why: Aligns action-value training with runtime behaviour while preserving the single frozen raw-sensor prognostic predictor and the monitor's information boundary.
Numerical boundary: Loss weights, state bins/support, thresholds, continuation settings and estimator calibration remain open.
Who decides: Researcher.

## D-007 | 2026-11-30 | Mask redundant same-cycle requests after a current push
Decision: APPROVED by the researcher.
Scope: If a successful current-cycle push has already delivered the current risk estimate \(p_t\), mask REQUEST for that monitor decision. Do not pay for a request/reply that returns information already delivered.
Why: Prevents redundant communication while retaining the declared causal same-cycle protocol.
Numerical boundary: No new numerical threshold selected; the successful-push definition and event order remain specified by the protocol.
Who decides: Researcher.

## D-008 | 2026-11-30 | Reply resets semantic-delivery reference; total interactive-system estimand
Decision: APPROVED by the researcher.
Scope: A successful reply resets the edge sender's last-semantic-delivery reference and clears the pending push. The fixed-age versus decision-aware comparison estimates the total interactive-system effect, including reply-mediated changes in subsequent sender pushes. Report sender-push changes as mediators; do not condition the primary contrast on them.
Why: The monitor has received the current semantic estimate on reply, so the sender reference must reflect delivered information; the estimand captures the complete interactive policy effect.
Numerical boundary: Sender thresholds and related settings remain open.
Who decides: Researcher.

## D-010 | 2026-11-30 | Rate-plus-burst token-bucket semantics
Decision: APPROVED by the researcher.
Scope: Use the shared token bucket as a rate-plus-burst envelope. \(G\) denotes the refill allowance/rate per 100 observed cycles, \(K\) is the burst cap, each engine starts with a full balance, and fractional accrual is exact. This is not a strict rolling-window cap.
Why: Defines the shared communication constraint without misrepresenting token-bucket behaviour as a rolling-window maximum.
Numerical boundary: \(G\), \(K\), packet costs and any allowance grid remain open.
Who decides: Researcher.

## D-011 | 2026-11-30 | Coalesced pending pushes transmit latest risk
Decision: APPROVED by the researcher.
Scope: Repeated edge push triggers coalesce into one pending flag. A successful push or reply clears the flag. When communication becomes affordable, transmit the latest current-cycle risk estimate, not a queued stale snapshot.
Why: Prevents stale-message queues and aligns the delivered semantic estimate with the current edge observation.
Numerical boundary: Sender trigger thresholds, maximum silence and related settings remain open.
Who decides: Researcher.

## D-012 | 2026-11-30 | Paired urgency profiles and deterministic tie-breaking
Decision: APPROVED by the researcher.
Scope: Evaluate both urgency profiles on every held-out engine as paired replays, preserving identical engine, predictor, sender, budget and packet conditions. Use deterministic action tie-breaking.
Why: Controls for engine difficulty in profile contrasts and ensures reproducible action selection.
Numerical boundary: Profile settings/weights and numerical tie tolerance remain open; the tie procedure does not introduce a byte-price penalty.
Who decides: Researcher.

## D-013 | 2026-11-30 | Conditional predictor/value split fallback remains dormant
Decision: NOT ACTIVATED; remains conditional and UNAPPROVED.
Scope: Do not activate this fallback after a failed or inconclusive validation gate. Any future activation requires a separate explicit researcher approval and a documented FROZEN CHOICE AFFECTED assessment because it changes predictor-fit engine allocation and the fitted predictor artifact.
Why: Preserve the approved primary design unless the researcher explicitly authorises a different predictor/value-engine allocation.
Numerical boundary: No fallback allocation or training count is selected.
Who decides: Researcher.

## D-014 | 2026-11-30 | Distinct engine-disjoint independent D_shift validation
Decision: APPROVED IN PRINCIPLE by the researcher; numerical allocation deferred.
Scope: Reserve a distinct engine-disjoint \(D_{shift}\) role for one-time independent predictor/state-occupancy and four-outcome value-estimator validation. Preserve 20 \(D_{test}\) and 20 \(D_{tune}\) engines per outer fold; the residual 60-engine pool must satisfy evidence-derived \(n_{pred,min}\) and \(n_{shift,min}\). Derive \(n_{pred,min}\) from development-only learning-curve evidence for the frozen predictor, and \(n_{shift,min}\) from a justified development-only independent-validation precision analysis accounting for engine clustering and the simultaneous validation family. If no admissible allocation exists, report infeasibility.
Why: Separates model fitting from independent validation without inventing a split or weakening the validation gate.
Numerical boundary: No D_pred/D_shift counts, engine IDs or minima are approved. Return an evidence-based admissible allocation for researcher confirmation; if none exists within 60 engines, report infeasibility.
Who decides: Researcher.

## D-015 | 2026-11-30 | Reference-action-stratified paired simultaneous inference
Decision: APPROVED by the researcher.
Scope: Index paired candidate/reference comparisons by \((k,\theta,c,r,a)\), where \(r\) is the actual row-specific reference action and \(a\) is a feasible alternative. Preserve exact feasible-action signatures and matched rows; enumerate the complete finite family across folds, profiles, cells/parents, reference actions and candidate actions; use shared positive engine-cluster multipliers and simultaneous max-statistic inference.
Why: Ensures like-for-like candidate/reference comparisons and simultaneous uncertainty control across the selected finite family.
Numerical boundary: \(n_{min}\), family enumeration details, bootstrap repetitions, confidence level, RNG/seed, precision and quantile conventions remain open. Inference is conditional on frozen artifacts and tuning, not full-pipeline uncertainty.
Who decides: Researcher.


## R2-A1a | 2026-12-02 | Adopt finite direct-size developmental evidence
Decision: APPROVED by the researcher through formal adoption of A1+B1.
Scope: For every predeclared actual required inner-OOF training size and every required fold/candidate fit/evaluation instance, require complete valid paired engine Brier scores against the frozen split-training-only equal-engine binary event-frequency climatology and a strictly negative observed equal-engine mean difference. Zero or positive fails that screen. No missing-engine deletion, interpolation, extrapolation, monotone-size assumption or population inference. Repeated fits/cycles do not add independent support. This replaces the former direct-size simultaneous UCB/error-budget/precision screen; direct-size evidence remains mandatory and provisional.
Why: The adopted finite-FD001 claim is limited to observed development cohorts and actual required training sizes.
Numerical boundary: Actual sizes, candidate schedules, cohort coverage and other support settings remain open; no numerical activation.
Who decides: Researcher; RES records.

## J1/J3-A1c | 2026-12-02 | Adopt five-fold finite-benchmark full-fit skill criterion
Decision: APPROVED by the researcher through formal adoption of A1+B1.
Scope: On the one-time independent D_shift cohort, score each of the five frozen fold-specific full-fit predictors against its D_pred-only frozen equal-engine binary climatology on identical eligible rows. The essential family is exactly five distinct fold predictor contrasts. PASS requires every observed equal-engine paired Brier difference to be strictly negative, complete valid scores and the adopted structural/reporting requirements. Zero or positive fails; no pooled rescue, significance test, population bound or minimum practical margin. D_shift remains sealed until separate authorized release and is never used for fitting/tuning/selection/retry.
Why: The thesis makes a finite benchmark claim about the five observed fold-specific systems, not population skill certification.
Numerical boundary: Cohort coverage, support and allocation remain open; no empirical PASS is claimed.
Who decides: Researcher; RES records.

## J2-C | 2026-12-02 | Adopt structural and diagnostic-availability acceptance consequences
Decision: APPROVED by the researcher through formal adoption of A1+B1.
Scope: Preserve all mandatory structural checks and original diagnostic measurements/reporting. Legitimate diagnostic unavailability under R4/R5 is reported with E_req/E_score/E_zero, counts, coverage and reasons; it does not independently fail the revised essential gate when structural integrity and mandatory reporting pass. Corrupt/invalid data or forecasts, missing essential instrumentation, leakage, failed required replay, invalid essential scores or invalid B1 construction remain structural stops. A valid empty/no-eligible B1 family may yield a reference-only policy only after A1c and structural PASS and separate ENG/researcher final clearance. No forced deviation or learned-agent advantage claim.
Why: Distinguishes genuine diagnostic unavailability from invalid execution while preserving mandatory transparency and structural integrity.
Numerical boundary: Diagnostic applicability and support definitions remain to be preregistered; no thresholds activated.
Who decides: Researcher; RES records.

## D-014-A1B1 | 2026-12-02 | Adopt staged finite-cohort support and allocation amendment
Decision: APPROVED by the researcher; supersedes the former D-014 population-precision interpretation for the adopted methodology.
Scope: Preserve five outer folds, 20 D_test, 20 D_tune and 60 residual engines per fold; preserve distinct engine-disjoint D_pred and D_shift, persistent IDs, protected roles and immutable manifest. Allocation evidence follows A1a–A1b and S_plan: actual direct-size evidence at all required sizes, fit feasibility, prospectively justified cohort coverage and single-engine replacement influence (2/m <= eta), original unique-engine support, lawful reserve/exclusion ledger and deterministic fold-local first-admissible selection. ENG verifies the evidence; the researcher confirms exact counts, IDs and manifest hash irreversibly before final fitting or any D_shift access. No population precision/power requirement or preallocation full-fit claim. Restricted search failure/missing rationale is INCONCLUSIVE; INFEASIBLE only for a necessary contradiction or certified exclusion of every lawful candidate under justified requirements. One-time validation and no retry remain binding.
Why: Provides finite-cohort support and capacity criteria without inventing allocation sizes or claiming population inference.
Numerical boundary: Eta, cohort coverage, n_min, D_pred/D_shift counts, IDs, inner schedules and related settings remain open. No allocation approved.
Who decides: Researcher; RES records.

## D-015-B1 | 2026-12-02 | Adopt fold-local strict observed-engine empirical robustness
Decision: APPROVED by the researcher; supersedes the former deployed simultaneous-bootstrap eligibility procedure.
Scope: Preserve actual reference-action stratification, exact feasible-action signatures, matched rows/engines, original unique-engine support, complete fold-local family J_k, exact cells and deduplicated parents, existing backoff hierarchy, deterministic tie rules and feasible actual reference fallback. For each supported matched comparison i, W_i=max_e D_e,i; a learned deviation is eligible iff W_i<0. Any zero/signed-zero/positive contributing-engine contrast vetoes. Rank eligible alternatives at the first qualifying lookup level by the most-negative equal-engine mean, not by W_i. The union across folds is reporting scope only, never a deployment input. Family membership is independent of observed losses/ranking/eligibility. Valid empty/no-eligible family permits reference-only construction; malformed matching/family/arithmetic is structural invalidity. No deployed bootstrap, statistical familywise guarantee, global critical value or cross-fold outcome-derived threshold.
Why: Guarantees an exact observed-engine reweighting property for the matched contributing engines without claiming sampling coverage or unseen-engine improvement.
Numerical boundary: Original n_min, finite grid, support, deterministic arithmetic representation and ranking-tie settings remain open. No inferential alpha/bootstrap/quantile setting is required for deployed B1.
Who decides: Researcher; RES records.

## R3-R5-C | 2026-12-02 | Carry forward request-value and diagnostic clarifications under A1+B1
Decision: APPROVED by the researcher through adoption of C and the integrated v0.3.0 specification.
Scope: Preserve the full feasible no-request V0 estimand; never substitute a supported-subset minimum. Preserve IB/OC/NV term-specific common-support conditions, same post-transaction budget and full transaction denominator; OC remains signed; no extra NV gate. Preserve R4 E_req/E_score/E_zero, class/bin entry support and CE/C_mass definitions and undefined cases. Preserve R5 fixed-scale/original-minus-replicate formula only for separately justified optional diagnostic intervals, with all-replicate validity and zero-scale/undefined stops. Legitimate diagnostic-only unavailability follows J2-C; structural invalidity remains a stop. These rules do not restore population/familywise acceptance.
Why: Maintains scientifically valid request diagnostics and transparent measurement while keeping the adopted finite-benchmark essential gate.
Numerical boundary: Support, applicability and any optional interval settings remain open; optional intervals are not an essential gate.
Who decides: Researcher; RES records.

## J4-AUTH | 2026-12-02 | Formal A1+B1 adoption and bounded normative integration
Decision: APPROVED by the researcher.
Scope: The researcher formally adopts A1a–c, B1, C, D and corrected E–G at source commit 2d905619cd71c1b373d14ddaf7c4a331be87c6aa and authorizes RES to integrate them into the authoritative normative specification, append the decision amendments and update the unlocked PREREG. The exact authorization is preserved in handoffs/researcher_A1_B1_formal_adoption_authorization.md. All unaffected approved decisions, frozen architecture, support/matching, mandatory reporting, protected fold-local roles, immutable manifest, one-time validation, no retry and separate final clearance remain binding. Execution readiness remains INCONCLUSIVE.
Why: Formalizes the researcher's adoption while preserving separate execution gates.
Numerical boundary: No numerical activation, implementation, tests, allocation, real-data access, PREREG lock, merges or Phase 3B authorization. D-013 remains dormant and unapproved.
Who decides: Researcher; RES records.
