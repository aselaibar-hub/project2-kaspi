"""Reproduce both CSVs from the documented simulation and official tariffs."""
import csv
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from random import Random

FOLDER = Path(__file__).resolve().parent
SEED = 20261203
FEES = {
    ('city', 'below'): Decimal('699.14'),
    ('city', 'above'): Decimal('1099.14'),
    ('nationwide', 'below'): Decimal('799.14'),
    ('nationwide', 'above'): Decimal('1299.14'),
}
RATES = {'clothing': Decimal('0.109'), 'food': Decimal('0.064')}
RAW_FIELDS = [
    'order_id', 'order_date_raw', 'product_category_raw', 'delivery_route_raw',
    'order_value_raw', 'parcel_weight_grams', 'assumed_cogs_share_raw',
    'assumed_packaging_raw',
]
CLEAN_FIELDS = [
    'order_id', 'order_date', 'product_category', 'delivery_route', 'price_band',
    'order_value_kzt', 'parcel_weight_kg', 'assumed_cogs_share', 'assumed_cogs_kzt',
    'assumed_packaging_kzt', 'commission_rate', 'commission_fee_kzt',
    'delivery_fee_kzt', 'contribution_margin_kzt', 'loss_flag', 'data_origin',
]


def money(value):
    return value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def generate_raw():
    rng = Random(SEED)
    start_date = date(2026, 1, 5)
    date_count = (date(2026, 6, 30) - start_date).days + 1
    designs = [
        (category, route, band)
        for category in RATES for route in ('city', 'nationwide')
        for band in ('below', 'above') for _ in range(200)
    ]
    rng.shuffle(designs)
    with (FOLDER / 'data_raw.csv').open('w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(RAW_FIELDS)
        for index, (category, route, band) in enumerate(designs, 1):
            low = 9500 if band == 'below' else 10000
            writer.writerow([
                f'SIM-{index:04}', (start_date + timedelta(days=rng.randrange(date_count))).strftime('%d.%m.%Y'),
                category.title(), route.title(), f'KZT {rng.randrange(low, low + 500):,}',
                rng.randint(100, 4900), f'{rng.triangular(.60, .86, .74) * 100:.2f}%',
                f'KZT {rng.randint(60, 200)}',
            ])


def parse_kzt(value):
    return Decimal(value.removeprefix('KZT ').replace(',', ''))


def clean_raw():
    seen = set()
    groups = Counter()
    with (FOLDER / 'data_raw.csv').open(newline='', encoding='utf-8') as source, (
        FOLDER / 'data_clean.csv'
    ).open('w', newline='', encoding='utf-8') as output:
        rows = csv.DictReader(source)
        writer = csv.writer(output)
        writer.writerow(CLEAN_FIELDS)
        for row in rows:
            if any(not value.strip() for value in row.values()):
                raise ValueError('Missing value in ' + row['order_id'])
            order_id = row['order_id']
            if order_id in seen:
                raise ValueError('Duplicate order ID: ' + order_id)
            seen.add(order_id)
            day, month, year = map(int, row['order_date_raw'].split('.'))
            order_date = date(year, month, day)
            category = row['product_category_raw'].strip().lower()
            route = row['delivery_route_raw'].strip().lower()
            value = parse_kzt(row['order_value_raw'])
            weight = Decimal(row['parcel_weight_grams']) / 1000
            cost_share = Decimal(row['assumed_cogs_share_raw'].removesuffix('%')) / 100
            packaging = parse_kzt(row['assumed_packaging_raw'])
            if not (9500 <= value <= 10499 and Decimal('0.1') <= weight < 5
                    and Decimal('0.60') <= cost_share <= Decimal('0.86')
                    and 60 <= packaging <= 200 and date(2026, 1, 5) <= order_date <= date(2026, 6, 30)):
                raise ValueError('Out-of-scope input in ' + order_id)
            band = 'below' if value < 10000 else 'above'
            commission_rate = RATES[category]
            commission = money(value * commission_rate)
            delivery = FEES[route, band]
            cogs = money(value * cost_share)
            margin = value - commission - delivery - cogs - packaging
            writer.writerow([
                order_id, order_date.isoformat(), category, route, band, value, f'{weight:.3f}',
                f'{cost_share:.4f}', cogs, f'{packaging:.2f}', commission_rate, commission,
                delivery, margin, int(margin < 0), 'simulated_order_published_fees',
            ])
            groups[category, route, band] += 1
    if len(seen) != 1600 or len(groups) != 8 or set(groups.values()) != {200}:
        raise ValueError('Unexpected size or sample balance')
    print('Validated 1,600 orders. Every category, route and price-band combination has 200 orders.')


if __name__ == '__main__':
    generate_raw()
    clean_raw()
