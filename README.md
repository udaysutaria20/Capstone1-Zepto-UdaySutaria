
# Zepto SKU-Level Demand Forecasting Model

## Project Overview

This project develops a SKU-level demand-forecasting model for a synthetic Zepto dark-store cluster using Python, Pandas, NumPy and SQL.

The objective is to forecast demand for the next four weeks, estimate festive demand uplift, evaluate forecast accuracy through historical backtesting, and provide inventory-planning insights.

### Key Project Results

| Metric | Result |
|---|---:|
| Raw sales records | 30,374 |
| Clean sales records | 30,324 |
| Unique SKUs | 33 |
| Weekly demand records | 4,332 |
| Core SKU forecasts | 120 |
| Backtesting records | 360 |
| Overall model MAPE | 8.81% |
| No-uplift baseline MAPE | 16.22% |
| Four-week forecast demand | 87,707.23 units |
| Four-week forecast value | INR 34,970,763.31 |

### Technologies Used

- Python
- Pandas and NumPy
- SQL and SQLite
- Git and GitHub

### Project Workflow

1. Data cleaning and quality validation.
2. Weekly demand calculation using SQL.
3. Festive uplift calculation and four-week forecasting.
4. SQL-based SKU ranking.
5. Historical backtesting and prediction-bound analysis.
6. AI-generated SQL draft auditing and validation.
7. Cold-start SKU forecasting.
8. Business decision memo and model documentation.
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Part A – Data Cleaning and Weekly Demand

### A1. Data Quality Checks

| Cleaning Rule | Rows/Records Affected | Check / Proof |
|---|---:|---|
| Remove exact duplicate rows | 50 | Row count reduced from 30,374 to 30,324. |
| Normalize SKU IDs | 2,143 | Distinct SKU IDs reduced from 96 to 33. |
| Convert selling price to INR | 24,188 | Formatted prices converted into numeric `price_inr` values. |
| Blank units_sold above 1,000 | 12 | Exactly 12 invalid sales values were set to blank. |
| Preserve existing missing units_sold | 242 | Existing blanks were kept unchanged; no missing values were filled with zero. |

**Final cleaning results:**
- Total rows: 30,324
- Distinct SKUs: 33
- Total blank `units_sold` values: 254
- Cleaned file: `data/clean_daily_sales.csv`

### Why are blank units_sold values retained?

A blank `units_sold` value means the sales quantity is missing or was not recorded. It does not mean that zero units were sold.

Filling missing values with zero would invent sales information and could reduce the accuracy of demand calculations. Therefore, missing values are retained as blank.

### A2. Weekly Demand Table

- SQL file: `sql/01_weekly_demand.sql`
- Output file: `data/weekly_demand.csv`
- Total rows: 4,332
- Distinct SKUs: 33
- The three newly launched SKUs have four weeks of data each.


## Part B – Festive Uplift Forecast

### B1. Forecast Method

1. Baseline demand is the average of non-festive weekly sales from the previous 12 weeks.
2. At least four valid non-festive weeks are required.
3. Festive ratios are calculated as actual weekly demand divided by baseline demand.
4. Category-level festive multipliers are calculated using historical festive ratios up to the forecast origin.
5. Forecast demand equals baseline multiplied by the applicable festive multiplier. A multiplier of 1 is used when no historical multiplier exists.

Forecast origin: Week 144 (5 October 2025).

Forecast period: Weeks 145–148 (6 October–2 November 2025).

### B2. Forecast Results

| Week | Forecast Units | Forecast Value (INR) |
|---:|---:|---:|
| 145 | 17,603.73 | 6,908,891 |
| 146 | 23,751.02 | 9,592,995 |
| 147 – Diwali | 29,851.68 | 12,222,900 |
| 148 | 16,500.80 | 6,245,979 |

Total forecast rows: 120.

Cold-start SKUs excluded from the main forecast: SKU031, SKU032, SKU033.

Output: `outputs/forecast_next4w.csv`

### B3. Top 3 SKUs by Category

Ranked by total forecast INR value across weeks 145–148.

| Category | SKU | Four-Week Value (INR) | Category Share (%) | Rank |
|---|---|---:|---:|---:|
| Beverages | SKU025 | 1,009,204.85 | 30.52 | 1 |
| Beverages | SKU024 | 860,388.74 | 26.02 | 2 |
| Beverages | SKU022 | 760,680.77 | 23.00 | 3 |
| Diyas & Decor | SKU012 | 1,070,670.31 | 37.12 | 1 |
| Diyas & Decor | SKU011 | 878,182.87 | 30.45 | 2 |
| Diyas & Decor | SKU015 | 363,876.34 | 12.62 | 3 |
| Dry Fruits | SKU006 | 1,938,768.07 | 24.49 | 1 |
| Dry Fruits | SKU007 | 1,894,293.36 | 23.93 | 2 |
| Dry Fruits | SKU008 | 1,609,152.36 | 20.33 | 3 |
| Snacks | SKU016 | 1,119,986.19 | 36.65 | 1 |
| Snacks | SKU020 | 591,581.14 | 19.36 | 2 |
| Snacks | SKU018 | 475,725.03 | 15.57 | 3 |
| Staples | SKU029 | 3,449,487.31 | 28.42 | 1 |
| Staples | SKU026 | 2,982,037.91 | 24.57 | 2 |
| Staples | SKU030 | 2,794,611.32 | 23.03 | 3 |
| Sweets | SKU005 | 1,582,578.83 | 27.90 | 1 |
| Sweets | SKU004 | 1,273,620.09 | 22.46 | 2 |
| Sweets | SKU002 | 1,254,076.05 | 22.11 | 3 |

SQL file: `sql/02_rank_forecast.sql`

Output: `outputs/top3_skus_by_category.csv`

### Key Observation

Week 147 (Diwali) has the highest forecast demand and revenue. Staples SKU029 is the highest-value SKU among the category leaders.


## Part C2 – Backtest Accuracy Analysis

### Overall comparison

| Forecast method | Mean APE |
|---|---:|
| Festive-uplift model | 8.81% |
| No-uplift baseline | 16.22% |

The festive-uplift model reduces mean APE by approximately 7.41 percentage points compared with the no-uplift baseline.

### Festive vs non-festive accuracy

| Week type | Model APE | No-uplift APE |
|---|---:|---:|
| Festive | 10.39% | 28.17% |
| Non-festive | 7.69% | 7.69% |

Festive multipliers improve forecasts during festive weeks. Both methods give identical results during non-festive weeks because the multiplier is 1.

### Category-wise accuracy

| Category | Model APE | No-uplift APE |
|---|---:|---:|
| Beverages | 7.93% | 11.05% |
| Diyas & Decor | 10.07% | 20.11% |
| Dry Fruits | 10.10% | 18.59% |
| Snacks | 8.70% | 16.27% |
| Staples | 8.17% | 9.21% |
| Sweets | 7.92% | 22.10% |

The festive-uplift model performs better in all six categories. The largest improvement is in Sweets, followed by Diyas & Decor and Dry Fruits.


## Part C3 – Relative Error and Prediction Bounds

### Relative Error Analysis

Relative error was calculated using:

`(actual_units - model_forecast_units) / model_forecast_units`

| Metric | Result | Reference |
|---|---:|---:|
| Mean relative error (mu) | 1.92% | - |
| Standard deviation (s) | 11.15% | - |
| Within mu ± 1s | 66.94% | 68% |
| Within mu ± 2s | 96.94% | 95% |
| Actuals inside prediction band | 96.67% | 95% |

### Interpretation

The mean relative error of 1.92% indicates a small average
under-forecasting tendency. The error distribution is close to
the normal reference, with 66.94% within one standard deviation
and 96.94% within two standard deviations.

The prediction band captured 96.67% of actual demand in the
backtest, slightly above the 95% reference. This suggests
reasonable historical calibration, but does not guarantee
future real-world coverage.

### Forecast Output

The final `outputs/forecast_next4w.csv` contains 120 SKU-week
forecasts with two additional columns:

- `lower_units`: lower prediction bound.
- `upper_units`: upper prediction bound.

The bounds use the pooled backtest mean relative error and
standard deviation.

## Part E3 – Cold-Start Forecasting

### Cold-Start Identification

The SQL query identified three SKUs with fewer than four valid non-festive observations during weeks 133–144.

| SKU | Category | Observations |
|---|---|---:|
| SKU031 | Sweets | 2 |
| SKU032 | Sweets | 2 |
| SKU033 | Diyas & Decor | 2 |

### Cold-Start Forecast

Generated `outputs/forecast_cold_start.csv` containing 12 records (3 SKUs × 4 weeks).

Each SKU uses its own non-festive baseline and the corresponding category-level festive multiplier from Part B.

### Navratri Reality Check

| SKU | Week 143 APE | Week 144 APE |
|---|---:|---:|
| SKU031 | 13.68% | 6.51% |
| SKU032 | 21.56% | 20.27% |
| SKU033 | 17.51% | 8.81% |

Mean APE across six comparisons: **14.72%**.

The category-level Navratri multipliers include observations from weeks 143 and 144 for the 30 established SKUs, as required by the project rules.

### Baseline Uncertainty

| SKU | Baseline | Lower Bound | Upper Bound |
|---|---:|---:|---:|
| SKU031 | 613.00 | 530.68 | 695.32 |
| SKU032 | 505.50 | 388.88 | 622.12 |
| SKU033 | 304.50 | 244.72 | 364.28 |

The intervals use the required approximate 1.96 multiplier and sample standard deviation.

### Trust Assessment

These cold-start forecasts have lower confidence than forecasts for established SKUs because each baseline uses only two observations. The 1.96 multiplier produces optimistic intervals; with one degree of freedom, the 95% Student's t multiplier is 12.71, approximately 6.5 times wider. More historical observations are needed for reliable uncertainty estimates.

---

# Model Card

## Forecast and Data

This model forecasts weekly SKU-level demand for weeks 145–148 (6 October–2 November 2025), using 144 weeks of synthetic historical sales data from 2 January 2023 to 5 October 2025. The forecast covers 30 established SKUs. Three cold-start SKUs are evaluated separately.

## Method

1. Clean duplicate rows, normalize SKU IDs and prices, and blank invalid sales quantities.
2. Aggregate daily sales into weekly demand using seven times the average nonblank daily units.
3. Calculate each SKU's baseline from the previous 12 non-festive weeks, requiring at least four observations.
4. Estimate category-level festive multipliers from historical SKU-level festive ratios.
5. Multiply the baseline by the relevant festive multiplier to produce four-week unit and INR forecasts.

## Backtest Performance

Across 360 backtest records, model mean APE was **8.81%**, compared with **16.22%** for the no-uplift baseline.

| Evaluation | Model APE | No-uplift APE |
|---|---:|---:|
| Overall | 8.81% | 16.22% |
| Festive | 10.39% | 28.17% |
| Non-festive | 7.69% | 7.69% |

The relative-error mean was 0.0192 and standard deviation was 0.1115. 66.94% of errors fell within one standard deviation and 96.94% within two. Actual demand fell inside the prediction band in 96.67% of records, compared with a 95% reference.

## Drift Monitoring Risks

- **Forecast error:** investigate if weekly WAPE exceeds 15%.
- **Festive behaviour:** review multipliers if a category-festival multiplier changes by more than 20% from its previous estimate.
- **Data quality:** investigate if missing weekly demand or price records exceed 5%.

## Limitations

- Data is synthetic and does not represent actual Zepto operations.
- Only a small number of historical occurrences are available for each festival.
- Cold-start SKUs have only two non-festive observations, making their baselines uncertain. Prediction bands are based on pooled historical backtest errors and are not guaranteed confidence intervals.

---

# Reproducing the Project

## Requirements
- Python 3
- pandas
- numpy
- SQLite

### Install Dependencies

```bash
pip install pandas numpy
```

### Step 1: Generate Synthetic Data

```bash
python generate_data.py
```

### Step 2: Clean the Data

```bash
python clean_data.py
```

### Step 3: Generate Weekly Demand Using SQL

```bash
python run_sql.py sql/01_weekly_demand.sql
```

### Step 4: Generate Four-Week Forecast

```bash
python forecast.py
```

### Step 5: Rank Top SKUs by Category

```bash
python run_sql.py sql/02_rank_forecast.sql
```

### Step 6: Run Historical Backtesting

```bash
python backtest.py
```

### Step 7: Identify Cold-Start SKUs

```bash
python run_sql.py sql/03_cold_start.sql
```

### Step 8: Generate Cold-Start Forecast

```bash
python cold_start.py
```

### Step 9: Review AI-Assisted SQL Audit

Run the draft and corrected SQL queries:

```bash
python run_sql.py sql/draft_ai.sql
python run_sql.py sql/d2_corrected.sql
```

### Expected Outputs

The project generates:

- `data/clean_daily_sales.csv`
- `data/weekly_demand.csv`
- `outputs/forecast_next4w.csv`
- `outputs/top3_skus_by_category.csv`
- `outputs/backtest.csv`
- `outputs/forecast_cold_start.csv`
- `outputs/cold_start_baseline_intervals.csv`
- `outputs/cold_start_navratri_check.csv`

All data used in this project is synthetic.
