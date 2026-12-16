WITH baseline AS (
    SELECT
        w.sku_id,
        s.category,
        AVG(w.weekly_units) AS baseline_units,
        COUNT(w.weekly_units) AS n_nonfestive_weeks
    FROM weekly_demand w
    INNER JOIN sku_master s
        ON w.sku_id = s.sku_id
    WHERE w.week_no BETWEEN 84 AND 95
      AND w.is_festive_week = 0
      AND w.weekly_units IS NOT NULL
    GROUP BY w.sku_id, s.category
    HAVING COUNT(w.weekly_units) >= 4
),
diwali_ratios AS (
    SELECT
        b.category,
        w.sku_id,
        w.weekly_units,
        b.baseline_units,
        w.weekly_units * 1.0 / b.baseline_units AS festive_ratio
    FROM weekly_demand w
    INNER JOIN baseline b
        ON w.sku_id = b.sku_id
    WHERE w.week_no = 96
      AND w.is_festive_week = 1
      AND w.festival_label = 'Diwali'
      AND b.baseline_units > 0
)
SELECT
    category,
    ROUND(AVG(festive_ratio), 2) AS uplift,
    COUNT(*) AS qualifying_sku_count
FROM diwali_ratios
GROUP BY category
ORDER BY category;
