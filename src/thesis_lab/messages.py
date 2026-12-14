"""Application packet encoding, accounting and exact per-engine budget management."""
from __future__ import annotations
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
import json
from struct import Struct
from types import MappingProxyType

KINDS = ("risk_packet", "request", "reply", "alarm", "config")


@dataclass(frozen=True)
class Packet:
    kind: str
    engine_id: int
    cycle: int          # measurement time
    risk: float | None = None
    payload: bytes | None = None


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


@dataclass(frozen=True)
class PacketSchema:
    """Explicit wire layout. Internal event and transaction IDs stay off the wire."""
    layout: str
    fields: tuple[str, ...]

    def __post_init__(self):
        object.__setattr__(self, "fields", tuple(self.fields))
        if not self.layout or self.layout[0] not in "<>!":
            raise ValueError("wire layout must declare byte order explicitly")
        if not set(self.fields) <= {"engine_id", "cycle", "risk", "payload"}:
            raise ValueError("unknown packet field")
        if len(self.fields) != len(set(self.fields)) or self.size < 1:
            raise ValueError("packet schemas must have positive size and unique fields")
        if len(self._struct.unpack(bytes(self.size))) != len(self.fields):
            raise ValueError("packet fields must match the wire layout")

    @property
    def _struct(self):
        return Struct(self.layout)

    @property
    def size(self):
        return self._struct.size

    def encode(self, packet: Packet) -> bytes:
        fields = tuple(getattr(packet, name) for name in self.fields)
        encoded = self._struct.pack(*fields)
        if self._struct.unpack(encoded) != fields:
            raise ValueError("wire layout would change packet values")
        return encoded

    def decode_fields(self, encoded: bytes) -> dict:
        return dict(zip(self.fields, self._struct.unpack(encoded)))


class PacketCodec:
    """Common wire contract: risks on updates/replies, payload on configuration.

    Engine and cycle may be carried by the caller's layout or supplied by the
    replay envelope. No other fields or sizes are assumed.
    """
    def __init__(self, schemas: Mapping[str, PacketSchema]):
        if set(schemas) != set(KINDS):
            raise ValueError("provide a wire schema for every packet kind")
        for kind, schema in schemas.items():
            if ("risk" in schema.fields) != (kind in {"risk_packet", "reply"}):
                raise ValueError("only updates and replies must encode a risk value")
            if ("payload" in schema.fields) != (kind == "config"):
                raise ValueError("only the config schema must encode a config payload")
        self._schemas = MappingProxyType(dict(schemas))

    @property
    def fingerprint(self) -> str:
        layouts = {
            kind: (">" + schema.layout[1:] if schema.layout.startswith("!") else schema.layout,
                   schema.fields)
            for kind, schema in self._schemas.items()
        }
        return sha256(json.dumps(layouts, sort_keys=True).encode()).hexdigest()

    def size(self, kind: str) -> int:
        return self._schemas[kind].size

    def encode(self, packet: Packet) -> bytes:
        if packet.kind in {"risk_packet", "reply"}:
            if packet.risk is None or not 0 <= packet.risk <= 1:
                raise ValueError("semantic packets require a probability")
        return self._schemas[packet.kind].encode(packet)

    def decode(self, kind: str, encoded: bytes, *, engine_id: int, cycle: int) -> Packet:
        fields = self._schemas[kind].decode_fields(encoded)
        if fields.pop("engine_id", engine_id) != engine_id or fields.pop("cycle", cycle) != cycle:
            raise ValueError("wire coordinates do not match the replay envelope")
        packet = Packet(kind, engine_id, cycle, **fields)
        if self.encode(packet) != encoded:
            raise ValueError("packet bytes do not round-trip through the wire schema")
        return packet


@dataclass(frozen=True)
class PacketEvent:
    event_id: str
    packet: Packet
    direction: str
    encoded: bytes
    balance_before: Fraction
    balance_after: Fraction
    transaction_id: str | None
    subtype: str | None = None


@dataclass(frozen=True)
class CycleRefill:
    cycle: int
    balance_before: Fraction
    balance_after: Fraction


@dataclass(frozen=True)
class BudgetTrace:
    initial: Fraction
    balance: Fraction
    refills: tuple[CycleRefill, ...]
    messages: tuple[PacketEvent, ...]

    @property
    def total(self) -> int:
        return sum(len(event.encoded) for event in self.messages)

    @property
    def by_kind(self) -> dict[str, int]:
        totals = dict.fromkeys(KINDS, 0)
        for event in self.messages:
            totals[event.packet.kind] += len(event.encoded)
        return totals

    @property
    def by_direction(self) -> dict[str, int]:
        totals = defaultdict(int)
        for event in self.messages:
            totals[event.direction] += len(event.encoded)
        return dict(totals)


class SharedBudgetManager:
    """Sole accounting owner for one deterministic, single-threaded engine replay."""

    def __init__(self, engine_id: int, codec: PacketCodec, rate: int | str | Fraction, cap: int):
        if type(cap) is not int or cap < 1 or isinstance(rate, (float, bool)):
            raise ValueError("use a positive integer cap and an exact rate per 100 cycles")
        self._rate = Fraction(rate) / 100
        if self._rate < 0:
            raise ValueError("refill rate cannot be negative")
        self._engine_id = engine_id
        self._codec = codec
        self._cap = Fraction(cap)
        self._balance = self._cap
        self._refills: list[CycleRefill] = []
        self._messages: list[PacketEvent] = []
        self._event_ids: set[str] = set()
        self._cycle = 0
        self._warned = False
        self._finished = False

    @property
    def balance(self) -> Fraction:
        return self._balance

    def begin_cycle(self, cycle: int) -> None:
        if self._finished or self._warned or cycle != self._cycle + 1:
            raise ValueError("cycles must be observed once in order before replay ends")
        self._cycle = cycle
        new_balance = min(self._cap, self._balance + self._rate)
        self._refills.append(CycleRefill(cycle, self._balance, new_balance))
        self._balance = new_balance

    def can_commit_packet(self, kind: str) -> bool:
        return bool(self._cycle and not self._finished and not self._warned
                    and self._codec.size(kind) <= self._balance)

    def can_request(self) -> bool:
        return bool(self._cycle and not self._finished and not self._warned
                    and self._codec.size("request") + self._codec.size("reply") <= self._balance)

    def commit_push(self, risk: float, *, bootstrap: bool = False) -> Packet:
        events = self._commit(((f"{self._cycle}:push", "risk_packet", "edge->monitor", risk, None),),
                              subtype="bootstrap" if bootstrap else None)
        return events[0].packet

    def commit_config(self, event_id: str, payload: bytes) -> None:
        self._commit(((event_id, "config", "monitor->edge", None, payload),))

    def commit_request_reply(self, risk: float) -> Packet:
        transaction_id = f"{self._cycle}:request"
        events = self._commit((
            (transaction_id, "request", "monitor->edge", None, None),
            (f"{self._cycle}:reply", "reply", "edge->monitor", risk, None),
        ), transaction_id)
        return events[-1].packet

    def commit_alarm(self, origin: str) -> None:
        if origin not in {"edge", "monitor"}:
            raise ValueError("alarm origin must be edge or monitor")
        self._commit(((f"{self._cycle}:alarm", "alarm", f"{origin}->warning_sink", None, None),))
        self._warned = True

    def _commit(self, proposals, transaction_id=None, subtype=None) -> list[PacketEvent]:
        if not self._cycle or self._finished or self._warned:
            raise RuntimeError("packet commitment requires an active cycle")
        new_balance = self._balance
        events = []
        for event_id, kind, direction, risk, payload in proposals:
            if event_id in self._event_ids:
                raise RuntimeError(f"duplicate packet event {event_id}")
            packet = Packet(kind, self._engine_id, self._cycle, risk, payload)
            encoded = self._codec.encode(packet)
            delivered = self._codec.decode(kind, encoded, engine_id=self._engine_id, cycle=self._cycle)
            remaining = new_balance - len(encoded)
            events.append(PacketEvent(event_id, delivered, direction, encoded, new_balance, remaining,
                                      transaction_id, subtype))
            new_balance = remaining
        if new_balance < 0:
            raise RuntimeError("insufficient shared budget")
        self._messages.extend(events)
        self._event_ids.update(event.event_id for event in events)
        self._balance = new_balance
        return events

    def snapshot(self) -> BudgetTrace:
        return BudgetTrace(self._cap, self._balance, tuple(self._refills), tuple(self._messages))

    def finalize_engine(self) -> BudgetTrace:
        trace = self.snapshot()
        credit = sum(refill.balance_after - refill.balance_before for refill in trace.refills)
        if trace.initial + credit - trace.total != trace.balance:
            raise RuntimeError("shared budget does not reconcile")
        self._finished = True
        return trace
