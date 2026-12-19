-- Telco churn (table: customers)
SELECT contract, COUNT(*) AS customers,
       ROUND(100.0*AVG(CASE WHEN churn='Yes' THEN 1 ELSE 0 END),1) AS churn_pct
FROM customers GROUP BY 1 ORDER BY churn_pct DESC;
SELECT CASE WHEN tenure<=6 THEN '0-6m' WHEN tenure<=12 THEN '7-12m'
            WHEN tenure<=24 THEN '13-24m' ELSE '25m+' END AS tenure_band,
       ROUND(100.0*AVG(CASE WHEN churn='Yes' THEN 1 ELSE 0 END),1) AS churn_pct
FROM customers GROUP BY 1 ORDER BY MIN(tenure);
