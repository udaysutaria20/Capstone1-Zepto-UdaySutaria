
WITH sku_value AS (
    SELECT
        s.category,
        f.sku_id,
        SUM(f.value_inr) AS four_week_value_inr
    FROM forecast_next4w f
    JOIN sku_master s
        ON f.sku_id = s.sku_id
    GROUP BY
        s.category,
        f.sku_id
),

category_share AS (
    SELECT
        category,
        sku_id,
        four_week_value_inr,

        SUM(four_week_value_inr) OVER (
            PARTITION BY category
        ) AS category_total_inr,

        ROW_NUMBER() OVER (
            PARTITION BY category
            ORDER BY four_week_value_inr DESC
        ) AS category_rank

    FROM sku_value
)

SELECT
    category,
    sku_id,
    ROUND(four_week_value_inr, 2) AS four_week_value_inr,
    ROUND(category_total_inr, 2) AS category_total_inr,
    ROUND(
        four_week_value_inr * 100.0 / category_total_inr,
        2
    ) AS category_share_pct,
    category_rank

FROM category_share
WHERE category_rank <= 3
ORDER BY
    category,
    category_rank;
