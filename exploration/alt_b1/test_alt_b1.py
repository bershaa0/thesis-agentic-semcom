"""Generated-only verification against the accepted S2 serialization and replay."""

from dataclasses import replace
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from types import MappingProxyType, SimpleNamespace
import subprocess
import sys

import pytest

from thesis_lab import predictor, s2_predictor, s2_workflow
from thesis_lab.agent import Action, Observation
from thesis_lab.b1 import Contrast, Grid, Hierarchy, PRIORITY
from thesis_lab.s1_pilot import reference_configuration
from thesis_lab.s1_scope import canonical, identity, parse
from thesis_lab.s2_policy import _family_json, final_families, policies
from thesis_lab.s2_scope import Settings, artifact_index
from thesis_lab.scoring import Outcome, classify

from exploration.alt_b1.adapter import ARMS, CANDIDATES, eligible, replay_adapters
from exploration.alt_b1.evidence import decode_family, load_fold
from exploration.alt_b1.reporting import check_budget, replay_group, summarize_group
from exploration.alt_b1.run import CEILINGS, INVENTORY, approval_check, no_fit, output_path, read_exact, read_fold

WAIT, WARN, REQUEST = PRIORITY
H = "a" * 64


def contrast(*values):
    return Contrast(tuple(enumerate(map(Q, values), 1)), len(values), 0)


@pytest.mark.parametrize(("values", "expected"), [
    ((-1, -1, -1, -1, -1), (1, 1, 1, 1, 1, 1)),
    ((-1, -1, -1, -1, 0), (0, 1, 1, 1, 1, 1)),
    ((-1, -1, -1, -1, Q(1, 4)), (0, 0, 1, 1, 1, 1)),
    ((-1, -1, -1, -1, Q(1, 4) + Q(1, 100)), (0, 0, 1, 0, 1, 1)),
    ((-1, -1, -1, -1, Q(1, 2)), (0, 0, 1, 0, 1, 1)),
    ((-1, -1, -1, -1, Q(1, 2) + Q(1, 100)), (0, 0, 1, 0, 0, 1)),
    ((-1, -1, -1, -1, 1), (0, 0, 1, 0, 0, 1)),
    ((-1, -1, -1, -1, 1 + Q(1, 100)), (0, 0, 1, 0, 0, 0)),
    ((-1, -1, -1, -1, 4), (0, 0, 0, 0, 0, 0)),
    ((0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0)),
    ((-1, -1, -1, -1), (0, 0, 0, 0, 0, 0)),
])
def test_predicate_boundaries_and_nesting(values, expected):
    result = tuple(eligible(arm, contrast(*values)) for arm in CANDIDATES)
    assert result == expected
    nested = [result[index] for index in (0, 1, 3, 4, 5, 2)]
    assert nested == sorted(nested)


def test_repeated_engine_is_not_five_distinct():
    item = Contrast(((1, Q(-1)),) * 100, 100, 0)
    assert not any(eligible(arm, item) for arm in CANDIDATES)


@pytest.fixture(scope="module")
def fixture():
    import thesis_lab

    root = Path(thesis_lab.__file__).resolve().parents[2]
    configs = root / "configs"
    settings = Settings(*((configs / f"{stage}_prospective_settings.json").read_bytes()
                          for stage in ("s2", "s1")))
    config = reference_configuration(settings.s1)
    train = range(1, 6)
    tune = range(41, 61)
    request = SimpleNamespace(role="tune", a1b_manifest=H, config=settings.fingerprint, fold=0)
    plan = {"schema": "s2-c-tune-plan-v1", "fold": 0, "engines": list(tune), "settings": settings.fingerprint,
            "profiles": settings.s2["profiles"], "sender": settings.s1["sender"], "codec": settings.s1["codec"],
            "budget": settings.s2["budget"], "rules": settings.s2["tuning"],
            **dict.fromkeys(("data", "source", "local_plan", "model", "upstream", "oof"), H)}
    thresholds = {"A": Q(3, 4), "B": Q(1, 2)}
    selection = {"schema": "s2-c-selected-thresholds-v1", "thresholds": thresholds,
                 "plan": identity(plan), "measurements": H, "reductions": []}

    def streams(engines):
        values = [Q(1, 4)] * 6 + [Q(3, 4)] * 4
        return [{"engine": engine, "risks": parse(canonical(values)),
                 "endpoint": 10, "keys": [[engine, t] for t in range(1, 11)]} for engine in engines]

    plans, _, scopes = final_families(settings, request, SimpleNamespace(predictor=tuple(train)),
                                      streams(train), parse(canonical(selection)))
    families = {"schema": "s2-c-estimator-families-v1", "reference_plans": identity(plans), "scopes": scopes}
    policy = {"schema": "s2-c-selected-policy-config-v1", "selection": identity(selection),
              "thresholds": thresholds, "reference_plans": identity(plans), "settings": settings.fingerprint,
              **{k: plan[k] for k in ("sender", "codec", "budget")},
              **{k: settings.s2[k] for k in ("baseline_policies", "edge_alarm_threshold", "periodic", "timely")},
              "postreply": "selected-threshold-once-or-wait"}
    files = {
        "tune-plan.json": canonical(plan), "reference-plans.json": canonical(plans),
        "selected-thresholds.json": canonical(selection), "policy-config.json": canonical(policy),
        "estimator-families.json": canonical(families),
        "tune-streams.json": canonical({"schema": "s2-c-tune-streams-v1", "plan": identity(plan),
                                         "streams": streams(tune)}),
    }
    pin = {"fold": 0, "a1b_manifest": H, "scope": H, "trajectory_cycles": 200,
           "threshold_b": parse(canonical(thresholds["B"])),
           "deployment_records": sum(len(scope["deployment"]["contrasts"]) for scope in scopes)}
    return settings, config, files, pin


def seal(files, pin):
    frozen = {
        "schema": "s2-c-frozen-fold-v1", "fold": 0, "local_release": H, "data": H, "upstream": {},
        "selection": identity(parse(files["selected-thresholds.json"])),
        "config": identity(parse(files["policy-config.json"])), "code": H, "runtime": H,
        "protected_plan": H, "artifacts": artifact_index(files),
    }
    files = {**files, "frozen-fold.json": canonical(frozen)}
    files["sealed.json"] = canonical({
        "schema": "s2-c-seal-v1", "fold": 0, "scope": H, "stage": "S2-TUNE",
        "authority": "trusted-researcher", "consumed": H, "descriptor": H, "artifacts": artifact_index(files),
    })
    return files, {**pin, "files": artifact_index(files)}


def decode(fixture):
    settings, config, files, pin = fixture
    files, pin = seal(files, pin)
    return load_fold(files, pin, settings, config, runtime=H, source=H)


@pytest.fixture(scope="module")
def decoded(fixture):
    return decode(fixture)


def test_full_generated_round_trip_and_deployment_selection(fixture, decoded):
    risks, scopes, binding = decoded
    families = parse(fixture[2]["estimator-families.json"])["scopes"]
    assert len(risks) == 20 and len(scopes) == 6
    assert binding["membership"] == identity(tuple(range(41, 61))) and binding["role"] == "tune"
    assert any(set(left.deployment.comparisons) & set(right.deployment.comparisons)
               for left, right in zip(scopes, scopes[1:]))
    for scope, row in zip(scopes, families, strict=True):
        assert scope.reference_id == row["reference"]
        assert canonical(_family_json(scope.deployment)) == canonical(row["deployment"])
        assert canonical(_family_json(scope.diagnostics)) == canonical(row["diagnostics"])
        assert scope.deployment.comparisons is not scope.diagnostics.comparisons
    with pytest.raises(TypeError):
        scopes[0].deployment.comparisons[()] = None


@pytest.mark.parametrize(("file", "mutate", "message"), [
    ("estimator-families.json", lambda doc: doc["scopes"].append(doc["scopes"][0]), "duplicate scoped"),
    ("tune-streams.json", lambda doc: doc["streams"][0].update(endpoint=9), "risk trajectory"),
    ("tune-streams.json", lambda doc: doc["streams"][0].update(engine=99), "TUNE20 membership"),
    ("tune-plan.json", lambda doc: doc.update(fold=1), "configuration, threshold or role"),
])
def test_bound_artifact_mismatch(fixture, file, mutate, message):
    settings, config, files, pin = fixture
    value = parse(files[file])
    mutate(value)
    with pytest.raises(ValueError, match=message):
        decode((settings, config, {**files, file: canonical(value)}, pin))


def test_duplicate_canonical_contrast_and_support_mismatch(decoded):
    _, scopes, _ = decoded
    scope = next(scope for scope in scopes if scope.deployment.comparisons)
    family = scope.deployment

    def restore(raw):
        return decode_family(raw, fold=family.fold, manifest=family.manifest_hash, grid=family.grid,
                             hierarchy=family.hierarchy, references=family.references,
                             profile=scope.profile, minimum=5)

    value = parse(canonical(_family_json(family)))
    value["contrasts"].append(value["contrasts"][0])
    with pytest.raises(ValueError, match="duplicate compound"):
        restore(value)
    value["contrasts"].pop()
    value["contrasts"][0][1]["by_engine"].pop()
    with pytest.raises(ValueError, match="support"):
        restore(value)


def test_accepted_lookup_hierarchy_feasibility_rank_and_ties(fixture, decoded):
    settings, config, _, _ = fixture
    _, scopes, _ = decoded
    scope = scopes[0]
    grid = Grid((Q(1, 2),), (5,), (), (), ("A",), ((WAIT,), PRIORITY))
    hierarchy = Hierarchy.make(grid)
    family = replace(scope.deployment, grid=grid, hierarchy=hierarchy)
    obs = Observation(risk=Q(1, 4), age=1, risk_change=None, balance=Q(40),
                      feasible=frozenset(PRIORITY), profile="A", last_delivery="bootstrap")
    exact, pooled, *_ = hierarchy.path(grid.classify(obs))

    def decide(records, arm="EXP-01", tolerance="0", costs=None, state=obs):
        candidate = replace(scope, deployment=replace(family, comparisons=MappingProxyType(records)))
        monitor = replay_adapters(settings, candidate, config[0])[arm]().monitor.monitor
        return monitor.family.choose(state, rank_tolerance=tolerance, costs=costs or monitor.immediate_costs)

    pareto = contrast(-1, -1, -1, -1, 0)
    strict = contrast(-1, -1, -1, -1, -1)
    contrast_map = {(exact, WAIT, REQUEST): pareto, (pooled, WAIT, WARN): strict}
    assert decide(contrast_map).action is REQUEST
    original = decide(contrast_map, "EXP-00")
    assert (original.action, original.status, original.level, original.parent) == (WARN, "pooled-deviation", 1, pooled)
    assert decide({(exact, WAIT, WARN): pareto, (exact, WAIT, REQUEST): strict}).action is REQUEST
    assert decide({(exact, WAIT, WARN): pareto, (exact, WAIT, REQUEST): strict}, tolerance="0.2").action is WARN
    tied = {(exact, WAIT, WARN): strict, (exact, WAIT, REQUEST): strict}
    assert decide(tied).action is WARN
    assert decide(tied, costs={WAIT: 0, WARN: 7, REQUEST: 7}).action is WARN
    assert decide(tied, costs={WAIT: 0, WARN: 8, REQUEST: 7}).action is REQUEST
    assert decide({}, state=replace(obs, feasible=frozenset({WAIT}))).status == "no-feasible-deviation"
    assert decide({}).status == "unsupported-reference-fallback"
    assert decide({(exact, WAIT, WARN): contrast(0, 0, 0, 0, 0)}).status == "reference-no-improvement"


def test_sequential_original_controls_trace_and_budget(fixture, decoded):
    settings, config, *_ = fixture
    risks, scopes, _ = decoded
    scope = scopes[0]
    reference = config[0]
    adapters = replay_adapters(settings, scope, reference)
    accepted = policies(settings, scope.profile, scope.threshold, scope.rate, scope.deployment, reference=reference)
    for arm, policy in (("EXP-00", "decision_aware"), ("fixed_age", "fixed_age")):
        assert adapters[arm]().run(risks[0]) == accepted[policy].run(risks[0])
    run = accepted["fixed_age"].run(risks[0])
    check_budget(run, scope.rate, 48)
    assert run.budget.total == sum(len(message.encoded) for message in run.budget.messages)
    assert any(message.packet.kind == "reply" for message in run.budget.messages)
    with pytest.raises(ValueError, match="initial balance"):
        check_budget(run, scope.rate, 49)

    def run_group():
        rows = []
        with no_fit() as attempts:
            assert replay_group(settings, scope, reference, risks[:2],
                                lambda file, row: rows.append((file, canonical(row)))) == 14
        assert not attempts
        return rows

    result = run_group()
    assert result == run_group()
    assert [name for name, _ in result].count("summaries.jsonl") == len(ARMS)
    assert {parse(row)["engine"] for name, row in result if name == "engines.jsonl"} == {41, 42}


@pytest.mark.parametrize(("lead", "outcome"), [(31, Outcome.PREMATURE), (30, Outcome.TIMELY),
                                                (5, Outcome.TIMELY), (4, Outcome.LATE),
                                                (0, Outcome.LATE), (None, Outcome.MISSED)])
def test_loss_classification_and_pair_reduction(fixture, lead, outcome):
    settings = fixture[0]
    assert classify(None if lead is None else 40 - lead, 40) is outcome
    for profile, weights in (("A", (1, 0, 2, 4)), ("B", (1, 0, 4, 8))):
        observed = list(Outcome)
        assert settings.s2["profiles"][profile]["loss"][observed.index(outcome)] == weights[observed.index(outcome)]
        rows = {arm: [
            {"engine": engine, "fold": 0, "profile": profile, "rate": 80, "reference": H, "policy": arm,
             "outcome": item, "warning_loss": weights[observed.index(item)], "bytes": byte_count,
             "bytes_per_100_observed_cycles": Q(byte_count), "lookup_status": {}}
            for engine, item, byte_count in (
                (41, Outcome.MISSED if arm == "EXP-01" else Outcome.TIMELY, 16),
                (42, Outcome.TIMELY if arm == "EXP-01" else Outcome.LATE, 24 if arm == "EXP-01" else 16),
            )]
            for arm in ARMS}
        summary = next(row for row in summarize_group(rows) if row["policy"] == "EXP-01")
        paired = summary["paired"]["EXP-00"]
        assert (paired["improved"], paired["unchanged"], paired["worsened"]) == (1, 0, 1)
        assert paired["worst_deterioration"] == weights[3] and paired["mean_bytes_delta"] == 4
        assert [row["loss_delta"] for row in paired["engine_deltas"]] == [weights[3], -weights[2]]
        assert paired["mean_loss_delta"] == Q(weights[3] - weights[2], 2)


def test_no_fit_and_no_model_or_rebuild_entrypoints():
    for target in (lambda: predictor._fit(), lambda: s2_predictor.predict(),
                   lambda: s2_workflow.build_tune_outputs()):
        with pytest.raises(PermissionError, match="forbids"):
            with no_fit() as attempts:
                target()
        assert attempts == ["blocked"]


def test_read_paths_hashes_and_fresh_output(tmp_path, fixture):
    _, _, raw, pin = fixture
    files, pin = seal(raw, pin)
    directory = tmp_path / "fold0/sealed"
    directory.mkdir(parents=True)
    for name, content in files.items():
        (directory / name).write_bytes(content)
    assert read_fold(tmp_path, pin) == files
    target = directory / "sealed.json"
    target.unlink()
    target.symlink_to(directory / "frozen-fold.json")
    with pytest.raises(PermissionError, match="nonsymlink"):
        read_fold(tmp_path, pin)
    other = directory / "frozen-fold.json"
    with pytest.raises(PermissionError, match="SHA-256"):
        read_exact(other, digest="1" * 64)
    assert output_path(tmp_path / "run-ok", tmp_path).name == "run-ok"
    (tmp_path / "run-used").mkdir()
    for denied in (tmp_path.parent / "run-outside", tmp_path / "run-used", tmp_path / "test"):
        with pytest.raises(PermissionError, match="fresh run"):
            output_path(denied, tmp_path)


def test_scoped_path_audit_in_subprocess(tmp_path):
    code = """
from pathlib import Path
import sys
from exploration.alt_b1.run import guard_paths, OUTPUT_NAMES, read_exact
root = Path(sys.argv[1])
allowed, forbidden, out = root/'allowed', root/'forbidden', root/'run-audit'
allowed.write_bytes(b'allowed')
forbidden.write_bytes(b'forbidden')
seen = guard_paths((allowed,), out)
assert read_exact(allowed) == b'allowed'
out.mkdir()
with (out/OUTPUT_NAMES[0]).open('xb') as stream:
    stream.write(b'output')
with (out/'manifest.json.pending').open('xb') as stream:
    stream.write(b'success')
(out/'manifest.json.pending').rename(out/'manifest.json')
assert (out/'manifest.json').is_file()
for callback in (lambda: forbidden.read_bytes(), lambda: allowed.write_bytes(b'changed'),
                 lambda: (out/'foreign').write_bytes(b'foreign')):
    try:
        callback()
    except PermissionError:
        pass
    else:
        raise AssertionError('guard permitted unauthorized path')
assert len(seen) == 3
"""
    subprocess.run([sys.executable, "-S", "-B", "-c", code, str(tmp_path)], check=True)


def test_approval_hash_bindings(tmp_path):
    output = tmp_path / "run-approval"
    pins = b"generated"
    hashes = {"run.py": H}
    approval = {"schema": "alt-b1-execution-approval-v1", "approval": "generated fixture",
                "independent_eng_review": "b" * 40, "publication_commit": "c" * 40,
                "host": "host_1681c0106c31b35e", "role": "tune",
                "input_pins": sha256(pins).hexdigest(), "code": hashes,
                "output": str(output), "ceilings": CEILINGS, "expected_replays": INVENTORY}
    assert approval_check(canonical(approval), pin_bytes=pins, code_hashes=hashes, output=output) == approval
    with pytest.raises(PermissionError):
        approval_check(canonical({**approval, "role": "shift"}), pin_bytes=pins, code_hashes=hashes, output=output)


def test_alternative_changes_trajectory_without_intervention(fixture, decoded):
    settings, config, *_ = fixture
    risks, scopes, _ = decoded
    scope = scopes[0]
    reference = config[0]
    risk = risks[0]
    original = policies(settings, scope.profile, scope.threshold, scope.rate,
                        reference=reference)["fixed_age"].run(risk)
    first = original.decisions[0]
    assert first.decision.action is WAIT and WARN in first.observation.feasible
    key = scope.deployment.grid.classify(first.observation)
    parent = scope.deployment.hierarchy.path(key)[0]
    deployment = replace(scope.deployment, comparisons=MappingProxyType({
        (parent, WAIT, WARN): contrast(-1, -1, -1, -1, 0),
    }))
    adapted = replay_adapters(settings, replace(scope, deployment=deployment), reference)
    assert adapted["EXP-00"]().run(risk).first_warning_cycle != 1
    learned = adapted["EXP-01"]().run(risk)
    assert learned.first_warning_cycle == 1 and learned.observed_cycles == 1
    assert learned.decisions[0].decision.reason == "exact-deviation"
    assert [item.packet.kind for item in learned.budget.messages] == ["risk_packet", "alarm"]


def test_generated_inventory_all_arms_folds_profiles_rates(tmp_path, fixture, decoded):
    from contextlib import ExitStack
    from exploration.alt_b1.run import Results

    settings, config, *_ = fixture
    risks, scopes, _ = decoded
    with no_fit() as attempts, ExitStack() as stack:
        outputs = Results(stack, tmp_path, 128 * 2**20)
        instances = 0
        for fold in range(5):
            for scope in scopes:
                local = replace(scope, deployment=replace(scope.deployment, fold=fold))
                instances += replay_group(settings, local, config[0], risks, outputs.write)
        index = outputs.index()
    assert instances == INVENTORY and not attempts
    assert {name: item["rows"] for name, item in index.items()} == {
        "engines.jsonl": 4200, "traces.jsonl": 4200, "summaries.jsonl": 210,
    }
    for name, item in index.items():
        raw = (tmp_path / name).read_bytes()
        assert len(raw) == item["size"] and sha256(raw).hexdigest() == item["sha256"]
    keys = {(row["fold"], row["profile"], row["rate"], row["policy"], row["engine"])
            for line in (tmp_path / "engines.jsonl").read_bytes().splitlines() for row in (parse(line),)}
    assert len(keys) == INVENTORY
