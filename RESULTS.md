# Findings

## Fee comparison

The published nationwide delivery tariff for a below-5-kg order at KZT 10,000 increased from KZT 799.00 under the February 2025 schedule to KZT 1,299.14 under the January 2026 schedule. This comparison is before VAT. At KZT 9,999, the respective tariffs are KZT 799.00 and KZT 799.14. The delivery fee changes by KZT 500 within the 2026 schedule when the order crosses from KZT 9,999 to KZT 10,000.

## Listing price tests

Each product contributes its latest observed price. The two sides of any window are [anchor − width, anchor) and [anchor, anchor + width). Fisher’s exact test compares the share below KZT 10,000 with the pooled share below KZT 8,000, 9,000, 11,000 and 12,000. The two tests are one-sided and use a 5% significance threshold.

| Sample and window | Below / at or above KZT 10,000 | Below / at or above nearby anchors | Exact binomial p | Fisher exact p |
|---|---:|---:|---:|---:|
| Latest per product, KZT 100 | 10 / 1 | 33 / 9 | 0.0059 | 0.3270 |
| Latest per product, KZT 200 | 12 / 1 | 42 / 11 | 0.0017 | 0.2555 |
| Latest per product, KZT 500 | 15 / 5 | 66 / 34 | 0.0207 | 0.3064 |
| December 3 snapshot only, KZT 100 | 7 / 0 | 21 / 4 | 0.0078 | 0.3518 |

There are more sampled prices just below KZT 10,000 than just above. The comparison with other round-price anchors gives insufficient evidence that this imbalance is stronger at KZT 10,000. The tests are exploratory and include very few listings in the primary price window. Posted prices are distinct from actual order totals, and the data have no comparable pre-change listing sample. The results cannot establish that the tariff caused sellers to change prices.

See [results.json](results.json) for exact outputs and [README.md](README.md) for provenance and recommendations.
