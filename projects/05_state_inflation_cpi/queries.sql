-- CPI state panel (table: cpi)
SELECT state_name, ROUND(AVG(inflation_rate),2) AS avg_inflation_2024_25
FROM cpi WHERE commodity_group='General Index (All Groups)' AND date>='2024-01-01'
  AND state_name<>'All India'
GROUP BY 1 ORDER BY avg_inflation_2024_25 DESC;
SELECT date, inflation_rate AS vegetable_inflation
FROM cpi WHERE commodity_group='Vegetables' AND state_name='All India' ORDER BY date;
