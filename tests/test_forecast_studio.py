import pandas as pd

from src.app import update_universal_forecast_options
from src.pages.data_workspace import serialize_workspace_dataset
from src.pages.forecast_studio import (
    build_forecast_panel,
    build_forecast_studio_page,
    forecast_readiness,
)
from src.pages.visual_explorer import build_universal_analytics_panel


def test_studio_and_explorer_share_forecast_controls_and_options():
    panel = str(build_forecast_panel())
    assert panel in str(build_forecast_studio_page())
    assert panel in str(build_universal_analytics_panel())

    frame = pd.DataFrame({"Date": pd.date_range("2024-01-01", periods=70), "Sales": range(70)})
    store = {"filename": "sales.csv", "payload": serialize_workspace_dataset(frame)}
    dates, selected_date, measures, selected_measure = update_universal_forecast_options(store)
    assert dates == [{"label": "Date", "value": "Date"}]
    assert measures == [{"label": "Sales", "value": "Sales"}]
    assert (selected_date, selected_measure) == ("Date", "Sales")


def test_forecast_readiness_explains_missing_dates_and_gaps():
    undated = {
        "payload": serialize_workspace_dataset(pd.DataFrame({"x": range(30)})),
        "filename": "undated.csv",
    }
    assert "no date column" in forecast_readiness(undated, None, "x", "weekly")
    data = pd.DataFrame(
        {"Date": pd.date_range("2024-01-01", periods=65).delete(20), "Sales": range(64)}
    )
    store = {"payload": serialize_workspace_dataset(data), "filename": "gaps.csv"}
    assert "gaps" in forecast_readiness(store, "Date", "Sales", "daily")
