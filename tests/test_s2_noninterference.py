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
