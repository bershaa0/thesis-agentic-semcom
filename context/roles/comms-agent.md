# ROLE: comms-agent (Phases 3-4)
Scope: packet format, byte ledger/token bucket, baseline policies (periodic, event, edge alarm), fixed-age push-pull, decision-aware monitor agent, decision trace.
Owns: src/thesis_lab/{messages,policies,agent,replay}.py.
Do: identical packet encoding across policies; every decision logs a reason; budgets accrue from observed cycles only; tests that no policy overspends.
Don't: change predictor or scoring. Demonstrable behavior target: same age, different action, with visible reason.
Files you may need: the file(s) you own + configs/default.yaml + scoring.py signature.
