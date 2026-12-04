# [RES] Bounded J1–J3 benchmark methodology simplification v0.1

Date: 2026-12-01
Verdict: CONDITIONAL — proposed methodological direction, not adopted; empirical feasibility not established.
Publication note: this document records the J1–J3 proposal already returned to the researcher in the preceding RES response. Publication only; no further research, methodology revision or execution. The associated matrix and handoff transcribe that proposal and identify its unresolved adoption conditions.
Authority: handoffs/researcher_J1_J3_bounded_simplification_authorisation.md.
Input RES HEAD a7e3adba0c345be743641ec3268080f25b877525; prior scientific justification 4affe2409d89da23682b18f7f7e3451ed498280f and researcher handoff; normative v0.2.4 + v0.2.5 erratum + approved R3–R5 clauses of v0.2.6; amendment matrix; D-014/D-015; ENG final changed-clause verification ddf78959ec4f7f71bb88f0aa1711d91940cc0600; researcher R1 conditional approval in principle 9a171633a05b62ddad1e2599fa130f4d6f2abc16.
Companion matrix: proposal/phase3a_J1_J3_gate_clause_matrix_v0.1.md.
Existing approved rules remain binding until explicit adoption. J1 in principle for benchmark-only claims; J2/J3 commissioned proposal/investigation; J4 deferred. No R1 formal adoption, numerical activation or execution.

## 1. Objective and J1 predictor adequacy

The objective is a scientifically defensible comparison of agentic semantic communication policies on FD001, rather than industrial predictive-maintenance certification. Preserve all frozen choices, including common predictor across policies, engine-level roles, warning outcomes, communication budget and accounting.

Proposed benchmark acceptance criterion: directional binary Brier skill against frozen training-only equal-engine climatology on identical independent evaluation engines/cycles. For required fold k, define paired difference Delta_BS,k = mean_engine(BS_model,e,k - BS_climatology,e,k). Require valid simultaneous upper bounds U_k(Delta_BS,k)<0. This is a proposed full-fit acceptance criterion for R1, not a change to the already approved R2 provisional evidence interpretation.

Report absolute Brier, predictor calibration and learning-curve stability descriptively. Log loss and average precision complementary diagnostics. Do not introduce an arbitrary absolute Brier ceiling. Claims limited to comparative benchmark performance with evidence of directional predictive skill; no claim of industrial safety, operational reliability or maintenance utility. Proper scoring supports the metric, not a universal practical adequacy threshold [1]. This proposal does not supply a practical loss ceiling or establish evidence that skill will pass.

## 2. J2 gate classification and consequences

The companion matrix records the proposed classification of the existing metrics and safeguards. Essential predictor acceptance, structural integrity and existing D-015 deployment remain distinguished from descriptive evidence. All existing measurements remain in reporting, including support, availability and limitations. Descriptive does not mean optional.

Proposed consequences:
- Structural validity failure: stop affected execution, no valid experimental claim.
- Essential predictor gate failure or inconclusive: stop progression to final evaluation.
- Unsupported learned deviation: execute existing feasible D-015 reference fallback; no unsupported action promotion.
- Descriptive metric unavailable: report undefined status, reason and coverage; no invented zero, silent denominator change or omitted measurement.
- Reference-only operation: report explicitly; no learned-agent advantage claim.

The proposal changes acceptance consequences for metrics that currently are mandatory. Under the currently approved rules R4 strict zero-score stop, R5 zero/undefined-scale and other validity stops, and the complete existing all-pass gate remain binding. The proposed treatment of unavailable descriptive metrics is contingent on explicit adoption of changed acceptance scope/consequences. It is not a waiver of R4/R5. The proposal does not itself authorise reference-only operation as a way to bypass failed current gates or final-evaluation clearance. The exact adoption consequences require researcher decision and focused ENG verification. No D-015 change.

## 3. J3 fold-local primitive bounds

For outer fold k, D_e,k=BS_model,e,k-BS_base,e,k is a paired engine-level quantity in [-1,1]. Under justified fold-local independent-engine sampling, the conservative one-sided upper bound is
\[
U_k=\overline D_k+2\sqrt{\log(1/\alpha_k)/(2m_k)}.
\]
Here m_k is independent contributing-engine count. For simultaneous coverage across the five fold-specific targets require sum_k alpha_k<=alpha. The union bound does not require independence between fold-specific coverage events, but each local confidence bound must itself be valid. This is the fold-local proposal described in the prior scientific justification: condition each local inference only on that fold's lawful development information and frozen artifacts; do not assume conditioning on all cross-fold fits or global acceptance preserves local independence. No cross-fold outcome feedback or pooled independent-occurrence claim. B2 remains unverified.

Nonregular absolute values/maxima: bound signed additive primitives and propagate uncertainty where appropriate, rather than directly applying an unjustified bootstrap to nonsmooth maps [5]. Constant observations: a bounded concentration radius stays positive even if sample variance is zero; no invented epsilon scale or certainty claim. Sparse support: report metric-specific unique-engine counts and undefined quantities. Cycles, resamples and repeated fold appearances never count as independent engines. Variance-sensitive methods may help only under independently justified assumptions [3]. Dependence due to shared training sets motivates caution [4]. No method is activated. R5 remains binding until separate explicit adoption of a justified alternative; no exemption from its current stops.

## 4. Prospective feasibility

Illustration only (not selected confidence, counts, error allocation or precision): five fold-specific tests, alpha=.05, equal allocation alpha_k=.01. The bounded radius is 2 sqrt(log(100)/(2m)). For m=59 (optimistic structural ceiling, not feasible allocation) radius approximately .395; for m=30 approximately .554; for m=13 approximately .842. A directional PASS under this illustrative bound requires observed mean paired difference strictly below negative radius. The 13-engine illustration also records the displayed slider value from the preceding response, not an allocation choice. More generally the radius depends on actual count and alpha_k. No evidence that FD001 achieves such skill, independent support or required precision. Actual m is less than 60 because p+m=60 and both positive; actual OOF capacity and support impose further constraints. Failure of sufficient conservative bound does not prove impossibility; variance-sensitive alternatives require justification and are not adopted.

No numerical minimum support or allocation certified. Prospective precision for any adopted essential family and support/availability of all descriptive metrics remain to be justified. Full existing family remains binding pending adoption. Fold-local validity, actual data access/release (B2) and engineering readiness (B5) unresolved. Verdict CONDITIONAL for methodological direction, not READY or demonstrated feasible.

## 5. Proposed integrated workflow (not adopted)

1. Development-only feasibility: directly supported OOF training sizes, prospective precision for proposed essential inference family, descriptive support planning; no real data access now. No monotonic learning-curve assumption or full-fit imputation.
2. Provisional allocation: ENG verifies evidence; researcher confirms immutable exact counts/IDs before final fitting and any independent validation access. Preserve five frozen test/tune memberships and 20/20/60 split structure. No actual manifest generated.
3. Frozen predictor/policy preparation: fit only on authorised development engines, perform permitted tuning, freeze configurations and comparator.
4. Preregistration and authorization: separate researcher approval, technical verification and access release; no lock now.
5. One-time independent validation: check proposed essential acceptance and structural validity, report every descriptive metric with support and limitations. Existing all-pass gate and R4/R5 remain binding unless explicitly revised.
6. Final held-out evaluation: only following required acceptance and separate authorization. Preserve D-015 fallback and report actual learned-deviation coverage; reference-only operation explicitly labelled, no claimed learned advantage. No alternative manifest, refit, retune, retry, reopening or outcome-driven redesign.

## 6. Remaining researcher decisions (one package)

J1: exact benchmark-only predictor acceptance criterion (directional full-fit skill; absolute Brier descriptive).
J2: exact gate classification and consequences of unavailable diagnostics, including how current mandatory R4/R5 stops and reference-only operation are to be treated in a future adopted design. No present waiver or adopted replacement.
J3: whether to adopt a justified validation-only fold-local inference framework. Support/validity/precision still require justification.
Integration: later formal R1 adoption and exact amendments, deferred J4; separate authority. No previous resolved finding reopened.

Shortest path remains focused ENG verification of this proposal only, then consolidated researcher decision; no automatic adoption or execution. If support/precision/validity cannot be justified, stop INCONCLUSIVE rather than implement.

## 7. Academic foundations retained from preceding proposal

[1] Gneiting T, Raftery AE. Strictly Proper Scoring Rules, Prediction, and Estimation. JASA 2007. https://doi.org/10.1198/016214506000001437
[2] Hoeffding W. Probability Inequalities for Sums of Bounded Random Variables. JASA 1963. https://doi.org/10.1080/01621459.1963.10500830
[3] Maurer A, Pontil M. Empirical Bernstein Bounds and Sample Variance Penalization. COLT 2009. https://arxiv.org/abs/0907.3740
[4] Bengio Y, Grandvalet Y. No Unbiased Estimator of the Variance of K-Fold Cross-Validation. JMLR 2004. https://jmlr.org/papers/v5/grandvalet04a.html
[5] Fang Z, Santos A. Inference on Directionally Differentiable Functions. Rev Econ Stud 2019. https://doi.org/10.1093/restud/rdy049
References are inherited from the preceding J1–J3 response and earlier scientific investigation; no new literature search or appraisal performed during publication. These support statistical principles, not empirical FD001 feasibility.

## 8. Preservation and stop

Existing approved rules remain binding. No formal adoption of J1–J3/R1, no new settings, code/tests/experiments, data access, allocation, decision-log integration, PREREG lock, merges or Phase 3B authorization. D-013 dormant; A–D, R2–R5 and ENG-001/002/005 not reopened. Stop after publication and focused verification handoff.
