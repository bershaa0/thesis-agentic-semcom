"""Phase 3-4: communication policies. All use the SAME packet encoding and ByteLedger/TokenBucket.
Interface: policy.step(state) -> one of {"warn","wait","request"} (+ optional push decision)."""


class Policy:
    name = "base"
    def step(self, state):
        raise NotImplementedError

# Phase 3: FullReporting, PeriodicReporting(k), EventReporting(delta, max_silence), EdgeAlarm
# Phase 4: FixedAgePushPull(max_silence), DecisionAwarePushPull (agent.py)
