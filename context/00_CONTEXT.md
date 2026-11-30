# THESIS CONTEXT (compressed). Detailed source: proposal/proposal.md; agent architecture: proposal/multi_agent_system_spec.md.

**Title:** Agentic Semantic Communication for Early Degradation Warnings in IIoT: a Budgeted Push-Pull Study on NASA C-MAPSS FD001.
**Question:** When does it pay for a remote monitor to ask an engine for fresh information before issuing a degradation warning?

## Setup
- Two autonomous agents: edge sees sensors, estimates risk and chooses PUSH/WAIT/RESPOND; monitor sees received semantic messages, age, objective and shared budget, and chooses WARN/WAIT/REQUEST.
- Supervisor confirmed Agentic AI means autonomous multi-agent systems. LLM planners are not required.
- Agents have distinct local observations, internal states, objectives, action sets and policies. One shared system-wide application-byte token bucket covers edge-monitor updates/requests/replies, configuration messages and alarm delivery to a common logical warning sink. Each packet event is charged once; alarm bytes are reported separately.
- Data: C-MAPSS FD001 TRAIN file (100 complete run-to-failure engines). Test file = secondary check only (truncated, never scored as "missed").
- Predictor: ONE gradient-boosted classifier, P(failure within 30 cycles), trailing mean/slope/current features. FROZEN across all policies.
- Splits: by ENGINE ID before windowing; grouped outer CV (one held-out outcome/engine); inner development engines tune thresholds/policy.
- Leakage: true RUL/lifetime only offline for labels; no %-lifetime features; no centered windows; cycle-count-only sanity predictor.

## Outcome
Per engine, lead = failure_cycle - first_warning_cycle:
premature >30 | timely 5..30 | late 0..4 | missed = no warning.
The window is an experimental utility, not a NASA requirement; sensitivity alternative fixed BEFORE results.

## Policies
Full reporting reference | Periodic(k) | One-way event | Edge-issued alarm | Fixed-age push-pull | Decision-aware push-pull. Same packet encoding across policies. In fixed-age vs decision-aware comparisons, edge-side sender policy is identical; only monitor request selection changes.

## Settings
1 Shared objective | 2 Two urgency profiles known only to monitor | 3 One charged config message to edge as fairness check.

## Metrics
Primary: #/% engines timely at each actual byte allowance (+ premature/late/missed). Main figure: timely vs actual bytes/100 cycles. Diagnostic: fraction of requests that change the immediate WARN/WAIT decision, counterfactually holding post-transaction budget constant. Paired comparisons; bootstrap by ENGINE.

## Out of scope
Better predictor, other C-MAPSS subsets, hardware, network latency, LLM planners, and raw-versus-semantic superiority claims.

## Open experimental parameters
Loss weights, urgency profiles, sender trigger, packet schema/sizes, budget grid/burst cap, sensitivity window, seeds/bootstrap count and replay event ordering remain to be justified and locked in experiments/PREREG.md.

## Prior art
Push-pull two-agent framework: Agheli et al. 2025. Request-when-stale: Stamatakis et al. 2024. Novelty claim remains narrow: receiver-query benefit on noisy degradation trajectories versus strong edge-only baselines when requests and replies cost bytes.

## Repo map
configs/default.yaml | src/thesis_lab/{data,scoring,predictor,messages,policies,agent,replay,stats}.py | proposal/multi_agent_system_spec.md | experiments/ | results/ | thesis/ | context/
