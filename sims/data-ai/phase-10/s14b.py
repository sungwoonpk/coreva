import numpy as np
from sklearn.linear_model import LinearRegression
rng=np.random.default_rng(14)
D=720; idx=np.zeros(D)
for d in range(1,D): idx[d]=0.97*idx[d-1]+rng.normal(0,0.03)
print('index sd',idx.std())
n=20000; day=rng.integers(30,D,n); y=idx[day]+rng.normal(0,0.06,n)
train=day<500; test=~train
def fit(f): 
    return LinearRegression().fit(f[train].reshape(-1,1),y[train])
def m(model,f): return np.mean(np.abs(model.predict(f[test].reshape(-1,1))-y[test]))*100
fresh=idx[day]; model=fit(fresh)
print('no feature (mean)',np.mean(np.abs(y[test]-y[train].mean()))*100)
print('A same logic fresh',m(model,fresh))
for r in [1,3,7,14,30]:
    stale=idx[(day//r)*r]; print('stale refresh every',r,'days:',round(m(model,stale),2))
avg30=np.array([idx[d-29:d+1].mean() for d in day]); print('B online defines it as 30-day average',m(model,avg30))
f=fresh.copy(); miss=rng.random(n)<0.15; f[miss]=0; print('C 15% of lookups miss and default to 0',m(model,f))
print('D units mismatch (percent vs fraction)',m(model,fresh*100))
leak=np.array([idx[max(d-7,0):d+8].mean() for d in day]); ml=fit(leak); print('E trained on window including next 7 days: offline',m(ml,leak),'served fresh',m(ml,fresh))
print('coef',model.coef_,'leaky coef',ml.coef_)
