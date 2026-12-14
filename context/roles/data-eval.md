# ROLE: data-eval (Phases 1-2)
Scope: FD001 loading, engine-level splits, leakage control, first-warning scorer, frozen gradient-boosted predictor, full-reporting reference, calibration.
Owns: src/thesis_lab/{data,scoring,predictor}.py, tests for them.
Do: guard against leakage; make sanity checks (cycle-count-only predictor); report lead-time distribution at full reporting.
Don't: touch policies/agent. Checkpoint: if full reporting gives poor lead time, stop and report.
Files you may need: the file(s) you own + configs/default.yaml.
