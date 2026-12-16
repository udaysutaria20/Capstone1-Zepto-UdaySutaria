[Supply Planning Team] needs to review and allocate inventory weekly so that festive demand is covered while reducing overstock risk.

## Headline

The four-week forecast for weeks 145–148 (6 October–2 November 2025) estimates demand of **87,707 units** worth **₹3.50 crore**. The aggregate prediction range is **70,225–108,558 units**.

## Context

The model uses 144 weeks of synthetic historical sales data through 5 October 2025. It applies SKU-level non-festive baselines and category-level festive multipliers. The forecast covers 30 established SKUs; three cold-start SKUs are assessed separately.

## Insight

Week 147 (Diwali) is the peak, with **29,852 units** and **₹1.22 crore** forecast. Week 146 is next, at **23,751 units** and **₹95.93 lakh**.

The five highest-value SKUs are SKU029 (₹34.49 lakh), SKU026 (₹29.82 lakh), SKU030 (₹27.95 lakh), SKU006 (₹19.39 lakh), and SKU007 (₹18.94 lakh).

The three cold-start SKUs add **₹40.44 lakh**: SKU031 ₹22.19 lakh, SKU032 ₹14.05 lakh, and SKU033 ₹4.20 lakh. Their baselines use only two non-festive observations each, so their estimates are less reliable.

In backtesting, model mean APE was **8.81%**, compared with **16.22%** for the no-uplift baseline. During festive weeks, the comparison was **10.39% versus 28.17%**. The cause of individual SKU-level forecast errors is unknown.

## Recommendation

Before the 6 October 2025 replenishment cycle, the supply planning team should prioritize availability of the five highest-value SKUs and prepare additional stock for week 147. Use the prediction range to plan a flexible inventory buffer, not as a guaranteed demand interval. Review cold-start SKUs separately and replenish cautiously until more sales history is available.
