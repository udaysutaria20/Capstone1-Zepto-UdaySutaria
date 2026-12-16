# D2 – AI Draft SQL Audit

## Objective

Audit the supplied SQL query for calculating category-level Diwali uplift in 2024.

The target Diwali week is week 96. The baseline uses the 12 preceding weeks, excluding festive weeks.

## 1. Defects Found and Corrections

| No. | Defect | Evidence | Correction |
|---|---|---|---|
| 1 | Duplicate raw records | Raw rows = 30,374; distinct rows = 30,324 | Remove 50 exact duplicates |
| 2 | SKU IDs are not normalized | Direct join matches 28,225 of 30,374 rows | Strip spaces and uppercase SKU IDs |
| 3 | Incorrect weekly aggregation | Draft uses SUM(units_sold), not R1 | Use 7 × AVG(nonblank daily units_sold) |
| 4 | Festive weeks included in baseline | Weeks 86, 88, 92 and 93 are festive | Exclude festive weeks |
| 5 | Incorrect Diwali week | Week 95 is Diwali run-up; week 96 is Diwali | Select week 96 |
| 6 | Incorrect uplift aggregation | Draft divides category totals | Calculate SKU-level ratios and average by category |
| 7 | Missing minimum observation rule | Draft has no four-week eligibility check | Require at least four valid baseline observations |

## 2. Corrected SQL

The corrected query uses the cleaned weekly_demand table.

- Target week: 96 (Diwali).
- Baseline weeks: 84–95.
- Festive weeks are excluded.
- At least four valid non-festive observations are required.
- Ratios are calculated per SKU and averaged by category.

See `sql/d2_corrected.sql`.

## 3. Before and After Category Uplift

| Category | Original Draft Uplift | Corrected Uplift |
|---|---:|---:|
| Beverages | 1.12 | 1.16 |
| Diyas & Decor | 1.49 | 3.17 |
| Dry Fruits | 1.64 | 2.29 |
| Snacks | 1.36 | 1.87 |
| Staples | 1.02 | 1.26 |
| Sweets | 1.48 | 2.40 |

Each corrected category has five qualifying SKUs.

## 4. Explanation

The original query used uncleaned daily data, included festive weeks in its baseline, selected Diwali run-up instead of Diwali, and calculated a ratio of category totals. The corrected query applies the cleaned weekly data, excludes festive baseline weeks, enforces the minimum observation rule, and averages SKU-level Diwali ratios by category.

## 5. Validation

- Raw rows: 30,374.
- Distinct raw rows: 30,324.
- Direct raw SKU join matches: 28,225.
- Correct target week: 96.
- Corrected qualifying SKUs: 5 per category.
- Corrected categories: 6.
