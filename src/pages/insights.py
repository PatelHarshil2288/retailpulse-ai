"""Dedicated, evidence-based deterministic insight review."""

from dash import Input, Output, dcc, html

from src.ai_insights import generate_deterministic_ai_insights
from src.insight_relationships import analyze_numeric_relationships, relationship_findings
from src.pages.workspace_state import load_workspace_profile


def build_insights_page():
    return html.Div(
        className="main-content rp-data-workspace",
        children=[
            html.Section(
                className="rp-overview-hero",
                children=[
                    html.P("ANALYZE  /  AI INSIGHTS", className="rp-eyebrow"),
                    html.H1("AI Insights"),
                    html.P(
                        "Review measured findings and recommendations for "
                        "your active uploaded dataset.",
                        className="rp-overview-lede",
                    ),
                ],
            ),
            html.Div(
                className="rp-analysis-detail-card",
                children=[
                    html.P(
                        [
                            "Upload a dataset in ", dcc.Link("Your Data", href="/data"),
                            ". Insights are deterministic rules applied to the "
                            "profile, not generative AI or external model calls.",
                        ]
                    ),
                    html.Label("Focus numeric column (optional)", htmlFor="insights-focus"),
                    dcc.Dropdown(
                        id="insights-focus",
                        options=[],
                        value=None,
                        placeholder="Compare all numeric columns",
                        clearable=True,
                    ),
                    html.Div(id="insights-page-results", role="status"),
                ],
            ),
        ],
    )


def render_insights_page(dataset_store, focus_column=None):
    if dataset_store is None:
        return html.P("Upload a dataset to generate insights.")
    try:
        data, profile, filename = load_workspace_profile(dataset_store)
        report = generate_deterministic_ai_insights(profile, filename)
        relationships = analyze_numeric_relationships(data, profile, focus_column)
    except ValueError as error:
        return html.P(str(error), className="rp-upload-error")
    return html.Div(
        [
            html.H2(f"Insights for {filename}"),
            html.H3("Measured numeric relationships"),
            html.P(
                f"Analyzed {relationships['rows_analyzed']:,} of "
                f"{relationships['total_rows']:,} rows and "
                f"{relationships['columns_analyzed']:,} of "
                f"{relationships['total_numeric_columns']:,} numeric columns. "
                "Pairs require 20 finite observations; correlation is not causation."
            ),
            html.Ul([html.Li(item) for item in relationship_findings(relationships)])
            if relationships["relationships"]
            else html.P("No eligible non-constant numeric pairs were found."),
            *[
                html.Div(
                    [html.H3(title), html.Ul([html.Li(item) for item in report[key]])]
                )
                for title, key in (
                    ("Findings", "findings"),
                    ("Recommendations", "recommendations"),
                    ("Limitations", "limitations"),
                )
            ],
        ]
    )


def register_insights_callbacks(app):
    app.callback(
        Output("insights-focus", "options"),
        Output("insights-focus", "value"),
        Input("uploaded-dataset-store", "data"),
    )(insights_focus_options)
    app.callback(
        Output("insights-page-results", "children"),
        Input("uploaded-dataset-store", "data"),
        Input("insights-focus", "value"),
    )(render_insights_page)


def insights_focus_options(dataset_store):
    if dataset_store is None:
        return [], None
    try:
        _, profile, _ = load_workspace_profile(dataset_store)
    except ValueError as error:
        return [{"label": f"Dataset error: {error}", "value": "", "disabled": True}], None
    return [
        {"label": column["name"], "value": column["name"]}
        for column in profile["columns"]
        if column["detected_type"] == "numeric"
    ], None
