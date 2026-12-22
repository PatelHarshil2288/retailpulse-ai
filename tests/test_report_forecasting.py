from io import BytesIO

import numpy as np
import pandas as pd
import reportlab.rl_config
from openpyxl import load_workbook

from src.pages.data_workspace import serialize_workspace_dataset
from src.pages.report_center import report_field_options
from src.reporting import build_report_context, create_excel_report, create_pdf_report


def _weekly_data():
    return pd.DataFrame(
        {
            "other": range(100, 135),
            "date": pd.date_range("2023-01-02", periods=35, freq="W-MON"),
            "sales": range(1, 36),
        }
    )


def test_report_uses_selected_measure_and_exports_forecast_values():
    data = _weekly_data()
    context = build_report_context(
        data, "weekly.csv", "weekly", "date", "sales", "sum", "sales"
    )
    workbook = load_workbook(BytesIO(create_excel_report(context)), data_only=True)

    assert context["time_series"].columns.tolist() == ["Period", "Sum sales"]
    assert context["relationships"]["focus_column"] == "sales"
    assert workbook["Forecast"]["A2"].value == pd.Timestamp("2023-09-04").to_pydatetime()
    assert workbook["Forecast Comparison"].max_row >= 3
    assert workbook["Relationships"].max_row >= 2
    assert "0 periods are missing" in context["time_analysis"]["findings"][0]


def test_pdf_includes_forecast_and_holdout_comparison(monkeypatch):
    data = _weekly_data()
    context = build_report_context(data, "weekly.csv", "weekly", "date", "sales")
    monkeypatch.setattr(reportlab.rl_config, "pageCompression", 0)

    pdf = create_pdf_report(data, "weekly.csv", context)

    for text in (
        b"Time-series analysis", b"Chronological forecast",
        b"Holdout model comparison", b"Forecast values", b"2023-09-04",
    ):
        assert text in pdf


def test_undated_report_explains_forecast_unavailability(monkeypatch):
    data = pd.DataFrame({"quality": range(30), "alcohol": range(30)})
    store = {"payload": serialize_workspace_dataset(data), "filename": "undated.csv"}

    options = report_field_options(store)
    context = build_report_context(data, "undated.csv", "weekly", focus_column="quality")

    assert "No date column detected" in options[-1]
    assert "no date column" in context["time_analysis"]["forecast_status"]
    assert context["time_analysis"]["forecast"].empty
    assert "quality" in context["findings"].to_string()
    monkeypatch.setattr(reportlab.rl_config, "pageCompression", 0)
    pdf = create_pdf_report(data, "undated.csv", context)
    assert b"no date column was detected" in pdf
    workbook = load_workbook(BytesIO(create_excel_report(context)), data_only=True)
    assert workbook["Forecast"].max_row == 1
    assert "Forecast unavailable" in " ".join(
        str(row[1].value) for row in workbook["Dataset Summary"].iter_rows(min_row=2)
    )


def test_pdf_chart_ignores_nonfinite_measure_values():
    data = pd.DataFrame({"value": [1.0, 2.0, np.inf, -np.inf]})
    context = build_report_context(data, "values.csv")

    assert create_pdf_report(data, "values.csv", context).startswith(b"%PDF-")
