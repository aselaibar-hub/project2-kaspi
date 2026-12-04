"""Build clean listing data from the supplied raw extract, or refresh from frozen sources."""
import argparse
import csv
from datetime import datetime
import gzip
import hashlib
import io
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'data_raw.csv'
CLEAN = ROOT / 'data_clean.csv'
RAW_FIELDS = [
    'snapshot_date', 'product_id', 'brand', 'price', 'rating', 'reviews_count',
    'category_id', 'position', 'captured_at',
]


def write_csv(path, fields, rows):
    with path.open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def extract_sources(local_dir=None):
    combined = []
    for item in json.loads((ROOT / 'SOURCES.json').read_text(encoding='utf-8')):
        if local_dir:
            data = (local_dir / (item['date'] + '.csv.gz')).read_bytes()
        else:
            with urllib.request.urlopen(item['url'], timeout=25) as response:
                data = response.read()
        if hashlib.sha256(data).hexdigest() != item['sha256']:
            raise ValueError('Source checksum mismatch for ' + item['date'])
        src = csv.DictReader(io.StringIO(gzip.decompress(data).decode('utf-8')))
        for row in src:
            combined.append({'snapshot_date': item['date'], **{field: row[field] for field in RAW_FIELDS[1:]}})
    write_csv(RAW, RAW_FIELDS, combined)


def clean():
    by_product_day = {}
    counts = {'invalid_price_or_id': 0, 'duplicate_product_date': 0, 'raw_rows': 0}
    with RAW.open(encoding='utf-8', newline='') as f:
        for raw in csv.DictReader(f):
            counts['raw_rows'] += 1
            price_value = float(raw['price'] or 0)
            pid = raw['product_id'].strip()
            if not pid or price_value <= 0 or not price_value.is_integer():
                counts['invalid_price_or_id'] += 1
                continue
            date = datetime.strptime(raw['snapshot_date'], '%Y-%m-%d').date().isoformat()
            price = int(price_value)
            reviews = int(raw['reviews_count']) if raw['reviews_count'] else None
            rating = float(raw['rating']) if raw['rating'] else None
            if rating is not None and (not 0 < rating <= 5 or reviews == 0):
                rating = None
            position = int(raw['position'])
            key = date, pid
            if key in by_product_day:
                counts['duplicate_product_date'] += 1
                if by_product_day[key]['result_position'] <= position:
                    continue
            last_two = price % 100
            by_product_day[key] = {
                'snapshot_date': date, 'product_id': pid, 'brand': raw['brand'].strip() or 'unknown',
                'price_kzt': price, 'rating_0_to_5': rating, 'review_count': reviews,
                'category_id': raw['category_id'].strip(), 'result_position': position,
                'captured_at': datetime.fromisoformat(raw['captured_at']).isoformat(),
                'price_side_10000': 'below' if price < 10000 else 'at_or_above',
                'price_ending': {0: '00', 90: '90', 99: '99'}.get(last_two, 'other'),
                'distance_to_10000_kzt': price - 10000,
            }
    latest_dates = {}
    rows = sorted(by_product_day.values(), key=lambda row: (row['snapshot_date'], row['product_id']))
    for row in rows:
        latest_dates[row['product_id']] = row['snapshot_date']
    for row in rows:
        row['latest_per_product'] = int(row['snapshot_date'] == latest_dates[row['product_id']])
    write_csv(CLEAN, list(rows[0]), rows)
    counts.update(clean_rows=len(rows), unique_products=len(latest_dates),
                  missing_ratings=sum(row['rating_0_to_5'] is None for row in rows),
                  missing_reviews=sum(row['review_count'] is None for row in rows),
                  unknown_brands=sum(row['brand']=='unknown' for row in rows),
                  min_price=min(row['price_kzt'] for row in rows),
                  max_price=max(row['price_kzt'] for row in rows))
    print(json.dumps(counts, indent=2))
    return counts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh', action='store_true', help='Download frozen sources and reproduce the raw extract.')
    parser.add_argument('--local-source', type=Path, help='Build the raw extract from already-downloaded source snapshots.')
    args = parser.parse_args()
    if args.refresh or args.local_source:
        extract_sources(args.local_source)
    clean()
