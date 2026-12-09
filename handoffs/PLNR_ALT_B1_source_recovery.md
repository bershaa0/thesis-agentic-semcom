> **Superseded update (2026-12-09):** The researcher subsequently supplied the exact original screening command and result. The candidate equations are now recovered, and all five terminal seal hashes plus all five estimator-family hashes have been verified against `/home/iot/thesis-s2-c-tune`. See [PLNR supplemental source recovery](PLNR_ALT_B1_supplemental_source_recovery.md). The earlier “NOT FOUND” findings below describe the bounded search before those artifacts were supplied; they are no longer the current blocker.

---

# PLNR — Alternative B1 source recovery and preflight reconciliation

**Date:** 2026-12-09  
**Planning branch:** `exploration/alt-b1-closed-loop-plan`  
**Planning branch input HEAD:** `085dca18662f055d085d4fe86cab9385eccf5911`  
**Official main:** `d2ca864696590882ebb86d5fd4e9ee71f5bf4074`  
**Scope:** Read-only documentary and source-identity recovery. No evaluation, fitting, protected-data access or official project change.

## 1. Specialist publications reconciled

### ENG
- Branch: `eng/alt-b1-technical-preflight`
- Commit: `d4ea3202717c02adf23756506043a4027c81eeb7`
- Report: `handoffs/ENG_ALT_B1_technical_preflight.md`
- Report blob: `ce54bcbc3fad100d487d0f0f035cb02dc663fe6f`
- Verdict: documentary preflight complete with material source-authentication blockers.
- Technical replay feasibility: conditional in principle, not established with currently authenticated artifacts.
- ENG's repository-tree inspection found no EXP screening script, candidate-rule module, 4,498-contrast result artifact, sealed EXP estimator manifest or authenticated EXP replay package in the planning tree.

### RES
- RES returned a scientific preflight disposition of CONDITIONAL / BLOCKED and did not publish a report.
- This is appropriate: the exact EXP equations and their generating evidence were not authenticated. The reported screening counts do not establish those definitions.
- Do not ask RES to repeat the same search or invent formulas.

## 2. PLNR source recovery performed

### Repository review
- Reviewed the live `main` status and four-role workflow.
- Reviewed the planning branch tree and ENG's complete committed technical report.
- Reviewed historical Phase 3A B1 specification and accepted S2 implementation source at `b91283177a188a1e12e5006ca2a3eab635f8695b`.
- Repository code search for the exact candidate labels, 4,498 contrasts, Pareto, Support-Constrained ELM and risk-limit terms returned no EXP implementation or result artifact.

### Read-only host metadata/source inventory
Host: `host_1681c0106c31b35e` (`rancher-server`).

Performed bounded read-only filename/metadata inventory and source/document keyword search under the existing thesis S1/S2 workspaces. No empirical payload, PRED payload, sealed TUNE payload, mixed source, model or predictor artifact was opened. No script was executed other than the inventory commands; no fitting or replay occurred.

Findings:
- No EXP-named screening script, EXP rule module or EXP report was found in the inspected project workspaces.
- Exact-string source/document search in the inspected S1/S2 source trees found no `EXP-01/02/03`, `Empirical Pareto`, `Support-Constrained`, risk-limit or 4,498 screening provenance.
- No output manifest, generating-job record or immutable input manifest for the reported 4,498 contrasts was located.
- A separate unrelated `Project-Agetic/Thesis_PD01_Automation_v3` folder was excluded from thesis evidence; it is not authenticated as part of this project.

This is a bounded search result, not proof that no external, temporary or uninspected copy exists.

## 3. Exact comparator source identities recovered

The accepted implementation commit `b91283177a188a1e12e5006ca2a3eab635f8695b` provides the following source identities:

| Component | Repository path | Git blob | Host SHA256 |
|---|---|---|---|
| Original B1 implementation | `src/thesis_lab/b1.py` | `1846e245f94222a7684d5a2bd6b53101e1ee2d1f` | `a26c79450f1b8a958e90d1d473bb30dbe54365ee05d3931b669ef2f057c7ad8d` |
| Fixed-age policy | `src/thesis_lab/policies.py` | `0cc281dcf72edc6c3b70f2302c80a9dd610a8091` | `7799e56591af7d2b7638060d506fab1189530e39d12782b4ac928315aa2754b3` |
| Warning outcome scorer | `src/thesis_lab/scoring.py` | `22fb13f053ce31edf5322a0dc9be0048bf9b55ed` | `ce6dafa40b41b9a3554b4d90a7617aeae46a3838bae1916aacaa7e8eee5806f3` |
| Wire/byte accounting | `src/thesis_lab/messages.py` | `344295c2c936e1af1453f4e3b59ab0a4db7ce105` | `041232ab32d3e03d5751a60e454100c6990c034bfcd1d043d86afa93f37792a3` |

The same `b1.py` host SHA256 was observed in multiple retained S1/S2 source workspaces. The exact local file inspected was:
`/home/iot/thesis-s2-c-reconcile-b912831/source/src/thesis_lab/b1.py`.

### B1 code-level rule
The implementation defines, for a supported matched contrast:
- `average`: equal-engine mean of per-engine paired branch-loss differences.
- `worst`: maximum per-engine paired branch-loss difference.
- `eligible`: `worst < 0`.

Thus every contributing engine's observed paired branch-loss difference must be strictly negative; equality or any positive engine difference vetoes eligibility. At each frozen lookup level, among eligible feasible deviations the implementation minimizes the equal-engine mean, then applies the configured ranking tolerance and immediate-byte/action-priority tie-break. If none qualifies, it follows the frozen hierarchy and falls back to the fixed-age reference with explicit statuses.

This source identity authenticates the accepted S2 B1 implementation. It does **not** prove that this exact file/version generated the historical 4,498 screening counts; that linkage remains missing.

### Fixed-age policy code-level rule
The recovered `FixedAge` implementation:
- emits WARN when warning is feasible and delivered risk is at least the configured warning threshold;
- otherwise emits REQUEST when request is feasible and information age reaches the configured request age;
- otherwise emits WAIT;
- after a reply, applies the same warning-threshold decision.

The code formula is recovered, but the exact threshold/request-age configuration used in the historical EXP screening has not been bound to a screening run.

### Outcome and byte semantics
- `scoring.py` classifies lead time (failure_cycle - first_warning_cycle): greater than 30 premature; 5–30 timely; 0–4 late; no warning missed.
- `messages.py` counts serialized application packet bytes for all traffic in both directions and tracks exact per-engine budget/refill/debit events.

These are accepted implementation-source identities, not proof that the EXP screening used these exact runtime/configuration bindings.

## 4. Still unauthenticated — hard blocker

| Required evidence | Current status |
|---|---|
| EXP-01 exact equation, comparison operator, tie rule, support guard and fallback | NOT FOUND |
| EXP-02 exact equation, support constraint and fallback | NOT FOUND |
| EXP-03a/b/c exact risk/harm constraints and implementation | NOT FOUND |
| Exact script that generated 4,498 supported contrasts | NOT FOUND |
| Exact generating commit/path/SHA256 or private host path | NOT FOUND |
| Exact immutable input manifest and support denominator/strata | NOT FOUND |
| Exact result artifact and SHA256 for reported counts | NOT FOUND |
| Exact sealed estimator-family IDs and artifact hashes used in screening | NOT FOUND |
| Exact risk-stream source and read-only interface used in screening | NOT FOUND |
| Exact fixed-age configuration used by that screening run | NOT FOUND |
| Demonstrated development-only replay input package for the proposed evaluation | NOT ESTABLISHED by ENG |

Previously reported counts remain reported historical results only:
B1 0; EXP-01 60; EXP-02 854; EXP-03a 78; EXP-03b 112; EXP-03c 844, out of 4,498 supported contrasts. They have not been independently authenticated here and must not be used to infer formulas.

## 5. Reconciliation and next action

1. Preserve ENG's published technical preflight and RES's honest BLOCKED disposition. No duplicate review.
2. The only missing input needed to resume RES scientific authentication is the exact original EXP screening source (script or source commit) plus its output/input provenance. The source must include the five candidate predicates and their configuration bindings.
3. If that source is not in GitHub or the inspected server workspaces, ask the researcher to provide the exact standalone script/file or identify its exact path. Do not reconstruct it from the candidate names or counts.
4. Once supplied, PLNR verifies its identity and provenance, then sends RES a narrow supplemental assignment to authenticate only the five predicates and their scientific interpretation. ENG should review only newly established technical identities and the safe development-only boundary.
5. No CDX implementation or execution package can be issued until both the exact rules and safe input boundary are established and the researcher separately authorizes execution.

## 6. Boundaries preserved

No data payload was opened or copied. No PRED payload was reopened. No model was loaded. No fit, tuning, screening, replay or closed-loop evaluation was run. No protected shift/test access, host configuration change, official main modification, PREREG lock or Phase 3B action occurred. The official project remains HOLD; alternatives remain exploratory and unadopted.
