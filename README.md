# RetailPulse AI 📊

**Interactive Retail Analytics Dashboard | Python · Plotly Dash · Pandas**

RetailPulse AI is an interactive retail analytics portfolio project built with Python, Pandas, Plotly, and Dash. Render and Hostless use the same application and Dockerfile.

**For visitors:** the built-in retail data is historical, not a live business feed. Start with Retail Intelligence or upload a CSV/XLSX file. Insights are deterministic analysis, not generative AI; forecasts and models are exploratory.

[Preview](#-dashboard-preview) · [Get started](#-getting-started) · [Tests](#-automated-testing) · [Roadmap](#-project-roadmap)

## 📸 Dashboard Preview

![RetailPulse AI retail intelligence dashboard](assets/images/retailpulse-retail-intelligence.png)

Additional views: [Overview](assets/images/retailpulse-overview.png) · [Data Quality Lab](assets/images/retailpulse-data-quality-lab.png) · [Visual Explorer](assets/images/retailpulse-visual-explorer.png).

Screenshots are from the live Hostless deployment running commit `3a62f88`.

## 🎯 Project Objectives

- Analyze historical retail sales and revenue trends.
- Monitor key performance indicators (KPIs) through an interactive dashboard.
- Compare product and country performance.
- Improve data quality through transaction validation and classification.
- Provide filtered transaction data through CSV export.
- Maintain a reproducible workflow with automated tests.

## ✨ Features

### Interactive Sales Dashboard

- **Gross Revenue:** Total revenue for the selected filters.
- **Unique Orders:** Number of distinct invoices.
- **Average Order Value:** Revenue divided by unique orders.
- **Daily and Weekly Performance:** Switch between daily and Monday-start weekly revenue, order, and period-growth analysis; active country and date filters apply.
- **Daily and Weekly Revenue Forecasts:** Compare chronological baselines and forecast up to 28 days or 4 weeks.
- **Top Products:** Identify products with the highest revenue.
- **Product Revenue Declines:** Compare product revenue in the latest two selected daily or weekly periods within the country/date filters.
- **Country Performance:** Compare revenue across countries.
- **Revenue Contribution:** Explore each country's share of revenue.
- **Product Association Analysis:** Surface products frequently purchased together in the same invoice. Exact pair analysis is bounded to 1,000,000 comparisons; narrow country or date filters for larger selections.
- **Top Customer Insights:** Rank the most valuable customer accounts by revenue, invoice count, and average order value.
- **Interactive Filters:** Filter results by country and date range.
- **Reset Filters:** Restore the default country and date selection.
- **CSV Export:** Download filtered sales transactions.
- **Your Data:** Upload a CSV or XLSX file (up to 10 MB) for a bounded column profile, missing-value summary, and sample preview. Excel workbooks support worksheet selection; datasets can be downloaded as CSV.
- **Data Quality Lab:** Review detected column types, missing values, exact duplicates, IQR-based outlier indicators, quality findings, and non-destructive cleaning recommendations for uploaded datasets.
- **Visual Explorer:** Compare retail dimensions with bar, donut, or line charts, select daily or Monday-start weekly time periods, or switch to type-aware universal analysis for uploaded tables, including grouped charts, numeric statistics, deterministic AI insights, machine-learning suitability checks, target-confirmed baseline model evaluations, user-selected K-means clustering and Isolation Forest anomaly analysis, daily/weekly chronological baseline forecasting, correlations, date trends, filters, previews, and CSV export.
- **Report Centre:** Choose report fields and generate PDF and Excel outputs with measured relationships, observed time-series trends, forecast availability, and chronological baseline forecasts when eligible. Export findings or the uploaded dataset as CSV.
- **Data Workspace:** Review the active session dataset, its preview and retail compatibility, and navigate to analysis workflows. Upload, replace or clear the dataset on Your Data.
- **AI Insights:** Review measured numeric relationships and their paired sample sizes, optionally focused on a selected numeric column, plus deterministic findings and limitations. No external AI calls are made.
- **Forecast Studio:** Select date and numeric columns, aggregation, cadence and horizon; compare chronological holdout errors and inspect the resulting forecast and heuristic range.
- **Model Evaluation:** Review ML suitability and run the same target-confirmed supervised baselines or feature-selected clustering and anomaly analyses available in Visual Explorer.
- **Documentation:** Find the available workflows and their limits.
- **Settings:** Set a session-only default daily or weekly cadence for forecast and report controls.

Uploads are processed in memory and are not written to disk. Uploaded payloads, DataFrames, and derived profiles are not held in process-wide caches after callback use. Flask enforces a request-body ceiling sized for base64 upload and bounded browser-store payloads, while rejecting unbounded callback requests. The workspace accepts up to 100,000 rows, 200 columns, and 2,000,000 cells. CSV parsing checks row and cell bounds before materializing the full dataset; XLSX uploads are limited to 100 MB of declared uncompressed archive contents and checked worksheet dimensions. Uploads that include the eight retail transaction columns listed on the Your Data page can also be activated in Retail Intelligence, with prices interpreted in GBP. Other datasets remain available for inspection in Your Data and Universal Analytics; Retail Intelligence and the Data Quality Lab's retail-specific diagnostics continue to use the built-in UCI data when the upload is not retail-compatible. Refreshing the browser clears session uploads.

### Data Quality and Processing

The data-processing workflow supports schema validation, duplicate removal, date parsing, missing-value handling, revenue calculation, and transaction classification.

Transaction categories include ordinary sales, cancellations, returns or reversals, zero-price records, negative-price reviews, and accounting adjustments.

The dashboard analyzes ordinary sales transactions separately from records that require review.

The **Your Data** page accepts general CSV and XLSX datasets, detects common delimiters and encodings, normalizes blank or duplicate headers, and displays a data profile and bounded preview. Excel workbooks allow worksheet selection. A dataset becomes active in **Retail Intelligence** only when it has the complete RetailPulse transaction schema and can be processed for dashboard analytics; otherwise, the built-in UCI dataset remains active. Use **Use built-in dataset** to clear uploaded datasets and switch back to UCI Online Retail.

The **Data Quality Lab** profiles the uploaded dataset, including schema hints, column statistics, missingness, duplicate rows, potential numeric outliers, and date coverage when detectable. Findings include affected-record counts, severity, investigation guidance, and whether an automatic correction is considered safe; the source data is never silently modified. Retail-specific transaction classifications and cleaning-funnel details appear only for a compatible retail upload. The bundled UCI data is already preprocessed, so raw-file checks are not presented as though they were measured from its source.

The **Visual Explorer** retains its retail-focused view for the built-in UCI dataset and supports daily or Monday-start weekly time periods. For any uploaded table, its universal mode detects column types, offers only compatible aggregations, filters and previews records, and exports grouped results. The same mode shows descriptive statistics for numeric columns, deterministic AI insight summaries derived from measured profile evidence, machine-learning suitability checks (dataset size, feature coverage, missingness, target readiness, class balance, leakage risk, and baseline workflow guidance), and target-confirmed baseline supervised model evaluations (regression or classification, with measured test-split metrics). Supervised and unsupervised ML runs are limited to 20,000 rows to bound resource use. Users can also explicitly select features for K-means clustering or Isolation Forest anomaly analysis; clustering includes cluster-size summaries and a silhouette score when calculable, while anomaly results are ranked review candidates rather than asserted errors. Uploaded datasets need at least 60 consecutive daily or 26 consecutive weekly observations for chronological baseline comparisons and forecasts of up to 28 days or 4 weeks; missing periods are not silently filled, and forecast ranges are labeled heuristic. The explorer includes Pearson correlation for numeric pairs, selectable daily/weekly mean trends where date and numeric columns are available, and data-driven analysis suggestions. Categorical chart results are limited to the top 15 groups, and row previews to 10 rows. Correlation is descriptive and does not imply causation; trend aggregation is labeled explicitly.

The **Report Centre** produces PDF and Excel reports from the active in-memory upload. Select the date column, numeric measure, mean or sum aggregation, daily or Monday-start weekly cadence, and an optional numeric relationship focus. Reports describe observed periods, gaps, and latest-period changes. When the selected series has enough consecutive history, they also include chronological baseline comparisons, future values, and heuristic ranges; otherwise they give the reason forecasts are unavailable. The PDF shows up to 120 observed points in its chart and the latest 60 periods in its table. Excel includes all observed periods and separate relationship, forecast-comparison, and forecast sheets. Excel text is sanitized for workbook compatibility and long values are truncated to Excel's cell limit; the uploaded data is unchanged. CSV outputs are available for the analytical summary and uploaded data.

**Interpreting results:** AI Insights and reports show up to five Pearson correlations, with pair counts. The calculation uses at most the first 20 numeric columns (including a selected focus) and 20,000 evenly spaced rows; sample ordering can influence results. At least 20 finite paired values are required, constant columns are omitted, and correlation does not establish causation. To forecast, a dataset must actually contain dates: row order or choosing “weekly” cannot create a time series. Choose a date and measure with at least 60 consecutive daily or 26 consecutive weekly periods. Missing periods are not automatically filled.

Supervised model comparisons include a mean or majority-class baseline. Imputation, category encoding, and logistic-regression scaling use only training rows; however, column types are inferred on the full upload, and the same holdout selects the best model. Treat results as exploratory: inspect duplicates and class imbalance, avoid leakage, use temporal splits when appropriate, and validate on independent data.

## 🛠️ Technology Stack

- **Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Dashboard:** Plotly Dash
- **Visualization:** Plotly Express
- **Testing:** Pytest
- **Development Tools:** VS Code, Anaconda, Git, GitHub

## 📂 Dataset

**Source:** [UCI Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail)

The dataset contains historical transactions from a UK-based online retail business.

The original dataset contains **541,909 transaction rows**. The current processing workflow produces **536,641 cleaned transactions** and **524,877 ordinary sales transactions**, classifying other records for review. The built-in daily and weekly views aggregate from those ordinary sales; generic uploaded-data forecasting rejects missing periods rather than silently filling them.

The dataset is used for educational and analytical purposes. Please refer to the original UCI source for dataset details and usage information.

### Data files

Place the downloaded Excel file at:

`data/raw/Online Retail.xlsx`

Processed datasets are generated during the Docker image build by `prepare_deployment.py`. Raw and processed datasets remain excluded from Git and are created inside the container.

## 🚀 Getting Started

### Prerequisites

- Python compatible with the project's dependencies
- Git
- The UCI Online Retail dataset

### 1. Clone the repository

```bash
git clone https://github.com/PatelHarshil2288/retailpulse-ai.git
cd retailpulse-ai
```

### 2. Create and activate an environment

Using Anaconda:

```bash
conda create -n retailpulse python=3.12
conda activate retailpulse
```

The declared dependency ranges have been verified with Python 3.12 and 3.14. The Docker image uses Python 3.12.

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Prepare the dataset

From the repository root, run the data-preparation script:

```bash
python prepare_deployment.py
```

The script downloads the [UCI Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail) if `data/raw/Online Retail.xlsx` is not present, then creates the processed CSV files required by the dashboard. The Docker image runs this same script during its build.

### 5. Run the dashboard locally

```bash
python -m src.app
```

Open the local address in your browser:

http://127.0.0.1:8050/

### 6. Build and run the Docker image locally

Install Docker Desktop, then from the repository root run:

```bash
docker build -t retailpulse-ai .
docker run --rm -p 7860:7860 retailpulse-ai
```

Open http://127.0.0.1:7860/. The image prepares the UCI dataset and processed CSVs during its build.

### 7. Deploy to Hostless

Create a Hostless App, connect the GitHub repository and `main` branch, and select **Docker** as the build system. The repository's `hostless.yaml` selects the Dockerfile, sets the HTTP health check, and caps runtime requests at the free pool's 0.5 vCPU and 1 GiB RAM for one replica. The container listens on Hostless's `PORT` environment variable.

The Hostless free allowance is shared across all apps, workers, and databases in the account. The app is configured to stay within that allowance by itself; other resources in the account also consume it. See [Hostless pricing](https://hostless.cloud/pricing) and the [Hostless first-app guide](https://docs.hostless.cloud/started).

### 8. Deploy to Render

The included [Render Blueprint](render.yaml) builds the same `Dockerfile` as Hostless:

1. Push your commit to the Git branch connected to Render.
2. For an **existing Docker web service**, check that its configured repository, branch, Dockerfile path (`Dockerfile`), and root build context match this repository. Leave the Docker command unset so the image's Gunicorn command runs; remove any conflicting start-command or `PORT` override.
3. For a **new service**, create a Blueprint from this repository and select the intended branch. Alternatively, create a Docker web service using the same Dockerfile and set the HTTP health check path to `/`. An existing service's settings are not automatically changed just because `render.yaml` is committed.
4. Deploy the new commit and check the Render build and application logs. The image downloads the public UCI dataset and prepares the processed files **during the build**; a failed UCI download prevents a successful build.
5. Open the Render URL, try Retail Intelligence, and upload a small nonsensitive CSV to test the workspace and reports. The container binds `0.0.0.0` to Render's `PORT`; the default in the Docker image is `7860` for local runs.

The Blueprint selects Render's free plan for a portfolio/demo deployment. According to [Render's free-service documentation](https://render.com/docs/free), free services spin down after inactivity, can take time to wake up, have an ephemeral filesystem and are not intended for production. The full demo dataset and analytical workloads may exceed free-tier resources; verify memory and logs on the actual service and upgrade if needed. No authentication is included: do not upload sensitive data to a publicly accessible deployment. Uploads and preferences are session-only and reset on browser refresh.

These settings are prepared in the repository; the latest commit has not been verified on a live Render service. See the [Render Docker documentation](https://render.com/docs/docker) and [web-service documentation](https://render.com/docs/web-services) for current platform details.

## 🧪 Automated Testing

The project includes automated tests for data processing and dashboard behavior.

Run the complete test suite from the repository root:

```bash
python -m pytest -v
```

The tests cover data validation, transaction classification, CSV/XLSX upload handling, generic dataset profiling and quality findings, deterministic insight generation, machine-learning suitability checks, supervised baseline model evaluation, clustering and anomaly-analysis helpers, daily and weekly chronological forecasting, PDF/Excel report generation, universal statistics, grouping, correlation, and trend analysis, upload-to-dashboard data selection, KPI calculations, daily and weekly revenue and order trends, product revenue declines, country and date filtering, reset behavior, Visual Explorer aggregation/type checks, and raw/grouped CSV exports.

GitHub Actions runs the Python test suite on pull requests and `main`. A
separate workflow builds and HTTP-smoke-tests the Docker image for changes to
container or application inputs, without publishing it to a registry.

## 🗺️ Project Roadmap

For a market-informed review, prioritized feature ideas, data requirements,
and an implementation sequence, see the
[Retail Analytics Opportunity Report](RETAIL_ANALYTICS_OPPORTUNITIES.md).

**Proposed delivery sequence:** first make KPI definitions, filter context and
data coverage visible beside results; next add equal-period sales drivers and
evidence-linked decision briefs; then improve rolling forecast validation and
independent model evaluation. Consider returns and customer workflows after
checking input eligibility. Inventory, profitability and omnichannel features
depend on data the current source does not establish. These are proposals, not
implemented features. For each stage, verify calculations against exports,
retain explicit unavailable states, and test privacy and performance limits.

Planned and implemented enhancements include:

- Daily and weekly revenue and order trends with the existing country/date filters. ✅
- Product revenue decline analysis across the latest two filtered daily or weekly periods. ✅
- RFM-based customer segmentation. ✅
- Product association analysis and cross-selling insights. ✅
- Sales forecasting and model evaluation. ✅
- Additional customer-level analytics. ✅
- Top customer performance summaries and ranking. ✅
- Interactive Visual Explorer for the active retail dataset. ✅
- Universal analytics for uploaded tables: statistics, grouping, correlation, and trends. ✅
- Deterministic AI insight summaries for uploaded datasets. ✅
- Machine-learning suitability assessment for uploaded datasets. ✅
- Baseline supervised model evaluation with target confirmation. ✅
- User-selected clustering and anomaly-detection workflows. ✅
- Generic chronological forecasting with holdout evaluation. ✅
- Downloadable PDF, Excel, summary CSV, and uploaded-data CSV reports. ✅
- Bounded CSV/XLSX parsing and workbook expansion checks. ✅
- Hostless deployment live; Render backup target configured. ✅
- Local Docker build/run verification. ✅
- Portfolio screenshots for the dashboard, Data Quality Lab, and Visual Explorer. ✅
- In-app workflow documentation. ✅
- Dedicated Data Workspace, AI Insights, Forecast Studio and Model Evaluation pages. ✅
- Session-only cadence settings, focused relationships, and eligible report forecasts. ✅

### Remaining work and limitations

- Settings and uploaded datasets are session-only and reset on browser refresh.
- Dedicated analysis pages share the existing uploaded dataset and engines
  with Visual Explorer. They do not add generative AI, persistent model runs,
  production-ready model validation, or automatic business decisions.
- Add independent or cross-validation and temporal model splits, train-only
  type inference, and duplicate-aware splitting before treating model metrics
  as production evidence.
- Add explicit missing-period policies, more forecast methods, and calibrated
  uncertainty only after validating their assumptions and evaluation.
- Add richer domain-specific insight templates, user-selected feature sets,
  and opt-in saved report/model history with an explicit privacy design.
- Validate the current image and workflows on both Hostless and Render before
  treating either deployment as verified for this revision.

## 📌 Current Status

The full Python Dash application supports the same Docker image on Render and
Hostless. Earlier screenshots and deployment observations refer to commit
`3a62f88`; the current revision must be deployed and verified separately.

## 👨‍💻 Author

**Harshil Patel**

Computer Science Engineering | Data Science & AI

- GitHub: [PatelHarshil2288](https://github.com/PatelHarshil2288)

## 📄 Responsible Use

This project is intended for educational and portfolio purposes. Analytical findings should be interpreted in the context of the underlying dataset. Future forecasts and customer segments will require appropriate validation before being presented as business recommendations.

## 📜 Acknowledgements

Dataset provided by the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/352/online+retail).