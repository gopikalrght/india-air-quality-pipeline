SELECT
    strftime('%Y', sampling_date) AS year,
    AVG(pm25) AS average_pm25
FROM air_quality
GROUP BY year
ORDER BY average_pm25 DESC;