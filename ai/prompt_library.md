# AI Prompt Library

## D1 – Festive Multiplier Calculation Prompt

### Task
Calculate the R2 baseline, R3 festive ratios, and R4 category-level festive multipliers for the Zepto demand-forecasting project.

### Context
Use these tables:

1. `weekly_demand`
   - `sku_id` (TEXT)
   - `week_no` (INTEGER)
   - `week_start` (TEXT/DATE)
   - `is_festive_week` (INTEGER: 0 or 1)
   - `festival_label` (TEXT, NULL for non-festive weeks)
   - `weekly_units` (REAL)
   - `price_inr` (REAL)

2. `sku_master`
   - `sku_id` (TEXT)
   - `sku_name` (TEXT)
   - `category` (TEXT)
   - `launch_date` (TEXT/DATE)

The forecast origin is `{origin}`.

### Constraints
- Use only the columns listed above.
- For R2, calculate the mean `weekly_units` from non-festive weeks among W-12 to W-1.
- Require at least four valid non-festive weekly observations. Otherwise, mark the SKU as cold-start.
- Ignore NULL `weekly_units` values. Do not replace missing values with zero.
- For R3, calculate festive `weekly_units` divided by that SKU's R2 baseline for the same festive week.
- Calculate R3 only for qualifying SKUs with a valid positive baseline.
- For R4, group R3 ratios by `category` and `festival_label`, and calculate their arithmetic mean.
- Include only festive weeks where `week_no` is less than or equal to `{origin}`.
- Do not use any future observations or future demand.
- Do not invent missing values or assumptions. List assumptions instead of guessing.
- Do not change the supplied business rules.

### Format
Return:
1. R2 baseline table with `sku_id`, `week_no`, `baseline_units`, and `n_nonfestive_weeks`.
2. R3 table with `sku_id`, `category`, `week_no`, `festival_label`, `weekly_units`, `baseline_units`, and `festive_ratio`.
3. R4 table with `category`, `festival_label`, `multiplier`, and `qualifying_ratio_count`.
4. List cold-start SKUs separately.
5. Provide executable Python/pandas or SQLite SQL code and a short explanation of the calculations.
6. List any assumptions or data limitations explicitly.

---

## D3 – SQL Audit and Validation Prompt

### Name
SQL Data Quality and Business Logic Audit

### Use When
Use this prompt when reviewing AI-generated SQL queries for demand forecasting, festive uplift, or category-level business analysis.

### Inputs
- Original SQL query
- Table names and column definitions
- Business requirements
- Expected calculation rules
- Sample query results, if available

### Prompt

**Task:**
Audit the supplied SQL query against the provided business requirements.

**Context:**
You are reviewing SQL for a SKU-level demand forecasting project. The data contains daily sales, SKU master information, calendar information, and cleaned weekly demand.

**Constraints:**
1. Check for exact duplicate records.
2. Check whether SKU IDs are consistently stripped and uppercased before joining.
3. Verify that weekly demand follows the required calculation: 7 multiplied by average non-blank daily units.
4. Check that festive weeks are excluded from non-festive baseline calculations.
5. Verify that the selected week matches the actual festival label and calendar.
6. Verify that uplift is calculated at SKU level before aggregation by category.
7. Check that the minimum four valid baseline observations rule is applied.
8. Use only the supplied tables and columns.
9. Do not invent missing values or business rules.
10. List assumptions instead of guessing.

**Format:**
Return:
- A list of identified defects.
- Evidence for each defect using a SQL query or numerical result.
- The correction required for each defect.
- A complete corrected SQL query.
- Before-and-after results in a comparison table.
- A short explanation of the impact of the corrections.

### Check Before Sending

- [ ] Checked exact duplicate records.
- [ ] Checked SKU ID trimming and uppercase normalization.
- [ ] Verified the weekly aggregation formula.
- [ ] Excluded festive weeks from the baseline.
- [ ] Verified the correct festival week.
- [ ] Used SKU-level ratios before category aggregation.
- [ ] Enforced at least four valid baseline observations.
- [ ] Checked for future-data leakage.
- [ ] Executed the corrected query successfully.
- [ ] Verified the output against the business requirements.
- [ ] Listed assumptions and limitations.

---

## D3 – SQL Audit and Validation Prompt

### Name
SQL Data Quality and Business Logic Audit

### Use When
Use this prompt when reviewing AI-generated SQL queries for demand forecasting, festive uplift, or category-level business analysis.

### Inputs
- Original SQL query
- Table names and column definitions
- Business requirements
- Expected calculation rules
- Sample query results, if available

### Prompt

**Task:**
Audit the supplied SQL query against the provided business requirements.

**Context:**
You are reviewing SQL for a SKU-level demand forecasting project. The data contains daily sales, SKU master information, calendar information, and cleaned weekly demand.

**Constraints:**
1. Check for exact duplicate records.
2. Check whether SKU IDs are consistently stripped and uppercased before joining.
3. Verify that weekly demand follows the required calculation: 7 multiplied by average non-blank daily units.
4. Check that festive weeks are excluded from non-festive baseline calculations.
5. Verify that the selected week matches the actual festival label and calendar.
6. Verify that uplift is calculated at SKU level before aggregation by category.
7. Check that the minimum four valid baseline observations rule is applied.
8. Use only the supplied tables and columns.
9. Do not invent missing values or business rules.
10. List assumptions instead of guessing.

**Format:**
Return:
- A list of identified defects.
- Evidence for each defect using a SQL query or numerical result.
- The correction required for each defect.
- A complete corrected SQL query.
- Before-and-after results in a comparison table.
- A short explanation of the impact of the corrections.

### Check Before Sending

- [ ] Checked exact duplicate records.
- [ ] Checked SKU ID trimming and uppercase normalization.
- [ ] Verified the weekly aggregation formula.
- [ ] Excluded festive weeks from the baseline.
- [ ] Verified the correct festival week.
- [ ] Used SKU-level ratios before category aggregation.
- [ ] Enforced at least four valid baseline observations.
- [ ] Checked for future-data leakage.
- [ ] Executed the corrected query successfully.
- [ ] Verified the output against the business requirements.
- [ ] Listed assumptions and limitations.
