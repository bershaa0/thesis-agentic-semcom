import pytest
from thesis_lab.scoring import classify, Outcome, summarize

def test_boundaries():
    assert classify(None, 200) == Outcome.MISSED
    assert classify(200 - 31, 200) == Outcome.PREMATURE
    assert classify(200 - 30, 200) == Outcome.TIMELY
    assert classify(200 - 5, 200) == Outcome.TIMELY
    assert classify(200 - 4, 200) == Outcome.LATE
    assert classify(200, 200) == Outcome.LATE

def test_warning_after_failure_rejected():
    with pytest.raises(ValueError):
        classify(201, 200)

def test_summary_counts_sum_to_n():
    s = summarize([Outcome.TIMELY, Outcome.MISSED, Outcome.LATE, Outcome.TIMELY])
    assert s["n"] == 4 and s["timely"] == 2 and s["timely_rate"] == 0.5
