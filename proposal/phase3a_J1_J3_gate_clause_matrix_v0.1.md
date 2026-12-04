# J1–J3 gate classification and changed-clause matrix v0.1

Date: 2026-12-01
Companion: proposal/phase3a_J1_J3_benchmark_simplification_v0.1.md at c7c740b2e3c51ecbfb3fa621b336693791874e34.
Status: PROPOSED ONLY. Records the preceding RES proposal; no additional methodological revision. All existing mandatory gates and R4/R5 validity stops remain binding until explicitly adopted amendments. Every metric remains reportable with support and availability; no silent waiver.

## 1. Gate-versus-diagnostic classification

| Component | Proposed classification | Rationale / consequence |
|---|---|---|
| Full-fit binary Brier skill | Essential acceptance gate | Evidence of informative common predictor for benchmark; failure/inconclusive stops final evaluation |
| Engine-role independence | Structural validity | Prevent leakage |
| Predictor/artifact integrity | Structural validity | Same frozen predictor, traceable fits |
| Nonzero required replay decision counts | Structural validity | Required replay denominators must exist |
| Causality and absence of leakage | Structural validity | Fair lawful evaluation |
| Communication-budget compliance | Structural validity | Core research constraint |
| Common packet accounting | Structural validity | Fair policy comparison |
| D-015 matched comparison support | Structural validity | No unsupported action estimates used for deviation |
| D-015 deviation eligibility | Existing mandatory deployment rule | Unchanged; reference fallback if no supported eligible deviation |
| Absolute binary Brier | Descriptive diagnostic | No justified universal ceiling; report score |
| Predictor calibration | Descriptive diagnostic | Report forecast quality without industrial certification |
| Learning-curve stability | Descriptive diagnostic | Report variation, not full-fit extrapolation |
| Log loss and average precision | Descriptive diagnostic | Complement Brier |
| Mean per-engine occupancy TV | Descriptive diagnostic | Characterize state shift |
| Mean per-engine max cell difference | Descriptive diagnostic | Characterize state shift |
| Aggregate occupancy TV | Descriptive diagnostic | Characterize joint distribution shift |
| Aggregate max cell difference | Descriptive diagnostic | Characterize joint distribution shift |
| Marginal risk differences | Descriptive diagnostic | Characterize predictor shift |
| Warning-threshold crossing differences | Descriptive diagnostic | Characterize decision-relevant shift |
| KS and Wasserstein distances | Descriptive diagnostic | Risk distribution summaries |
| Received-risk-change distributions | Descriptive diagnostic | Semantic stream differences |
| Four-outcome Brier difference | Descriptive diagnostic | Downstream forecast quality, not operational certification |
| All four classwise CIL gaps | Descriptive diagnostic | Report calibration errors |
| Reliability gap CE | Descriptive diagnostic | Report supported-bin calibration and limitations |
| Supported calibration-bin mass | Descriptive diagnostic | Report coverage/support, no fabricated mass |
| Overall unsupported fallback rate | Descriptive diagnostic | Quantify actual reference reliance |
| Eligible-only unsupported fallback rate | Descriptive diagnostic | Quantify fallback among eligible decisions, retain no-eligible accounting |
| Exact and pooled lookup rates | Descriptive diagnostic | Report support hierarchy reliance |
| Backoff-level reliance | Descriptive diagnostic | Report pooling and limitations |
| REQUEST-value decomposition IB/OC/NV | Descriptive diagnostic | Existing R3 diagnostic-only definitions |
| Request decision-change rate | Descriptive diagnostic | Existing R3 denominator and availability rules |

Preserve all reporting across required folds, policies, profiles, streams, configurations, classes/actions and original applicable scope; supporting counts, matched rows/engines, class-bin support, five lookup status categories, absent/under-supported bins, nonzero-decision and zero-score reasons, maximum engine summaries and other required diagnostics are not removed. Preserve first-warning outcomes, loss, byte categories and paired policy comparisons as the final scientific outcomes, not new validation acceptance thresholds. No change to D-015 family, comparison rule, backoff or fallback.

Consequences transcribed from the report: structural failure => stop affected execution, no valid claim; essential predictor failure/inconclusive => stop; unsupported learned deviation => existing reference fallback; unavailable descriptive metric => report undefined/reason/coverage; reference-only => label explicitly, no learned-agent advantage claim. Proposed descriptive classification does not itself permit final test following current gate failure. Current strict R4/R5 consequences remain operative until explicit adoption. Exact future treatment of unavailable diagnostics and reference-only operation remains a researcher decision; no silent denominator change or gate waiver.

## 2. Changed-clause matrix

| Current location | Proposed change | Status / preservation |
|---|---|---|
| v0.2.6 section 1.2; 3A design sections 4–5 | Prospective precision focused on proposed essential inference family; descriptive support planning retained | R1/J2 draft only; current complete-family requirement binding |
| v0.2.6 section 1.4 | Directional full-fit Brier gate, absolute Brier descriptive | J1 in principle; R1 not adopted; R2 unchanged |
| v0.2.4 section 4.7.6 | Distinguish mandatory acceptance, structural validity and descriptive diagnostics | J2 proposal; all current gates binding |
| v0.2.6 section 4 / v0.2.4 section 4.7.4 | Preserve class-bin counting and required-cohort definition; any changed acceptance consequences explicitly approved separately | R4 strict current zero-score stop unchanged |
| v0.2.6 section 5 / v0.2.4 section 4.7.6 | Investigate validation-only fold-local primitive bounds and simultaneous union coverage | J3 proposal; R5 and its validity stops binding, no substitute adopted |
| D-014 / PREREG sections 5, 6, 11 | Proposed staged allocation, scope and validation sequence would require later explicit integration | J4 deferred; original records unchanged |
| v0.2.5 erratum, D-015 and section 4.8 | None | Unchanged |
| Sections 6 and 13 / v0.2.6 section 3 | None | Approved R3 definitions unchanged |
| Frozen architecture, predictor, dataset roles, budget, warning outcomes | None | Unchanged |
| Immutable manifest, one-time validation, no retry | None | Preserved |

No normative patch applied. No R1 or J1–J3 adoption, no numerical activation or actual allocation. See companion report for references, inference assumptions, capacity limits, unresolved decisions and complete proposed sequence.
