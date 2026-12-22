"""Session dataset workspace and navigation."""

from dash import Input, Output, dcc, html

from src.pages.data_workspace import build_dataset_upload_results
from src.pages.workspace_state import load_workspace_profile


def build_workspace_hub_page():
    return html.Div(
        className="main-content rp-data-workspace",
        children=[
            html.Section(
                className="rp-overview-hero",
                children=[
                    html.P("WORKSPACE  /  DATA WORKSPACE", className="rp-eyebrow"),
                    html.H1("Data Workspace"),
                    html.P(
                        "Review your active session dataset and move between "
                        "quality, insights, forecasting and model workflows.",
                        className="rp-overview-lede",
                    ),
                ],
            ),
            html.Div(
                className="rp-analysis-detail-card",
                children=[
                    html.H2("Active dataset"),
                    html.P(
                        "One upload is active per browser session. Refreshing "
                        "clears it; uploading another file replaces it."
                    ),
                    html.Div(id="workspace-hub-content", role="status"),
                    html.Div(
                        className="rp-upload-actions",
                        children=[
                            dcc.Link(
                                "Upload or switch dataset",
                                href="/data",
                                className="rp-primary-action",
                            ),
                            dcc.Link("Data Quality Lab", href="/quality"),
                            dcc.Link("AI Insights", href="/insights"),
                            dcc.Link("Forecast Studio", href="/forecast"),
                            dcc.Link("Model Evaluation", href="/models"),
                            dcc.Link("Report Centre", href="/reports"),
                        ],
                    ),
                ],
            ),
        ],
    )


def render_workspace_hub(dataset_store):
    if dataset_store is None:
        return html.P(
            "No uploaded dataset is active. Retail Intelligence uses the built-in UCI dataset."
        )
    try:
        data, profile, filename = load_workspace_profile(dataset_store)
    except ValueError as error:
        return html.P(str(error), className="rp-upload-error")
    sheet = dataset_store.get("selected_sheet")
    retail_status = dataset_store.get("retail_status")
    return html.Div(
        [
            html.H3(filename),
            html.P(
                f"{profile['summary']['rows']:,} rows and "
                f"{profile['summary']['columns']:,} columns."
            ),
            html.P(str(retail_status)) if retail_status else html.Div(),
            build_dataset_upload_results(data, sheet if isinstance(sheet, str) else None),
        ]
    )


def register_workspace_hub_callbacks(app):
    app.callback(
        Output("workspace-hub-content", "children"),
        Input("uploaded-dataset-store", "data"),
    )(render_workspace_hub)
