select AVG(pm25) as average_pm25,
    case
    WHEN strftime('%m', sampling_date) between '03' and '05' THEN 'Summer'
    WHEN strftime('%m', sampling_date) between '06' and '09' THEN 'Monsoon'
    WHEN strftime('%m', sampling_date) between '10' and '11' THEN'Post-Monsoon'
    ELSE 'Winter'
END as season from air_quality group by season order by average_pm25 desc ;