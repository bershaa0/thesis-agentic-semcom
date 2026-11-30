# [ENG] Independent Consistency Review — Agent Decision Models v0.2.3

**Date:** 2026-11-30  
**Repository:** `bershaa0/thesis-agentic-semcom`  
**Review branch:** `eng/agent-decision-models-v0.2.3-review`  
**Reviewed RES baseline:** `6eb3521a566ca6f804a257b15b3a44dd95146982`  
**Specification:** `proposal/agent_decision_models_v0.2.3.md`  
**Decision log:** `context/02_DECISIONS.md`  
**Researcher brief:** `proposal/researcher_decision_brief_v0.1.md`  
**Preregistration:** `experiments/PREREG.md` — unlocked  
**Review type:** independent engineering / mathematical consistency / implementation-readiness review  
**Verdict:** **NOT CLEARED — corrections and clarifications required before Phase 1 can exit.**  
**Implementation status:** CDX remains blocked. No Python implementation was changed.

---

## 1. Executive assessment

RES has correctly completed the Phase 0 decision-recording work. The repository records D-005–D-012 and D-015 as approved, D-014 as approved in principle only, D-013 as dormant/unapproved, and preserves the earlier D-009 entry. The decision log, researcher brief, and unlocked PREREG draft largely agree.

The core event protocol and communication-budget principles are technically implementable. In particular, the same-cycle push/request mask, reply-reset semantics, coalesced pending-push state, once-only alarm accounting, and rate-plus-burst token-bucket definition are represented consistently in the main specification.

However, this review found two clear blockers and three material specification gaps:

1. **D-015 upper-confidence-bound bootstrap sign is reversed** in Section 4.8.3. The current formula uses the wrong tail for the stated upper confidence bound under the positive exponential multiplier bootstrap.
2. **Section 17.6 contains stale approval statements** that directly contradict the v0.2.3 status, decision log, brief and PREREG.
3. Section 6 does not fully define the supported-action handling for (V_0) when one or both feasible no-request action estimates are unsupported.
4. The supported calibration-bin mass (C_{mass}) is undefined when an engine has zero scored branch forecasts; the validation gate does not explicitly settle that case.
5. D-014's validation-minimum calculation must distinguish a per-fold (D_{shift}) count from the number of unique persistent engine clusters across the repeated outer folds.

The first two findings prevent a clean consistency sign-off. Findings 3–5 must be resolved before implementing the affected decision-value and validation/allocation logic. They do not justify selecting numerical values now.

---

## 2. Review scope and evidence

The following repository materials were inspected at the RES baseline:

- `ROADMAP.md`
- `context/00_CONTEXT.md`
- `context/01_STATE.md`
- `context/02_DECISIONS.md`
- `proposal/agent_decision_models_v0.2.3.md`
- `proposal/researcher_decision_brief_v0.1.md`
- `experiments/PREREG.md`
- `handoffs/RES_to_ENG_researcher_approval_D005_D015_v0.2.3.md`
- `configs/default.yaml`
- Existing scaffold files under `src/thesis_lab/`
- `data/README.md`
- Prior raw-data audit: `handoffs/ENG_FD001_feasibility_preflight.md` on `eng/fd001-empirical-preflight`

The prior FD001 audit establishes 100 training engines and 20,631 rows, and reproduces the 20-test / 20-tune / 60-residual structure in each outer fold. It does **not** establish action support, a (D_{pred}/D_{shift}) allocation, state occupancy, fallback rates, or independent-validation precision. The raw training data and a four-role manifest are not present in the current repository branch.

This review did not execute experiments, inspect outer-test outcomes, select thresholds, choose numerical parameters, change frozen choices, or modify Python code.

---

## 3. Findings requiring action

### ENG-001 — D-015 bootstrap upper-bound tail is reversed

**Classification:** **IMPLEMENTATION-BLOCKING — mathematical correction required**  
**Location:** `proposal/agent_decision_models_v0.2.3.md`, Section 4.8.3, positive-weight simultaneous paired engine bootstrap.

The comparison is defined as:

[
Delta_iota =
	ext{candidate loss} - 	ext{reference loss},
]

so a beneficial deviation has (Delta_iota<0), and the decision rule requires an upper confidence bound below zero.

The current bootstrap replicate is:

[
M^{(b)} =
max_{iotainmathcal J}
left(widehatDelta_iota-
widehatDelta_iota^{*(b)}ight),
]

followed by:

[
UCB^{sim}_{1-alpha}(Delta_iota)
=widehatDelta_iota+q_{1-alpha}.
]

For a positive-weight multiplier bootstrap, the centred replicate error
(widehatDelta_iota^{*(b)}-widehatDelta_iota) approximates the sampling error
(widehatDelta_iota-Delta_iota). Therefore an upper confidence bound must use the upper tail of the bootstrap estimation error. The current expression takes the opposite sign. With positive exponential weights the bootstrap distribution need not be symmetric, so the two tails cannot be treated as interchangeable.

The validation-gate formula in Section 4.7.6 uses (g_m^{*(b)}-widehat g_m), which is the upper-tail direction for its stated upper bound. Section 4.8.3 should use the same direction for the action-value contrasts.

**Required correction for RES to confirm:**

[
M^{(b)} =
max_{iotainmathcal J}
left(widehatDelta_iota^{*(b)}-
widehatDelta_iotaight),
]

with the same inverse-ECDF quantile and:

[
UCB^{sim}_{1-alpha}(Delta_iota)
=widehatDelta_iota+q_{1-alpha}.
]

Alternatively, RES may provide a mathematically equivalent sign convention, but it must demonstrably produce a one-sided upper bound. Keep the finite family, shared positive engine multipliers, paired rows and conditional-inference scope unchanged unless separately justified.

**ENG disposition:** do not implement or use the current Section 4.8.3 decision gate until corrected.

### ENG-002 — Stale approval language in Section 17.6 contradicts v0.2.3

**Classification:** **IMPLEMENTATION-BLOCKING — specification/decision-record inconsistency**  
**Location:** `proposal/agent_decision_models_v0.2.3.md`, Section 17, especially the unresolved-issues item 6 and the paragraph immediately after it.

Section 17.6 states that:

- D-014 and D-015 remain proposals only;
- D-009 is the sole newly approved decision recorded in the decision log;
- the preregistration has not been modified.

These statements are stale and false for the v0.2.3 baseline. The same document's Sections 0, 16, 18 and 19, `context/02_DECISIONS.md`, the researcher brief, and `experiments/PREREG.md` correctly record D-005–D-012 and D-015 as approved, D-014 as principle-approved, and the preregistration as an updated but unlocked working draft.

The following sentence is also stale:

> “The v0.2.2 accounting clarification is submitted to [ENG] for review…”

The current ENG handoff is for v0.2.3 researcher approvals and consistency verification.

**Required correction:** RES should amend the stale Section 17 status statements in a successor specification. Do not edit v0.2.3 in place; preserve it as the historical baseline. The corrected text must agree with the append-only decision log and current PREREG status.

### ENG-003 — (V_0) does not define support handling for feasible no-request actions

**Classification:** **IMPLEMENTATION-BLOCKING for the request-value calculation/diagnostic; methodological clarification required**  
**Locations:** Specification Sections 4.8, 6 and 13; PREREG Sections 4.4 and 6.

Section 6 defines:

[
V_0(z,b)=
min_{ainmathcal A_0(z,b)}Q_	heta(z,b,a),
]

where (mathcal A_0) contains feasible WARN and WAIT actions. However, the estimator and paired-support procedure do not guarantee that every feasible action has a supported estimate in every state.

Section 4.8 defines fallback relative to the fixed-age reference action, but it does not say how the (V_0) minimum is formed when:
- only one feasible no-request action has a supported estimate;
- both feasible no-request actions are unsupported; or
- the fixed-age reference action is REQUEST and neither no-request deviation has adequate support.

Section 13's diagnostic says to use a fixed-threshold fallback if neither no-request action is supported, but does not specify the one-supported/one-unsupported case. Nor does it state whether Section 6's (V_0) is merely a descriptive decomposition or is directly used in deployed action selection.

**Required clarification:** RES must state:
1. whether (V_0) is calculated only over supported feasible no-request actions;
2. what happens if exactly one such action is supported;
3. what happens if none is supported;
4. whether the fixed-age reference action or a separate fixed-threshold rule is the fallback; and
5. whether (NV^{ref}) is diagnostic only or an operative request-selection criterion.

Do not assign zero, infinity, or an invented loss to an unsupported action. The clarification must preserve the approved reference-action-stratified comparison rule and not create a new numerical threshold.

### ENG-004 — (C_{mass}) is undefined for an engine with zero scored branch forecasts

**Classification:** **IMPLEMENTATION-BLOCKING for the independent validation gate; denominator rule required**  
**Location:** Specification Section 4.7.4 and Section 4.7.6; PREREG Section 6.

The supported-bin-mass definition uses:

[
C_{mass}=
rac{1}{|E_{score}|}
sum_{ein E_{score}}
rac{N^{supported}_e}{N^{scored}_e}.
]

The text does not define (E_{score}) or the gate result when an engine has (N^{scored}_e=0). Such an engine can have nonzero monitor decision points but no supported scored branch forecasts. The Section 4.7.6 condition that every required replay has nonzero decision points does not resolve this denominator.

**Required clarification:** define the engine cohort in (E_{score}), explicitly report engines with zero scored forecasts, and state whether their presence makes the calibration-mass metric inconclusive/failing or is handled by another preregistered rule. Do not silently omit these engines or assign an invented score. Preserve the separate fallback/unsupported-state reporting.

### ENG-005 — D-014 minimum must be defined on the repeated-fold engine-cluster structure

**Classification:** **PHASE-3 ALLOCATION BLOCKER; not a reason to choose counts now**  
**Locations:** Specification Sections 4.7.1, 4.7.6 and 4.9; Section 14.1; PREREG Sections 5.2–5.3.

The specification correctly says that engines can rotate roles across outer folds and that pooled inference must cluster by persistent engine ID. However, (n_{shift,min}) is not explicitly identified as either:
- a minimum number of (D_{shift}) engines **per outer fold**, or
- a minimum number of **unique persistent engine IDs across the pooled validation family**.

These are not interchangeable. The same engine can appear in (D_{shift}) in one fold and (D_{test}), (D_{pred}), or (D_{tune}) in another. Five per-fold (D_{shift}) counts cannot be multiplied by five and treated as independent clusters.

**Required clarification before Phase 3 allocation:**
- Define the per-fold (D_{shift,k}) count and the union of persistent IDs used in the validation family.
- Define whether the precision target applies per fold, to the pooled validation family, or both.
- Make the precision calculation and bootstrap use the same persistent-engine clustering and fold-dependence structure.
- Evaluate candidate five-fold role manifests jointly; do not infer global precision from per-fold counts alone.

The existing rule remains binding: preserve 20 (D_{test}) and 20 (D_{tune}) engines per fold, use the residual 60 for (D_{pred}+D_{shift}), and report infeasibility if the evidence-derived minima cannot both be met.

---

## 4. Non-blocking engineering clarifications

### ENG-006 — Placeholder defaults must not be mistaken for approved numerical settings

**Classification:** **NON-BLOCKING CLARIFICATION; enforce before experimental execution**  
**Location:** `configs/default.yaml`, `experiments/PREREG.md`, and the implementation configuration contract.

The YAML contains example packet costs (8/4/8/8/4 bytes), a budget grid (50/100/200/400) and burst cap (32). The file labels itself as a source of frozen choices, while the PREREG correctly leaves these numerical values unlocked and D-009's alarm size unapproved.

Treat these YAML values as **scaffold placeholders only**. They must not be used to claim approved packet costs, a locked budget grid, or a confirmed burst cap. Before any experiment, the final locked PREREG and versioned run configuration must agree. A future configuration cleanup should separate frozen choices from unapproved calibration placeholders.

### ENG-007 — Existing Python files are scaffolds, not v0.2.3-conforming implementation

**Classification:** **NON-BLOCKING for this consistency review; mandatory Phase-2 implementation work**

The existing code was inspected only to define the implementation contract. No code was changed.

- `src/thesis_lab/data.py`: `engine_folds` returns only train/tune/test. The returned train pool is the residual 60-engine pool; it is not yet a four-role (D_{pred}/D_{tune}/D_{shift}/D_{test}) manifest.
- `src/thesis_lab/predictor.py`: predictor functions are unimplemented; `fit_frozen_predictor(train_df, tune_df)` has a tune-data argument that must not be used to fit or calibrate the predictor under the v0.2.3 role boundary. Predictor fitting must use (D_{pred}) only; tuning data may be used for declared policy/state calibration.
- `src/thesis_lab/messages.py`: the current TokenBucket starts at zero rather than full (K), uses floating-point accrual, and is separate from ByteLedger. It does not yet satisfy D-009/D-010's full initial balance, exact accrual, one shared budget manager and atomic request/reply requirements.
- `src/thesis_lab/replay.py`, `policies.py` and `agent.py`: replay and agent/policy logic remain unimplemented placeholders.
- `src/thesis_lab/stats.py`: its ordinary paired percentile bootstrap for timely-rate differences is not the D-015 positive-weight simultaneous max-statistic procedure. It may remain useful for a separate descriptive paired outcome analysis, but must not be reused as the action-selection inference engine.

These are expected development tasks, not changes requested of RES in this review. Phase 2 must implement and test the approved contract only after Phase 1 clearance and researcher authorisation.

---

## 5. Confirmed consistent elements

Subject to ENG-001–ENG-005 being corrected/clarified, the following parts of the current design are consistent across the specification and decision records:

| Area | ENG assessment |
|---|---|
| D-005 objective | Constrained four-outcome warning-loss minimisation under the shared budget; the provisional separate (lambda_B) term is expressly superseded. |
| D-006 predictor boundary | The four-outcome estimator is downstream and monitor-observable; the single frozen raw-sensor predictor is retained. |
| D-007 same-cycle request mask | A successful current-cycle push delivers (p_t) before the monitor decision and removes redundant REQUEST. |
| D-008 reply reset | A successful reply resets the sender's semantic-delivery reference and clears pending push; the primary comparison is the total interactive-system effect. |
| D-009 accounting | Alarm delivery to the common logical sink is charged once as its own category and included in the shared total. |
| D-010 bucket | Rate-plus-burst token bucket, full initial balance, exact fractional accrual and atomic request/reply are specified mathematically. |
| D-011 pending push | One coalesced pending flag; successful push/reply clears it; next affordable push transmits latest current risk. |
| D-012 profiles/ties | Both urgency profiles are paired on every held-out engine; deterministic tie order is stated; numerical tolerance remains open. |
| D-013 | Dormant/unapproved; no automatic activation after failure or inconclusive validation. |
| D-014 principle | Distinct engine-disjoint validation role and 20/20/60 per-fold structure are clear; allocation remains unapproved. |
| D-015 structure | Actual row-specific reference action, exact feasibility signature, common matched rows, finite family and shared persistent-engine multipliers are specified; the UCB sign in ENG-001 must be corrected. |
| PREREG | Correctly remains an unlocked draft; numerical calibration, role counts and IDs remain open. |
| Frozen choices | No change to predictor identity/target, primary [5,30] window, split-before-windowing, application-byte accounting or common packet encoding is required by the v0.2.3 approvals. |

---

## 6. Phase-1 disposition and required RES response

**Phase 1 status: NOT COMPLETE.**

RES should publish a successor specification (do not overwrite v0.2.3) that:

1. Corrects the D-015 bootstrap upper-tail sign (ENG-001).
2. Removes stale approval language and reconciles Section 17 with the actual researcher dispositions (ENG-002).
3. Defines support-aware (V_0)/request-value handling (ENG-003).
4. Defines the zero-scored-engine rule for (C_{mass}) and the independent validation gate (ENG-004).
5. Clarifies the per-fold versus pooled persistent-engine interpretation for (n_{shift,min}) before Phase 3 (ENG-005).

ENG will then re-review the successor. Numerical parameters, allocation counts and engine IDs must remain open until the approved evidence-based procedures establish them.

**No implementation is authorised by this report.** CDX remains blocked. PR #2 remains open and unmerged.
