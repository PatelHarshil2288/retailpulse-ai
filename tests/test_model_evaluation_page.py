import pandas as pd

from src.pages.data_workspace import serialize_workspace_dataset
from src.pages.model_evaluation import (
    build_model_evaluation_page,
    build_supervised_panel,
    build_unsupervised_panel,
    render_model_suitability,
)
from src.pages.visual_explorer import build_universal_analytics_panel


def test_models_page_and_explorer_share_evaluation_controls():
    page = str(build_model_evaluation_page())
    explorer = str(build_universal_analytics_panel())
    for panel in (str(build_supervised_panel()), str(build_unsupervised_panel())):
        assert panel in page
        assert panel in explorer


def test_model_readiness_uses_active_dataset_and_reports_errors():
    store = {
        "filename": "sample.csv",
        "payload": serialize_workspace_dataset(pd.DataFrame({"x": range(80), "y": range(80)})),
    }
    assert "Suggested baseline workflows" in str(render_model_suitability(store))
    assert "Upload a dataset" in str(render_model_suitability(None))
    assert "invalid" in str(render_model_suitability({"filename": "bad.csv", "payload": "bad"}))
