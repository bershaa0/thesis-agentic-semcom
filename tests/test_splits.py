import numpy as np
from thesis_lab.data import engine_folds

def test_each_engine_tested_once_and_no_overlap():
    ids = list(range(1, 101))
    folds = list(engine_folds(ids, n_splits=5, seed=1))
    tested = np.concatenate([f["test"] for f in folds])
    assert sorted(tested) == ids
    for f in folds:
        assert not set(f["test"]) & set(f["train"]) | set(f["test"]) & set(f["tune"])
        assert not set(f["train"]) & set(f["tune"])
        assert len(f["train"]) + len(f["tune"]) + len(f["test"]) == 100

def test_deterministic():
    a = list(engine_folds(range(50), seed=3)); b = list(engine_folds(range(50), seed=3))
    assert all((x["test"] == y["test"]).all() for x, y in zip(a, b))
