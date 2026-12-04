# Kaspi.kz and the KZT 10,000 delivery threshold

Data Analytics · Project 2 · Task 2

Start with [the one-page management memo](memo.pdf). This study separates the documented change in seller delivery fees from the question of how prices are distributed near the threshold.

## Business problem and bottleneck

For merchants selling lightweight home goods, moving through KZT 10,000 can sharply increase the delivery charge. The fee becomes relevant when a seller sets a listing price but is charged when an eligible order is fulfilled. A seller needs to know the fee before deciding whether the price covers costs.

**Seller sets price → Buyer orders → Kaspi selects route and tariff tier → Order is fulfilled → Fee is debited → Seller reviews margin.**

The bottleneck is tariff selection at the pricing boundary. The price tier, delivery route and parcel weight determine the published shipping charge. Commission, procurement and packaging determine whether the seller can absorb it. Individual subsidies, discounts and the VAT treatment can affect the amount the seller ultimately bears.

## Published tariff comparison

These are historical tariff schedules, effective February 3, 2025 and January 1, 2026. Fees are before VAT. The cases hold order value, route and the below-5-kg parcel band constant.

| Route | KZT 9,999 in 2025 → 2026 | KZT 10,000 in 2025 → 2026 | 2026 fee step at KZT 10,000 |
|---|---:|---:|---:|
| City | 699.00 → 699.14 | 699.00 → 1,099.14 | +400.00 |
| Nationwide | 799.00 → 799.14 | 799.00 → 1,299.14 | +500.00 |
| Express | 799.00 → 799.14 | 799.00 → 1,699.14 | +900.00 |

At KZT 10,000, the nationwide fee increases by KZT 500.14 year over year under these schedules. The within-2026 fee increase between KZT 9,999 and 10,000 is KZT 500, before VAT. At exactly KZT 10,000, KZT 8,700.86 remains after the standard nationwide delivery fee alone. A merchant can deduct their actual commission, procurement and packing costs from that amount to evaluate the order. These are fee comparisons and budget thresholds; no merchant cost distribution is assumed.

## What the observed listing data show

The expanded file covers all 186 published snapshots of home-goods results in Astana, from May 29 to December 3, 2026. The 66,140 clean observations cover 1,778 distinct products. Each product contributes only its latest price to the tests. The same hypotheses and windows were used in the original eight-snapshot analysis. We expanded the coverage after seeing the original results, so the analysis is exploratory.

| Test | H0 | H1 | Expanded outcome |
|---|---|---|---|
| 1 · Exact one-sided binomial test | Probability of being below the threshold, conditional on entering the window, is 50% | More prices are below than at or above | 23 below vs 1 at or above, p < 0.001 |
| 2 · One-sided Fisher exact test | The below-window share equals the share at nearby round-price anchors | The below-window share is higher at KZT 10,000 | 23/24 vs 64/89 at KZT 8,000, 9,000, 11,000 and 12,000, p = 0.0085 |

Both nulls are rejected in the expanded sample at 5%. Test 2 did not reach significance in the original eight snapshots or the December 3 snapshot alone. The pattern depends on the coverage of the sample. Common price endings, catalog ranking and product mix may affect the result. The tests cannot identify whether the delivery fee caused the pattern. The data do not contain transactions, charged fees or merchant costs.

**Recommendation.** Pilot a fee preview at listing time near KZT 10,000. Show separate quotes for city, nationwide and Express shipping and let sellers enter their own costs. Measure actual contribution margin per eligible fulfilled order and conversion by merchant group. Use authorized, de-identified transactional data for validation.

## Sources and scope

- [Kaspi seller delivery tariff effective February 3, 2025](https://guide.kaspi.kz/cdn/content/pay/Informatsiya-o-stoimosti-uslug-k-dogovoru-s-Kaspi-Magazinom-Kaspi-Dostavka.pdf?ri=d7585bf3-d059-4a93-a78a-6af873f823b6) and [2026 fee schedule](https://guide.kaspi.kz/cdn/content/pay/product/documents/Magazin/stoimost-servisa-kaspi-dostavka-s-1-1-2026.pdf?ri=c83b8b14-612d-4aab-908c-44648aa9eb51) establish the actual fee rules.
- [Kaspi Partner Guide on the tariff change](https://guide.kaspi.kz/partner/ru/shop/delivery/shipping/q4440) gives Kaspi’s rationale and its estimate of around KZT 100 billion in 2026 shipping subsidies. That figure does not identify which orders are subsidized or the costs of individual sellers.
- [Invoices.kz’s delivery guide](https://invoices.kz/guides/tarify-dostavki-kaspi-magazin) gives the seller-facing interpretation, including that the fee is charged when the order is delivered.
- [KaspiPulse by Academica](https://github.com/gzharassov/kaspipulse) publishes the real listing observations under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). This student adaptation selects fields and snapshots, deduplicates and adds derived variables. Source file URLs, access date and checksums are in [SOURCES.json](SOURCES.json). This project is independent of Kaspi and Academica.

All web sources above were accessed December 4, 2026.

## Run or review

- [data_raw.csv](data_raw.csv) is an extracted, uncleaned set of public listing fields with seller and product names excluded. [data_clean.csv](data_clean.csv) retains one row per product per snapshot date. [Data dictionary](DATA_DICTIONARY.md) explains all fields, admissible values and missing-value handling.
- [analysis.ipynb](analysis.ipynb) has executed outputs for preparation and both hypotheses. [results.json](results.json) contains the exact results. [delivery_tariffs.csv](delivery_tariffs.csv) transcribes the six official scenario comparisons.
- [data_note.pdf](data_note.pdf) documents data provenance, bias and limitations.
- Run `python -m pip install scipy`, then `python prepare_data.py` and `python analyze.py` in this directory with Python 3.10 or later. Use `python prepare_data.py --refresh` to recreate the raw extraction from the pinned source files. The refresh downloads 186 published files. No scraping of Kaspi is required.
