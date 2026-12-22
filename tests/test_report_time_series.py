import pandas as pd
import pytest

from src.report_time_series import build_report_time_series


def test_weekly_report_contains_observed_trend_and_real_forecast():
    data = pd.DataFrame(
        {
            "day": pd.date_range("2023-01-02", periods=35, freq="W-MON"),
            "sales": range(1, 36),
        }
    )

    result = build_report_time_series(data, "day", "sales", "weekly", "sum")

    assert len(result["series"]) == 35
    assert "0 periods are missing" in result["findings"][0]
    assert "2023-08-28" in result["findings"][1]
    assert result["forecast"]["Period"].tolist() == list(
        pd.date_range("2023-09-04", periods=4, freq="W-MON")
    )
    assert {"Model", "MAE", "RMSE"} == set(result["metrics"].columns)
    assert "heuristic" in result["forecast_status"]


def test_report_explains_why_forecast_is_unavailable_without_date_or_with_gaps():
    no_dates = build_report_time_series(pd.DataFrame({"x": [1, 2]}), None, "x")
    assert "no date column" in no_dates["forecast_status"]
    data = pd.DataFrame(
        {"day": pd.date_range("2024-01-01", periods=65).delete(20), "x": range(64)}
    )
    gaps = build_report_time_series(data, "day", "x")
    assert "1 periods are missing" in gaps["findings"][0]
    assert "gaps" in gaps["forecast_status"]
    assert gaps["forecast"].empty


def test_report_rejects_invalid_aggregation():
    with pytest.raises(ValueError, match="aggregation"):
        build_report_time_series(pd.DataFrame(), None, None, aggregation="median")
