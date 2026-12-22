from src.pages.overview import build_overview_page


def test_overview_explains_demo_and_links_to_first_steps():
    page = str(build_overview_page())

    assert "Explore the retail demo" in page
    assert "href='/retail'" in page
    assert "Upload your data" in page
    assert "href='/data'" in page
    assert "href='/documentation'" in page
    assert "not live sales" in page
    assert "clear on browser refresh" in page
    assert "not generative AI" in page
