# Data dictionary

Each row represents one simulated fulfilled marketplace order. Blank fields are the missing-value code for all columns and are rejected. No missing values, invalid extremes or duplicate IDs were found. Unusually low calculated margins within the model bounds are valid outcomes and are kept.

## data_raw.csv

| Column | Definition | Type and unit | Allowed values |
|---|---|---|---|
| order_id | Simulated order key | String | SIM-0001 to SIM-1600, unique |
| order_date_raw | Simulated order date | Date as DD.MM.YYYY text | 05.01.2026 to 30.06.2026 |
| product_category_raw | Marketplace category | Text | Clothing or Food |
| delivery_route_raw | Type of delivery | Text | City or Nationwide |
| order_value_raw | Order amount used to select tariff | Currency text, KZT | KZT 9,500 to KZT 10,499 |
| parcel_weight_grams | Simulated parcel weight | Integer, g | 100 to 4,900 |
| assumed_cogs_share_raw | Assumed product cost as a share of order value | Percent text | 60.00% to 86.00% |
| assumed_packaging_raw | Assumed packaging cost | Currency text, KZT | KZT 60 to KZT 200 |

## data_clean.csv

| Column | Definition | Type and unit | Allowed values |
|---|---|---|---|
| order_id | Simulated order key | String | SIM-0001 to SIM-1600, unique |
| order_date | Simulated order date | ISO date | 2026-01-05 to 2026-06-30 |
| product_category | Marketplace category | Category | clothing or food |
| delivery_route | Type of delivery | Category | city or nationwide |
| price_band | Tariff group | Category | below (9,500–9,999) or above (10,000–10,499) |
| order_value_kzt | Simulated order value used for threshold and modeled revenue | Integer, KZT | 9,500 to 10,499 |
| parcel_weight_kg | Simulated parcel weight after unit conversion | Decimal, kg | 0.100 to 4.900 |
| assumed_cogs_share | Assumed product cost divided by order value | Decimal, fraction | 0.6000 to 0.8600 |
| assumed_cogs_kzt | Order value times assumed product cost share | Decimal, KZT | 5,700.00 to 9,029.14 |
| assumed_packaging_kzt | Simulated cost of packing the order | Decimal, KZT | 60.00 to 200.00 |
| commission_rate | Published category fee rate before VAT | Decimal, fraction | 0.064 or 0.109 |
| commission_fee_kzt | Order value times marketplace commission rate | Decimal, KZT | 608.00 to 1,144.39 |
| delivery_fee_kzt | Published seller delivery tariff before VAT | Decimal, KZT | 699.14, 799.14, 1,099.14 or 1,299.14 |
| contribution_margin_kzt | Revenue less product cost, packing, commission and delivery (test 1 outcome) | Decimal, KZT | Negative or positive, calculated from validated inputs |
| loss_flag | Whether contribution margin is strictly below zero (test 2 outcome) | Binary integer | 0 = zero or positive, 1 = loss |
| data_origin | Identifies the mixed provenance of each row | Category | simulated_order_published_fees |

## Reproduction

Run `python prepare_data.py` with Python 3.9+. It regenerates data_raw.csv with seed 20261203 and transforms it into data_clean.csv. It parses currency and percent strings, converts dates and grams, standardizes labels, applies published fee rules and checks completeness, unique IDs, bounds and the scenario counts. There are no external Python dependencies.
