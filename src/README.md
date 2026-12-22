# Source Code

This directory contains reusable Python modules for RetailPulse AI.

## Modules and pages

- `data_processing.py` — data loading, validation, and cleaning
- `universal_analytics.py` — general-purpose statistics and charts
- `customer_segmentation.py` — RFM analysis and customer segments
- `revenue_forecasting.py` and `universal_forecasting.py` — forecasts and evaluation
- `pages/` — individual dashboard pages, including the in-app guide
- `ui/` — shared application shell

## Development principles

- Keep functions modular and reusable.
- Validate inputs and handle missing data carefully.
- Document important assumptions and business rules.
- Separate data processing, analysis, modelling, and presentation.
- Test calculations before using them in the dashboard.

## Proposed next steps

- Make KPI definitions and filter context visible where results are displayed.
- Add train-only type inference and independent or temporal evaluation before treating model metrics as production evidence.
- Keep new workflows bounded and report unavailable states when required data is missing.

See the [project roadmap](../README.md#-project-roadmap).
