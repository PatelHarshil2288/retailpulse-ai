"""Bounded, descriptive numeric relationship analysis for uploaded tables."""

import numpy as np
import pandas as pd


MAX_RELATIONSHIP_ROWS = 20_000
MAX_RELATIONSHIP_COLUMNS = 20
MIN_PAIRED_VALUES = 20
MAX_RELATIONSHIPS = 5


def analyze_numeric_relationships(data, profile, focus_column=None):
    """Rank Pearson correlations using finite, pairwise-complete observations."""
    numeric_columns = [
        item["name"]
        for item in profile["columns"]
        if item["detected_type"] == "numeric"
    ]
    if focus_column is not None and focus_column not in numeric_columns:
        raise ValueError("Choose a detected numeric column for the insight focus.")

    selected = numeric_columns[:MAX_RELATIONSHIP_COLUMNS]
    if focus_column and focus_column not in selected:
        selected = selected[:-1] + [focus_column]

    if len(data) > MAX_RELATIONSHIP_ROWS:
        positions = np.linspace(
            0, len(data) - 1, MAX_RELATIONSHIP_ROWS, dtype=int
        )
        sample = data.iloc[positions]
    else:
        sample = data

    numeric = pd.DataFrame(
        {
            column: pd.to_numeric(sample[column], errors="coerce")
            for column in selected
        },
        index=sample.index,
    )
    numeric = numeric.replace([np.inf, -np.inf], np.nan)
    correlations = numeric.corr(method="pearson", min_periods=MIN_PAIRED_VALUES)
    relationships = []
    for index, left in enumerate(selected):
        for right in selected[index + 1:]:
            if focus_column and focus_column not in (left, right):
                continue
            coefficient = correlations.loc[left, right]
            if pd.isna(coefficient):
                continue
            count = int((numeric[left].notna() & numeric[right].notna()).sum())
            relationships.append(
                {
                    "column": left,
                    "other_column": right,
                    "correlation": float(coefficient),
                    "paired_values": count,
                }
            )
    relationships.sort(
        key=lambda item: (
            -abs(item["correlation"]), item["column"], item["other_column"]
        )
    )
    return {
        "relationships": relationships[:MAX_RELATIONSHIPS],
        "rows_analyzed": len(sample),
        "total_rows": len(data),
        "columns_analyzed": len(selected),
        "total_numeric_columns": len(numeric_columns),
        "focus_column": focus_column,
    }


def relationship_findings(report):
    """Turn measured associations and their sample sizes into readable text."""
    return [
        (
            f"{item['column']} and {item['other_column']}: Pearson r = "
            f"{item['correlation']:.3f} across {item['paired_values']:,} "
            "paired observations."
        )
        for item in report["relationships"]
    ]
