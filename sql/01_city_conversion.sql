SELECT
    u.city,
    COUNT(DISTINCT u.user_id) as total_users,
    COUNT(DISTINCT o.user_id) AS paying_users,
    ROUND(
        COUNT(DISTINCT o.user_id) * 100.0 / COUNT(DISTINCT u.user_id),
        2
    ) AS conversion_rate,
    SUM(o.amount) AS total_revenue,
    ROUND(AVG(o.amount) AS numeric, 2) AS avg_check
FROM
    users AS u
    LEFT JOIN orders AS o ON u.user_id = o.user_id
GROUP BY
    u.city
ORDER BY
    total_revenue DESC;