"""First-warning outcome scoring (proposal section 8.2). One outcome per engine."""
from __future__ import annotations
from enum import Enum


class Outcome(str, Enum):
    PREMATURE = "premature"
    TIMELY = "timely"
    LATE = "late"
    MISSED = "missed"


def classify(first_warning_cycle: int | None, failure_cycle: int, window=(5, 30)) -> Outcome:
    """lead = failure_cycle - first_warning_cycle.
    premature: lead > hi | timely: lo <= lead <= hi | late: 0 <= lead < lo | missed: no warning."""
    lo, hi = window
    if first_warning_cycle is None:
        return Outcome.MISSED
    lead = failure_cycle - first_warning_cycle
    if lead < 0:
        raise ValueError("warning after failure: replay must stop at the failure cycle")
    if lead > hi:
        return Outcome.PREMATURE
    if lead >= lo:
        return Outcome.TIMELY
    return Outcome.LATE


def summarize(outcomes: list[Outcome]) -> dict:
    n = len(outcomes)
    out = {o.value: sum(x == o for x in outcomes) for o in Outcome}
    out["n"] = n
    out["timely_rate"] = out["timely"] / n if n else float("nan")
    return out
