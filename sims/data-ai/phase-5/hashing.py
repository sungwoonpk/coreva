"""Feature hashing: 1,000 keys, 100 of which move the price.

Used in: crosses-hashing.
"""
import numpy as np

KEYS, IMPORTANT, SALES = 1000, 100, 20000
EFFECT, NOISE = 11.0, 4.0  # dollars
RUNS = 20


def run(seed):
    rng = np.random.default_rng(seed)
    effect = np.zeros(KEYS)
    important = rng.choice(KEYS, IMPORTANT, replace=False)
    effect[important] = rng.choice([-EFFECT, EFFECT], IMPORTANT)

    def sales():
        key = rng.integers(0, KEYS, SALES)
        return key, 40 + effect[key] + rng.normal(0, NOISE, SALES)

    key, price = sales()
    new_key, new_price = sales()

    def error(column, columns):
        """Fit one average price per column, return the RMSE on unseen sales."""
        total = np.bincount(column[key], price, columns)
        count = np.bincount(column[key], minlength=columns)
        weight = np.where(count > 0, total / np.maximum(count, 1), price.mean())
        return np.sqrt(np.mean((weight[column[new_key]] - new_price) ** 2))

    rows = {
        'no key feature': (None, error(np.zeros(KEYS, int), 1)),
        'a column per key': (0, error(np.arange(KEYS), KEYS)),
    }
    for buckets in (1000, 300, 100, 30, 10):
        # A good hash function behaves like a random bucket for each key.
        column = rng.integers(0, buckets, KEYS)
        shared = int((np.bincount(column, minlength=buckets)[column[important]] > 1).sum())
        rows[f'{buckets} buckets'] = (shared, error(column, buckets))
    return rows


results = [run(seed) for seed in range(RUNS)]
for name in results[0]:
    shared = results[0][name][0]
    if shared is not None:
        shared = np.mean([r[name][0] for r in results])
    errors = [r[name][1] for r in results]
    print(f'{name:18} shared={shared} error=${np.mean(errors):.2f} (min {min(errors):.2f}, max {max(errors):.2f})')
