# A/B tests with no real difference, looked at several times, used in "Pitfalls of Online Experiments"
import numpy as np

N, RATE, RUNS = 4200, 0.20, 40_000    # sellers per group, true sale rate in both groups
rng = np.random.default_rng(0)

for looks in (1, 2, 5, 14, 30):
    ends = np.linspace(0, N, looks + 1).round().astype(int)
    a = b = 0
    flagged = np.zeros(RUNS, bool)
    for start, end in zip(ends[:-1], ends[1:]):
        a = a + rng.binomial(end - start, RATE, RUNS)
        b = b + rng.binomial(end - start, RATE, RUNS)
        p = (a + b) / (2 * end)
        se = np.sqrt(p * (1 - p) * 2 / end)
        flagged |= np.abs(b / end - a / end) > 1.96 * se    # p below 0.05
    print(f'{looks:3d} looks: {flagged.mean():.1%} false positives')
