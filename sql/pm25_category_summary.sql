select case when pm25<=50 then 'Good'
when pm25 between 51 and 100 then 'Moderate'
when pm25 between 101 and 200 then 'Poor'
when pm25 between 201 and 300 then 'Very Poor'
else 'Severe'
end as category,count(*) as No_pm25 from air_quality group by category
order by No_pm25 DESC;