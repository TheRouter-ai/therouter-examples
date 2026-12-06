#!/usr/bin/env python3
"""Export TheRouter's public benchmark snapshot as CSV."""

import argparse
import csv
import json
from pathlib import Path
import sys
from urllib.request import Request, urlopen


URL = 'https://api.therouter.ai/v1/public/benchmarks'
MODEL_COLUMNS = (
    'model',
    'sample_bucket',
    'success_rate_pct',
    'avg_ttft_ms',
    'avg_latency_ms',
    'avg_tokens_per_sec',
)


def load_snapshot(source):
    if source is not None:
        with source.open(encoding='utf-8') as stream:
            return json.load(stream)

    request = Request(URL, headers={
        'Accept': 'application/json',
        'User-Agent': 'TheRouter-Public-Benchmarks-Example/1.0',
    })
    with urlopen(request, timeout=10) as stream:
        return json.load(stream)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', nargs='?', type=Path, help='Replay a saved JSON snapshot')
    args = parser.parse_args()

    try:
        snapshot = load_snapshot(args.snapshot)
        window = (snapshot['generated_at'], snapshot['window_days'])
        rows = [(*window, *(model[field] for field in MODEL_COLUMNS)) for model in snapshot['models']]
        if not rows:
            raise ValueError('the snapshot has no eligible model rows')
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f'Could not export benchmarks: {error}', file=sys.stderr)
        return 1

    csv_writer = csv.writer(sys.stdout, lineterminator='\n')
    csv_writer.writerow(('generated_at', 'window_days', *MODEL_COLUMNS))
    csv_writer.writerows(rows)
    return 0


if __name__ == '__main__':
    sys.exit(main())
