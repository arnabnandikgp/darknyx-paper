"""Reproduce the relocking and historical throughput summaries."""

from collections import Counter
from hashlib import sha256
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_bytes())


for name in ('fresh', 'continuation'):
    metrics = read(ROOT / 'local' / f'{name}.json')
    ledger = read(ROOT / 'local' / f'{name}-ledger.json')
    counts = Counter(ix for r in ledger['events'] if r['success'] for ix in r['instructions'])
    confirmations = sum(batch['outcomes']['confirmed'] for batch in metrics['batches'])
    links = sum(row['consumesPreviousBuyerRelock'] for row in ledger['chain'])
    print(name, dict(orders=metrics['accepted_orders'], proofs=metrics['client_prove']['proof_count'],
                     standalone_locks=counts['lock_note'], batch_verifications=counts['verify_match_batch'],
                     settlements=counts['tee_forced_settle_batched'], confirmed=confirmations, relock_links=links))

live = ROOT / 'historical-devnet'
for run in read(live / 'manifest.json')['runs']:
    raw = (live / run['rawJson']).read_bytes()
    assert sha256(raw).hexdigest() == run['companionJsonSha256'], run['rawJson']
    capture = json.loads(raw)
    measured = capture['batches'][capture['warmup_batches_excluded']:]
    confirmed = sum(row['outcomes']['confirmed'] for row in measured)
    elapsed_ms = max(row['completed_at_ms'] for row in measured) - min(row['started_at_ms'] for row in measured)
    occupancy = 100 * sum(row['active_matches'] for row in measured) / sum(row['padded_slots'] for row in measured)
    wall_times = sorted(row['timings']['total_ms'] for row in measured)
    p50_ms, p95_ms = (wall_times[math.floor((len(wall_times) - 1) * q + .5)] for q in (.5, .95))
    print(run['strategy'], dict(measured_batches=len(wall_times), measured_confirmed=confirmed,
                                confirmed_per_second=round(confirmed * 1000 / elapsed_ms, 3),
                                occupancy_pct=round(occupancy, 2), p50_ms=p50_ms, p95_ms=p95_ms))
