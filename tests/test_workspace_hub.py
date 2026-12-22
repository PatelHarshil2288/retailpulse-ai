import pandas as pd

from src.pages.data_workspace import serialize_workspace_dataset
from src.pages.workspace_hub import build_workspace_hub_page, render_workspace_hub
from src.app import update_dataset_source_notice


def test_workspace_shows_session_dataset_and_links_to_workflows():
    store = {
        "filename": "stock.csv",
        "payload": serialize_workspace_dataset(pd.DataFrame({"Amount": [1, 2]})),
        "retail_status": "Built-in retail data remains active.",
    }

    content = str(render_workspace_hub(store))
    assert "stock.csv" in content
    assert "2 rows and 1 columns" in content
    assert "Built-in retail data remains active." in content
    page = str(build_workspace_hub_page())
    for route in ("/data", "/quality", "/insights", "/forecast", "/models", "/reports"):
        assert f"href='{route}'" in page


def test_workspace_shows_empty_and_invalid_state():
    assert "No uploaded dataset" in str(render_workspace_hub(None))
    assert "invalid" in str(render_workspace_hub({"filename": "bad.csv", "payload": "bad"}))
    assert "Upload failed" in str(render_workspace_hub({"error": "Upload failed"}))


def test_analysis_pages_identify_the_active_uploaded_dataset():
    store = {"filename": "stock.csv", "payload": "encoded"}
    for route in ("/workspace", "/insights", "/forecast", "/models"):
        class_name, content = update_dataset_source_notice(None, store, route)
        assert class_name == "rp-data-source-notice"
        assert "stock.csv" in str(content)
        _, error = update_dataset_source_notice(None, {"error": "Upload failed"}, route)
        assert "Upload failed" in str(error)
