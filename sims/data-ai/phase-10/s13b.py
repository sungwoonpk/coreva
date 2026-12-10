from lib10 import *
tr=gen(0,24,seed=1); te=gen(24,36,seed=2)
m=fit_hgb(tr,True); e=np.abs(pred(m,te,True)-te['sold']); print('sd',e.std(),'mean',e.mean(),'n',len(e))
rng=np.random.default_rng(0)
for n in [10,25,100,400,1200]:
    ms=[rng.choice(e,n).mean() for _ in range(2000)]; print(n,round(np.quantile(ms,.025),2),round(np.quantile(ms,.975),2))
# the model on price slices: share
for lo,hi in [(0,50),(50,100),(100,260)]:
    mk=(te['L']>=lo)&(te['L']<hi); print(lo,hi,round(mk.mean(),3),round(e[mk].mean(),2))
# relative error by price
rel=np.abs(pred(m,te,True)-te['sold'])/te['sold']
for lo,hi in [(0,50),(50,100),(100,260)]:
    mk=(te['L']>=lo)&(te['L']<hi); print('rel',lo,hi,round(rel[mk].mean()*100,1))
