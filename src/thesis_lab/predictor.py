"""Phase 2: frozen risk predictor (single gradient-boosted classifier: P(fail within 30 cycles)).
Features: trailing means, slopes, current values. NO centered windows, NO %-of-lifetime features.
Fit/scale/calibrate on development engines only; then freeze for all policies."""


def build_features(df, window: int = 10):
    raise NotImplementedError("Phase 2")


def fit_frozen_predictor(train_df, tune_df, horizon: int = 30):
    raise NotImplementedError("Phase 2")
