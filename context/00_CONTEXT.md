# THESIS CONTEXT (compressed, ~700 tokens). Source of truth: proposal/proposal.md

**Title:** Agentic Semantic Communication for Early Degradation Warnings in IIoT: a Budgeted Push-Pull Study on NASA C-MAPSS.
**Question:** When does it pay for a remote monitor to ask (pull) an engine for fresh info before issuing a degradation warning?

## Setup
- Edge agent sees all sensors, estimates risk, may PUSH updates. Monitor sees only received msgs, their age, remaining byte allowance; actions: warn / wait / request (PULL).
- Every update, request, reply, alarm, config message costs bytes (application bytes; both directions). Same allowance per fixed number of OBSERVED cycles, same burst rule. Never allocate from eventual lifetime.
- Data: C-MAPSS FD001 TRAIN file (100 complete run-to-failure engines). Test file = secondary check only (truncated, never scored as "missed").
- Predictor: ONE gradient-boosted classifier, P(failure within 30 cycles), trailing mean/slope/current features. FROZEN across all policies. Not the contribution.
- Splits: by ENGINE ID before windowing; grouped outer CV (one held-out outcome/engine); inner dev engines tune thresholds/policy.
- Leakage rules: true RUL/lifetime only offline for labels; no %-lifetime features; no centered windows; cycle-count-only sanity predictor.

## Outcome (per engine, lead = failure_cycle - first_warning_cycle)
premature >30 | timely 5..30 | late 0..4 | missed = no warning. Window is an experimental utility, not a NASA requirement; alt window fixed BEFORE results (sensitivity).

## Policies (same packet encoding)
Full reporting | Periodic(k) | One-way event (tuned silence limit) | Edge-issued alarm | Fixed-age push-pull | **Decision-aware push-pull (proposed)**: lowest expected-loss among warn/wait/request via lookup table learned on dev engines; decision costs fixed before final test. Must log a reason per decision.

## Settings
1 Shared objective (edge can afford one alarm) | 2 Information asymmetry (two warning-urgency profiles, known only to monitor) | 3 Fairness: one config msg to edge (charged) - if it suffices, that's the cheaper design.

## RQ / Hypotheses (falsifiable; null results are valid)
RQ1 simple-sender baseline strength; RQ2 decision-aware vs fixed-age at equal bytes; RQ3 does dialogue pay under asymmetry; RQ4 fraction of requests that change the decision.
H1 shared objective: queries vs edge alarm. H2 asymmetry: decision-aware requests per byte. H3 decision-aware vs fixed-age at matched budgets.

## Metrics / stats
Primary: #/% engines timely per byte allowance (+premature/late/missed). Main figure: timely vs actual bytes/100 cycles. Diagnostic: % requests that changed decision. Paired on same engines; bootstrap CIs resampled BY ENGINE.

## Out of scope
Better predictor, other C-MAPSS subsets, hardware, LLM planners. "Agentic" = goal-directed software agents w/ state+actions (confirm with supervisor if programme requires LLM).

## Prior art (do NOT claim as novel)
Push-pull two-agent framework: Agheli et al. 2025. Request-when-stale: Stamatakis et al. 2024. Novelty claim is narrow: does receiver-query benefit survive on noisy degradation trajectories vs strong edge-only baseline when requests+replies cost bytes.

## Repo map
configs/default.yaml (frozen params) | src/thesis_lab/{data,scoring,predictor,messages,policies,agent,replay,stats}.py | experiments/ | results/ | thesis/ chapters | context/ (this system)
