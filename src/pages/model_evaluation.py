"""Dedicated supervised and unsupervised model evaluation workflows."""

from dash import Input, Output, dcc, html

from src.ml_suitability import assess_ml_suitability
from src.pages.workflow_controls import dropdown
from src.pages.workspace_state import load_workspace_profile


def build_supervised_panel():
    return html.Div(
        className="rp-analysis-detail-card",
        children=[
            html.H3("Baseline model evaluation"),
            html.P(
                "Confirm a target column, choose an evaluation mode, and run "
                "a baseline comparison. Model workflows accept up to 20,000 rows."
            ),
            html.Div(
                className="rp-explorer-controls",
                children=[
                    dropdown("Target column", "universal-ml-target", [], None),
                    dropdown(
                        "Evaluation mode", "universal-ml-task",
                        [
                            {"label": "Auto-detect", "value": "auto"},
                            {"label": "Regression", "value": "regression"},
                            {"label": "Classification", "value": "classification"},
                        ],
                        "auto",
                    ),
                ],
            ),
            html.Div(
                className="rp-upload-actions",
                children=[
                    html.Button(
                        "Run baseline evaluation", id="universal-ml-run-button",
                        className="rp-primary-action",
                    )
                ],
            ),
            html.Div(id="universal-ml-evaluation", role="status"),
        ],
    )


def build_unsupervised_panel():
    return html.Div(
        className="rp-analysis-detail-card",
        children=[
            html.H3("Clustering and anomaly analysis"),
            html.P(
                "Choose features explicitly. Results are exploratory signals, "
                "not automatic business decisions. Runs are limited to 20,000 rows."
            ),
            html.Div(
                className="rp-explorer-controls",
                children=[
                    html.Div(
                        className="rp-explorer-field",
                        children=[
                            html.Label("Feature columns", htmlFor="universal-ml-features"),
                            dcc.Dropdown(
                                id="universal-ml-features", options=[], value=[],
                                multi=True, clearable=True, searchable=True,
                            ),
                        ],
                    ),
                    dropdown(
                        "Unsupervised workflow", "universal-ml-unsupervised-type",
                        [
                            {"label": "K-means clustering", "value": "clustering"},
                            {"label": "Anomaly detection", "value": "anomaly"},
                        ],
                        "clustering",
                    ),
                    html.Div(
                        className="rp-explorer-field",
                        children=[
                            html.Label("Number of clusters", htmlFor="universal-ml-clusters"),
                            dcc.Input(
                                id="universal-ml-clusters", type="number",
                                min=2, max=10, step=1, value=3,
                            ),
                        ],
                    ),
                ],
            ),
            html.Div(
                className="rp-upload-actions",
                children=[
                    html.Button(
                        "Run unsupervised analysis", id="universal-ml-unsupervised-run",
                        className="rp-primary-action",
                    )
                ],
            ),
            html.Div(id="universal-ml-unsupervised-results", role="status"),
        ],
    )


def build_model_evaluation_page():
    return html.Div(
        className="main-content rp-data-workspace",
        children=[
            html.Section(
                className="rp-overview-hero",
                children=[
                    html.P("ANALYZE  /  MODEL EVALUATION", className="rp-eyebrow"),
                    html.H1("Model Evaluation"),
                    html.P(
                        "Review dataset readiness and compare exploratory "
                        "baseline models on your uploaded data.",
                        className="rp-overview-lede",
                    ),
                ],
            ),
            html.P(
                [
                    "First upload a dataset in ", dcc.Link("Your Data", href="/data"),
                    ". Supervised results use a random holdout, not a temporal "
                    "split. Validate leakage and model suitability before using results.",
                ]
            ),
            html.Div(
                className="rp-analysis-detail-card",
                children=[
                    html.H3("Machine learning suitability"),
                    html.Div(id="model-page-suitability", role="status"),
                ],
            ),
            build_supervised_panel(),
            build_unsupervised_panel(),
        ],
    )


def render_model_suitability(dataset_store):
    if dataset_store is None:
        return html.P("Upload a dataset to evaluate ML suitability.")
    try:
        data, profile, _ = load_workspace_profile(dataset_store)
        report = assess_ml_suitability(data, profile)
    except ValueError as error:
        return html.P(str(error), className="rp-upload-error")
    return html.Div(
        [
            html.Ul([
                html.Li([html.Strong(f"{item['name']} — {item['label']}: "), item["evidence"]])
                for item in report["checks"]
            ]),
            html.P("Suggested baseline workflows:"),
            html.Ul([html.Li(item) for item in report["workflows"]]),
        ]
    )


def register_model_page_callbacks(app):
    app.callback(
        Output("model-page-suitability", "children"),
        Input("uploaded-dataset-store", "data"),
    )(render_model_suitability)
