# ENG — Alternative B1 Technical Preflight

**Verdict:** DOCUMENTARY PREFLIGHT COMPLETE WITH MATERIAL SOURCE-AUTHENTICATION BLOCKERS  
**Disposition:** Technical feasibility is conditional; execution inputs are not yet authenticated. No execution authority is granted or implied.

## 1. Scope and governing state

- Repository: `bershaa0/thesis-agentic-semcom`
- Planning branch reviewed: `exploration/alt-b1-closed-loop-plan`
- Planning branch HEAD at review: `085dca18662f055d085d4fe86cab9385eccf5911`
- Planning branch parent: `6d7d54e6eb867cc16850e3d594dbf44f0214d90b`
- Planning branch tree: `d7e46f4ec12178400c68478eb330077de0a7141a`
- Governing workflow: `context/WORKFLOW_OPERATING_MODEL.md`, blob `ac46a59d82b61a40e6d73196f72708fcb82dfbf0`
- Live state read from main: `context/01_STATE.md`, blob `2c17a961f645b86f94e924e9da4aef5926d686b9`
- Context: `context/00_CONTEXT.md`, blob `8db11b0c4a6260e0dd2775986688d7b0e01c16b6`
- Project instructions: `context/chatgpt_project_instructions.md`, blob `ae8e370b0c19f29a80ece0079ec74b57efa3ca70`
- ENG role: `context/roles/eng.md`, blob `f1ba1c9724a3fb715539c4250c140fa3e4f330d0`

The current state says the official project remains HOLD while isolated alternative-B1 research is considered. Alternative B1 is not adopted. No fitting, experiment execution, protected access, PREREG lock or Phase 3B is authorized. This report is read-only and documentary.

The planning branch contains:
- `handoffs/PLNR_RES_ENG_ALT_B1_preflight_assignment.md`, blob `7a1500ed08a54c0b62ecaa864758bdb96f1f6706`
- `handoffs/PLNR_alt_B1_closed_loop_exploration_plan.md`, blob `240be15c556b3e5da8a31ee766f51c8624248763`

These define the scope and proposed design, but are not implementation sources or evidence that the 4,498 contrasts have been independently reproduced.

## 2. Source recovery — authenticated versus not authenticated

### 2.1 Repository inventory finding

The complete recursive Git tree at planning HEAD was inspected. It contains the initial thesis application skeleton (`src/thesis_lab/{agent,data,messages,policies,predictor,replay,scoring,stats}.py`), tests, configuration, and the two planning handoffs. It does **not** contain an EXP screening script, an EXP rule module, a 4,498-contrast result artifact, a sealed EXP estimator manifest, or an authenticated closed-loop replay package.

The tracked initial application modules are not accepted evidence for the later EXP screening implementation. Their Git blob identities in the planning tree include:
- `src/thesis_lab/policies.py`: `2b6206ef6f6acb39932edad8b64d3c4104f0e0ab`
- `src/thesis_lab/replay.py`: `a2156158a0c967f5c287a2d6e90d2ef05079b249`
- `src/thesis_lab/scoring.py`: `22fb13f053ce31edf5322a0dc9be0048bf9b55ed`
- `src/thesis_lab/predictor.py`: `68e154e7e73107a4d47e00266af194790da9f715`

These are inventory identities only; they are not asserted to implement original B1, fixed-age, or any EXP candidate.

### 2.2 Required implementation identity matrix

| Item | Exact path/version/SHA256 | ENG finding |
|---|---|---|
| Original EXP screening script | Not present in reviewed planning tree; no exact path, commit, blob or SHA256 authenticated | BLOCKED |
| Source that generated 4,498 supported contrasts | Not present in reviewed planning tree; generating job, source commit, inputs and output digest not authenticated | BLOCKED |
| EXP-01 exact rule implementation | No authoritative source recovered | BLOCKED; do not infer from label |
| EXP-02 exact rule implementation | No authoritative source recovered | BLOCKED; do not infer from label |
| EXP-03a/b/c exact rule implementations | No authoritative source recovered | BLOCKED; do not infer from risk-limit labels |
| Original B1 implementation/config | No authoritative source recovered | BLOCKED |
| Fixed-age reference implementation/config | No authoritative source recovered | BLOCKED |
| Sealed estimator families used by screening | No manifest, artifact paths, version IDs or hashes recovered | BLOCKED |
| Existing risk streams and replay interfaces | No authenticated EXP screening/replay interface recovered | BLOCKED |

The planning document reports the prior screening counts (B1 0; EXP-01 60; EXP-02 854; EXP-03a 78, 03b 112, 03c 844 over 4,498 contrasts). Those figures are explicitly treated as reported historical results, not as source-authenticated facts or closed-loop outcomes. They are not used to reconstruct any formula.

The accepted S2-PRED/S2-TUNE implementation and terminal acceptance are separate project evidence. In particular, the exact S2 implementation pin `b91283177a188a1e12e5006ca2a3eab635f8695b` and accepted empirical S2-TUNE publications do not, by themselves, identify the estimator family or rule source used by the earlier EXP screening. No equivalence is assumed between S2 frozen-fold estimator artifacts and the unidentified EXP screening estimators.

### 2.3 Exact recovery required to close the source gap

A later documentary handoff must provide, without opening or copying payloads:
1. Repository commit/path or exact private host path of the screening script, its SHA256, and the exact generating commit.
2. The script's recorded input manifest, output manifest and SHA256 for the 4,498-contrast result.
3. Exact estimator-family identifiers, immutable artifact hashes, fit/freeze provenance and read-only prediction/risk-stream API.
4. Exact source/config identities for B1 and fixed-age, including constants, state transitions and byte ledger.
5. A source-level mapping from every EXP candidate to the exact normative rule, comparison operator, tie rule, support guard, fallback and candidate universe.

If the screening source exists only on the server, report its precise path and file hash from an already approved inventory or operator attestation. Do not read empirical payloads, load models, execute scripts or stage copies to establish this documentary identity.

## 3. Technical feasibility assessment

**Conditional answer:** The proposed comparison is technically feasible in principle as a deterministic replay over a common, already materialized development-only evidence bundle, provided the missing source and custody bindings are authenticated and all candidates consume the same immutable replay inputs. It is **not yet demonstrated feasible with the currently authenticated artifacts**, because the candidate implementations, estimator/risk stream identities and safe development-only input boundary are missing.

No new predictor fitting is intrinsically required if the authenticated screening outputs already contain all per-engine/per-cycle risk, support, reference, and candidate quantities needed by the closed-loop policy. This is a condition to verify from the existing interface, not a claim that those streams have been found.

### 3.1 Candidate execution matrix

| Candidate | Required execution behavior | Current technical status |
|---|---|---|
| Original B1 | Replay exact unchanged rule | Rule implementation unavailable |
| Fixed-age reference | Replay exact fixed-age request schedule and same communication protocol | Implementation/config unavailable |
| EXP-01 | Replay exact screened rule against its sealed inputs | Rule and estimator binding unavailable |
| EXP-02 | Replay exact screened rule, including support-constrained behavior | Rule, support predicate and estimator binding unavailable |
| EXP-03a | Same replay with authenticated risk limit 0.25 | Rule/threshold semantics unavailable |
| EXP-03b | Same replay with authenticated risk limit 0.50 | Rule/threshold semantics unavailable |
| EXP-03c | Same replay with authenticated risk limit 1.00 | Rule/threshold semantics unavailable |

A candidate must not be implemented from its descriptive name. The exact rule source must first be recovered and reconciled with RES.

### 3.2 Conditions for a fair shared replay

All candidates must receive the same immutable:
- Engine set, engine order, cycle range and development-only scope.
- Per-engine event sequence and initial monitor/edge state.
- Sealed predictor/estimator outputs and their exact version identities.
- Support labels, strata, candidate universe and denominator.
- Warning-loss terms and constants.
- Packet/message schemas, serialization, application-level byte definitions and per-direction charge rules.
- Budget grid, initial budget, refill/burst behavior and budget update timing.
- Fixed-age schedule and all control behavior.
- Replay seed and deterministic tie-breaking rules.

Candidate-specific differences may affect the selected action, resulting messages, downstream state and consequent bytes/warning outcomes. They must not alter the exogenous input stream, support population, cost model, or ordering.

The replay must be a single deterministic event engine with candidate policy injected at a documented decision boundary. Avoid separate candidate-specific replay implementations: they create ordering and accounting drift. Each candidate should start from a fresh identical initial state and process the same canonical engine-cycle order. A candidate's own requests/responses may change its later state, but no candidate may borrow another candidate's state or budget.

### 3.3 No-fit requirement

- Load no training pipeline and expose no `fit`, `fit_transform`, `partial_fit`, retrain or tuning path.
- Prefer serialized risk/score streams or an explicitly read-only estimator interface if the authenticated original source proves those are required.
- If model inference is unavoidable, it must use already sealed estimator artifacts and a prediction-only API, with hashes checked before use. Inference is not fitting, but must not mutate model state.
- Record fit-call counters or deny fit entry points at runtime; expected count is zero.
- No estimator artifact may be regenerated, refit, recalibrated or substituted.
- No additional predictor fit is required or authorized by this preflight.

## 4. Deterministic replay contract

Before execution authorization, freeze the following contract in a machine-readable manifest:

1. **Identity:** source commit, script hash, candidate rule IDs/versions, estimator hashes, input-manifest hash, replay schema version, configuration hash and interpreter/runtime identity.
2. **Ordering:** stable engine order; within engine, strictly increasing cycle; deterministic sub-event ordering for edge push, monitor receive, monitor decision, request, edge response, receive/debit, warning and terminal events. The exact order must be copied from the recovered existing replay implementation; this report does not invent or select it.
3. **State:** explicit initial state for edge and monitor, message queue, warning state and token budget. State serialization must be canonical.
4. **Randomness:** no randomness unless already required by the recovered implementation; otherwise freeze the seed and PRNG/version and prove repeatability.
5. **Accounting:** charge serialized application payload bytes in both directions using the existing accepted message/byte accounting, including headers/metadata exactly as the original implementation specifies. Distinguish application bytes from transport/host overhead. Record each charged event once and reconcile event totals to per-engine and aggregate totals.
6. **Tie behavior:** preserve exact source-defined comparison precision, strict versus weak inequalities, tie-break order and fallback. Never replace equality handling with a guessed epsilon.
7. **Replay isolation:** independent fresh state per candidate, same exogenous input and budgets; no cross-candidate mutable objects.
8. **Determinism check:** replay an identical candidate/input/config twice and require byte-identical canonical trace and summary hashes before accepting candidate comparisons.

## 5. Closed-loop output and reconstruction schema

At minimum, emit one canonical event row per decision/transaction and one per-engine summary. Preserve source-level quantities needed to reconstruct every decision.

### 5.1 Event trace fields

- Run ID; candidate ID and exact rule version.
- Engine pseudonymous key; cycle; monotonically increasing event sequence.
- Event type and actor: edge/monitor.
- Action: WARN, WAIT, REQUEST or RESPOND, with direction and message type.
- Decision reason/code; rule branch; reference/deviation selection; tie/fallback reason.
- Risk/loss values actually read by the rule, their source stream IDs and precision.
- Support status, support stratum and unsupported reason.
- First-warning state before and after event.
- Budget before/after, refill/debit, transaction ID and cumulative spend.
- Serialized application byte count, direction and byte-ledger entry ID.
- Message schema/version and canonical message digest.
- State digest before/after the event.

Do not export raw engine membership or sensitive source payloads in broadly shared reports. Use pseudonymous engine keys and controlled local artifacts; share aggregate results and cryptographic hashes.

### 5.2 Per-engine summary fields

- Candidate/rule and input/configuration identities.
- First-warning cycle (null if none).
- Outcome class: premature (>30 cycles), timely (5–30), late (0–4), missed (no warning), using the approved definitions.
- Warning-loss components and total, with exact units and aggregation.
- Actual application-level bytes, split by direction and message class.
- WARN/WAIT/REQUEST/RESPOND counts.
- Support/unsupported/fallback counts and exact reason codes.
- Initial/final budget, total debits, refills and remaining budget.
- Candidate-specific action changes against original B1 at matched engine-cycle decision points.
- Trace digest, summary digest and schema version.

### 5.3 Aggregate and independent reconstruction

Provide:
- Timely/premature/late/missed counts and percentages.
- Paired per-engine differences against original B1 and fixed-age.
- Actual bytes and timely warnings at every predeclared matched budget allowance.
- Warning-loss distributions and paired differences; no substitution of eligibility count for warning performance.
- Request-effect diagnostic only if its exact accepted counterfactual definition and applicability are authenticated.
- Support and fallback denominators alongside outcomes.
- A canonical manifest binding input, config, source, estimator, trace, summary and aggregate hashes.

An independent verifier must be able to recompute action decisions from the logged inputs and exact rule version, reconstruct budget debits from message records, derive first-warning cycles/outcome classes, and reproduce per-engine and aggregate summaries without fitting or opening any protected source.

## 6. Minimum ENG verification scope for a future authorized run

The minimum checks are:
1. Verify source, rule, estimator, input and configuration hashes before replay.
2. Verify development-only membership and scope at the custody boundary before any payload access.
3. Assert identical engine set, order, cycles, support population, strata, candidate universe, message schemas, cost constants and budgets across candidates.
4. Assert no fit/retrain/tune calls and no writes to sealed estimator/input artifacts.
5. Assert deterministic event ordering and exact budget debit/refill semantics.
6. Recompute application-byte totals independently from serialized message records.
7. Recompute first-warning cycles, outcome classes and warning-loss components independently.
8. Re-run one deterministic replay and require byte-identical canonical outputs.
9. Verify candidate-specific action changes against B1 without altering exogenous inputs.
10. Verify output completeness, hashes, resource ceiling and cleanup; preserve immutable source/input artifacts and remove only explicitly authorized scratch outputs.

No blanket regression suite or S1/S2 requalification is required. Reuse accepted S2 software/runtime/measurement evidence only for components whose exact code, environment and dependency identities are unchanged. S2 evidence does not certify the EXP candidate source, the earlier screening pipeline, or the development-only custody boundary.

## 7. Development-only custody and stop condition

The current documentary evidence does not identify an approved isolated development-only input package for this comparison. The planning handoff explicitly prohibits source extraction, copying and staging until the custody design preserves existing separation and the researcher authorizes the exact operation.

The source boundary therefore **cannot yet be established from the inspected repository artifacts**. No source data or payload was read, copied, staged, or opened during this preflight. No protected shift/test data was accessed.

Before any future execution request:
- Identify the exact existing development-derived artifact paths and hashes through approved metadata-only records.
- Demonstrate that those artifacts exclude shift/test membership and payload, and cannot resolve to mixed-source containers.
- Identify the exact permitted read-only estimator/risk interfaces and deny all other paths.
- Keep all scratch outputs outside official project and protected locations.
- Obtain a separate explicit researcher authorization naming exact inputs, source, script, host/workspace, allowed operations, resource ceilings and output paths.

If the development-only boundary cannot be proved without opening mixed-source content, stop. Do not attempt to solve the problem by copying a subset from a mixed container.

## 8. Resource, runtime and cleanup

No empirical runtime or resource ceiling can be responsibly specified from the authenticated artifacts: the actual screening implementation and payload shape were not recovered. The future approval package must set a conservative ceiling from existing read-only metadata and accepted environment evidence, then require hard enforcement and measured peak memory/CPU/time. Do not infer a ceiling from unrelated S2 runs.

Record start/end, interpreter, process/resource peak, exit status, event counts, bytes written and all artifact hashes. A failed or interrupted replay must not be silently retried; preserve the failure record and obtain new authorization if a retry would constitute a new execution.

## 9. Limitations and unresolved questions

1. What exact script and commit generated the reported 4,498 contrasts?
2. Where are its immutable inputs, output, support manifest and hash records?
3. What are the exact EXP formulas, comparison operators, tie handling, loss components and fallbacks?
4. Which sealed estimator families and exact artifacts were used, and how do their versions relate to the accepted S2 artifacts, if at all?
5. What are the exact original B1 and fixed-age code/config identities?
6. What exact risk streams exist, what do they represent, and can all candidate rules consume them read-only?
7. What is the exact engine/cycle support population and denominator?
8. What existing replay implementation defines event order, byte charges, budget transitions and warning-loss accounting?
9. Which development-only artifacts can be permitted without mixed-source extraction or protected membership exposure?
10. What resource ceiling is justified by the actual candidate code and approved development package?

These are source/custody authentication questions, not invitations to reconstruct missing scientific definitions from the candidate names or previously reported counts.

## 10. Final ENG disposition

**Technical design:** A shared deterministic closed-loop replay is feasible in principle, without additional predictor fitting, if all candidates can consume the same sealed risk/estimator outputs and immutable development-only evidence.

**Current executable readiness:** NOT ESTABLISHED. The exact screening source, EXP rule implementations, B1/fixed-age implementations, sealed estimator identities, risk/replay interfaces and approved development-only package have not been authenticated from the inspected Git evidence.

**Required next step:** PLNR should obtain a metadata-only source/provenance handoff for the missing exact artifacts and custody manifest. RES must independently authenticate the scientific rules. ENG can then close the technical matrix without repeating unrelated S2 verification. Only after both reviews and researcher approval of a fully bound execution package may CDX be assigned implementation or execution work.

No worker was launched. No script or model was executed or loaded. No fitting, tuning, source extraction, data payload access, staging, protected access, host modification, official project modification, or methodology change occurred. No candidate is selected or adopted.
