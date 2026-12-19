-- Food delivery: delivery-time drivers (table: food_orders)
SELECT road_traffic_density, COUNT(*) AS orders, ROUND(AVG(time_taken_min),1) AS avg_mins
FROM food_orders GROUP BY 1 ORDER BY avg_mins;
SELECT multiple_deliveries, COUNT(*) AS orders, ROUND(AVG(time_taken_min),1) AS avg_mins,
       ROUND(100.0*SUM(CASE WHEN time_taken_min>40 THEN 1 ELSE 0 END)/COUNT(*),1) AS pct_over_40min
FROM food_orders GROUP BY 1 ORDER BY 1;
SELECT city, type_of_vehicle, ROUND(AVG(time_taken_min),1) AS avg_mins
FROM food_orders GROUP BY 1,2 ORDER BY 1, avg_mins;
