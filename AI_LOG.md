# AI Usage Log

## 1. Data Cleaning (Part A)
- **Tool:** ChatGPT
- **Ask:** Help implement Pandas cleaning rules for duplicate rows, SKU normalization, price conversion, and invalid sales quantities.
- **Checked:** Row counts, distinct SKU counts, price conversion, and blank quantity totals against expected results.
- **Changed:** Corrected cleaning logic and documented the audit results.

## 2. Weekly Demand and Forecasting (Parts A–B)
- **Tool:** ChatGPT
- **Ask:** Help write weekly SQL aggregation and implement baseline and festive multiplier calculations.
- **Checked:** Weekly row count, SKU coverage, forecast horizon, festive labels, and cold-start handling.
- **Changed:** Corrected SQL and forecast logic to follow the project rules.

## 3. Backtesting and Prediction Bounds (Part C)
- **Tool:** ChatGPT
- **Ask:** Help calculate APE, compare the model with the no-uplift baseline, and estimate prediction bounds.
- **Checked:** Backtest row count, origin weeks, category results, festive/non-festive results, and coverage percentages.
- **Changed:** Added evaluation calculations and prediction-bound columns.

## 4. AI Prompt and Draft Audit (Part D)
- **Tool:** ChatGPT
- **Ask:** Help structure the R2–R4 prompt and audit the supplied SQL draft.
- **Checked:** Draft defects against raw and cleaned data, including duplicates, SKU joins, festive-week filters, target week, and aggregation logic.
- **Changed:** Corrected the SQL, documented seven defects, and added a reusable prompt and checklist.

## 5. Cold-Start Analysis (Part E3)
- **Tool:** ChatGPT
- **Ask:** Help forecast the three cold-start SKUs and assess baseline uncertainty.
- **Checked:** SKU counts, four-week outputs, Navratri reality-check APE, and baseline intervals.
- **Changed:** Corrected the calendar join and saved separate cold-start forecast and interval outputs.

## 6. Decision Memo and Model Card (Parts E1–E2)
- **Tool:** ChatGPT
- **Ask:** Help organize forecast results into a stakeholder memo and model card.
- **Checked:** All reported figures against generated forecast and backtest outputs.
- **Changed:** Added the decision memo and README model card.

## Analysis Limitations

AI assistance was used for coding guidance, debugging, SQL review, and documentation. All generated code and outputs must be reviewed and tested by the project author. Results are based on synthetic data and should not be interpreted as actual Zepto business performance.
