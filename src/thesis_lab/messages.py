"""Phase 3: packet types, byte ledger, and token-bucket allowance (same rule for every policy)."""
from __future__ import annotations
from collections import defaultdict
from dataclasses import dataclass

KINDS = ("risk_packet", "request", "reply", "alarm", "config")


@dataclass
class Packet:
    kind: str
    engine_id: int
    cycle: int          # measurement time
    risk: float | None = None


class ByteLedger:
    """Counts serialized bytes of ALL traffic in both directions."""
    def __init__(self, sizes: dict[str, int]):
        self.sizes, self.by_kind, self.cycles = sizes, defaultdict(int), 0

    def charge(self, kind: str) -> int:
        n = self.sizes[kind]
        self.by_kind[kind] += n
        return n

    def tick(self, n: int = 1):
        self.cycles += n

    @property
    def total(self) -> int:
        return sum(self.by_kind.values())

    def bytes_per_100_cycles(self) -> float:
        return 100.0 * self.total / self.cycles if self.cycles else 0.0


class TokenBucket:
    """Allowance accrues per observed cycle (never from eventual lifetime), capped by burst rule."""
    def __init__(self, bytes_per_100_cycles: float, burst_cap: float):
        self.rate, self.cap, self.level = bytes_per_100_cycles / 100.0, burst_cap, 0.0

    def tick(self):
        self.level = min(self.cap, self.level + self.rate)

    def can_afford(self, nbytes: int) -> bool:
        return self.level >= nbytes

    def spend(self, nbytes: int):
        if not self.can_afford(nbytes):
            raise RuntimeError("budget violated")
        self.level -= nbytes
