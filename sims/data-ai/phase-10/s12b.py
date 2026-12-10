from lib10 import *
tr=gen(0,24,seed=1); te=gen(24,30,seed=2)
m=fit_hgb(tr,False); p=pred(m,te,False); r=p-te['sold']
o=np.argsort(-r)[:50]; u=np.argsort(r)[:50]
print('top50 over-predictions: newed share',te['newed'][o].mean(),'mean resid',r[o].mean(),'subj2 share',np.mean(te['subj'][o]==2))
print('top50 under-predictions: newed share',te['newed'][u].mean(),'mean resid',r[u].mean())
print('overall newed share',te['newed'].mean())
# error by month in test, and proportion of residual variance explained by newed
import numpy as np
tot=np.sum(r**2); within=sum(np.sum((r[te['newed']==k]-r[te['newed']==k].mean())**2) for k in [0,1]); print('share of squared residual explained by newed group means',1-within/tot)
# after fix: top overpredictions
m2=fit_hgb(tr,True); p2=pred(m2,te,True); r2=p2-te['sold']
o2=np.argsort(-r2)[:50]; print('after fix top50 over: subj2 share',np.mean(te['subj'][o2]==2), 'mean resid',r2[o2].mean())
tot=np.sum(r2**2); 
within=sum(np.sum((r2[te['subj']==k]-r2[te['subj']==k].mean())**2) for k in range(6)); print('after fix: share of squared resid explained by subject',1-within/tot)
# does month matter within subj2
for mo in [24,26,28,29]:
    mk=(te['subj']==2)&(te['month']==mo); print('subj2 month',mo,'bias',round(r2[mk].mean(),2))
# training: how many subj2 listings after sale in train
print('train subj2 post-shift share',np.mean((tr['subj']==2)&(tr['month']>=18))/np.mean(tr['subj']==2))
# fix attempt: add feature "months since shift"? simply retrain on months 18-24 only for subject... test: train on 12-24
tr2={k:v[tr['month']>=12] for k,v in tr.items()}; m3=fit_hgb(tr2,True); p3=pred(m3,te,True); print('train last 12 months mae',mae(p3,te['sold']),'subj2 bias',np.mean((p3-te['sold'])[te['subj']==2]))
