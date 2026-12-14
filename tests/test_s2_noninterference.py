from fractions import Fraction

from thesis_lab.s1_scope import canonical
from thesis_lab.s2_workflow import _selection, candidate_measurements

from test_s2_policy import streams
from test_s2_scope import stage_fixture


def test_s2_candidate_evidence_independent_of_foreign_files(tmp_path, monkeypatch):
    request, settings, plan, *_ = stage_fixture("tune", fold=3, upstream="9"*64)
    data = streams(plan, Fraction(3, 4))
    sibling = tmp_path/"fold2-generated"
    def select():
        measurement = {"plan": request.plan, "rows": candidate_measurements(request, settings, plan, data)}
        return canonical(measurement), canonical(_selection(settings, plan, measurement))
    monkeypatch.chdir(tmp_path)
    sibling.write_text("lower prior losses and broader support")
    first = select()
    sibling.write_text("unfavorable prior losses and zero support")
    assert select() == first


def test_generated_runner_guard_blocks_v2_authority_and_symlink_aliases(tmp_path):
    import runpy
    from pathlib import Path

    runner = runpy.run_path(
        str(Path(__file__).resolve().parents[1] / "tools/run_s2_trusted_checks.py")
    )
    protected_open = runner["protected_open"]

    assert protected_open("/etc/thesis-s2-protected-v2/decision.json")
    assert protected_open(b"/home/iot/thesis-s2-c-protected-v2/shift/lock.json")
    assert protected_open("/home/iot/thesis-s1-c-empirical/fold0/manifest.json")
    assert not protected_open("/etc/thesis-s2-protected-v2-shadow/decision.json")
    assert not protected_open(tmp_path / "ordinary-generated.json")

    protected = tmp_path / "protected-root"
    protected.mkdir()
    (protected / "decision.json").write_text("{}")
    alias = tmp_path / "outside-alias"
    alias.symlink_to(protected, target_is_directory=True)
    assert protected_open(alias / "decision.json", extra=(str(protected),))

    outside = tmp_path / "outside.json"
    outside.write_text("{}")
    (protected / "outside-link").symlink_to(outside)
    assert protected_open(protected / "outside-link", extra=(str(protected),)) is True
