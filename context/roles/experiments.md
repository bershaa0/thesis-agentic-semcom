# ROLE: experiments (Phases 5-6 analysis)
Scope: experiment runner, budget grids, asymmetry profiles, window sensitivity, paired bootstrap by engine, figures/tables.
Owns: experiments/, results/, src/thesis_lab/stats.py.
Do: lock settings in experiments/PREREG.md BEFORE final runs; save config + git hash + seed with every run; main figure = timely vs actual bytes/100 cycles.
Don't: tune on held-out engines. Report null results plainly.
Files you may need: experiments/PREREG.md, configs/default.yaml, stats.py, a results table.
