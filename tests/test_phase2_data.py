import numpy as np
import pandas as pd
import pytest

from thesis_lab.data import COLS, SENSORS, OuterFold, RoleManifest, load_cmapss, outer_folds
from thesis_lab.predictor import build_features, fit_frozen_predictor, oof_risks


def sensor_rows():
    records = [
        [engine, cycle, 0, 0, 0] + [engine + (sensor + 1) * cycle for sensor in range(len(SENSORS))]
        for engine in (1, 2)
        for cycle in range(1, 41)
    ]
    return pd.DataFrame(records, columns=COLS)


def test_loader_preserves_keys_and_orders_shuffled_rows(tmp_path):
    path = tmp_path / "fixture.txt"
    rows = sensor_rows()
    rows.iloc[::-1].to_csv(path, sep=" ", header=False, index=False)
    pd.testing.assert_frame_equal(load_cmapss(path), rows, check_dtype=False)


@pytest.mark.parametrize("defect", ["short", "nan", "fractional", "gap", "duplicate"])
def test_loader_rejects_invalid_schema_and_keys(tmp_path, defect):
    path = tmp_path / "fixture.txt"
    rows = sensor_rows().astype(float)
    if defect == "short":
        rows = rows.iloc[:, :-1]
    elif defect == "nan":
        rows.loc[0, "s1"] = np.nan
    elif defect == "fractional":
        rows.loc[0, "unit"] = 1.5
    elif defect == "gap":
        rows = rows.drop(index=0)
    else:
        rows = pd.concat([rows, rows.iloc[[0]]])
    rows.to_csv(path, sep=" ", header=False, index=False, na_rep="nan")
    with pytest.raises(ValueError):
        load_cmapss(path)


def test_outer_partition_and_explicit_role_manifest():
    folds = list(outer_folds(range(1, 101)))
    assert sorted(engine for fold in folds for engine in fold.test) == list(range(1, 101))
    assert all((len(fold.residual), len(fold.tune), len(fold.test)) == (60, 20, 20) for fold in folds)
    outer = OuterFold(0, (1, 2, 3), (4,), (5,))
    manifest = RoleManifest(outer, (2, 1), (3,), ((1,), (2,)))
    assert manifest.pred == (1, 2)
    assert manifest.fingerprint == RoleManifest(outer, (1, 2), (3,), ((1,), (2,))).fingerprint
    with pytest.raises(ValueError, match="residual"):
        RoleManifest(outer, (1, 4), (3,), ((1,), (4,)))
    with pytest.raises(ValueError, match="inner validation"):
        RoleManifest(outer, (1, 2), (3,), ((1,), (1,)))


def test_features_are_prefix_causal_and_do_not_use_metadata_or_other_engines():
    rows = sensor_rows().assign(failure_cycle=999, true_rul=0)
    features = build_features(rows, 4)
    assert features.loc[(1, 1), "s1_slope"] == 0
    assert features.loc[(1, 8), "s1_slope"] == 1
    assert features.loc[(1, 8), "s1_mean"] == pytest.approx(7.5)
    prefix = rows[(rows.unit == 1) & (rows.cycle <= 8)].assign(unit=100, op1=-1)
    pd.testing.assert_frame_equal(
        build_features(prefix, 4).reset_index(drop=True),
        features.loc[1].iloc[:8].reset_index(drop=True),
    )
    assert len(features.columns) == 3 * len(SENSORS)
    changed = rows.copy()
    changed.loc[(changed.unit == 1) & (changed.cycle > 8), "s1"] = 9999
    pd.testing.assert_frame_equal(build_features(changed, 4).loc[1].iloc[:8],
                                  features.loc[1].iloc[:8])


def test_oof_lineage_and_frozen_predictor_reject_unapproved_roles():
    rows = sensor_rows()
    manifest = RoleManifest(OuterFold(0, (1, 2, 3), (4,), (5,)), (1, 2), (3,), ((1,), (2,)))
    settings = {"window": 4, "model_params": {"random_state": 4, "n_estimators": 3}}
    risks, lineage = oof_risks(rows, manifest, **settings)
    assert risks.index.equals(pd.MultiIndex.from_frame(rows[["unit", "cycle"]]))
    assert risks.between(0, 1).all()
    assert [(item.predicted_engines, item.training_engines) for item in lineage] == [
        ((1,), (2,)), ((2,), (1,))
    ]
    assert all(item.training_count == 1 and item.manifest_hash == manifest.fingerprint
               for item in lineage)

    changed = rows.copy()
    changed.loc[changed.unit == 1, "s1"] *= 5
    assert oof_risks(changed, manifest, **settings)[1][0].artifact_hash == lineage[0].artifact_hash
    repeated, repeated_lineage = oof_risks(rows, manifest, **settings)
    pd.testing.assert_series_equal(risks, repeated)
    assert repeated_lineage == lineage

    model = fit_frozen_predictor(rows, manifest, **settings)
    assert model.lineage.training_engines == (1, 2)
    with pytest.raises(ValueError, match="D_pred"):
        fit_frozen_predictor(pd.concat([rows, rows.iloc[[0]].assign(unit=4)]), manifest, **settings)
    with pytest.raises(ValueError, match="D_pred"):
        oof_risks(rows[rows.unit == 1], manifest, **settings)
