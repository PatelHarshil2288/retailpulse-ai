"""Baseline supervised model evaluation for uploaded datasets."""

import warnings

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    precision_score,
    r2_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from src.ml_limits import MAX_MODEL_ROWS
from src.model_preprocessing import prepare_model_features


def _select_task_type(target_profile, target_values, requested_task):
    if requested_task in {"regression", "classification"}:
        return requested_task
    if target_profile["detected_type"] == "numeric" and target_values.nunique(
        dropna=True
    ) >= 10:
        return "regression"
    return "classification"


def _fit_baseline(name, model, features, target):
    with warnings.catch_warnings():
        warnings.simplefilter("error", ConvergenceWarning)
        try:
            model.fit(features, target)
        except ConvergenceWarning as error:
            raise ValueError(
                f"{name} did not converge; review the target and feature values."
            ) from error


def run_baseline_model_evaluation(
    data,
    profile,
    target_column,
    requested_task="auto",
):
    """Run supervised baseline evaluation after an explicit target selection."""
    if target_column not in data.columns:
        raise ValueError(f"Unknown target column: {target_column}")
    if requested_task not in {"auto", "regression", "classification"}:
        raise ValueError(f"Unsupported ML task: {requested_task}")
    if len(data) > MAX_MODEL_ROWS:
        raise ValueError(
            f"Baseline model evaluation is limited to {MAX_MODEL_ROWS:,} "
            "rows per run. Upload a smaller dataset before training."
        )

    target_profile = next(
        (
            item
            for item in profile["columns"]
            if item["name"] == target_column
        ),
        None,
    )
    if not target_profile:
        raise ValueError(f"No profile metadata found for target: {target_column}")

    target_values = data[target_column]
    task_type = _select_task_type(
        target_profile,
        target_values,
        requested_task,
    )
    duplicate_count = profile["summary"]["duplicate_rows"]
    duplicate_note = (
        f"{duplicate_count:,} exact duplicate rows were detected; review whether "
        "related records can appear in both training and holdout sets."
        if duplicate_count else None
    )

    if task_type == "regression":
        y = pd.to_numeric(target_values, errors="coerce")
        valid = y.notna() & np.isfinite(y)
        y = y.loc[valid]
        x = data.loc[valid]
        if len(y) < 60:
            raise ValueError(
                "At least 60 valid target rows are required for regression evaluation."
            )
        train_data, test_data, y_train, y_test = train_test_split(
            x,
            y,
            test_size=0.2,
            random_state=42,
        )
        x_train, x_test, dropped_features = prepare_model_features(
            train_data, test_data, profile, target_column
        )
        models = [
            ("Mean Baseline", DummyRegressor(strategy="mean")),
            ("Linear Regression", LinearRegression()),
            (
                "Random Forest Regressor",
                RandomForestRegressor(
                    n_estimators=200,
                    random_state=42,
                    n_jobs=1,
                ),
            ),
        ]
        model_rows = []
        for name, model in models:
            _fit_baseline(name, model, x_train, y_train)
            prediction = model.predict(x_test)
            model_rows.append(
                {
                    "Model": name,
                    "MAE": float(mean_absolute_error(y_test, prediction)),
                    "RMSE": float(
                        np.sqrt(mean_squared_error(y_test, prediction))
                    ),
                    "R2": float(r2_score(y_test, prediction)),
                }
            )
        best_model = min(model_rows, key=lambda row: row["RMSE"])["Model"]
        return {
            "task_type": task_type,
            "target_column": target_column,
            "rows_used": int(len(y)),
            "feature_count": int(x_train.shape[1]),
            "dropped_features": dropped_features,
            "models": model_rows,
            "best_model": best_model,
            "notes": [
                "Regression metrics are based on a random 80/20 split.",
                f"Target range: {y.min():.4g} to {y.max():.4g}; "
                f"median: {y.median():.4g}.",
                "Imputation and category encoding are fitted on training rows only.",
                "Column types were inferred from the complete uploaded dataset.",
                "Model selection uses this holdout; confirm results on independent data.",
                "Use temporal splits for forecasting-style targets.",
            ] + ([duplicate_note] if duplicate_note else []),
            "confusion_matrix": None,
        }

    y = target_values.astype("string")
    valid = y.notna() & (y.str.len() > 0)
    y = y.loc[valid]
    x = data.loc[valid]
    class_counts = y.value_counts()
    if len(class_counts) < 2:
        raise ValueError(
            "Classification requires at least two target classes."
        )
    if int(class_counts.min()) < 2:
        raise ValueError(
            "Each target class needs at least two rows for train/test splitting."
        )
    if len(y) < 80:
        raise ValueError(
            "At least 80 labeled rows are required for classification evaluation."
        )

    train_data, test_data, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )
    x_train, x_test, dropped_features = prepare_model_features(
        train_data, test_data, profile, target_column
    )
    models = [
        ("Majority Class Baseline", DummyClassifier(strategy="most_frequent")),
        (
            "Logistic Regression",
            make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)),
        ),
        (
            "Random Forest Classifier",
            RandomForestClassifier(
                n_estimators=200,
                random_state=42,
                n_jobs=1,
                class_weight="balanced_subsample",
            ),
        ),
    ]
    model_rows = []
    predictions_by_model = {}
    for name, model in models:
        _fit_baseline(name, model, x_train, y_train)
        prediction = model.predict(x_test)
        predictions_by_model[name] = prediction
        model_rows.append(
            {
                "Model": name,
                "Accuracy": float(accuracy_score(y_test, prediction)),
                "Precision": float(
                    precision_score(
                        y_test,
                        prediction,
                        average="weighted",
                        zero_division=0,
                    )
                ),
                "Recall": float(
                    recall_score(
                        y_test,
                        prediction,
                        average="weighted",
                        zero_division=0,
                    )
                ),
                "F1": float(
                    f1_score(
                        y_test,
                        prediction,
                        average="weighted",
                        zero_division=0,
                    )
                ),
            }
        )
    best_model = max(model_rows, key=lambda row: row["F1"])["Model"]
    labels = sorted(y_test.unique())
    matrix = confusion_matrix(
        y_test,
        predictions_by_model[best_model],
        labels=labels,
    )
    return {
        "task_type": task_type,
        "target_column": target_column,
        "rows_used": int(len(y)),
        "feature_count": int(x_train.shape[1]),
        "dropped_features": dropped_features,
        "models": model_rows,
        "best_model": best_model,
        "notes": [
            "Classification metrics are weighted by class frequency.",
            f"Target has {len(class_counts):,} classes; the largest class "
            f"contains {int(class_counts.max()):,} rows and the smallest "
            f"contains {int(class_counts.min()):,} rows.",
            "Imputation and category encoding are fitted on training rows only.",
            "Column types were inferred from the complete uploaded dataset.",
            "Model selection uses this holdout; confirm results on independent data.",
            "Confusion matrix is for the best-F1 baseline model.",
        ] + ([duplicate_note] if duplicate_note else []),
        "confusion_matrix": {
            "labels": [str(label) for label in labels],
            "matrix": matrix.tolist(),
        },
    }
