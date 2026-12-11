"""Ridge and lasso on 60 rows with 25 features, 20 of them pure noise.

Used in: regularization.
"""
import numpy as np
from sklearn.linear_model import Lasso, LinearRegression, Ridge

ROWS, FEATURES, NOISE_SD = 60, 25, 2.0  # noise variance 4 is the error floor
REAL = np.array([3.0, 2.5, 2.0, 1.0, 0.7])
WEIGHTS = np.concatenate([REAL, np.zeros(FEATURES - len(REAL))])
RUNS = 200


def draw(rng, rows):
    x = rng.normal(size=(rows, FEATURES))
    return x, x @ WEIGHTS + rng.normal(0, NOISE_SD, rows)


def run(model, seed):
    rng = np.random.default_rng(seed)
    x, y = draw(rng, ROWS)
    new_x, new_y = draw(rng, 2000)
    model.fit(x, y)
    w = model.coef_
    return (
        np.mean((model.predict(x) - y) ** 2),
        np.mean((model.predict(new_x) - new_y) ** 2),
        np.abs(w[len(REAL):]).sum(),
        *(np.abs(w) > 1e-8).astype(float),
    )


def report(name, model):
    r = np.mean([run(model, seed) for seed in range(RUNS)], axis=0)
    kept = r[3:]
    print(f'{name:12} train={r[0]:.2f} fresh={r[1]:.2f} noise_size={r[2]:.2f} '
          f'real_kept={kept[:5].sum():.1f} noise_kept={kept[5:].sum():.1f} '
          f'real_each={np.round(kept[:5], 2).tolist()}')


report('ridge 0', LinearRegression())
for lam in (1, 3, 5, 10, 20, 60, 200, 1000):
    report(f'ridge {lam}', Ridge(alpha=lam))
for lam in (0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0, 2.0):
    report(f'lasso {lam}', Lasso(alpha=lam, max_iter=100000))
