# Testing

This directory contains automated tests for RetailPulse AI.

## Covered areas

- Data loading and schema validation
- Missing values and duplicate handling
- Cancellation and invalid transaction filtering
- Revenue and KPI calculations
- Customer RFM metrics and segmentation
- Forecast evaluation
- Dashboard input validation

## Testing principles

- Test calculations against known expected results.
- Cover empty datasets and unusual input values.
- Validate assumptions before reporting analytical results.
- Run tests before publishing important changes.

Run `python -m pytest` from the repository root. Add focused tests alongside
new workflows and regressions.

## Proposed next steps

- Add cases for equal-period comparisons, incomplete periods and zero denominators as those features are built.
- Exercise chronological splits, leakage safeguards and forecast eligibility with small deterministic fixtures.
- Check keyboard access and deployment smoke tests when interface or hosting behavior changes.

See the [project roadmap](../README.md#-project-roadmap).
