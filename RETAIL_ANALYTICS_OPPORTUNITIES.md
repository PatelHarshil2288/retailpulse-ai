# RetailPulse AI: Market-Informed Opportunity Report

Reviewed: 22 December 2026. This is a proposed roadmap, not a list of
implemented features or a promise of business outcomes.

## Executive recommendation

Position RetailPulse as a **transparent retail decision-support workspace**:
show what happened, quantify the change, explain the evidence and its limits,
and suggest what a human should investigate next. The current product already
has a strong breadth of exploratory tools. Its highest-value next step is to
connect them into a few believable, repeatable workflows rather than adding
isolated dashboards or claiming automated business decisions.

First strengthen the demo, KPI definitions, decision summaries and forecast
validation using data already available. Next add return and customer
workflows, with clear eligibility checks. Only then add inventory,
profitability, campaign and omnichannel features when the necessary data and
privacy controls exist.

## What exists today

- **Retail Intelligence:** historical UCI sales, country/date filters, revenue,
  order and average-order-value metrics, trends, product declines, customer
  summaries, RFM-based segmentation, product associations and baseline
  forecasts.
- **Your Data and Data Workspace:** session-only CSV/XLSX upload, schema
  profiling, preview and navigation; compatible retail uploads can also power
  Retail Intelligence.
- **Data Quality Lab and Visual Explorer:** quality findings, charts,
  statistics, filtering, correlations and exploratory analyses.
- **AI Insights, Forecast Studio and Model Evaluation:** deterministic
  relationships, chronological forecasting, supervised baselines, clustering
  and anomaly candidates. These are exploratory, not autonomous decisions.
- **Report Centre, Documentation and Settings:** downloadable reports,
  workflow guidance and a session-only cadence preference.

The demo is historical (December 2010 to December 2011), not a live feed.
Generic uploads do not automatically provide retail semantics. Forecasts
require suitable date and numeric columns and sufficient consecutive
observations; correlations do not prove causes. Uploads and preferences clear
on browser refresh. Some pages reuse engines and controls already present in
Visual Explorer; they are not independent AI systems.

## Market signals and how they apply

1. **Sales alone is not enough.** Shopify's retail KPI guide groups measures
   across revenue/profit, inventory efficiency, customer behavior and
   conversion. RetailPulse already shows revenue and AOV; add the missing
   context only when its required inputs exist. [1]
2. **Returns deserve attention.** NRF and Happy Returns projected $849.9
   billion in US retail returns in 2025 and estimated 19.3% of online sales
   would be returned. These are US industry estimates, not benchmarks for a
   particular RetailPulse user or the historical UCI data. [2]
3. **Targeting needs measurement, not just a model.** McKinsey describes
   personalized promotions and A/B testing; its reported benefits are
   contextual observations, not expected gains for this application. [3]
4. **Better forecasting starts with better evaluation.** Forecasting:
   Principles and Practice recommends assessing methods using data ordered in
   time and appropriate benchmarks. A sophisticated model is not useful if it
   cannot outperform a simple baseline on relevant holdouts. [4]
5. **Omnichannel and inventory analysis need connected data.** Shopify
   discusses joining store and online information, plus SKU/store-level stock
   and demand. The current UCI sales feed alone cannot establish stock levels,
   profit or channel attribution. [1]

## Feature opportunities

**Priority:** P0 = next foundation; P1 = next product increment;
P2 = later, dependent on additional data or infrastructure.
**Effort:** S/M/L are relative engineering sizes, not schedules. Every
calculation should show its period, filters, source, denominator, missing-data
policy and an explicit unavailable state when prerequisites are missing.

### A. Decision-ready sales analysis

1. **KPI definitions and data trust panel** — **P0 / S**. Explain revenue,
   orders, AOV and transaction exclusions beside each figure; show source,
   date coverage and last data period. Uses existing transactions and quality
   checks. Success: a visitor can reproduce each metric from an export and
   distinguish historical demo data from live data.
2. **Period-over-period sales bridge** — **P0 / M**. Compare selected equal
   periods and decompose the change by country and product, ranking positive
   and negative contributors in currency and percentage points. Requires
   dated sales and stable product/country identifiers. Guard against zero
   denominators, incomplete periods and inconsistent filters.
3. **Executive action brief** — **P0 / M**. Turn measured changes into a
   concise “what changed / evidence / investigate next” summary with links to
   the underlying charts and report export. Reuse existing insights and
   contributor calculations; label suggestions as hypotheses, never causes.
4. **Calendar and comparable-period view** — **P1 / M**. Show day-of-week
   patterns and compare matching weekdays or year-over-year periods when
   history covers both. Requires timestamped sales; flag missing, partial and
   unmatched periods instead of filling them silently.
5. **Basket composition dashboard** — **P1 / M**. Extend existing product
   association analysis with basket size, items per order and product-pair
   support; give invoice counts and a minimum-support filter. Requires invoice
   and product IDs and bounded computation; co-occurrence is not proof that a
   bundle will increase revenue.
6. **Category and product concentration** — **P1 / S**. Show cumulative
   sales share and top-SKU dependence under current filters. Requires product
   identifiers and sales values; category analysis additionally requires a
   trustworthy category mapping. Do not equate revenue share with profit.

### B. Customers, returns and commercial execution

7. **RFM segment explorer** — **P1 / M**. Enhance the existing segmentation
   with segment size, spend distribution, time coverage and drill-downs.
   Requires usable customer IDs and dated orders. Show missing-customer
   coverage and describe segments as exploratory, not permanent labels.
8. **Customer cohort retention** — **P1 / M**. Group customers by first
   observed purchase and show repeat-purchase rates by elapsed month. Requires
   stable customer IDs and dates. Call this “first observed,” not first-ever,
   and suppress small cohorts; left truncation and incomplete months matter.
9. **Return and cancellation review** — **P1 / M**. Display classified
   returns/cancellations alongside ordinary sales, with counts, values and
   data-quality exceptions by period and product. Requires raw or cleaned
   classified transactions. Do not claim a true order-level return rate
   unless returns can be reliably matched to original sales.
10. **Product decline investigation** — **P1 / M**. Extend the existing
    decline view with units, price mix and sales contribution for comparable
    periods. Requires dated line-item sales; price/mix explanations are
    descriptive and cannot establish the cause of a decline.
11. **Promotion evaluation workbench** — **P2 / L**. Compare promotion and
    control groups, baseline periods and margin, with sample sizes and an
    experiment-design checklist. Requires promotion exposure, timing, price,
    sales and preferably cost; randomized or otherwise credible controls are
    needed before claiming incremental lift.
12. **Customer reactivation opportunity** — **P2 / M**. Rank aggregate
    segments by time since last observed purchase and historical value, then
    export an opt-in review list. Requires stable customer IDs, sufficient
    history and a consent/privacy policy. Do not infer intent or automatically
    contact customers.

### C. Forecasting and decision quality

13. **Rolling-origin backtesting** — **P0 / M**. Evaluate forecasts across
    several chronological cutoffs and report MAE/RMSE by horizon and fold,
    plus a final untouched holdout where sufficient history exists. Requires
    dated consecutive observations; reuse existing baselines and avoid
    selecting and reporting on the same holdout.
14. **Seasonal-naive benchmark** — **P1 / M**. Compare a repeat-of-last-season
    baseline with current last-period and trend models when enough complete
    seasonal history exists. Show the seasonal length and skip unsupported
    cases; do not imply seasonality from too little data.
15. **Forecast diagnostics** — **P1 / M**. Add residual plots, bias and
    horizon-specific errors, alongside observed-vs-predicted values. Requires
    historical backtests. State clearly that current heuristic ranges are
    not calibrated prediction intervals.
16. **Explicit missing-period policy** — **P1 / M**. Let users choose between
    rejecting gaps, marking unknown, or treating a gap as zero only with
    explicit domain confirmation. Preserve the original series and display
    every affected period in reports.
17. **Forecast scenarios** — **P2 / M**. Let a user apply a clearly labeled
    percentage or absolute adjustment to a baseline and compare scenarios.
    Requires a valid baseline and user-specified assumptions; scenarios are
    not calibrated forecasts or automatic purchasing advice.
18. **Model validation upgrade** — **P1 / L**. Add time-aware and
    duplicate-aware split options, train-only type inference, independent
    evaluation and class-level metrics. Requires a confirmed target and
    sufficient samples; never fit preprocessing on validation rows.

### D. Inventory, profitability and channels

19. **Inventory coverage and stockout risk** — **P2 / L**. Combine daily
    stock snapshots and recent unit sales to show observed stockout periods
    and estimated days of cover. Requires SKU/location, on-hand timestamps,
    sales and explicit calendar rules. Sales alone cannot prove a stockout;
    demand can be censored when inventory is unavailable.
20. **Sell-through and inventory turnover** — **P2 / L**. Compare units
    sold with receipts or opening-plus-received stock under a stated
    definition; calculate turnover only with consistent COGS and average
    inventory at cost. Requires receipts, stock snapshots and cost data.
    Definitions and time windows must be displayed and kept consistent.
21. **Gross margin and GMROI** — **P2 / M**. Show revenue minus COGS and
    gross margin return on average inventory cost by SKU/category. Requires
    reliable product costs and time-aligned inventory valuations. Do not label
    revenue as profit or infer missing costs.
22. **Omnichannel and store comparison** — **P2 / L**. Compare sales, AOV
    and repeat behavior by verified channel and store; same-store growth only
    for a documented comparable store set. Requires consistent store/channel
    IDs and calendars. Conversion additionally requires matching traffic or
    session counts and defined attribution.

### E. Trust, usability and deployment

23. **Guided demo and schema mapping** — **P0 / M**. Offer a guided path
    through the built-in historical data and let users map their own columns
    to retail concepts, validate units/currency and preview errors before
    activation. Never silently guess a financial meaning or mutate uploads.
24. **Report templates and reproducibility** — **P1 / M**. Add executive,
    sales and data-quality templates that record date range, filters,
    aggregation, source and limitations. Reuse existing PDF/Excel exports;
    verify that the report numbers exactly match the dashboard selection.
25. **Alerts and saved workspaces** — **P2 / L**. Only after a privacy and
    persistence design, allow users to save a report configuration and
    optionally request threshold alerts. Requires authentication, authorization,
    durable storage, retention/deletion rules, alert delivery and tenant
    isolation; no private data should go into application logs.
26. **Operational readiness and performance** — **P0 / M**. Measure startup,
    memory and concurrent report/model workloads on the actual Render plan;
    add safe operational monitoring, repeatable deployment smoke tests and
    load limits. Render's free service is intended for demos and can sleep;
    do not promise uptime or capacity without measurements. [5, 6]

## Suggested delivery order and acceptance checks

1. **Foundation:** items 1, 2, 3, 13, 23 and 26. Demonstrate a complete
   path from upload or historical demo to explainable insight and export.
   Verify metric arithmetic, matching filters, missing data, zero denominators,
   chronological splits, accessibility and bounded memory.
2. **Retail depth:** items 4–10, 14–16, 18 and 24. Prioritize return review,
   cohorts and forecast reliability. Test coverage and independently
   recompute representative report values.
3. **Connected operations:** items 11, 12, 17, 19–22 and 25. First specify
   data contracts, permissions and deployment architecture, then validate
   each new input and test permissions, tenant isolation and failure states.

Useful pilot measures: percentage of uploads successfully mapped; time to a
reproducible report; number of insights with traceable evidence; forecast error
relative to the naive benchmark; report generation success; peak memory and
startup time. Set targets only after measuring a baseline and agreeing on
the target users. A pilot is not proof of revenue lift without an experiment.

## Implementation and deployment constraints

- Keep distinct processes in separate source modules with corresponding
  focused test files, following the project structure.
- Do not add persistent user data, accounts, external AI or scheduled delivery
  without an explicit design for consent, security, cost and retention.
- The Docker build downloads UCI and prepares the demo data. A network or
  upstream change can fail a build; monitor build logs and consider a
  reproducible, licensed data artifact before relying on repeat deployments.
- Render binds the container through `PORT`, and the repository configures
  `/` as the HTTP health check. Free instances can sleep and have ephemeral
  storage; validate the real deployment and resource usage before sharing
  widely. Do not upload sensitive data to the current public, unauthenticated
  app. The latest revision has not been verified on live Render. [5, 6]

## Sources

1. Shopify, [Retail Metrics: 16 Key Metrics for Your Store (2026)](https://www.shopify.com/blog/retail-metrics),
   updated 6 November 2026. Commercial vendor guidance; formulas and
   benchmarks must be adapted to each business.
2. National Retail Federation and Happy Returns, [2025 Retail Returns Landscape](https://nrf.com/research/2025-retail-returns-landscape),
   15 October 2025. US estimates, not universal targets.
3. McKinsey, [The next frontier of personalized marketing](https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/unlocking-the-next-frontier-of-personalized-marketing),
   30 January 2025. Consulting research; case outcomes are not guarantees.
4. Hyndman and Athanasopoulos, [Forecasting: Principles and Practice, 3rd ed., the forecaster's toolbox](https://otexts.com/fpp3/toolbox.html#sec-tscv).
5. Render, [Web services](https://render.com/docs/web-services) and
   [Docker on Render](https://render.com/docs/docker).
6. Render, [Deploy for Free](https://render.com/docs/free) and
   [Health Checks](https://render.com/docs/health-checks). Platform details
   can change; consult current documentation before deployment.
