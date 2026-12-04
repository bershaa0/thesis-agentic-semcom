# Thesis Roadmap — Adopted A1+B1 Methodology

**Project:** Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Roadmap owner:** Researcher  
**Roles:** [RES] Research & Methodology · [ENG] Engineering & Experiments · [CDX] Codex  
**Source of truth:** this repository  
**Authoritative specification:** proposal/agent_decision_models_v0.3.0.md  
**Adoption record:** handoffs/researcher_A1_B1_formal_adoption_authorization.md  
**Settings register:** proposal/phase3a_A1_B1_outstanding_settings_register_v0.1.md  
**Current branch:** res/agent-decision-models-v0.2-reconciliation  
**Last update:** 2026-12-02

This roadmap supersedes the pre-J4 roadmap preserved at handoffs/ROADMAP_pre_J4_historical_2026-12-01.md. Historical specifications, approvals and prior roadmap text remain preserved. The v0.3.0 specification controls where older documents conflict.

## 1. Current status

<badge>J4 documentation integration complete</badge>

- The researcher formally adopted A1a–c, B1, C, D and corrected E–G at source commit 2d905619cd71c1b373d14ddaf7c4a331be87c6aa.
- RES integrated the adopted methodology into authoritative specification v0.3.0.
- D-014 and D-015 addenda and the R2/J1/J3/J2 acceptance amendments are appended to the decision log.
- PREREG is aligned with v0.3.0 and remains UNLOCKED.
- A consolidated staged settings register is published.
- ENG's core A1+B1 mathematics review was PASS; its eight documentary findings were closed before researcher adoption. No additional ENG verification or technical readiness is implied by J4.

**Execution readiness: INCONCLUSIVE.** No numerical activation, implementation, tests, experiments, allocation, real-data access, PREREG lock, merges or Phase 3B authorization occurred. No empirical PASS is claimed. D-013 remains dormant and unapproved.

## 2. Adopted methodology in brief

### A1 — finite-benchmark skill evidence
- **A1a / R2:** strictly negative observed paired equal-engine binary Brier differences at every required actual inner-OOF training size and required fit/evaluation instance. No simultaneous UCB or population precision.
- **A1b / D-014:** prospective cohort coverage and single-engine influence, \(2/m\leq\eta\), original support, lawful reserve, deterministic fold-local selection and immutable manifest confirmation. No arbitrary minima or allocation.
- **A1c / J1/J3:** exactly five distinct fold-specific full-fit contrasts on one-time D_shift; all five observed equal-engine means must be strictly negative. No population inference, pooled rescue or practical margin.

### B1 — deployed D-015 empirical robustness
For each supported matched fold-local comparison:
\[
W_i=\max_eD_{e,i},\qquad \text{eligible iff }W_i<0.
\]
Preserve exact reference-action stratification, matched rows/engines, original support, complete fold-local family, hierarchy, mean-based ranking, deterministic ties and feasible reference fallback. No deployed bootstrap or statistical familywise guarantee.

### C/D — structural and protected execution
Preserve J2 structural gates, mandatory diagnostics, R3 request-value diagnostics, R4/R5 availability consequences, fold-local noninterference, immutable manifest, one-time validation, no retry and separate final D_test clearance. Legitimate diagnostic unavailability is not structural corruption; invalid execution remains a stop.

## 3. Role ownership and handoff rules

| Role | Owns | Must not |
|---|---|---|
| **[RES] Research & Methodology** | Scientific definitions, settings rationale, preregistration, claims and interpretation | Implement code, access data without authorization, invent evidence or select values without researcher approval |
| **[ENG] Engineering & Experiments** | Technical contracts, feasibility, access/noninterference audit, implementation review, diagnostics and release verification | Change methodology, select scientific parameters or authorize data release |
| **[CDX] Codex** | Code, tests and execution only under an approved contract and explicit scope | Choose methodology/settings, access D_shift/test early, or alter frozen choices |
| **Researcher** | Numerical settings, allocation/manifest, stage-specific data release, PREREG lock, deviations and final test clearance | Treat a completed document as implementation or data-access permission |

RES proposes; researcher approves; ENG verifies; CDX implements only when separately authorized. GitHub is the shared source of truth; role environments do not communicate automatically.

## 4. Frozen choices and global prohibitions

Preserve D-001–D-012 and the frozen primary design:
1. One gradient-boosted sensor predictor with the existing failure-within-30-cycle target.
2. Existing primary first-warning window [5,30] cycles and any sensitivity window only if separately specified before results.
3. Engine-level partitioning before feature/window generation.
4. Application-level serialized-byte accounting, not physical network traffic, latency or energy.
5. Common packet encoding across communication policies.
6. Five engine-grouped outer folds; per fold 20 D_test, 20 D_tune and 60 residual engines for D_pred + D_shift.
7. D-009 common logical warning sink and exactly-once alarm charge; report alarm bytes separately.
8. D-010 rate-plus-burst token bucket, full initial balance and exact fractional accrual.
9. D-007 same-cycle request mask; D-008 reply reset/total-system effect; D-011 coalesced latest-risk pushes; D-012 paired urgency profiles.

D-013 remains dormant and unapproved. No population skill certification, population precision/power requirement, statistical familywise guarantee, deployed D-015 bootstrap eligibility or outcome-derived cross-fold critical values. No post-outcome partition/support/tolerance changes, retry, D_shift tuning or cross-fold feedback.

## 5. Staged execution roadmap

### J4 — bounded normative integration

**Owner:** [RES] · **Status: COMPLETE — documentation only**

Deliverables completed:
- Authoritative v0.3.0 specification and precedence.
- Append-only approved decision addenda.
- Unlocked PREREG update.
- Updated roadmap and project state.
- Staged outstanding-settings register.
- Researcher authorization record and focused handoff.

J4 does not authorize implementation, tests, data access, allocation, PREREG lock or Phase 3B.

### Stage S0 — synthetic-only technical readiness and possible implementation

**Owners:** [ENG] technical contract/review; [CDX] implementation only if separately authorized; [RES] scientific scope.  
**Status: NOT AUTHORIZED.**

Before S0:
1. ENG defines the technical contract for the adopted v0.3.0 method, including interfaces, data flow, configuration keys, event order, invariants, logging and acceptance fixtures.
2. ENG establishes the B5 technical verification plan and the fold-local/noninterference architecture. No real data is accessed.
3. Synthetic fixtures cover A1 scoring/signs, B1 strict sign and negative-mean veto, exact matching/support, family and parent enumeration, mean ranking versus W, ties/fallback, reference-only versus structural invalidity, R3 diagnostics, R4/R5 unavailable versus corrupt, shared bytes/token budget, once-only alarm accounting, immutable one-use release and foreign-fold perturbation.
4. RES checks scientific traceability; ENG confirms feasibility.
5. Researcher gives a separate explicit S0 authorization before any CDX implementation or test execution.

Synthetic fixture values are not research settings and must never enter empirical configuration or be reported as calibration. No code/tests are authorized by this roadmap.

**Exit gate:** separately authorized synthetic implementation, reproducible acceptance evidence, ENG sign-off and researcher approval to consider S1. Passing S0 does not release real data.

### Stage S1 — development-only pilot and A1a/S_plan evidence

**Owners:** RES (method), ENG (feasibility/access audit), CDX (only if separately authorized).  
**Status: NOT AUTHORIZED.**

Before development-pilot access:
- A1a required actual training sizes, fold/candidate schedule, fit/evaluation instances, comparator and reporting plan are prospectively fixed.
- Cohort coverage definitions and \(\eta\) are justified for each required cohort purpose; \(2/m\leq\eta\) is used only as fixed-score replacement sensitivity.
- Original \(n_{min}\), class/bin support, feasible branch/action support and diagnostic applicability are justified.
- Legal reserve, exclusions, protected role IDs, candidate manifests, deterministic local order and terminal stop are predeclared.
- ENG completes the B2 operational custodian/access audit, including no cross-fold foreign-outcome or human-mediated feedback.
- Researcher separately authorizes the exact development-only pilot release. D_shift and D_test remain sealed.

A1a requires complete valid paired scores and a strictly negative observed equal-engine mean at every required actual size/instance. No missing-engine deletion, interpolation, extrapolation or monotonicity assumption. Repeated fits/cycles do not increase independent support.

S_plan PASS requires prospective coverage/influence justification, actual A1a evidence, fit feasibility, original support/diagnostic plan and lawful fold-local B1 construction path. Missing rationale/restricted search failure is INCONCLUSIVE. INFEASIBLE requires a necessary contradiction or certified exclusion of every lawful candidate under justified requirements.

**Exit gate:** ENG verifies actual evidence and admissible candidate manifest; researcher confirms exact per-fold counts, IDs, reserve/exclusions and manifest hash irreversibly. No D_shift access is implied.

### Stage S2 — final fit, calibration freeze and one-time D_shift validation

**Owners:** RES/ENG; CDX execution only after separate authorization.  
**Status: NOT AUTHORIZED.**

Before final fit:
1. Researcher confirms the immutable manifest.
2. Separately authorize final predictor fit on D_pred, OOF generation and permitted D_tune calibration.
3. Freeze predictor/comparator/OOF artifacts, estimator, state grid, branch generation, fixed continuation, post-reply rule, sender/policy, loss/profile weights, B1 family/support/backoff, packet/budget settings, diagnostic applicability and all reporting/invalid-run rules.
4. ENG verifies hashes, data lineage, matching/family construction, noninterference and structural controls.
5. Researcher separately approves final PREREG lock. PREREG remains UNLOCKED until that approval.

D_shift is opened once only after the lock and separate release approval. A1c PASS requires all five distinct observed fold-specific full-fit paired Brier means to be strictly negative, complete valid scoring, all structural checks and mandatory reporting. Legitimate diagnostic-only unavailability follows C/R4/R5; structural invalidity stops. No retuning, refit, rebinning, reallocation, retry, reopening, tolerance/support changes or D_shift tuning.

A valid empty/no-eligible B1 family can produce a reference-only policy, but only after A1c/structural PASS and separate ENG/researcher clearance. It is not evidence of learned-agent advantage.

### Stage S3 — final D_test clearance and paired evaluation

**Owners:** ENG (clearance), CDX (execution only if authorized), RES (interpretation).  
**Status: NOT AUTHORIZED.**

Before D_test:
- A1c and all structural/mandatory-reporting gates pass.
- B1 construction/deployment is valid, or a legitimate reference-only policy is recorded.
- ENG signs the reproducibility, leakage, manifest, policy, predictor and byte-accounting audit.
- Researcher separately authorizes D_test access.

Run the frozen paired policies on the held-out engines; both urgency profiles are paired. Report premature/timely/late/missed outcomes, warning loss, timely-warning rates, application bytes per 100 observed cycles, alarm bytes separately, push/request/reply diagnostics and all required strata. No retuning or selective reruns.

### Stage S4 — thesis analysis and reproducibility package

**Owners:** RES (scientific writing), ENG (technical audit), researcher.  
**Status: PENDING future gates.**

Every empirical claim must trace to a reproducible result and remain limited to the observed FD001 cohorts and frozen systems. Report negative/null/reference-only/inconclusive results honestly. Do not claim population skill, familywise coverage, unseen-engine superiority, refitted-system improvement or industrial causal benefit.

## 6. Settings register and stage ownership

The complete item-by-item register is maintained at:
proposal/phase3a_A1_B1_outstanding_settings_register_v0.1.md

It distinguishes:
- Definitions/interfaces needed before synthetic implementation (without numerical activation).
- A1a/S_plan, cohort coverage, \(\eta\), \(n_{min}\), candidate schedules and lawful pilot release before development data access.
- Final predictor/estimator/policy settings, immutable manifest, B1 family, mandatory diagnostics, noninterference audit and separate PREREG lock before D_shift.
- A1c/structural PASS and separate ENG/researcher clearance before D_test.

No numerical values are selected in the roadmap.

## 7. Immediate next owner

**Next owner: [PLANNER].** Coordinate only the next separately authorized prerequisite and obtain researcher approval where required. Do not treat J4 completion as an automatic S0 or S1 start.

**Current methodology:** A1+B1 formally adopted.  
**Current execution readiness:** INCONCLUSIVE.  
**PREREG:** UNLOCKED.  
**CDX:** not authorized.  
**D-013:** dormant/unapproved.  
**Phase 3B:** NOT AUTHORIZED.  
**Merges:** none authorized by J4.
