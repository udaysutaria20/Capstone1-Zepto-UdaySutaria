SELECT
    s.sku_id,
    s.category,
    COUNT(w.weekly_units) AS n_nonfestive_weeks
FROM sku_master s
LEFT JOIN weekly_demand w
    ON s.sku_id = w.sku_id
    AND w.week_no BETWEEN 133 AND 144
    AND w.is_festive_week = 0
    AND w.weekly_units IS NOT NULL
GROUP BY
    s.sku_id,
    s.category
HAVING COUNT(w.weekly_units) < 4
ORDER BY s.sku_id;
