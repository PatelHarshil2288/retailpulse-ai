"""Shared controls used by the explorer and dedicated analysis pages."""

from dash import dcc, html


def dropdown(label, element_id, options, value):
    return html.Div(
        className="rp-explorer-field",
        children=[
            html.Label(label, htmlFor=element_id),
            dcc.Dropdown(
                id=element_id,
                options=options,
                value=value,
                clearable=False,
                searchable=False,
            ),
        ],
    )
