import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor as HGB
from sklearn.linear_model import Ridge, LinearRegression

NS = 6
SUBJ_BASE = np.array([0.62, 0.55, 0.58, 0.50, 0.66, 0.52])

def gen(m0, m1, per_month=200, seed=0, drift=True, sale_month=18, age_shift=0.0, concept_from=None, extra_event=None):
    """Simulated textbook listings in months [m0, m1). Month 0 is September."""
    rng = np.random.default_rng(seed)
    out = {k: [] for k in ['month', 'L', 'age', 'cond', 'subj', 'newed', 'fair', 'sold']}
    for m in range(m0, m1):
        n = per_month
        L = np.clip(rng.lognormal(np.log(85), 0.45, n), 20, 260)
        # older books are listed more often as time goes on if drift
        age_mean = 2.5 + (0.04 * m if drift else 0) + age_shift
        age = np.clip(rng.gamma(2.0, age_mean / 2.0, n), 0, 9)
        cond = rng.choice([1, 2, 3, 4], n, p=[.08, .25, .42, .25])
        subj = rng.integers(0, NS, n)
        # a newer edition exists with probability growing with age
        newed = (rng.random(n) < np.clip(0.08 * age, 0, 0.7)).astype(float)
        season = 1 + 0.08 * np.cos(2 * np.pi * (m % 6) / 6)
        trend = 1 + 0.004 * m
        fair = (L * SUBJ_BASE[subj] * np.exp(-0.11 * age) * (0.62 + 0.10 * cond)
                * np.where(newed > 0, 0.45, 1.0) * season * trend)
        if drift and m >= sale_month:
            fair = np.where(subj == 2, fair * 0.72, fair)
        if concept_from is not None and m >= concept_from:
            fair = np.where(subj == 2, fair * 0.72, fair)
        if extra_event is not None and m >= extra_event[0]:
            fair = np.where(subj == extra_event[1], fair * extra_event[2], fair)
        sold = fair * np.exp(rng.normal(0, 0.09, n))
        for k, v in zip(out, [np.full(n, m), L, age, cond, subj, newed, fair, sold]):
            out[k].append(v)
    return {k: np.concatenate(v) for k, v in out.items()}

def X(d, hidden=False, season=True):
    cols = [np.log(d['L']), d['age'], d['cond']]
    for s in range(NS):
        cols.append((d['subj'] == s).astype(float))
    if hidden:
        cols.append(d['newed'])
    if season:
        cols.append(np.cos(2 * np.pi * (d['month'] % 6) / 6))
    return np.column_stack(cols)

def fit_hgb(d, hidden=False, seed=0, **kw):
    m = HGB(max_iter=kw.get('max_iter', 200), learning_rate=kw.get('lr', 0.08),
            max_leaf_nodes=kw.get('leaves', 15), random_state=seed)
    m.fit(X(d, hidden), np.log(d['sold'] / d['L']))
    return m

def pred(m, d, hidden=False):
    return d['L'] * np.exp(m.predict(X(d, hidden)))

def mae(a, b):
    return float(np.mean(np.abs(a - b)))
