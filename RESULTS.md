# Findings

The 2025 and 2026 schedules show a nationwide charge increase of KZT 500.14 for a KZT 10,000 parcel under 5 kg, before VAT. In the 2026 schedule alone, the fee rises KZT 500 when an order crosses from KZT 9,999 to 10,000.

Each test uses one price per product in its sample. Counts are for [anchor − width, anchor) and [anchor, anchor + width). Fisher’s exact test compares the KZT 10,000 anchor to the pooled KZT 8,000, 9,000, 11,000 and 12,000 anchors.

| Sample and window | Below / upper at 10,000 | Below / upper at controls | Binomial p | Fisher exact p |
|---|---:|---:|---:|---:|
| All snapshots, KZT 100 | 23 / 1 | 64 / 25 | 1.49012e-06 | 0.0085 |
| All snapshots, KZT 200 | 28 / 2 | 79 / 34 | 4.33996e-07 | 0.0051 |
| All snapshots, KZT 500 | 36 / 10 | 132 / 81 | 7.82086e-05 | 0.0245 |
| Original eight snapshots, KZT 100 | 10 / 1 | 33 / 9 | 0.00585938 | 0.3270 |
| December 3 only, KZT 100 | 7 / 0 | 21 / 4 | 0.0078125 | 0.3518 |

Both tests reject their nulls at 5% in the expanded sample. The original eight-snapshot analysis and December 3 alone do not reject the second null. Differences in coverage, price endings and product mix may matter. These are exploratory comparisons of published prices; no pre-policy listings, sales records or merchant margins are observed.

The source contains a price of KZT 10. Its meaning is unverified, so it is retained in the clean extract and excluded from every test by the stated price windows. No prices were imputed.
