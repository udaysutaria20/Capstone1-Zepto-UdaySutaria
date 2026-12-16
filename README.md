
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

Install dependencies:

```bash
pip install pandas numpy
