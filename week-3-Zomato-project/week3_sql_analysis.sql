SELECT
    r.restaurant_name,
    ROUND(AVG(o.delivery_minutes), 2) AS avg_delivery_time
FROM restaurants r
JOIN orders o
    ON r.restaurant_id = o.restaurant_id
GROUP BY r.restaurant_id, r.restaurant_name
ORDER BY avg_delivery_time ASC;