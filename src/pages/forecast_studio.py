"""Dedicated chronological forecasting workflow."""

from dash import Input, Output, dcc, html

from src.pages.data_workspace import deserialize_workspace_dataset
from src.pages.workflow_controls import dropdown
from src.universal_analytics import profile_workspace_payload
from src.universal_forecasting import build_period_series


def build_forecast_panel():
    """Build the forecasting controls shared with Visual Explorer."""
    return html.Div(
        className="rp-analysis-detail-card",
        children=[
            html.H3("Time-series forecasting"),
            html.P(
                "Choose a detected date and numeric measure. Models are "
                "evaluated on a chronological holdout."
            ),
            html.Div(
                className="rp-explorer-controls",
                children=[
                    dropdown("Date column", "universal-forecast-date", [], None),
                    dropdown("Numeric measure", "universal-forecast-measure", [], None),
                    dropdown(
                        "Time granularity",
                        "universal-forecast-granularity",
                        [
                            {"label": "Daily", "value": "daily"},
                            {"label": "Weekly (Monday start)", "value": "weekly"},
                        ],
                        "daily",
                    ),
                    dropdown(
                        "Period aggregation",
                        "universal-forecast-aggregation",
                        [
                            {"label": "Sum", "value": "sum"},
                            {"label": "Mean", "value": "mean"},
                        ],
                        "sum",
                    ),
                    html.Div(
                        className="rp-explorer-field",
                        children=[
                            html.Label(
                                "Forecast horizon (days or weeks)",
                                id="universal-forecast-horizon-label",
                                htmlFor="universal-forecast-horizon",
                            ),
                            dcc.Input(
                                id="universal-forecast-horizon",
                                type="number", min=1, max=28, step=1, value=28,
                            ),
                        ],
                    ),
                ],
            ),
            html.P(id="forecast-readiness", role="status"),
            html.Div(
                className="rp-upload-actions",
                children=[
                    html.Button(
                        "Evaluate and forecast",
                        id="universal-forecast-run",
                        className="rp-primary-action",
                    )
                ],
            ),
            html.Div(id="universal-forecast-results", role="status"),
        ],
    )


def forecast_readiness(dataset_store, date_column, measure_column, granularity):
    if dataset_store is None:
        return "Upload a dataset to check forecasting readiness."
    try:
        if not isinstance(dataset_store, dict):
            raise ValueError("The uploaded workspace store is invalid.")
        if "error" in dataset_store:
            raise ValueError(str(dataset_store["error"]))
        payload = dataset_store.get("payload")
        if not date_column or not measure_column:
            profile = profile_workspace_payload(payload)
            types = {column["detected_type"] for column in profile["columns"]}
            if "date" not in types:
                return "Forecast unavailable: no date column was detected. Row order is not a time series."
            if "numeric" not in types:
                return "Forecast unavailable: no numeric measure was detected."
            return "Choose a date column and numeric measure to check readiness."
        data = deserialize_workspace_dataset(payload)
        periods = build_period_series(
            data, date_column, measure_column, "mean", granularity
        )
    except ValueError as error:
        return f"Forecast unavailable: {error}"
    return (
        f"Ready: {len(periods):,} consecutive {granularity} periods "
        f"from {periods.index[0]:%Y-%m-%d} to {periods.index[-1]:%Y-%m-%d}."
    )


def register_forecast_readiness_callback(app):
    app.callback(
        Output("forecast-readiness", "children"),
        Input("uploaded-dataset-store", "data"),
        Input("universal-forecast-date", "value"),
        Input("universal-forecast-measure", "value"),
        Input("universal-forecast-granularity", "value"),
    )(forecast_readiness)


def build_forecast_studio_page():
    return html.Div(
        className="main-content rp-data-workspace",
        children=[
            html.Section(
                className="rp-overview-hero",
                children=[
                    html.P("ANALYZE  /  FORECAST STUDIO", className="rp-eyebrow"),
                    html.H1("Forecast Studio"),
                    html.P(
                        "Compare chronological baselines for your uploaded "
                        "dataset and inspect the forecast and holdout errors.",
                        className="rp-overview-lede",
                    ),
                ],
            ),
            html.P(
                [
                    "Upload a dataset in ",
                    dcc.Link("Your Data", href="/data"),
                    ". Forecasting requires 60 consecutive daily or 26 "
                    "consecutive weekly periods; missing periods are not filled. "
                    "Ranges are heuristic, not confidence intervals.",
                ]
            ),
            build_forecast_panel(),
        ],
    )
