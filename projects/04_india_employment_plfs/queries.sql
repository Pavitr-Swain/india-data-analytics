-- PLFS published aggregates (table: plfs_aggregates)
SELECT period, lfpr_persons, lfpr_female, wpr_persons, unemployment_rate,
       lfpr_female - LAG(lfpr_female) OVER (ORDER BY period_order) AS female_lfpr_change_pp
FROM plfs_aggregates ORDER BY period_order;
