# [ENG] FD001 Empirical Feasibility Preflight — Access Blocked; No Empirical Claims

**Date:** 2026-11-30  
**Repository:** \`bershaa0/thesis-agentic-semcom\`  
**Specification:** \`proposal/agent_decision_models_v0.2.1.md\`  
**User-reported data directory:** \`03_Data/Raw/\`  
**Required deliverable:** \`handoffs/ENG_FD001_feasibility_preflight.md\`  
**Status:** NOT EXECUTED — the reported Codespace directory is not accessible through the connected repository or execution environment used for this review.

---

## 1. Executive conclusion

**Empirical FD001 feasibility is NOT YET ESTABLISHED.**

The user reports that the four original NASA C-MAPSS FD001 files are present in the live Codespace at \`03_Data/Raw/\`. The current review environment has GitHub repository access but no live Codespace filesystem/terminal connector. The reported directory and files are not present in any repository ref inspected, and they are not mounted in the local execution environment.

Accordingly, ENG did **not** read, hash, parse, copy, modify or otherwise inspect the raw dataset. No empirical dataset count, action-support count, occupancy statistic, backoff rate, fallback rate, Brier score or bootstrap result is claimed in this report.

This is an access limitation, not evidence that the files are absent from the user's Codespace.

The methodology remains mathematically specified and structurally plausible, but empirical feasibility is **unverified**. CDX remains blocked.

## 2. Access and file inventory verification

### 2.1 User-reported inventory

| File | User-reported location | Review status |
|---|---|---|
| \`train_FD001.txt\` | \`03_Data/Raw/\` | Not accessible; not inspected |
| \`test_FD001.txt\` | \`03_Data/Raw/\` | Not accessible; not inspected |
| \`RUL_FD001.txt\` | \`03_Data/Raw/\` | Not accessible; not inspected |
| \`readme.txt\` | \`03_Data/Raw/\` | Not accessible; not inspected |

No file sizes, hashes, line counts, column counts, engine IDs, cycle ranges or schema checks are available from the actual files.

### 2.2 Repository and runtime checks

The following repository refs were checked for \`03_Data/Raw/\` and the FD001 filenames:

- \`main\`
- \`res/agent-decision-models-v0.2-reconciliation\`
- \`eng/v0.2.1-final-review\`

No matching paths were present in those committed trees. The local execution container also did not contain the reported directory.

The repository's \`data/README.md\` documents the canonical FD001 training-file sanity values as 100 engines and 20,631 rows. These are repository metadata/documentation values, **not independently verified raw-file results in this preflight**.

### 2.3 Access required to resume

Make the exact files available through one of these supported routes:
1. Upload \`03_Data/Raw/\` as a ZIP attachment in this conversation; or
2. Commit/push the data directory to an accessible repository branch, then provide the exact branch/ref.

Do not alter the source files to prepare them. If repository policy requires keeping raw data uncommitted, use the ZIP attachment route.

## 3. Dataset integrity checks — pending

The following checks must be run against the actual \`train_FD001.txt\` before its integrity can be certified:

| Check | Required result / procedure | Current status |
|---|---|---|
| File identity | Confirm exact filename and readable text format | Not run |
| Row count | Count parsed observations, excluding no valid records | Not run |
| Unique engines | Count distinct unit IDs | Not run |
| Expected training shape | Verify 100 units and 20,631 observations | Not verified |
| Per-engine trajectory | Check cycle ordering, duplicates, gaps and final observed cycle | Not run |
| Sensor schema | Verify 26 columns: unit, cycle, 3 operational settings, 21 sensors | Not run |
| Missing/invalid values | Check parse failures, missing values and non-finite numeric values | Not run |
| Cycle consistency | Verify each unit's cycles are ordered and inspect start/end cycle counts | Not run |
| Test/RUL alignment | Check 20 test engines and one RUL value per test engine | Not run |
| Readme consistency | Compare local readme with expected file format/metadata | Not run |

No raw file should be edited or normalised in place. Any parsing or derived analysis must operate read-only and write outputs elsewhere.

## 4. Four-role engine partition feasibility

The repository configuration inspected at \`configs/default.yaml\` specifies:
- five outer folds;
- \`tune_fraction: 0.25\`;
- seed 42.

The existing \`src/thesis_lab/data.py\` implements a three-role grouped split (\`train/tune/test\`), not the proposed four-role split.

Using the repository-documented 100-engine cohort, the **conditional structural arithmetic** is:

| Role/pool per outer fold | Engines | Basis |
|---|---:|---|
| Full training cohort | 100 | Repository metadata; raw file not verified |
| Outer test \(D_{test}\) | 20 | 100 / 5 equal folds |
| Outer development pool | 80 | 100 − 20 |
| Tune \(D_{tune}\) | 20 | 0.25 × 80 |
| Remaining pool | 60 | 80 − 20 |
| \(D_{pred}\) | Not selected | Researcher approval required |
| \(D_{shift}\) | Not selected | Researcher approval required |

Thus, conditional on the documented cohort and current split settings:

\[
|D_{pred,k}|+|D_{shift,k}|=60,\quad
|D_{tune,k}|=20,\quad
|D_{test,k}|=20.
\]

This establishes only arithmetic compatibility. It does **not** establish adequate independent validation power, sufficient action support, or a viable allocation. No numerical \(D_{pred}/D_{shift}\) allocation is proposed or selected here.

Before allocation approval, the raw-data-based manifest must list exact engine IDs for all four roles in every outer fold and verify:
- no within-fold role overlap;
- each engine is outer-test exactly once;
- the same deterministic role manifest is used for all policy comparisons within a fold;
- persistent engine IDs are retained for cross-fold clustering;
- each OOF predictor's training-engine IDs exclude its scored engine.

## 5. Action support and finite comparison family

**Status: NOT CALCULABLE from the accessible evidence.**

The required support table is indexed by:

\[
\iota=(k,\theta,c,r,a),
\]

where \(k\) is outer fold, \(\theta\) is urgency profile, \(c\) is exact cell or generated parent, \(r\) is the actual row-specific reference action, and \(a\) is a feasible candidate action.

No actual state rows, branch outcomes, four-role manifest, approved state-bin values or replay outputs were accessible. Therefore the following quantities are unknown:

- unique-engine support \(n_{eng}(k,\theta,c,r,a)\);
- matched row counts and contributing engine IDs;
- number of comparisons meeting the approved \(n_{min}\);
- finite family size \(|\mathcal J|\);
- proportion of comparisons excluded for insufficient support;
- support by WARN/WAIT/REQUEST reference-action stratum;
- support by candidate action and exact feasible-action signature;
- support after each deterministic parent/backoff level.

No zero, positive or approximate support values are imputed.

The support preflight must use engine counts as independent units. Cycle rows must not be treated as independent engines.

## 6. Joint state occupancy, backoff and fallback

**Status: NOT CALCULABLE.**

The v0.2.1 specification requires paired replays of \(p^{cf}\) and \(p^{full}\) on the same \(D_{shift}\) sensor trajectories, separately for each frozen policy/profile.

The required empirical outputs remain unavailable:

| Required metric | Status |
|---|---|
| Per-engine joint-cell occupancy vectors | Not calculated |
| Per-engine paired total-variation distance | Not calculated |
| Per-engine maximum-cell distance | Not calculated |
| Equal-engine aggregate occupancy distances | Not calculated |
| Marginal risk and threshold-crossing shifts | Not calculated |
| Exact-cell lookup share | Not calculated |
| Each parent/backoff-level share | Not calculated |
| Exact-deviation rate | Not calculated |
| Pooled-deviation rate | Not calculated |
| Reference-no-improvement rate | Not calculated |
| Unsupported-reference-fallback rate | Not calculated |
| No-feasible-deviation rate | Not calculated |
| Zero-decision-point / zero-support engines | Not identified |

These quantities require both actual FD001-derived states and frozen state/action/policy definitions. They cannot be recovered from row totals alone.

## 7. Four-outcome validation and bootstrap feasibility

### 7.1 Four-outcome validation

No independent \(D_{shift}\) engine set or counterfactual branch outcomes were available. Therefore no empirical Brier score, climatology comparison, classwise calibration-in-the-large, reliability gap, supported calibration-bin mass or validation precision can be reported.

The v0.2.1 scoring definitions are mathematically implementable, but the actual four-class validation is not demonstrated.

### 7.2 Bootstrap

The positive-weight engine-cluster multiplier bootstrap is mathematically specified in v0.2.1. Its empirical feasibility is not established.

Unknown items include:
- number of independent engines contributing to each comparison;
- whether the approved \(n_{min}\) can be met;
- whether the fixed family \(\mathcal J\) is empty or sufficiently populated;
- whether every primary validation metric is defined;
- whether bootstrap standard errors are nonzero;
- whether the simultaneous validation family can be evaluated without invalid replicates.

No bootstrap was run. Cycle-level resampling is not an acceptable substitute.

## 8. Implementation-readiness constraints

The current repository code inspected during the review still contains unimplemented components:
- \`src/thesis_lab/predictor.py\`: feature builder and frozen predictor fitting are placeholders;
- \`src/thesis_lab/replay.py\`: replay function is \`NotImplemented\`;
- \`src/thesis_lab/agent.py\`: monitor decision function is \`NotImplemented\`;
- \`src/thesis_lab/policies.py\`: policy classes are interface placeholders.

This report does not implement these components. The user explicitly prohibited agent implementation.

Additionally, \`configs/default.yaml\` and \`experiments/PREREG.md\` contain placeholder or not-yet-locked research parameters, including sensitivity window, byte/budget settings and decision costs. The v0.2.1 state bins, support thresholds, bootstrap conventions and shift/calibration/fallback acceptance tolerances also require researcher approval before empirical gate results can be interpreted.

The configured repository data path is \`data/raw/train_FD001.txt\`, whereas the user-reported Codespace path is \`03_Data/Raw/train_FD001.txt\`. This path difference is recorded only; no path or configuration was changed.

## 9. Empirical limitations and researcher decisions

### A — Blocking

**A1. Actual data not accessible to this review.** The reported Codespace directory is not exposed through the available repository or execution tools. Raw file integrity and expected counts cannot be independently verified.

**A2. Four-role allocation not selected.** The 60-engine residual pool is known only conditionally from repository metadata and current configuration. The \(D_{pred}/D_{shift}\) split and OOF fold convention require researcher approval.

**A3. Action support and shift/fallback evidence unavailable.** The actual state/action comparison family, joint occupancy, backoff and fallback rates, and four-outcome independent validation cannot be calculated without the data and frozen/approved replay settings.

**A4. Bootstrap feasibility unverified.** The number of contributing independent engines and the validity of all primary metrics are unknown.

### B — Non-blocking / already acknowledged

- The state abstraction is not guaranteed Markov-sufficient.
- The multiplier-bootstrap guarantee is asymptotic and conditional on frozen fitted objects.
- Same-cycle request/reply remains a zero-latency reliable in-process simulation assumption.
- Counterfactual replay assumes communication does not alter the physical degradation trajectory.

These are not reopened by this preflight.

### Required researcher decisions

- Approve or reject the proposed four-role design and the eventual \(D_{pred}/D_{shift}\) allocation after inspecting actual support.
- Approve \(n_{min}\), bins, backoff parameters, bootstrap repetitions, \(\alpha\), RNG conventions and validation tolerances before opening \(D_{shift}\).
- Approve D-005–D-012 and D-014/D-015 and lock the preregistration.
- Keep D-013 conditional and unapproved unless its specified gate-failure condition is met and the researcher explicitly authorises the frozen-choice change.

No decision-log or preregistration change is made by this report.

## 10. Final ENG assessment

**Mathematical methodology:** FEASIBLE IN PRINCIPLE under the v0.2.1 definitions.

**Dataset integrity and expected FD001 counts:** NOT VERIFIED in this execution because the raw files could not be accessed.

**Four-role structural arithmetic:** CONDITIONALLY CONSISTENT with the repository-documented 100-engine cohort, five folds and 0.25 tuning fraction; not empirically verified.

**Action support, occupancy, backoff, fallback, four-outcome validation and bootstrap feasibility:** NOT ESTABLISHED.

**Overall empirical methodology feasibility:** NOT YET DEMONSTRATED. This is not a finding that the design is infeasible; the required empirical evidence is unavailable.

**Final status: NOT READY — SUBSTANTIVE BLOCKER REMAINS.**

### Next action

Make the exact \`03_Data/Raw/\` files accessible to the review environment (ZIP attachment or pushed repository branch). Then perform read-only dataset integrity checks. The researcher must approve the four-role allocation and all relevant preregistration parameters before the support/shift/fallback gate is run. Do not choose arbitrary partition sizes or thresholds.

**CDX remains blocked pending empirical evidence and researcher approval.**
