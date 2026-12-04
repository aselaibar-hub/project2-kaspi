"""Check the two pre-specified hypotheses. Requires NumPy and SciPy."""
import csv
from decimal import Decimal, ROUND_CEILING
from pathlib import Path

import numpy as np
from scipy import stats

FOLDER = Path(__file__).resolve().parent
ALPHA = 0.05

with (FOLDER / 'data_clean.csv').open(newline='', encoding='utf-8') as source:
    orders = list(csv.DictReader(source))

groups = {}
for route in ('city', 'nationwide'):
    for band in ('below', 'above'):
        rows = [row for row in orders if row['delivery_route'] == route and row['price_band'] == band]
        groups[route, band] = (
            np.array([float(row['contribution_margin_kzt']) for row in rows]),
            np.array([float(row['order_value_kzt']) for row in rows]),
        )

assert len(orders) == 1600 and all(len(margins) == 400 for margins, _ in groups.values())
assert all((float(row['contribution_margin_kzt']) < 0) == bool(int(row['loss_flag'])) for row in orders)


def adjusted_margin(route, band, cost_shift=0):
    margin, order_value = groups[route, band]
    return margin - cost_shift * order_value


below = adjusted_margin('nationwide', 'below')
above = adjusted_margin('nationwide', 'above')
city = adjusted_margin('city', 'above')
welch = stats.ttest_ind(above, below, equal_var=False, alternative='less')
welch_ci = stats.ttest_ind(above, below, equal_var=False).confidence_interval()
city_loss = int(np.count_nonzero(city < 0))
nation_loss = int(np.count_nonzero(above < 0))
counts = [[city_loss, len(city) - city_loss], [nation_loss, len(above) - nation_loss]]
chi = stats.chi2_contingency(counts, correction=False)
assert min(chi.expected_freq.flat) >= 5
rate_city = city_loss / len(city)
rate_nation = nation_loss / len(above)
effect = rate_nation - rate_city
standard_error = np.sqrt(rate_city * (1 - rate_city) / len(city) + rate_nation * (1 - rate_nation) / len(above))
ci_radius = stats.norm.ppf(0.975) * standard_error

h1_decision = 'Reject H0' if welch.pvalue < ALPHA else 'Do not reject H0'
h2_decision = 'Reject H0' if chi.pvalue < ALPHA else 'Do not reject H0'
report = [
    '# Kaspi.kz — hypothesis tests',
    '',
    'The significance threshold was 0.05. All 1,600 orders are simulated. Published',
    'fees determine part of each modeled margin, so the tests summarize outcomes',
    'under these assumptions. They cannot establish actual merchant loss rates or',
    'how real customers would respond to a price change.',
    '',
    '## Test 1 — margin near the KZT 10,000 threshold',
    '',
    'One-sided Welch t-test for nationwide deliveries under 5 kg. H0 is equal mean',
    'contribution margin in the two price bands. H1 is lower mean margin in the upper band.',
    '',
    f'- KZT 9,500–9,999: n = {len(below)}, mean = KZT {below.mean():,.2f}, SD = KZT {below.std(ddof=1):,.2f}.',
    f'- KZT 10,000–10,499: n = {len(above)}, mean = KZT {above.mean():,.2f}, SD = KZT {above.std(ddof=1):,.2f}.',
    f'- Upper minus lower band: KZT {above.mean()-below.mean():,.2f} (two-sided 95% CI {welch_ci.low:,.2f} to {welch_ci.high:,.2f}).',
    f'- t = {welch.statistic:.3f}, df = {welch.df:.1f}, p = {welch.pvalue:.4g}. **{h1_decision}.**',
    '',
    '## Test 2 — loss rate by delivery route',
    '',
    'Pearson chi-square test for KZT 10,000–10,499, under 5 kg. H0 is equal loss rates.',
    'The test detects any difference. Its direction is checked against the pre-specified',
    'expectation that nationwide deliveries have a higher loss rate.',
    '',
    f'- City: {city_loss}/{len(city)} orders below zero ({rate_city:.2%}).',
    f'- Nationwide: {nation_loss}/{len(above)} orders below zero ({rate_nation:.2%}).',
    f'- Nationwide minus city: {100*effect:.2f} percentage points (approximate 95% CI {100*(effect-ci_radius):.2f} to {100*(effect+ci_radius):.2f}).',
    f'- Chi-square = {chi.statistic:.3f}, df = {chi.dof}, p = {chi.pvalue:.4g}. **{h2_decision}.**',
    '',
    '## Sensitivity to assumed product cost',
    '',
    'Applied each cost-share change equally to every order. All other inputs stayed fixed.',
    '',
    '| Cost share change | Upper minus lower nationwide margin, KZT | City loss rate above threshold | Nationwide loss rate above threshold | Gap, percentage points |',
    '|---|---:|---:|---:|---:|',
]
for shift in (-0.05, 0, 0.05):
    below_scenario = adjusted_margin('nationwide', 'below', shift)
    above_scenario = adjusted_margin('nationwide', 'above', shift)
    city_scenario = adjusted_margin('city', 'above', shift)
    city_rate = np.mean(city_scenario < 0)
    nationwide_rate = np.mean(above_scenario < 0)
    report.append(f'| {shift*100:+.0f} pp | {above_scenario.mean()-below_scenario.mean():,.2f} | {city_rate:.2%} | {nationwide_rate:.2%} | {100*(nationwide_rate-city_rate):.2f} |')

report += [
    '',
    '## Alternative price windows and fee VAT',
    '',
    '| Scenario | Orders per comparison, group A / group B | Effect |',
    '|---|---:|---:|',
]
for width in (250, 100):
    below_prices = groups['nationwide', 'below'][1]
    above_prices = groups['nationwide', 'above'][1]
    narrow_below = below[below_prices >= 10000 - width]
    narrow_above = above[above_prices < 10000 + width]
    report.append(f'| Test 1, within KZT {width} each side of threshold | {len(narrow_below)} / {len(narrow_above)} | KZT {narrow_above.mean()-narrow_below.mean():,.2f} |')
    city_prices = groups['city', 'above'][1]
    narrow_city = city[city_prices < 10000 + width]
    narrow_gap = np.mean(narrow_above < 0) - np.mean(narrow_city < 0)
    report.append(f'| Test 2, first KZT {width} above threshold | {len(narrow_city)} / {len(narrow_above)} | {narrow_gap*100:.2f} pp |')

def margin_with_fee_vat(route, band):
    return np.array([
        float(Decimal(row['contribution_margin_kzt']) - (
            Decimal(row['delivery_fee_kzt']) + Decimal(row['commission_fee_kzt'])
        ) * Decimal('0.16'))
        for row in orders if row['delivery_route'] == route and row['price_band'] == band
    ])

vat_below = margin_with_fee_vat('nationwide', 'below')
vat_above = margin_with_fee_vat('nationwide', 'above')
vat_city = margin_with_fee_vat('city', 'above')
report += [
    f'| Test 1, add 16% VAT to platform fees as an extra seller cost | {len(vat_below)} / {len(vat_above)} | KZT {vat_above.mean()-vat_below.mean():,.2f} |',
    f'| Test 2, add 16% VAT to platform fees as an extra seller cost | {len(vat_city)} / {len(vat_above)} | {(np.mean(vat_above < 0)-np.mean(vat_city < 0))*100:.2f} pp |',
    '',
    f'With this fee-only VAT assumption, loss rates are {np.mean(vat_city < 0):.2%} for city and {np.mean(vat_above < 0):.2%} for nationwide delivery in the upper band.',
    'The margin result stays negative across the narrower windows. The route loss-rate',
    'gap shrinks in the KZT 250 window and reverses in the KZT 100 window. Loss rates',
    'are therefore sensitive to the price window as well as assumed costs.',
    '',
    'The VAT scenario treats the tax on platform fees as an additional cost while',
    'keeping revenue and other modeled costs fixed. It does not model output VAT or',
    'seller-specific input tax credits. Kaspi discusses VAT on fees in its',
    '[commission guide](https://guide.kaspi.kz/partner/ru/shop/conditions/q4467),',
    'and the delivery guide notes that the fee is charged including VAT.',
    '',
    '## Fee-only counterfactual',
    '',
    'Reprice the shipping fee for the same 400 upper-band nationwide orders from',
    'KZT 1,299.14 to KZT 799.14. Keep order value and all other costs fixed. Margin',
    'rises by exactly KZT 500 for each order. This is a tariff scenario, not a real',
    'policy change. It isolates the fee from the different order values in Test 1.',
    f'- Modeled loss rate: {rate_nation:.2%} under the published fee versus {np.mean(above + 500 < 0):.2%} under the lower fee.',
    '',
    '## Same-item pricing illustration',
    '',
    'For an unchanged item priced at KZT 9,999, hold product cost and packaging cost',
    'fixed. The nationwide delivery charge rises by KZT 500. The extra selling price',
    'needed to recover the original margin is 500 divided by (1 minus the commission',
    'rate). This calculation is on the same simplified pre-VAT basis as the simulation.',
]
for category, rate in [('clothing', Decimal('0.109')), ('food', Decimal('0.064'))]:
    price = Decimal('9999') + Decimal('500') / (1 - rate)
    first_whole_price = int(price.to_integral_value(rounding=ROUND_CEILING))
    report.append(f'- {category.title()}: approximately KZT {first_whole_price:,}, rounded up to a whole tenge.')
report += [
    '',
    'These prices recover the modeled margin at KZT 9,999, which may itself be below',
    'zero. The calculation assumes the same order would still be sold at the higher price.',
    '',
    'Run `python analyze.py` in an environment with NumPy and SciPy installed to regenerate this file.',
    '',
]
result = '\n'.join(report)
(FOLDER / 'RESULTS.md').write_text(result, encoding='utf-8')
print(result)
