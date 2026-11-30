"""Phase 4: monitoring agent. State = last risk estimate, its age, message history, active objective, budget left.
Actions: warn / wait / request. Choose lowest expected-loss feasible action (lookup table is enough).
Every decision must log a human-readable reason (core deliverable: the trace)."""


class MonitorAgent:
    def decide(self, state):
        raise NotImplementedError("Phase 4")
