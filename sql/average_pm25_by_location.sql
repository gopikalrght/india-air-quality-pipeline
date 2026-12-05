SELECT
    station_location,
    AVG(pm25) AS average_pm2_5
FROM air_quality
GROUP BY station_location
ORDER BY average_pm2_5 DESC
LIMIT 10;