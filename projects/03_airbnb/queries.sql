-- Airbnb listings (table: listings)
SELECT room_type, COUNT(*) AS listings, PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price) AS median_price
FROM listings WHERE price BETWEEN 100 AND 30000 GROUP BY 1 ORDER BY listings DESC;
SELECT neighbourhood, COUNT(*) AS listings FROM listings GROUP BY 1 ORDER BY listings DESC LIMIT 10;
SELECT CASE WHEN calculated_host_listings_count>=5 THEN 'operator (5+)' ELSE 'small host' END AS host_type,
       COUNT(*) AS listings FROM listings GROUP BY 1;
