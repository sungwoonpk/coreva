from lib10 import *
from sklearn.ensemble import HistGradientBoostingRegressor as H
tr = gen(0, 22, seed=1); cal = gen(22,24,seed=3); te = gen(24, 30, seed=2)
Xtr=X(tr,True); y=np.log(tr['sold']/tr['L'])
mid = H(max_iter=200,learning_rate=.08,random_state=0).fit(Xtr,y)
lo = H(loss='quantile',quantile=.1,max_iter=150,random_state=0).fit(Xtr,y)
hi = H(loss='quantile',quantile=.9,max_iter=150,random_state=0).fit(Xtr,y)
def P(m,d): return d['L']*np.exp(m.predict(X(d,True)))
pm,pl,ph = P(mid,te),P(lo,te),P(hi,te)
print('interval coverage test (nominal 80%)', np.mean((te['sold']>=pl)&(te['sold']<=ph)))
# conformalized using cal set
pmc, plc, phc = P(mid,cal),P(lo,cal),P(hi,cal)
s = np.maximum(plc-cal['sold'], cal['sold']-phc)
q = np.quantile(s, np.ceil((len(s)+1)*.8)/len(s))
print('conformal adjust $', q, 'coverage', np.mean((te['sold']>=pl-q)&(te['sold']<=ph+q)))
w = (ph+q)-(pl-q)
print('median width', np.median(w), 'mean sold', te['sold'].mean())
err = np.abs(pm-te['sold'])
# rule fallback: age x cond median ratio table from train
r = tr['sold']/tr['L']
ab=lambda d: np.minimum(d['age']//2,3).astype(int)
tab={(a,c):np.median(r[(ab(tr)==a)&(tr['cond']==c)]) for a in range(4) for c in [1,2,3,4]}
prule = te['L']*np.array([tab[(a,c)] for a,c in zip(ab(te),te['cond'])]); erule=np.abs(prule-te['sold'])
print('rule mae', erule.mean(), 'model mae', err.mean())
order = np.argsort(w)
for cov in [1.0,.9,.8,.7,.5]:
    k=int(cov*len(w)); sel=np.zeros(len(w),bool); sel[order[:k]]=True
    mixed = np.where(sel, err, erule)
    print(f'autofill {cov*100:.0f}%: model-share mae {err[sel].mean():.2f} within5 {np.mean(err[sel]<=5)*100:.0f}% | rest(rule) mae {erule[~sel].mean() if (~sel).any() else 0:.2f} | overall mae {mixed.mean():.2f}  width cut {w[order[k-1]]:.1f}')
# dollars-off for sellers: share with error > $10
print('share err>10', np.mean(err>10), 'err>20', np.mean(err>20))
