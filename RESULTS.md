# Kaspi.kz — hypothesis tests

The significance threshold was 0.05. All 1,600 orders are simulated. Published
fees determine part of each modeled margin, so the tests summarize outcomes
under these assumptions. They cannot establish actual merchant loss rates or
how real customers would respond to a price change.

## Test 1 — margin near the KZT 10,000 threshold

One-sided Welch t-test for nationwide deliveries under 5 kg. H0 is equal mean
contribution margin in the two price bands. H1 is lower mean margin in the upper band.

- KZT 9,500–9,999: n = 400, mean = KZT 858.99, SD = KZT 601.70.
- KZT 10,000–10,499: n = 400, mean = KZT 440.74, SD = KZT 608.29.
- Upper minus lower band: KZT -418.25 (two-sided 95% CI -502.23 to -334.28).
- t = -9.777, df = 797.9, p = 1.064e-21. **Reject H0.**

## Test 2 — loss rate by delivery route

Pearson chi-square test for KZT 10,000–10,499, under 5 kg. H0 is equal loss rates.
The test detects any difference. Its direction is checked against the pre-specified
expectation that nationwide deliveries have a higher loss rate.

- City: 59/400 orders below zero (14.75%).
- Nationwide: 95/400 orders below zero (23.75%).
- Nationwide minus city: 9.00 percentage points (approximate 95% CI 3.57 to 14.43).
- Chi-square = 10.422, df = 1, p = 0.001245. **Reject H0.**

## Sensitivity to assumed product cost

Applied each cost-share change equally to every order. All other inputs stayed fixed.

| Cost share change | Upper minus lower nationwide margin, KZT | City loss rate above threshold | Nationwide loss rate above threshold | Gap, percentage points |
|---|---:|---:|---:|---:|
| -5 pp | -393.28 | 2.00% | 7.50% | 5.50 |
| +0 pp | -418.25 | 14.75% | 23.75% | 9.00 |
| +5 pp | -443.22 | 42.50% | 52.75% | 10.25 |

## Alternative price windows and fee VAT

| Scenario | Orders per comparison, group A / group B | Effect |
|---|---:|---:|
| Test 1, within KZT 250 each side of threshold | 208 / 200 | KZT -420.31 |
| Test 2, first KZT 250 above threshold | 216 / 200 | 3.44 pp |
| Test 1, within KZT 100 each side of threshold | 68 / 80 | KZT -417.96 |
| Test 2, first KZT 100 above threshold | 79 / 80 | -1.53 pp |
| Test 1, add 16% VAT to platform fees as an extra seller cost | 400 / 400 | KZT -505.16 |
| Test 2, add 16% VAT to platform fees as an extra seller cost | 400 / 400 | 12.75 pp |

With this fee-only VAT assumption, loss rates are 31.25% for city and 44.00% for nationwide delivery in the upper band.
The margin result stays negative across the narrower windows. The route loss-rate
gap shrinks in the KZT 250 window and reverses in the KZT 100 window. Loss rates
are therefore sensitive to the price window as well as assumed costs.

The VAT scenario treats the tax on platform fees as an additional cost while
keeping revenue and other modeled costs fixed. It does not model output VAT or
seller-specific input tax credits. Kaspi discusses VAT on fees in its
[commission guide](https://guide.kaspi.kz/partner/ru/shop/conditions/q4467),
and the delivery guide notes that the fee is charged including VAT.

## Fee-only counterfactual

Reprice the shipping fee for the same 400 upper-band nationwide orders from
KZT 1,299.14 to KZT 799.14. Keep order value and all other costs fixed. Margin
rises by exactly KZT 500 for each order. This is a tariff scenario, not a real
policy change. It isolates the fee from the different order values in Test 1.
- Modeled loss rate: 23.75% under the published fee versus 7.75% under the lower fee.

## Same-item pricing illustration

For an unchanged item priced at KZT 9,999, hold product cost and packaging cost
fixed. The nationwide delivery charge rises by KZT 500. The extra selling price
needed to recover the original margin is 500 divided by (1 minus the commission
rate). This calculation is on the same simplified pre-VAT basis as the simulation.
- Clothing: approximately KZT 10,561, rounded up to a whole tenge.
- Food: approximately KZT 10,534, rounded up to a whole tenge.

These prices recover the modeled margin at KZT 9,999, which may itself be below
zero. The calculation assumes the same order would still be sold at the higher price.

Run `python analyze.py` in an environment with NumPy and SciPy installed to regenerate this file.
