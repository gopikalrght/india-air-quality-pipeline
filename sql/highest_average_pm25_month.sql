SELECT
    strftime('%Y-%m', sampling_date) AS month,
    AVG(pm25) AS average_pm2_5
FROM air_quality
GROUP BY month
ORDER BY average_pm2_5 DESC
LIMIT 1;