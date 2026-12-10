from lib10 import *
tr = gen(0, 24, seed=1); te = gen(24, 30, seed=2)
r = tr['sold']/tr['L']
ab = lambda d: np.minimum(d['age']//2, 3).astype(int)
tab={}
for a in range(4):
  for c in [1,2,3,4]:
    for n in [0,1]:
      mk=(ab(tr)==a)&(tr['cond']==c)&(tr['newed']==n)
      tab[(a,c,n)]=np.median(r[mk]) if mk.sum()>3 else np.median(r[(tr['cond']==c)&(tr['newed']==n)])
p=te['L']*np.array([tab[(a,c,int(n))] for a,c,n in zip(ab(te),te['cond'],te['newed'])])
print('rule table w/ newed', mae(p,te['sold']))
# heuristic as feature: feed rule table prediction to ridge
import numpy as np
f_tr = np.log(tr['L']*np.array([tab[(a,c,int(n))] for a,c,n in zip(ab(tr),tr['cond'],tr['newed'])]))
f_te = np.log(p)
lr=Ridge(1).fit(np.column_stack([X(tr,True),f_tr]),np.log(r)); 
print('ridge + rule feature', mae(te['L']*np.exp(lr.predict(np.column_stack([X(te,True),f_te]))),te['sold']))
print('n rungs data sizes', len(r), len(te['sold']))
# training size curve for ridge vs table
for n in [100,300,1000,4800]:
    idx=np.arange(n); sub={k:v[idx] for k,v in tr.items()}
    lr=Ridge(1).fit(X(sub,True),np.log(sub['sold']/sub['L']))
    print(n,'ridge',mae(te['L']*np.exp(lr.predict(X(te,True))),te['sold']))
