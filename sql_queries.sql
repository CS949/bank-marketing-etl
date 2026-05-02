-- checking which job group converts better
SELECT job, AVG(y) AS conversion_rate
FROM campaign_data
GROUP BY job
ORDER BY conversion_rate DESC;

-- monthly campaign performance
SELECT month, COUNT(*) AS total_calls, AVG(y) AS conversion
FROM campaign_data
GROUP BY month;

-- does call duration matter?
SELECT y, AVG(duration) AS avg_duration
FROM campaign_data
GROUP BY y;