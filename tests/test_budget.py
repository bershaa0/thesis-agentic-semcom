import pytest
from thesis_lab.messages import ByteLedger, TokenBucket

SIZES = {"risk_packet": 8, "request": 4, "reply": 8, "alarm": 8, "config": 4}

def test_ledger_counts_both_directions():
    L = ByteLedger(SIZES)
    L.charge("request"); L.charge("reply"); L.tick(100)
    assert L.total == 12 and L.bytes_per_100_cycles() == 12.0

def test_bucket_accrues_by_observed_cycles_and_caps():
    b = TokenBucket(bytes_per_100_cycles=100, burst_cap=5)
    for _ in range(100): b.tick()
    assert b.level == 5          # capped by burst rule
    assert b.can_afford(5) and not b.can_afford(6)

def test_overspend_raises():
    b = TokenBucket(10, 8)
    with pytest.raises(RuntimeError):
        b.spend(1)
