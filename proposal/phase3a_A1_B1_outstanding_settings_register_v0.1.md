# J4 — Consolidated outstanding settings and execution prerequisites

**Authority:** adopted Agent Decision Models v0.3.0 and researcher authorization dated 2026-12-02.  
**Status:** register only. No value is selected, activated, or approved by this document. Execution readiness remains INCONCLUSIVE.  
**Purpose:** distinguish what must be specified before synthetic implementation, before any development-pilot data access, and before final independent validation / test evaluation.

## 1. Release-stage definitions

| Stage | Meaning | Data boundary | Current status |
|---|---|---|---|
| S0 — Synthetic implementation | Parameterized code/interfaces and synthetic fixtures only; no real FD001 reads | Synthetic/generated fixtures only | Not authorized |
| S1 — Development-pilot access | A1a direct-size predictor evidence and S_plan support/feasibility work on specifically authorized development engines | Authorized development-only engines; no D_shift/D_test outcomes | Not authorized |
| S2 — Final fit and one-time validation preparation | Exact manifest confirmed; final predictor/OOF/value estimator/policy frozen; PREREG locked before one D_shift opening | D_pred fit, D_tune permitted tuning; D_shift sealed until one-time release | Not authorized |
| S3 — Final evaluation | A1c and structural/reporting PASS, valid B1 policy or valid reference-only result, separate ENG/researcher clearance | D_test opened once | Not authorized |

Approval is stage-specific. Approval for S0 does not imply S1; S1 does not imply final fitting or D_shift release; D_shift PASS does not imply D_test release.

## 2. Settings required before synthetic implementation (S0)

The purpose at S0 is to define executable interfaces and invariants, not to activate empirical values. Parameterized configuration fields may remain unset. Any values used in synthetic fixtures are test fixtures only and must be clearly separated from research configuration.

| Item | Required definition/evidence | Scientific/technical justification | Responsible role | Required approval | Dependency/release stage |
|---|---|---|---|---|---|
| Agent interfaces and event contract | Edge/monitor observations, private state, action sets, event order, successful-delivery semantics, request/reply sequence, same-cycle push mask, reply reset, pending-push coalescing | Preserve autonomous two-agent architecture and D-006–D-008/D-011 causality | RES specifies; ENG verifies | Researcher confirms contract; ENG feasibility sign-off | Before S0 |
| Frozen predictor boundary | Existing predictor identity, feature/target contract, 30-cycle risk output, no RUL/future sensor/absolute lifetime runtime features | Prevent predictor substitution and leakage; preserve D-001/D-002 and frozen choices | RES + ENG | Researcher; ENG verifies | Before S0 |
| Four-outcome scorer | Premature/timely/late/missed definitions, first-warning absorbing rule, per-engine scoring and loss interface | Missed warnings must remain explicit; consistent D-005 outcome semantics | RES; ENG verifies | Researcher approves definitions; weights remain open | Before S0 |
| Shared budget interface | Token-bucket state, rate-plus-burst equation, full initial balance, exact fractional accrual, atomic affordability, per-engine reset, shared ledger event semantics | Implement D-009/D-010 without confusing application bytes with physical network performance | RES specifies; ENG verifies | Researcher confirms semantics; numeric G/K/costs remain open | Before S0 |
| Packet and accounting schema | Typed message categories: push/update, request, reply, alarm to common logical sink, configuration and semantic startup/bootstrap packet; count each committed event once; alarm exactly once and separately reported | Preserve common packet encoding and D-009 accounting boundary; prevent double charging | ENG specifies serialization contract; RES verifies scope | Researcher approves any final schema/costs later | Schema before S0; sizes before S2 |
| Deterministic arithmetic | B1 strict sign rule, representation/precision policy that cannot round a zero/nonnegative contrast into negative; invalid arithmetic stop; separate ranking-tie behavior | Eligibility requires exact W_i<0; ranking tolerance cannot alter sign | RES defines; ENG verifies implementation feasibility | Researcher approves final convention | Convention before S0; numeric precision before S2 |
| State/action interface | Monitor-observable variables, exact feasible-action signature, reference action, action-value estimator inputs/outputs, fixed continuation and post-reply interface | Preserve information asymmetry and matching; prevent use of private edge or future information | RES specifies; ENG verifies | Researcher approves final state/policy settings later | Interface before S0; bins/thresholds before S1/S2 |
| B1 data structures | Exact reference-action stratum, matched row/engine representation, fold-local J_k, unique-parent deduplication, deterministic backoff order, five lookup statuses, reference fallback | Preserve D-015 matching/support and B1 selection semantics | RES specifies; ENG verifies | Researcher approves n_min/grid later | Algorithm interface before S0; grid/support before S2 |
| R3 diagnostic interface | Full V0 over all feasible no-request actions; supported-subset minimum never substitutes; IB/OC/NV availability and common-support logic; same post-transaction budget | Prevent overstated request value and preserve signed OC; no extra NV gate | RES specifies; ENG verifies | Researcher approves calibration later | Interface before S0; settings before S2 |
| R4/R5 diagnostics | E_req/E_score/E_zero, class/bin entries, CE undefined when empty, C_mass availability, optional interval validity and reason codes | Avoid fabricated scores/intervals and preserve structural versus diagnostic-unavailable distinction | RES + ENG | Researcher approves applicability/optional interval scope | Interface before S0; component applicability before S2 |
| Fold-local noninterference | Access-control model, local-only inputs, manifest lineage/hash, no cross-fold summaries/PASS bits/human feedback, terminal stop cannot change local artifacts, no retry | Implement D without relying on informal role separation | ENG owns access design; RES checks scientific scope | Researcher authorizes access model; ENG audits | Architecture before S0; operational audit before S1 |
| Immutable release controls | One-time manifest confirmation, sealed D_shift, one-use release, run ledger, abort/terminal-stop behavior, separate D_test clearance | Preserve immutable manifest, one-time validation and no retry | ENG specifies; CDX only after authorization | Researcher approves release gates; ENG verifies | Before S0 |
| Synthetic acceptance contract | Fixtures for negative/zero/positive B1 contrasts, veto despite negative mean, support/matching, parent order, tie/fallback, A1 five-fold signs, structural invalidity, R4/R5 unavailable vs corrupt, byte/token invariants and foreign-fold perturbation | Make later implementation review falsifiable without touching real data | ENG authors; RES checks coverage | ENG review; researcher separately authorizes S0 | Before S0 |

**Not required to be numerically activated for S0:** loss weights, \(\eta\), cohort minima, D_pred/D_shift allocation, state bins, \(n_{min}\), warning/request thresholds, packet costs, G/K, profile values, ranking tolerance, optional interval settings. Synthetic fixtures must not be copied into research configuration or reported as calibration.

## 3. Settings and evidence required before development-pilot access (S1)

S1 is limited to the exact development-only pilot scope separately authorized by the researcher. It does not open D_shift or D_test.

| Item | Required setting/evidence | Scientific justification | Responsible role | Required approval | Dependency/release stage |
|---|---|---|---|---|---|
| Pilot purpose and scope | Exact A1a direct-size evidence question, permitted data roles, target cohorts, outputs, exclusions and stopping rule | Prevent pilot from becoming unbounded model/policy tuning | RES | Researcher pilot authorization; ENG verifies boundary | Before S1 |
| Actual training-size schedule | Every required inner-OOF training size, fold/candidate schedule, fit/evaluation instance, inner group structure and deterministic candidate order | A1a requires evidence at actual sizes; no interpolation, extrapolation or monotonicity | RES proposes; ENG verifies | Researcher approves schedule | Before S1 |
| A1a comparator and score contract | Frozen split-training-only equal-engine binary event-frequency climatology; identical eligible rows; binary failure-within-30 target; complete paired engine scoring | Makes Brier differences comparable and avoids in-sample baseline leakage | RES; ENG verifies | Researcher approves protocol | Before S1 |
| A1a reporting plan | All attempts, engines/rows, fit/class/branch support, absolute Brier and comparator, paired engine dispersion, stability, log loss, signed/absolute CIL, weighted AP/prevalence, missingness and failures | Prevent selective reporting and preserve provisional evidence limitations | RES; ENG verifies | Researcher approves mandatory report | Before S1 |
| Cohort coverage definition | Distinct trajectories, eligible rows, target/class representation and fit/branch/diagnostic applicability for each required pilot and final shift cohort | Support must represent meaningful cohorts, not just a nominal engine count | RES proposes; ENG checks feasibility | Researcher approves definitions | Before S1 |
| Single-engine influence tolerance | \(\eta\in(0,2)\) by cohort purpose where distinct purposes justify distinct values; derive \(2/m\leq\eta\) from maximum interpretable replacement change in Brier contrast | Fixed-score arithmetic sensitivity only; not a CI, power, refit stability or observed margin | RES justifies; ENG reviews | Explicit researcher approval | Before S1 |
| Original B1 support | \(n_{min}\), class/bin support, matched row/engine requirements and meaningful representation of reference-action strata | Prevent accidental unanimity and unsupported comparison claims; preserve original support | RES justifies; ENG verifies | Researcher approves values | Before S1 / freeze before B1 construction |
| Legal reserve and exclusion ledger | Per-fold inspected reserve, protected IDs, exclusions, allowed predictor-side engines, nonempty inner groups and all lawful candidate manifests | Ensure inspected development engines remain predictor-side and no validation engine is inspected | ENG constructs from authorized IDs; RES checks A1b | Researcher authorizes IDs/access | Before S1 |
| S_plan feasibility rationale | Actual candidate count arithmetic, required H/q/g conditions where applicable, fit feasibility, class/branch support, diagnostic plan and first-admissible local order | Necessary minima alone do not prove an admissible 60-engine allocation | RES + ENG | Researcher accepts rationale before manifest confirmation | Before S1; evidence completed during S1 |
| Pilot data release | Exact read-only development-engine scope, role mapping and audit log; D_shift and D_test excluded | Protect one-time independent validation and final test | ENG custodian/access owner | Separate researcher authorization | S1 release only |

### A1a pilot decision rule

For each predeclared actual required size and every required fit/evaluation instance, all paired engine scores must be valid and the observed equal-engine mean Brier difference must be strictly negative. A zero or positive mean fails that direct-size screen. Missing engines cannot be deleted; repeats/cycles do not add independent support. This evidence is provisional and makes no population, practical adequacy or full-fit claim.

### S_plan decision

S_plan is PASS only if the prospectively justified cohort influence/coverage requirements are met in planned counts, A1a pilot evidence and fit feasibility are established, original support and diagnostic plans are specified, and the legal reserve/roles and fold-local B1 construction path are verified. Restricted search failure or missing rationale is INCONCLUSIVE. INFEASIBLE requires a necessary contradiction or certified exclusion of every lawful candidate under justified requirements. ENG verifies; researcher confirms exact counts, IDs and manifest hash irreversibly before final fitting or D_shift access.

No D_shift outcome may be accessed, inspected or used for pilot tuning, support selection, allocation, thresholds or tolerances.

## 4. Settings and prerequisites before final fit, one-time D_shift validation and D_test evaluation (S2/S3)

| Item | Required setting/evidence | Scientific justification | Responsible role | Required approval | Dependency/release stage |
|---|---|---|---|---|---|
| Exact immutable role manifest | Per-fold D_pred/D_tune/D_shift/D_test IDs, reserve/exclusion ledger, inner OOF assignments, persistent IDs and hash | A1b/D; no role overlap within fold, preserve 20/20/60 and one-time D_shift | ENG prepares; RES checks | Researcher irreversible confirmation | Before final fit and any D_shift access |
| Frozen predictor/full-fit lineage | Predictor artifact/config/features, target, training IDs/counts, OOF lineage and deterministic mapping | Preserve one frozen sensor predictor; no full-fit extrapolation from pilot | CDX may produce only after authorization; ENG audits | Researcher fit authorization | Before S2 |
| Value estimator and calibration | Estimator type/config, monitor-observable inputs, state bins, branch generation, fixed continuation, post-reply rule, D_tune calibration scope and hashes | D-006; no raw sensor or future data at monitor; fixed post-reply continuation | RES specifies; CDX implements if authorized; ENG audits | Researcher numerical/fit approval | Freeze before D_shift |
| Four-outcome loss and profiles | Premature/timely/late/missed weights, positive missed penalty, profile A/B settings, warning thresholds | D-005 constrained loss; no separate byte-price coefficient | RES justifies; researcher decides; ENG checks | Explicit researcher approval | Freeze before D_shift |
| Sender and interaction settings | Edge trigger/delta, max silence, initial report, push coalescing, request-age, same-cycle mask, reply reset and event ordering | Preserve D-007/D-008/D-011 and common causal event protocol | RES + ENG; CDX if authorized | Researcher approves numerical settings | Freeze before D_shift |
| Packet costs and shared budget | Common packet encoding, serialized sizes for push/request/reply/alarm/config/startup, G/K, exact fractional representation, initial balance, affordability and alarm charge once | D-009/D-010; byte accounting only, not latency/energy/physical traffic | ENG implements/validates; RES checks | Researcher approves numeric costs and budget | Freeze before D_shift |
| State grid and exact feasibility | Bins/boundaries, exact feasible-action signatures, parent hierarchy, deduplication and deterministic lookup order | Preserve matched comparison meaning and fold-local family | RES specifies; ENG verifies | Researcher approves settings | Freeze before B1 construction |
| B1 support and family | Original n_min, all supported J_k members, exact reference-action strata, matched rows/engines, parent families, unsupported handling, ranking tolerance and tie priority | Complete family, strict W_i<0, mean-based ranking and feasible reference fallback | RES specifies; ENG verifies; CDX implements if authorized | Researcher approves numerical support/ties | Freeze before D_shift; deployment artifact frozen |
| Arithmetic and reproducibility | Exact sign convention, numeric precision, no rounding into eligibility, deterministic ties, software versions, seeds relevant to actual randomized components | Ensure strict B1 sign and reproducibility; no deployed D-015 bootstrap settings | ENG specifies/verifies; RES reviews | Researcher approves conventions | Freeze before D_shift |
| Essential A1c scoring | Five distinct fold contrasts, identical eligible rows, actual full-fit probabilities, D_pred-only climatology, complete finite scores and nonzero denominators | All five observed fold means strictly negative; no pooled rescue or inferential bounds | RES defines; ENG verifies | Researcher approves locked protocol | Before D_shift opening |
| Mandatory diagnostics/applicability | Full list of Section 4.7.3–4.7.5 measures, E_req/E_score/E_zero, CE/C_mass, fallback/backoff, R3 IB/OC/NV, warning outcomes/loss/bytes and availability reasons | Mandatory transparent reporting; demoted metrics have no hard tolerance gate | RES defines; ENG checks | Researcher approves applicability/reporting register | Freeze before D_shift |
| Optional interval (if any) | Separate estimand, target, law, multiplicity, positive fixed scales, all-replicate validity, RNG/quantile conventions | Optional diagnostics only; not deployed B1 eligibility or essential A1 gate | RES justifies; ENG reviews | Separate researcher approval | Before relevant diagnostic calculation |
| Noninterference/custodian audit | Actual access permissions, data release, fold-local artifacts, no foreign outcome/count/PASS feedback, no human-mediated cross-fold leakage, terminal stop and one-time ledger | D; operational isolation must be demonstrated, not assumed | ENG | Researcher authorizes access; ENG signs audit | Before D_shift access |
| PREREG lock | v0.3.0 alignment, all required values justified/approved, exact manifest and hash, complete reporting and invalid-run rules | No tuning or changes after one-time validation | RES prepares; ENG verifies | Separate explicit researcher lock approval | Immediately before D_shift release |
| One-time D_shift release | Authorized sealed cohort, immutable run/config hash, access log and no-retry control | A1c is one-time independent validation | ENG custodian; CDX execution if authorized | Separate researcher release approval | S2 one-time release |
| A1c and structural outcome | All five DeltaHat_k<0; all structural checks and mandatory reporting complete; valid B1 construction/deployment; reference-only only if legitimately empty/no eligible deviation | Essential finite-benchmark acceptance, no population or familywise claim | ENG validates; RES interprets | Researcher confirms gate result | Before D_test |
| Final D_test clearance | Frozen systems, valid A1c/structural PASS, valid B1 or legitimate reference-only policy, final artifacts and reproducibility audit | Protect final held-out comparison | ENG | Separate researcher authorization | S3 only |

## 5. Explicitly dormant or excluded

- D-013 remains dormant and unapproved; no automatic fallback.
- No population skill certification, population precision/power requirement or statistical familywise guarantee.
- No deployed D-015 bootstrap eligibility, global critical values, cross-fold outcome-derived thresholds or bootstrap confidence settings.
- No numerical setting is activated by J4 or this register.
- No synthetic implementation, development-pilot access, final fit, D_shift opening, D_test opening, PREREG lock or Phase 3B is authorized by this document.

## 6. Ownership summary

- **RES:** scientific justification, definitions, preregistration text and interpretation; no code or access release.
- **ENG:** feasibility, implementation contract, noninterference/custodian audit, technical verification, metric applicability and release checks.
- **CDX:** implementation and execution only after separate explicit researcher authorization and ENG contract; no methodological choices.
- **Researcher:** approves numerical values, allocation/manifest, each data release, PREREG lock, deviations and final D_test clearance.

**Current conclusion:** methodology adopted and documentation integrated; execution readiness remains INCONCLUSIVE. No empirical result or technical readiness is claimed.
