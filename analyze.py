"""Exact price concentration tests and a separate published-tariff comparison."""
import csv
from decimal import Decimal
import json
from pathlib import Path

from scipy.stats import binomtest, fisher_exact

ROOT = Path(__file__).resolve().parent
PRICES = (8000, 9000, 11000, 12000)
TARGET = 10000


def count_window(prices, threshold, width):
    below = sum(threshold - width <= p < threshold for p in prices)
    above = sum(threshold <= p < threshold + width for p in prices)
    return below, above


def comparisons(prices, width):
    a, b = count_window(prices, TARGET, width)
    control = [count_window(prices, threshold, width) for threshold in PRICES]
    c, d = map(sum, zip(*control))
    return dict(below=a, above=b, control_below=c, control_above=d,
                binom_p=binomtest(a, a + b, p=0.5, alternative='greater').pvalue,
                fisher_p=fisher_exact([[a, b], [c, d]], alternative='greater').pvalue)


def main():
    with (ROOT / 'data_clean.csv').open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    latest = [int(row['price_kzt']) for row in rows if row['latest_per_product'] == '1']
    december = [int(row['price_kzt']) for row in rows if row['snapshot_date'] == '2026-12-03']
    assert len({row['product_id'] for row in rows if row['latest_per_product'] == '1'}) == len(latest)
    month_end_dates = {
        '2026-05-31', '2026-06-30', '2026-07-31', '2026-08-31',
        '2026-09-30', '2026-10-31', '2026-11-30', '2026-12-03',
    }
    month_end_latest = {}
    for row in rows:
        if row['snapshot_date'] in month_end_dates:
            month_end_latest[row['product_id']] = int(row['price_kzt'])
    result = {'rows': len(rows), 'unique_products': len(latest),
              'main': comparisons(latest, 100),
              'window_200': comparisons(latest, 200),
              'window_500': comparisons(latest, 500),
              'last_snapshot': comparisons(december, 100),
              'original_month_end_sample': comparisons(month_end_latest.values(), 100)}
    with (ROOT / 'delivery_tariffs.csv').open(newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            assert Decimal(row['fee_2026_kzt']) - Decimal(row['fee_2025_kzt']) == Decimal(row['fee_change_kzt'])
    (ROOT / 'results.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
