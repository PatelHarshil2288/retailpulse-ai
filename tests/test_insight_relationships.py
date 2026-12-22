import numpy as np
import pandas as pd
import pytest

from src.data_profiling import profile_dataset
from src.insight_relationships import (
    MAX_RELATIONSHIP_ROWS,
    analyze_numeric_relationships,
    relationship_findings,
)


def test_focused_relationships_use_paired_finite_values():
    data = pd.DataFrame(
        {
            "feature": np.arange(30, dtype=float),
            "target": np.arange(30, dtype=float) * 2,
            "constant": 1.0,
        }
    )
    data.loc[0, "target"] = np.inf
    result = analyze_numeric_relationships(data, profile_dataset(data), "target")

    assert len(result["relationships"]) == 1
    assert result["relationships"][0]["paired_values"] == 29
    assert result["relationships"][0]["correlation"] == pytest.approx(1.0)
    assert "29 paired observations" in relationship_findings(result)[0]


def test_relationships_are_bounded_and_reject_invalid_focus():
    data = pd.DataFrame(
        {"a": np.arange(MAX_RELATIONSHIP_ROWS + 1), "b": np.arange(MAX_RELATIONSHIP_ROWS + 1)}
    )
    profile = profile_dataset(data)
    result = analyze_numeric_relationships(data, profile)

    assert result["rows_analyzed"] == MAX_RELATIONSHIP_ROWS
    assert result["total_rows"] == MAX_RELATIONSHIP_ROWS + 1
    with pytest.raises(ValueError, match="numeric column"):
        analyze_numeric_relationships(data, profile, "missing")


def test_too_few_pairs_do_not_create_a_finding():
    data = pd.DataFrame({"a": range(19), "b": range(19)})
    assert analyze_numeric_relationships(data, profile_dataset(data))["relationships"] == []
