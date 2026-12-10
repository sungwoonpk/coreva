from lib10 import *
import time
from sklearn.neighbors import KNeighborsRegressor
from sklearn.ensemble import RandomForestRegressor
tr = gen(0, 24, seed=1); te = gen(24, 30, seed=2)
Xtr = X(tr, True); y = np.log(tr['sold']/tr['L']); Xte = X(te, True)
one = {k: v[:1] for k, v in te.items()}
Xone = X(one, True)
def lat(m, n=300):
    m.predict(Xone)
    t=time.perf_counter()
    for _ in range(n): m.predict(Xone)
    return (time.perf_counter()-t)/n*1000
def lat_batch(m):
    t=time.perf_counter(); m.predict(Xte); return (time.perf_counter()-t)/len(Xte)*1e6
models = {'Ridge': Ridge(1.0), 'HistGB 200 trees': HGB(max_iter=200, random_state=0),
          'Random forest 300 trees': RandomForestRegressor(300, min_samples_leaf=3, n_jobs=1, random_state=0),
          'kNN k=10': KNeighborsRegressor(10)}
print('train n', len(y))
for n, m in models.items():
    m.fit(Xtr, y)
    p = te['L']*np.exp(m.predict(Xte))
    print(f'{n:26s} mae {mae(p, te["sold"]):.2f} single-ms {lat(m):.3f} batch-us/row {lat_batch(m):.1f}')
# break-even: cost per wrong suggestion
# value: seller edits when error > 5 dollars; share within $5
m = models['HistGB 200 trees']; p = te['L']*np.exp(m.predict(Xte))
for t in [2,5,10]: print('within', t, np.mean(np.abs(p-te['sold'])<=t))
