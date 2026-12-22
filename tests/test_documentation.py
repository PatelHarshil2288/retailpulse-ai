from src.pages.documentation import build_documentation_page


def test_documentation_links_to_existing_workflows_and_explains_limits():
    content = str(build_documentation_page())

    for route in (
        "/retail", "/data", "/quality", "/explorer", "/reports",
        "/workspace", "/insights", "/forecast", "/models", "/settings",
    ):
        assert f"href='{route}'" in content
    assert "Settings" in content
    assert "cleared when the browser is refreshed" in content
    assert "not generative AI" in content
    assert "row order is not a substitute for dates" in content
    assert "holdout" in content
