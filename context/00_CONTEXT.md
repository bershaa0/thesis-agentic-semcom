# THESIS CONTEXT — current compressed project state

**Title:** Agentic Semantic Communication for Early Degradation Warnings in IIoT: A Budgeted Push-Pull Study on NASA C-MAPSS FD001.  
**Question:** When does it pay for a remote monitor to request fresh information before issuing a degradation warning?

## Architecture
- Two autonomous agents: edge observes sensors, computes the frozen risk predictor and chooses PUSH/WAIT/RESPOND; monitor observes delivered semantic messages, age, urgency profile and shared budget, and chooses WARN/WAIT/REQUEST.
- LLM planners are not required.
- One shared system-wide application-byte token bucket covers edge-monitor updates, requests, replies, configuration messages and warning-alarm delivery to a common logical sink. Each committed event is charged once; alarm bytes are reported separately.
- Same-cycle request/reply is a deterministic zero-latency software-simulation assumption, not a physical-network claim.

## Data and frozen choices
- NASA C-MAPSS FD001 TRAIN: 100 run-to-failure engines, 20,631 rows. NASA test file is secondary only, never scored as missed.
- One gradient-boosted sensor predictor estimates P(failure within 30 cycles) from trailing/current features; frozen across policies.
- Primary first-warning window [5,30] cycles; [10,40] is a sensitivity placeholder until preregistered.
- Split by engine ID before any window/feature generation. Five outer folds, seed 42; each fold preserves 20 outer-test and 20 tune engines, leaving 60 residual engines for (D_{pred}+D_{shift}).
- True RUL/failure cycle and future sensor values are offline label/scoring data only, never runtime inputs.
- Findings are limited to FD001's simulated degradation setting unless separately validated.

## Researcher-approved methodology — v0.2.3
- D-005–D-012 and D-015 are approved methodological principles.
- D-009's existing approval covers once-only alarm delivery in the shared system-wide byte budget.
- D-013 remains dormant/unapproved; no automatic activation after failed/inconclusive validation.
- D-014's distinct engine-disjoint (D_{shift}) validation principle is approved, but minima, allocation and engine IDs remain open.
- No separate byte-price coefficient; bytes are constrained by feasibility and reported as outcomes.
- The four-outcome decision-value estimator is downstream and monitor-observable; it does not replace or alter the frozen raw-sensor predictor.
- Successful current-cycle push masks REQUEST; successful reply resets the sender semantic-delivery reference and clears pending push; pending triggers coalesce and transmit latest current risk.
- D-010 is a rate-plus-burst bucket with full initial balance and exact fractional accrual, not a strict rolling-window cap.
- Both urgency profiles are paired on every held-out engine; deterministic tie-breaking is required.

## Current status
- Current spec baseline: `proposal/agent_decision_models_v0.2.3.md`.
- `experiments/PREREG.md` is an unlocked working draft; all numerical calibration remains open.
- ENG review found blockers in the D-015 UCB sign and stale Section 17.6 status text, plus clarifications required for supported (V_0), zero-scored-engine (C_{mass}), and repeated-fold (n_{shift,min}) clustering.
- CDX implementation remains blocked pending RES corrections, ENG re-review and explicit researcher authorisation.

## Roles
- [RES] owns scientific reasoning, decisions, specification, preregistration and thesis interpretation.
- [ENG] owns feasibility review, implementation contract, tests, validation and reproducibility audit.
- [CDX] implements only approved contracts and runs only authorised experiments.
- Researcher retains approval authority.

## Repo map
`configs/default.yaml` | `src/thesis_lab/{data,scoring,predictor,messages,policies,agent,replay,stats}.py` | `proposal/` | `experiments/PREREG.md` | `handoffs/` | `context/`
