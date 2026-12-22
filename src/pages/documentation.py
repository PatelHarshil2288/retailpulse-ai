"""In-app guide to available workflows and their limitations."""

from dash import dcc, html


def build_documentation_page():
    """Explain where to find the implemented workflows."""
    return html.Div(
        className="main-content rp-overview",
        children=[
            html.Section(
                className="rp-overview-hero",
                children=[
                    html.P("WORKSPACE GUIDE", className="rp-eyebrow"),
                    html.H1("Documentation"),
                    html.P(
                        "Choose a workflow and review its limitations before "
                        "using results to make decisions.",
                        className="rp-overview-lede",
                    ),
                ],
            ),
            html.Section(
                className="rp-overview-section",
                children=[
                    html.H2("Getting started"),
                    html.Ol(
                        [
                            html.Li(
                                [
                                    "Explore the built-in UCI dataset in ",
                                    dcc.Link("Retail Intelligence", href="/retail"),
                                    ".",
                                ]
                            ),
                            html.Li(
                                [
                                    "Upload a CSV or XLSX file in ",
                                    dcc.Link("Your Data", href="/data"),
                                    ". General tables are supported; retail "
                                    "analytics requires the listed transaction columns.",
                                ]
                            ),
                            html.Li(
                                [
                                    "Review missing values, duplicates, "
                                    "outliers and findings in ",
                                    dcc.Link("Data Quality Lab", href="/quality"),
                                    ". Recommendations do not change the source data.",
                                ]
                            ),
                            html.Li(
                                [
                                    "Review the active upload and choose the next "
                                    "workflow in ",
                                    dcc.Link("Data Workspace", href="/workspace"),
                                    ". Uploads remain session-only.",
                                ]
                            ),
                            html.Li(
                                [
                                    "Review evidence and limitations in ",
                                    dcc.Link("AI Insights", href="/insights"),
                                    ". Optionally select a numeric focus column "
                                    "to rank measured correlations against it.",
                                ]
                            ),
                            html.Li(
                                [
                                    "Compare chronological baselines in ",
                                    dcc.Link("Forecast Studio", href="/forecast"),
                                    ", and review readiness and exploratory "
                                    "models in ",
                                    dcc.Link("Model Evaluation", href="/models"),
                                    ".",
                                ]
                            ),
                            html.Li(
                                [
                                    "Use ",
                                    dcc.Link("Visual Explorer", href="/explorer"),
                                    " for charts, deterministic insights, ML "
                                    "suitability, baseline models, clustering, "
                                    "anomaly review and chronological forecasts "
                                    "for uploaded tables.",
                                ]
                            ),
                            html.Li(
                                [
                                    "Create reports for an uploaded dataset in ",
                                    dcc.Link("Report Centre", href="/reports"),
                                    ". Choose the date, measure, aggregation, "
                                    "cadence, and optional relationship focus.",
                                ]
                            ),
                        ]
                    ),
                    html.H2("Why is forecasting unavailable?"),
                    html.P(
                        "A forecast needs a detected date column and a numeric "
                        "measure. Choose meaningful columns, then check for at "
                        "least 60 consecutive daily or 26 consecutive weekly "
                        "periods. Weeks start on Monday. Missing periods are not "
                        "treated as zero and row order is not a substitute for dates."
                    ),
                    html.P(
                        "Forecast Studio explains readiness before you run. "
                        "Reports show observed trends where possible and state "
                        "why a forecast was omitted when data is insufficient "
                        "or contains gaps."
                    ),
                    html.H2("Understanding insights and models"),
                    html.P(
                        "Numeric relationships report Pearson correlation and "
                        "the number of paired finite observations. At least 20 "
                        "pairs are required. To bound resource use, up to 20 "
                        "numeric columns and 20,000 evenly spaced rows are "
                        "analyzed; this sample can be affected by row order."
                    ),
                    html.P(
                        "Model Evaluation compares supervised models with a "
                        "mean or majority-class baseline. Imputation and category "
                        "encoding are learned on training rows, but column types "
                        "are inferred from the full upload. The displayed holdout "
                        "also selects the best model; validate with independent "
                        "data, and review duplicates, leakage, class balance, "
                        "and temporal ordering."
                    ),
                    html.H2("What is in a report?"),
                    html.P(
                        "PDF and Excel reports include measured relationships, "
                        "time-series findings, forecast availability, and, for "
                        "eligible data, chronological holdout errors and forecast "
                        "values. The PDF shows the latest 60 observed periods; "
                        "Excel contains all observed periods and separate "
                        "relationship, forecast-comparison, and forecast sheets."
                    ),
                    html.H2("Important limits"),
                    html.Ul(
                        [
                            html.Li(
                                "Uploads are held in memory and cleared when "
                                "the browser is refreshed. The limit is 10 MB, "
                                "100,000 rows, 200 columns and 2,000,000 cells."
                            ),
                            html.Li(
                                "Supervised and unsupervised ML runs are limited "
                                "to 20,000 rows. Explicitly select a target or "
                                "features before running a model."
                            ),
                            html.Li(
                                "Forecasts require consecutive periods and are "
                                "baseline estimates; forecast ranges are heuristic."
                            ),
                            html.Li(
                                "Insights are deterministic summaries, not "
                                "generative AI. Correlation does not establish "
                                "causation, and anomaly candidates are not "
                                "automatically errors."
                            ),
                            html.Li(
                                "A non-retail upload does not replace the "
                                "built-in data in Retail Intelligence."
                            ),
                        ]
                    ),
                    html.H2("Session settings"),
                    html.P([
                        "Use ", dcc.Link("Settings", href="/settings"),
                        " to set the default forecast/report cadence for this "
                        "session. Refreshing clears both the preference and uploads.",
                    ]),
                ],
            ),
        ],
    )
