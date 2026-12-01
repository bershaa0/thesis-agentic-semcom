"""Exact fold-local matched branch comparisons and deterministic B1 lookup."""

from __future__ import annotations

from bisect import bisect_right
from dataclasses import dataclass
from itertools import product
from types import MappingProxyType

from .access import digest, exact, losses, mean
from .agent import Action, Decision, Observation
from .policies import FixedAge
from .scoring import Outcome

PRIORITY = (Action.WAIT, Action.WARN, Action.REQUEST)


@dataclass(frozen=True)
class StateKey:
    no_message: bool
    risk: int | None
    age: int | None
    change: int | None
    delivery: str | None
    profile: str
    feasible: tuple[Action, ...]
    budget: int


@dataclass(frozen=True)
class Grid:
    risk: tuple
    age: tuple
    change: tuple
    budget: tuple
    profiles: tuple[str, ...]
    signatures: tuple[tuple[Action, ...], ...]

    def __post_init__(self):
        for name in ("risk", "age", "change", "budget"):
            boundaries = tuple(map(exact, getattr(self, name)))
            if tuple(sorted(set(boundaries))) != boundaries:
                raise ValueError("state bins require strictly ordered boundaries")
            object.__setattr__(self, name, boundaries)
        if not self.profiles or len(set(self.profiles)) != len(self.profiles):
            raise ValueError("distinct declared profiles required")
        object.__setattr__(self, "profiles", tuple(self.profiles))
        signatures = tuple(tuple(action for action in PRIORITY if action in signature)
                           for signature in self.signatures)
        if (
            not signatures or len(set(signatures)) != len(signatures)
            or any(Action.WAIT not in sig or len(sig) != len(raw)
                   for sig, raw in zip(signatures, self.signatures))
        ):
            raise ValueError("invalid or duplicate exact feasibility signatures")
        object.__setattr__(self, "signatures", signatures)

    def cells(self):
        for profile, signature, budget in product(
            self.profiles, self.signatures, range(len(self.budget) + 1)
        ):
            yield StateKey(True, None, None, None, None, profile, signature, budget)
            for risk, age in product(range(len(self.risk) + 1), range(len(self.age) + 1)):
                yield StateKey(False, risk, age, None, "bootstrap", profile, signature, budget)
                for change, delivery in product((None, *range(len(self.change) + 1)),
                                                ("push", "reply")):
                    yield StateKey(False, risk, age, change, delivery, profile, signature, budget)

    def classify(self, state: Observation):
        def bucket(bounds, value):
            return None if value is None else bisect_right(bounds, exact(value))
        key = StateKey(
            state.risk is None, bucket(self.risk, state.risk), bucket(self.age, state.age),
            bucket(self.change, state.risk_change), state.last_delivery, state.profile,
            tuple(action for action in PRIORITY if action in state.feasible),
            bucket(self.budget, state.balance),
        )
        if (
            key.profile not in self.profiles or key.feasible not in self.signatures
            or key.budget is None or state.balance < 0 or len(key.feasible) != len(state.feasible)
            or (state.risk is not None and not 0 <= state.risk <= 1)
            or (state.age is not None and (type(state.age) is not int or state.age < 0))
            or (state.risk_change is not None and not -1 <= state.risk_change <= 1)
            or (key.no_message and any(item is not None for item in (key.age, key.change, key.delivery)))
            or (not key.no_message and (key.age is None or key.delivery not in ("bootstrap", "push", "reply")))
            or (key.delivery == "bootstrap" and key.change is not None)
        ):
            raise ValueError("observation falls outside the declared structural grid")
        return key


@dataclass(frozen=True)
class Hierarchy:
    cells: tuple[StateKey, ...]
    roots: MappingProxyType
    paths: tuple[tuple[tuple[int, ...], ...], ...]

    @classmethod
    def make(cls, grid: Grid):
        cells = tuple(grid.cells())
        indexes = {cell: index for index, cell in enumerate(cells)}
        protected = {}
        for index, cell in enumerate(cells):
            key = (cell.no_message, cell.delivery, cell.profile, cell.feasible)
            protected.setdefault(key, []).append(index)
        canonical = {}
        paths = []
        for index, cell in enumerate(cells):
            peers = protected[(cell.no_message, cell.delivery, cell.profile, cell.feasible)]
            regions = {name: {getattr(cell, name)} for name in ("age", "risk", "budget")}
            path = [(index,)]

            def current_region():
                identifiers = tuple(i for i in peers if all(
                    getattr(cells[i], axis) in values for axis, values in regions.items()
                ))
                if identifiers != path[-1]:
                    path.append(canonical.setdefault(identifiers, identifiers))

            current_region()
            for axis in ("age", "risk", "budget"):
                root = getattr(cell, axis)
                if root is not None:
                    order = sorted(range(len(getattr(grid, axis)) + 1),
                                   key=lambda bin_id: (abs(root - bin_id), bin_id))
                    for bin_id in order[1:]:
                        regions[axis].add(bin_id)
                        current_region()
            paths.append(tuple(path))
        return cls(cells, MappingProxyType(indexes), tuple(paths))

    def path(self, key: StateKey):
        if key not in self.roots:
            raise ValueError("missing exact state cell")
        return self.paths[self.roots[key]]


@dataclass(frozen=True)
class BranchRow:
    engine: int
    cycle: int
    state: Observation
    reference: Action
    outcomes: tuple[tuple[Action, Outcome], ...]
    manifest_hash: str
    stream_hash: str


@dataclass(frozen=True)
class Contrast:
    by_engine: tuple
    matched_rows: int
    omitted_rows: int

    @property
    def average(self):
        return mean(value for _, value in self.by_engine)

    @property
    def worst(self):
        return max(value for _, value in self.by_engine)

    @property
    def eligible(self):
        return self.worst < 0

    @property
    def signs(self):
        values = [value for _, value in self.by_engine]
        return sum(x < 0 for x in values), sum(x == 0 for x in values), sum(x > 0 for x in values)


@dataclass(frozen=True)
class Forecast:
    probabilities: tuple
    engine_rows: tuple[tuple[int, int], ...]
    parent: tuple[int, ...]
    reference: Action
    feasible: tuple[Action, ...]
    row_keys: tuple[tuple[int, int], ...]


@dataclass(frozen=True)
class Lookup:
    action: Action
    status: str
    level: int | None
    parent: tuple[int, ...] | None


@dataclass(frozen=True)
class Family:
    fold: int
    manifest_hash: str
    grid: Grid
    hierarchy: Hierarchy
    references: MappingProxyType
    comparisons: MappingProxyType
    forecasts: MappingProxyType
    support: MappingProxyType
    fingerprint: str

    def choose(self, state, *, rank_tolerance, costs):
        tolerance = exact(rank_tolerance)
        if tolerance < 0 or set(costs) != set(Action) or any(
            type(cost) is not int or cost < 0 for cost in costs.values()
        ):
            raise ValueError("ranking requires explicit valid tolerance and immediate byte costs")
        key = self.grid.classify(state)
        reference = self.references[key.profile].step(state).action
        if reference not in key.feasible:
            raise ValueError("reference action is infeasible")
        if len(key.feasible) == 1:
            return Lookup(reference, "no-feasible-deviation", None, None)
        supported = False
        for level, parent in enumerate(self.hierarchy.path(key)):
            candidates = {}
            for action in key.feasible:
                item = self.comparisons.get((parent, reference, action))
                if item is not None:
                    supported = True
                    if item.eligible:
                        candidates[action] = item.average
            if candidates:
                minimum = min(candidates.values())
                tied = (action for action, value in candidates.items() if value - minimum <= tolerance)
                action = min(tied, key=lambda a: (costs[a], PRIORITY.index(a)))
                return Lookup(action, "exact-deviation" if level == 0 else "pooled-deviation",
                              level, parent)
        status = "reference-no-improvement" if supported else "unsupported-reference-fallback"
        return Lookup(reference, status, None, None)

    def common_forecasts(self, state, actions, *, allow_partial=False):
        key = self.grid.classify(state)
        reference = self.references[key.profile].step(state).action
        if not actions or not set(actions) <= set(key.feasible):
            raise ValueError("forecast requires nonempty feasible action scope")
        partial = {}
        for parent in self.hierarchy.path(key):
            forecasts = {action: self.forecasts.get((parent, reference, action)) for action in actions}
            if all(forecasts.values()):
                return forecasts
            if allow_partial and not partial:
                partial = {action: forecast for action, forecast in forecasts.items()
                           if forecast is not None}
        return partial


def summarize_branch_rows(manifest, grid, rows, *, references, profile_losses, min_engines, required_rows):
    """Matched arithmetic. Caller-selected rows alone cannot issue OOF run evidence."""
    if (
        type(min_engines) is not int or min_engines < 1
        or set(references) != set(grid.profiles) or set(profile_losses) != set(grid.profiles)
        or any(not isinstance(rule, FixedAge) for rule in references.values())
    ):
        raise ValueError("explicit local references, losses and original support are required")
    costs = {profile: losses(profile_losses[profile]) for profile in grid.profiles}
    hierarchy = Hierarchy.make(grid)
    strata, counts, seen, identities, streams = {}, {}, set(), {}, {}
    for row in rows:
        key = grid.classify(row.state)
        identity = (row.engine, row.cycle, key.profile)
        outcomes = dict(row.outcomes)
        if (
            identity in seen or row.engine not in manifest.roles.pred or row.cycle < 1
            or row.manifest_hash != manifest.fingerprint or not row.stream_hash
            or streams.get(row.engine, row.stream_hash) != row.stream_hash
            or row.reference is not references[key.profile].step(row.state).action
            or row.reference not in key.feasible or set(outcomes) != set(key.feasible)
            or len(outcomes) != len(row.outcomes)
            or any(not isinstance(value, Outcome) for value in outcomes.values())
        ):
            raise ValueError("corrupt, duplicate, foreign or unmatched OOF branch row")
        seen.add(identity)
        streams[row.engine] = row.stream_hash
        for parent in hierarchy.path(key):
            counts[parent] = counts.get(parent, 0) + 1
            strata.setdefault((parent, row.reference), {}).setdefault(row.engine, []).append(outcomes)
            identities.setdefault((parent, row.reference), []).append(identity[:2])
    required_rows = tuple(required_rows)
    if len(set(required_rows)) != len(required_rows) or seen != set(required_rows):
        raise ValueError("OOF branch evidence does not cover the declared decision rows")

    family, forecasts, support = {}, {}, {}
    for (parent, reference), engines in sorted(strata.items()):
        cell = hierarchy.cells[parent[0]]
        weight = costs[cell.profile]
        n_rows = sum(map(len, engines.values()))
        engine_rows = tuple(sorted((engine, len(records)) for engine, records in engines.items()))
        support[(parent, reference)] = (engine_rows, n_rows, counts[parent] - n_rows)
        if len(engines) < min_engines:
            continue
        for action in cell.feasible:
            key = (parent, reference, action)
            forecasts[key] = Forecast(
                tuple(mean(mean(int(record[action] is outcome) for record in records)
                           for records in engines.values()) for outcome in Outcome),
                engine_rows, parent, reference, cell.feasible,
                tuple(sorted(identities[parent, reference])),
            )
            if action is reference:
                continue
            effects = tuple(sorted((engine, mean(weight[record[action]] - weight[record[reference]]
                                                 for record in records))
                                   for engine, records in engines.items()))
            family[key] = Contrast(effects, n_rows, counts[parent] - n_rows)
    fingerprint = digest((
        manifest.fingerprint, vars(grid), min_engines, sorted(streams.items()),
        [(key, vars(item)) for key, item in sorted(family.items())],
        [(key, vars(item)) for key, item in sorted(forecasts.items())],
        [(key, value) for key, value in sorted(support.items())],
        {key: vars(value) for key, value in references.items()}, costs,
    ))
    return Family(manifest.roles.outer.fold_id, manifest.fingerprint, grid, hierarchy,
                  MappingProxyType(dict(references)), MappingProxyType(family),
                  MappingProxyType(forecasts), MappingProxyType(support), fingerprint)


@dataclass(frozen=True)
class DecisionAware:
    family: Family
    ranking_tolerance: str
    immediate_costs: MappingProxyType

    def __post_init__(self):
        object.__setattr__(self, "immediate_costs", MappingProxyType(dict(self.immediate_costs)))
        if exact(self.ranking_tolerance) < 0:
            raise ValueError("ranking tolerance must be nonnegative")

    @property
    def fingerprint(self):
        return digest((self.family.fingerprint, exact(self.ranking_tolerance), dict(self.immediate_costs)))

    def step(self, state):
        result = self.family.choose(state, rank_tolerance=self.ranking_tolerance,
                                    costs=self.immediate_costs)
        return Decision(result.action, result.status)


def build_family(manifest, grid, evidence, *, plans, profile_losses, min_engines, diagnostic=False):
    """Build only from complete certified OOF evidence and its frozen reference plans."""
    from .s0_replay import CertifiedBranches

    if type(evidence) is not CertifiedBranches:
        raise TypeError("B1 requires complete certified OOF branch evidence")
    evidence.verify(manifest, plans)
    rows = evidence.diagnostic_rows if diagnostic else evidence.rows
    return summarize_branch_rows(
        manifest, grid, rows, references={profile: plan.settings.reference for profile, plan in plans.items()},
        profile_losses=profile_losses, min_engines=min_engines,
        required_rows=tuple((row.engine, row.cycle, row.state.profile) for row in rows),
    )
