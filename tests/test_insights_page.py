import pandas as pd

from src.pages.data_workspace import serialize_workspace_dataset
from src.pages.insights import render_insights_page


def test_insights_are_based_on_active_dataset():
    store = {
        "filename": "sample.csv",
        "payload": serialize_workspace_dataset(pd.DataFrame({"amount": [1, None, 1]})),
    }
    result = str(render_insights_page(store))

    assert "sample.csv" in result
    assert "3 rows and 1 columns" in result
    assert "missing cell" in result
    assert "Limitations" in result


def test_insights_report_empty_and_invalid_dataset():
    assert "Upload a dataset" in str(render_insights_page(None))
    assert "invalid" in str(render_insights_page({"filename": "bad.csv", "payload": "bad"}))


def test_insights_focus_on_real_numeric_relationships():
    store = {
        "filename": "sample.csv",
        "payload": serialize_workspace_dataset(
            pd.DataFrame({"feature": range(30), "target": range(0, 60, 2)})
        ),
    }
    result = str(render_insights_page(store, "target"))
    assert "Pearson r = 1.000" in result
    assert "30 paired observations" in result
    assert "correlation is not causation" in result
