"""How often t-tests call two equally good models different.

Model A sees one noisy reading of a hidden signal and model B sees another
reading with the same noise, so by symmetry neither method is better.

Used in: comparing-models.
"""
import numpy as np
from scipy import stats

TRIALS = 1000


def fit(x, y):
    """Logistic regression with a tiny L2 penalty, by Newton's method."""
    w = np.zeros(x.shape[1])
    for _ in range(8):
        p = 1 / (1 + np.exp(-np.clip(x @ w, -30, 30)))
        gradient = x.T @ (p - y) + 0.1 * w
        hessian = (x * (p * (1 - p))[:, None]).T @ x + 0.1 * np.eye(len(w))
        w -= np.linalg.solve(hessian, gradient)
    return w


def difference(a, b, y, train, test):
    """Accuracy of model A minus accuracy of model B on the test rows."""
    right = [((x[test] @ fit(x[train], y[train]) > 0) == y[test]).mean() for x in (a, b)]
    return right[0] - right[1]


def calls_different(d, test_share):
    """Run the plain and the corrected t-test on the differences."""
    k, variance = len(d), np.var(d, ddof=1)
    if variance < 1e-20:
        return False, False
    out = []
    for factor in (1 / k, 1 / k + test_share):
        t = np.mean(d) / np.sqrt(factor * variance)
        out.append(2 * stats.t.sf(abs(t), k - 1) < 0.05)
    return tuple(out)


def run(rows):
    counts = np.zeros((2, 2))
    for seed in range(TRIALS):
        rng = np.random.default_rng(seed)
        signal, other = rng.normal(size=(2, rows))
        y = rng.random(rows) < 1 / (1 + np.exp(-(1.5 * signal + other - 1.5)))
        a, b = (np.column_stack([np.ones(rows), signal + rng.normal(size=rows), other])
                for _ in range(2))

        # 10-fold cross-validation
        folds = np.array_split(rng.permutation(rows), 10)
        d = [difference(a, b, y, np.concatenate(folds[:i] + folds[i + 1:]), folds[i])
             for i in range(10)]
        counts[0] += calls_different(d, 1 / 9)

        # 30 random splits, 90% train and 10% test
        d = []
        for _ in range(30):
            order = rng.permutation(rows)
            cut = rows // 10
            d.append(difference(a, b, y, order[cut:], order[:cut]))
        counts[1] += calls_different(d, 1 / 9)
    return counts / TRIALS


for rows in (200, 1000):
    (cv_plain, cv_fixed), (split_plain, split_fixed) = run(rows)
    print(f'{rows} rows, 10-fold:          plain {cv_plain:.1%}  corrected {cv_fixed:.1%}')
    print(f'{rows} rows, 30 random splits: plain {split_plain:.1%}  corrected {split_fixed:.1%}')
