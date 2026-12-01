"""Generated inputs for the authorised S0 tests."""
from dataclasses import replace
from fractions import Fraction
import json
from pathlib import Path

from thesis_lab.access import CertifiedSubset, LocalManifest, SyntheticConfig
from thesis_lab.agent import Action, Observation, SenderSettings
from thesis_lab.data import OuterFold, RoleManifest
from thesis_lab.messages import PacketCodec, PacketSchema
from thesis_lab.policies import FixedAge
from thesis_lab.replay import ReplaySettings
from thesis_lab.s0_replay import ReplayPlan, RiskInput
from thesis_lab.scoring import Outcome

CONFIG = Path(__file__).resolve().parents[1] / "configs" / "s0_synthetic_fixture.json"
LOSS = {Outcome.PREMATURE: "5", Outcome.TIMELY: "0", Outcome.LATE: "4", Outcome.MISSED: "6"}
FULL = frozenset(Action)


def configuration():
    return SyntheticConfig.from_mapping(json.loads(CONFIG.read_text()))


def manifest(fold=0):
    offset = 10 * fold
    fit = tuple(offset + x for x in (1, 2, 3))
    roles = RoleManifest(OuterFold(fold, (*fit, offset + 4), (offset + 5,), (offset + 6,)),
                         fit, (offset + 4,), ((fit[0], fit[1]), (fit[2],)))
    return LocalManifest(roles, (fit[0],), (), configuration())


def subset(local, role, *, perturb=0, endpoint_adjustment=0):
    engines = local.ids(role)
    ends = {engine: 35 + (engine % 10) + endpoint_adjustment for engine in engines}
    rows = [
        (engine, cycle, 0, 0, 0, *(cycle + (engine % 10) + perturb + i for i in range(21)))
        for engine, last in ends.items() for cycle in range(1, last + 1)
    ]
    return CertifiedSubset.generated(local, role, rows, ends)


def codec(push="!d"):
    return PacketCodec({
        "risk_packet": PacketSchema(push, ("risk",)),
        "reply": PacketSchema("!d", ("risk",)),
        "request": PacketSchema("!B", ("engine_id",)),
        "alarm": PacketSchema("!H", ("cycle",)),
        "config": PacketSchema("!2s", ("payload",)),
    })


def plan(local, *, baseline="fixed_age", cap=25, rate=0, profile="A", age=1,
         silence=100, delta=.9, threshold=.5, push="!d", period=None, monitor=None):
    if baseline == "full":
        period = 1
    edge_threshold = str(threshold) if baseline == "edge_alarm" else None
    settings = ReplaySettings(SenderSettings(delta, silence), FixedAge(threshold, age),
                              profile, codec(push), rate, cap)
    return ReplayPlan(local.config, settings, baseline, period, edge_threshold, monitor)


def risks(local, values, *, artifact="generated-risk"):
    return RiskInput.from_fixture(local.config, local.roles.pred[0], values,
                                  artifact=artifact, manifest_hash=local.fingerprint)


def observation(**changes):
    return replace(Observation(.125, 1, None, "push", "A", Fraction(15), FULL), **changes)
