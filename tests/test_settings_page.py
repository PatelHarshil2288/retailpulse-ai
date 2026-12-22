from dash import no_update
import pytest
from dash.exceptions import PreventUpdate

from src.pages.settings import (
    apply_session_cadence,
    build_settings_page,
    preference_error,
    save_session_preference,
)


def test_preference_applies_to_analysis_cadence():
    saved, message = save_session_preference(1, "weekly")
    assert saved == {"time_granularity": "weekly"}
    assert "weekly" in message
    assert apply_session_cadence(saved) == "weekly"
    assert "session" in str(build_settings_page()).lower()


def test_invalid_or_unconfirmed_preference_is_not_saved():
    with pytest.raises(PreventUpdate):
        save_session_preference(0, "daily")
    saved, message = save_session_preference(1, "monthly")
    assert saved is no_update
    assert "Choose daily or weekly" in message
    assert apply_session_cadence({}) is no_update
    assert "invalid" in preference_error({})
