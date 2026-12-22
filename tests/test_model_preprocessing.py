import numpy as np
import pandas as pd
import pytest
import warnings
from sklearn.exceptions import ConvergenceWarning

from src.data_profiling import profile_dataset
from src.model_preprocessing import prepare_model_features
from src.ml_baseline import _fit_baseline


def test_imputation_and_category_mapping_are_fitted_on_training_rows():
    train = pd.DataFrame(
        {"number": [1.0, 3.0, None], "group": ["A", "B", "A"], "target": [1, 2, 3]}
    )
    test = pd.DataFrame(
        {"number": [1000.0, None], "group": ["new", None], "target": [4, 5]}
    )
    profile = profile_dataset(pd.concat([train, test], ignore_index=True))

    x_train, x_test, dropped = prepare_model_features(train, test, profile, "target")

    assert x_train["number"].tolist() == [1, 3, 2]
    assert x_test["number"].tolist() == [1000, 2]
    assert x_test["group"].tolist()[0] == -1
    assert dropped == []


def test_nonfinite_values_are_imputed_and_empty_training_columns_are_dropped():
    train = pd.DataFrame({"x": [1.0, np.inf, 3.0], "empty": [None] * 3, "target": [1, 2, 3]})
    test = pd.DataFrame({"x": [-np.inf], "empty": [100], "target": [4]})
    profile = profile_dataset(pd.concat([train, test], ignore_index=True))

    x_train, x_test, dropped = prepare_model_features(train, test, profile, "target")

    assert x_train["x"].tolist() == [1, 2, 3]
    assert x_test["x"].tolist() == [2]
    assert "empty" in dropped


def test_rejects_no_usable_training_features():
    data = pd.DataFrame({"feature": [None, None], "target": [1, 2]})
    profile = profile_dataset(data)
    with pytest.raises(ValueError, match="training data"):
        prepare_model_features(data, data, profile, "target")


def test_nonconvergent_model_is_reported_instead_of_returning_metrics():
    class NonconvergentModel:
        def fit(self, features, target):
            warnings.warn("failed", ConvergenceWarning)

    with pytest.raises(ValueError, match="did not converge"):
        _fit_baseline("Test model", NonconvergentModel(), [[1]], [1])
