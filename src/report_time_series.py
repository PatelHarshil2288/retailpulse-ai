"""Descriptive time-series and chronological forecast results for reports."""

import numpy as np
import pandas as pd

from src.time_series import granularity_label, period_starts, validate_granularity
from src.universal_forecasting import build_period_series, evaluate_and_forecast


def build_report_time_series(
    data, date_column, measure_column, time_granularity="daily", aggregation="mean"
):
    """Describe observed periods and forecast only when history is eligible."""
    validate_granularity(time_granularity)
    if aggregation not in {"sum", "mean"}:
        raise ValueError("Report time-series aggregation must be Sum or Mean.")

    empty_forecast = pd.DataFrame(
        columns=["Period", "Forecast", "Lower range", "Upper range"]
    )
    result = {
        "series": pd.DataFrame(columns=["Period", "Value"]),
        "title": None,
        "findings": [],
        "forecast": empty_forecast,
        "metrics": pd.DataFrame(columns=["Model", "MAE", "RMSE"]),
        "forecast_status": "",
        "forecast_notes": [],
    }
    if not date_column:
        result["forecast_status"] = (
            "Forecast unavailable: no date column was detected or selected. "
            "Daily and weekly analysis requires actual dates; row order is not time."
        )
        return result
    if not measure_column:
        result["forecast_status"] = (
            "Forecast unavailable: no numeric measure was detected or selected."
        )
        return result
    if date_column not in data.columns or measure_column not in data.columns:
        raise ValueError("The selected report date or measure column is unavailable.")

    dates = pd.to_datetime(
        data[date_column], errors="coerce", format="mixed", utc=True
    ).dt.tz_convert(None)
    values = pd.to_numeric(data[measure_column], errors="coerce")
    values = values.where(np.isfinite(values), np.nan)
    pairs = pd.DataFrame({"Date": dates, "Value": values}).dropna()
    if pairs.empty:
        result["forecast_status"] = (
            "Forecast unavailable: no valid date and numeric value pairs were found."
        )
        return result
    pairs["Period"] = period_starts(pairs["Date"], time_granularity)
    value_label = f"{aggregation.title()} {measure_column}"
    series = (
        pairs.groupby("Period", as_index=False)["Value"]
        .agg(aggregation)
        .rename(columns={"Value": value_label})
    )
    result["series"] = series
    result["title"] = (
        f"{granularity_label(time_granularity)} {aggregation} of "
        f"{measure_column} by {date_column}"
    )
    first, last = series.iloc[0], series.iloc[-1]
    days = (last["Period"] - first["Period"]).days
    expected_periods = days // (7 if time_granularity == "weekly" else 1) + 1
    missing_periods = expected_periods - len(series)
    result["findings"].append(
        f"{len(pairs):,} valid date/value rows across {len(series):,} observed "
        f"periods from {first['Period']:%Y-%m-%d} to {last['Period']:%Y-%m-%d}; "
        f"{missing_periods:,} periods are missing within that span."
    )
    result["findings"].append(
        f"Latest observed period ({last['Period']:%Y-%m-%d}): "
        f"{float(last[value_label]):.4g}."
    )
    if len(series) > 1:
        previous = series.iloc[-2]
        change = float(last[value_label] - previous[value_label])
        text = (
            f"Change from the previous observed period "
            f"({previous['Period']:%Y-%m-%d}): {change:+.4g}"
        )
        if float(previous[value_label]) > 0:
            text += f" ({change / float(previous[value_label]) * 100:+.2f}%)"
        result["findings"].append(text + ".")

    try:
        periods = build_period_series(
            data, date_column, measure_column, aggregation, time_granularity
        )
        forecast = evaluate_and_forecast(periods, time_granularity=time_granularity)
    except ValueError as error:
        result["forecast_status"] = f"Forecast unavailable: {error}"
        return result
    result["forecast"] = forecast["forecast"]
    result["metrics"] = pd.DataFrame(forecast["metrics"])
    result["forecast_status"] = (
        f"Best holdout baseline: {forecast['best_model']}; "
        f"{forecast['test_periods']} chronological test periods. "
        "Ranges are heuristic, not calibrated prediction intervals."
    )
    result["forecast_notes"] = forecast["notes"]
    return result
