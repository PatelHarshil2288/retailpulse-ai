"""Downloadable report centre for uploaded datasets."""

from dash import Input, Output, dcc, html

from src.universal_analytics import profile_workspace_payload


def build_report_center_page():
    return html.Div(
        className="main-content rp-data-workspace rp-report-center",
        children=[
            html.Section(
                className="rp-overview-hero",
                children=[
                    html.P("REPORTS  /  REPORT CENTRE", className="rp-eyebrow"),
                    html.H1("Turn your analysis into a clear report."),
                    html.P(
                        "Generate downloadable PDF, Excel, and CSV outputs "
                        "from the currently uploaded dataset. Reports include "
                        "measured profile results and disclose their "
                        "methodology and limitations. Excel exports sanitize "
                        "text and truncate cell values above Excel's limit; "
                        "the uploaded dataset remains unchanged.",
                        className="rp-overview-lede",
                    ),
                ],
            ),
            html.Section(
                className="rp-analysis-detail-card",
                **{"aria-labelledby": "report-download-heading"},
                children=[
                    html.H2(
                        "Download analytical reports",
                        id="report-download-heading",
                    ),
                    html.P(
                        "Uploads are held in this browser session. Select "
                        "Your Data and upload a file before generating "
                        "reports."
                    ),
                    html.Label(
                        "Time-series granularity",
                        htmlFor="report-time-granularity",
                    ),
                    dcc.Dropdown(
                        id="report-time-granularity",
                        options=[
                            {"label": "Daily", "value": "daily"},
                            {
                                "label": "Weekly (Monday start)",
                                "value": "weekly",
                            },
                        ],
                        value="daily",
                        clearable=False,
                        className="rp-select",
                    ),
                    html.P(
                        "Select the date and numeric measure to analyze. "
                        "Forecasts are included only when the chosen series "
                        "has enough consecutive periods; otherwise the report "
                        "explains why forecasting is unavailable."
                    ),
                    html.Div(
                        className="rp-explorer-controls",
                        children=[
                            html.Div(
                                className="rp-explorer-field",
                                children=[
                                    html.Label("Date column", htmlFor="report-date"),
                                    dcc.Dropdown(
                                        id="report-date", options=[], value=None,
                                        placeholder="No date column available",
                                        clearable=False,
                                    ),
                                ],
                            ),
                            html.Div(
                                className="rp-explorer-field",
                                children=[
                                    html.Label("Numeric measure", htmlFor="report-measure"),
                                    dcc.Dropdown(
                                        id="report-measure", options=[], value=None,
                                        placeholder="No numeric column available",
                                        clearable=False,
                                    ),
                                ],
                            ),
                            html.Div(
                                className="rp-explorer-field",
                                children=[
                                    html.Label("Period aggregation", htmlFor="report-aggregation"),
                                    dcc.Dropdown(
                                        id="report-aggregation",
                                        options=[
                                            {"label": "Mean", "value": "mean"},
                                            {"label": "Sum", "value": "sum"},
                                        ],
                                        value="mean", clearable=False,
                                    ),
                                ],
                            ),
                            html.Div(
                                className="rp-explorer-field",
                                children=[
                                    html.Label(
                                        "Relationship focus (optional)",
                                        htmlFor="report-focus",
                                    ),
                                    dcc.Dropdown(
                                        id="report-focus", options=[], value=None,
                                        placeholder="Compare all numeric columns",
                                        clearable=True,
                                    ),
                                ],
                            ),
                        ],
                    ),
                    html.P(id="report-fields-status", role="status"),
                    html.P(
                        id="report-center-status",
                        role="status",
                        **{"aria-live": "polite"},
                    ),
                    html.Div(
                        className="rp-upload-actions",
                        children=[
                            html.Button(
                                "Download PDF report",
                                id="report-pdf-button",
                                className="rp-primary-action",
                                disabled=True,
                            ),
                            dcc.Download(id="report-pdf-download"),
                            html.Button(
                                "Download Excel workbook",
                                id="report-excel-button",
                                className="rp-primary-action",
                                disabled=True,
                            ),
                            dcc.Download(id="report-excel-download"),
                            html.Button(
                                "Download summary CSV",
                                id="report-summary-button",
                                className="rp-primary-action",
                                disabled=True,
                            ),
                            dcc.Download(id="report-summary-download"),
                            html.Button(
                                "Download dataset CSV",
                                id="report-data-button",
                                className="rp-primary-action",
                                disabled=True,
                            ),
                            dcc.Download(id="report-data-download"),
                        ],
                    ),
                ],
            ),
        ],
    )


def report_field_options(dataset_store):
    """Offer detected date and numeric columns for report calculations."""
    if dataset_store is None:
        return [], None, [], None, [], None, "Upload a dataset to choose report fields."
    try:
        if not isinstance(dataset_store, dict):
            raise ValueError("The uploaded workspace store is invalid.")
        if "error" in dataset_store:
            raise ValueError(str(dataset_store["error"]))
        profile = profile_workspace_payload(dataset_store.get("payload"))
    except ValueError as error:
        return [], None, [], None, [], None, f"Dataset error: {error}"
    dates = [
        item["name"] for item in profile["columns"] if item["detected_type"] == "date"
    ]
    numeric = [
        item["name"] for item in profile["columns"] if item["detected_type"] == "numeric"
    ]
    date_options = [{"label": name, "value": name} for name in dates]
    numeric_options = [{"label": name, "value": name} for name in numeric]
    if not dates:
        status = "No date column detected; time-series analysis and forecasts will be unavailable."
    elif not numeric:
        status = "No numeric measure detected; time-series analysis and forecasts will be unavailable."
    else:
        status = "Check that the selected date and measure match your analytical question."
    return (
        date_options, dates[0] if dates else None,
        numeric_options, numeric[0] if numeric else None,
        numeric_options, None, status,
    )


def register_report_field_callbacks(app):
    app.callback(
        Output("report-date", "options"),
        Output("report-date", "value"),
        Output("report-measure", "options"),
        Output("report-measure", "value"),
        Output("report-focus", "options"),
        Output("report-focus", "value"),
        Output("report-fields-status", "children"),
        Input("uploaded-dataset-store", "data"),
    )(report_field_options)
