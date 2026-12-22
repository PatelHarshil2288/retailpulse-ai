"""Fit supervised baseline preprocessing on training rows only."""

import numpy as np
import pandas as pd


def _numeric_values(series, detected_type):
    if detected_type == "numeric":
        return pd.to_numeric(series, errors="coerce").replace([np.inf, -np.inf], np.nan)
    if detected_type == "date":
        dates = pd.to_datetime(series, errors="coerce", format="mixed", utc=True)
        values = dates.dt.tz_convert(None).astype("int64") / 1_000_000_000
        return values.where(dates.notna(), np.nan)
    normalized = series.astype("string").str.strip().str.lower()
    return pd.to_numeric(
        normalized.map(
            {
                "true": 1.0, "false": 0.0, "yes": 1.0, "no": 0.0,
                "y": 1.0, "n": 0.0, "1": 1.0, "0": 0.0,
            }
        ),
        errors="coerce",
    )


def prepare_model_features(train_data, test_data, profile, target_column):
    """Encode and impute using training values; never fit on holdout rows."""
    train_features = pd.DataFrame(index=train_data.index)
    test_features = pd.DataFrame(index=test_data.index)
    dropped = []
    for column in profile["columns"]:
        name = column["name"]
        if name == target_column:
            continue
        detected_type = column["detected_type"]
        if detected_type in {"numeric", "date", "boolean"}:
            train_values = _numeric_values(train_data[name], detected_type)
            test_values = _numeric_values(test_data[name], detected_type)
        elif detected_type == "categorical":
            training_values = train_data[name].astype("string")
            levels = sorted(training_values.dropna().unique())
            if len(levels) > 100:
                dropped.append(name)
                continue
            mapping = {value: index for index, value in enumerate(levels)}
            train_values = training_values.map(mapping).astype(float)
            testing_values = test_data[name].astype("string")
            test_values = testing_values.map(mapping).astype(float)
            test_values = test_values.where(
                testing_values.isna() | test_values.notna(), -1.0
            )
        else:
            dropped.append(name)
            continue
        if train_values.notna().sum() == 0:
            dropped.append(name)
            continue
        median = float(train_values.median())
        train_features[name] = train_values.fillna(median).astype(float)
        test_features[name] = test_values.fillna(median).astype(float)

    if train_features.empty:
        raise ValueError("No usable feature columns are available in the training data.")
    return train_features, test_features, dropped
