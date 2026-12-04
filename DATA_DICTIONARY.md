# Data dictionary

## Raw extract — data_raw.csv

Blank denotes missing. Source-specific numeric identifiers are treated as text, even if CSV software displays them as numbers.

| Field | Meaning | Type and unit | Allowed values |
|---|---|---|---|
| snapshot_date | Published source snapshot date | ISO date | One of the 186 dates listed in SOURCES.json |
| product_id | Public catalog product identifier | Text ID | Nonempty source identifier |
| brand | Public product brand label | Category | Source text or blank |
| price | Observed listed price | Number, KZT | Positive whole tenge |
| rating | Source overall rating | Number, points out of 5 | 0–5 or blank |
| reviews_count | Source review count | Integer, reviews | At least 0 or blank |
| category_id | Public listing category identifier | Category | Nonempty source identifier |
| position | Rank in the published snapshot | Integer, rank | 1–360 in this extract |
| captured_at | Time label supplied by the data publisher | ISO timestamp | Valid source timestamp; timezone unspecified in the extracted values |

## Clean observations — data_clean.csv

Blank denotes missing numeric values. Unknown brands use `unknown`. No product cost, personal contact details, order records or seller names are included.

| Field | Meaning | Type and unit | Allowed values |
|---|---|---|---|
| snapshot_date | Source snapshot date | ISO date | Dates listed in SOURCES.json |
| product_id | Public catalog identifier | Text ID | Nonempty, unique within a snapshot |
| brand | Product brand as shown by the source | Category | Source label or unknown |
| price_kzt | Observed listed price | Integer, KZT | Positive; 10–734,844 observed |
| rating_0_to_5 | Valid rating when reviews support it | Number, points / 5 | Greater than 0 up to 5, or blank |
| review_count | Source review count | Integer, reviews | At least 0 or blank |
| category_id | Source listing category ID | Category | Nonempty |
| result_position | Rank retained after deduplication | Integer, index | 1–360 observed |
| captured_at | Parsed timestamp from source | ISO timestamp | Valid source datetime, timezone unspecified |
| price_side_10000 | Target used in Test 1 inside the defined window | Category | below, at_or_above |
| price_ending | Last two digits of the listing price grouped | Category | 00, 90, 99 or other |
| distance_to_10000_kzt | Observed price less 10,000 | Integer, KZT | −9,990 to 724,844 observed |
| latest_per_product | Most recent of the product’s selected snapshots | Binary integer | 0 or 1 |

Cleaning removed 817 repeated product-date entries by keeping the lowest numerical ranking. 25 ratings without a valid rating signal are blank. No prices were imputed and no valid prices were dropped as outliers. Extreme positive prices stay in the CSV for transparency. The hypothesis tests apply explicit price windows.

## Published fee scenarios — delivery_tariffs.csv

`route` and `weight_scope` are categorical (city/nationwide/express and under_5kg). `order_value_kzt` is 9,999 or 10,000 KZT. `fee_2025_kzt` and `fee_2026_kzt` are decimal KZT before VAT from the schedules in the README. `fee_change_kzt` is 2026 minus 2025, in KZT. There are no missing values. These rows are tariff examples. The observed listings are in data_clean.csv.

The KZT 10 listing price is retained in the source-preserving clean file because its meaning cannot be confirmed. It cannot affect the tests because it falls outside all price windows.
