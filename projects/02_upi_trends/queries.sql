-- UPI annual trends (table: upi_annual)
SELECT year, volume_billion, value_inr_trillion,
       ROUND(value_inr_trillion*1000/volume_billion,0) AS avg_ticket_inr,
       ROUND(100.0*(volume_billion/LAG(volume_billion) OVER (ORDER BY year)-1),1) AS volume_yoy_pct
FROM upi_annual ORDER BY year;
