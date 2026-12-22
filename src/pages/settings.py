"""Browser-session preferences for analysis workflows."""

from dash import Input, Output, State, dcc, html, no_update
from dash.exceptions import PreventUpdate


def build_settings_page():
    return html.Div(
        className="main-content rp-data-workspace",
        children=[
            html.Section(
                className="rp-overview-hero",
                children=[
                    html.P("WORKSPACE  /  SETTINGS", className="rp-eyebrow"),
                    html.H1("Settings"),
                    html.P(
                        "Set the default cadence for forecasts and reports "
                        "during this browser session.",
                        className="rp-overview-lede",
                    ),
                ],
            ),
            html.Div(
                className="rp-analysis-detail-card",
                children=[
                    html.H2("Default time granularity"),
                    html.P(
                        "This preference applies when opening Forecast Studio, "
                        "Visual Explorer, or Report Centre. You can still change "
                        "the cadence for an individual analysis. Refreshing the "
                        "browser clears this preference and uploaded data."
                    ),
                    dcc.RadioItems(
                        id="settings-time-granularity",
                        options=[
                            {"label": "Daily", "value": "daily"},
                            {"label": "Weekly (Monday start)", "value": "weekly"},
                        ],
                        value=None,
                    ),
                    html.Button(
                        "Save session preference",
                        id="settings-save",
                        className="rp-primary-action",
                    ),
                    html.P(id="settings-save-status", role="status"),
                ],
            ),
        ],
    )


def preference_cadence(preferences):
    if not isinstance(preferences, dict):
        return None
    value = preferences.get("time_granularity")
    return value if value in ("daily", "weekly") else None


def save_session_preference(clicks, cadence):
    if not clicks:
        raise PreventUpdate
    if cadence not in ("daily", "weekly"):
        return no_update, "Choose daily or weekly before saving."
    return {"time_granularity": cadence}, f"Default cadence saved: {cadence}."


def register_settings_callbacks(app):
    app.callback(
        Output("settings-time-granularity", "value"),
        Input("preferences-store", "data"),
    )(lambda preferences: preference_cadence(preferences))
    app.callback(
        Output("preferences-store", "data"),
        Output("settings-save-status", "children"),
        Input("settings-save", "n_clicks"),
        State("settings-time-granularity", "value"),
        prevent_initial_call=True,
    )(save_session_preference)
    for component in ("report-time-granularity", "universal-forecast-granularity"):
        app.callback(
            Output(component, "value"),
            Input("preferences-store", "data"),
        )(apply_session_cadence)
    app.callback(
        Output("preferences-error", "children"),
        Input("preferences-store", "data"),
    )(preference_error)


def apply_session_cadence(preferences):
    return preference_cadence(preferences) or no_update


def preference_error(preferences):
    if preference_cadence(preferences) is None:
        return "Session preferences are invalid. Open Settings and save a cadence."
    return ""
