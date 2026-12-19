# India Data Analytics — Six Projects, Six Insights

**Pavitr Kumar Swain** · Data Services Engineer (TCS) · Data Engineering | Cloud | Analytics

Six end-to-end analytics projects on real Indian datasets. Every project follows the same discipline: one business question → reproducible Python (pandas) analysis + SQL → chart → **one sharp insight** → one recommendation. Original analysis throughout.

**Live dashboard:** https://india-data-analytics.vercel.app

## The six projects

| # | Project | Question | Insight |
|---|---------|----------|---------|
| 1 | Food Delivery | Why do orders run late? | Batching, not distance, is the silent SLA killer: orders carried with 2+ other deliveries average 41.6 min vs 22.9 min solo, a bigger penalty than Jam traffic (31.2 vs 21.3 min in Low). |
| 2 | UPI Trends | What is actually driving UPI growth? | UPI growth is a small-ticket story: volume rose 94.1% (2023-25) while value rose 63.9%, so the average ticket fell from Rs 1555 to Rs 1313 - chai-stall payments, not big transfers, drive the rail. |
| 3 | Airbnb Market | Is Airbnb still a spare-room economy? | This is no longer a spare-room economy: 66.9% of Bangkok listings are entire homes and 68.8% belong to hosts running 5+ listings - professional operators, competing with hotels. |
| 4 | India Employment — PLFS | Who is joining India's workforce? | India's participation story is a women's story: female LFPR jumped 23.3% to 41.7% (2017-18 to 2023-24) while unemployment fell 6.0% to 3.2% - the next question is job quality, not job count. |
| 5 | State-wise Inflation — CPI | Is there one Indian inflation rate? | There is no single Indian inflation rate: since 2024, average CPI inflation ran at 6.55% in Kerala but only 1.89% in Delhi - and vegetable inflation swung between -27.6% and 60.5%, so food shocks hit states very unevenly. |
| 6 | Telco Churn | When do customers actually leave? | Churn is decided early and by contract: month-to-month customers churn at 42.7% vs 2.8% on two-year plans, and 53.3% of customers in their first 6 months leave vs 14.0% after two years. |

## How to run

```bash
pip install -r requirements.txt
python run_all.py        # runs all six analyses, writes results.json + charts per project
python -m pytest tests/  # smoke test: all six run and produce insight + chart
```

Each project folder contains `analysis.py` (notebook-style, commented), `queries.sql` (the same questions in SQL), `charts/` and `results.json` (machine-readable findings the dashboard is built from).

## Data sources & honesty notes

| Project | Source | Real or sample? |
|---|---|---|
| Food delivery | Kaggle — Gaurav Malik, *Food Delivery Dataset* (train.csv, 45,162 orders) | Real |
| UPI trends | NPCI UPI product statistics, published annual volume/value 2023–2025 | Real published aggregates |
| Airbnb | Inside Airbnb, Bangkok listings snapshot 22 Sep 2026 (CC BY 4.0). **No Indian city is published in the current Inside Airbnb release**, so Bangkok is analysed and labelled as such — swap in an Indian city file with the same schema to rerun. | Real (Bangkok) |
| India employment | MoSPI PLFS published aggregates (usual status, age 15+). Unit-level microdata requires a free account at microdata.gov.in, so **no microdata is claimed**; 2025 revamped-design figures are flagged not strictly comparable. | Real published aggregates |
| State inflation | MoSPI CPI via India Data Portal (state × month × commodity, 2014–2025); a filtered extract is committed in `data/raw/` | Real |
| Telco churn | IBM Telco Customer Churn (public mirror of the Kaggle dataset), 7,043 customers | Real |

No dataset is fabricated and no sample is presented as real. Attribution: Inside Airbnb data under CC BY 4.0; NPCI/MoSPI figures are official published statistics.

## Structure

```
projects/01_food_delivery/   analysis.py · queries.sql · charts/ · results.json
projects/02_upi_trends/      ...
projects/03_airbnb/
projects/04_india_employment_plfs/
projects/05_state_inflation_cpi/
projects/06_telco_churn/
data/raw/                    committed datasets / extracts / published aggregates
demo/                        static dashboard (deployed)
tests/                       smoke tests
run_all.py
```
