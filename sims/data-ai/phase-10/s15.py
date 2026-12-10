from lib10 import *
import hashlib
tr=gen(0,24,seed=1); te=gen(24,30,seed=2)
def sub(d,mask): return {k:v[mask] for k,v in d.items()}
prod=fit_hgb(tr,True); pp=pred(prod,te,True); ep=np.abs(pp-te['sold'])
def slices(e): 
    out={}
    for s in range(6): out[f'subj{s}']=e[te['subj']==s].mean()
    for lo,hi in [(0,50),(50,100),(100,260)]: out[f'price{lo}']=e[(te['L']>=lo)&(te['L']<hi)].mean()
    for c in [1,2,3,4]: out[f'cond{c}']=e[te['cond']==c].mean()
    return out
sp=slices(ep); print('prod',ep.mean())
cands={}
for name,mask in [('last12',tr['month']>=12),('last6',tr['month']>=18),('last3',tr['month']>=21),('last2',tr['month']>=22)]:
    m=fit_hgb(sub(tr,mask),True); e=np.abs(pred(m,te,True)-te['sold']); cands[name]=e
# ridge no subject
cols=[0,1,2]+list(range(9,11))
lr=Ridge(1).fit(X(tr,True)[:,cols],np.log(tr['sold']/tr['L'])); e=np.abs(te['L']*np.exp(lr.predict(X(te,True)[:,cols]))-te['sold']); cands['ridge_nosubj']=e
# hgb few trees
m=HGB(max_iter=25,learning_rate=.08,random_state=0).fit(X(tr,True),np.log(tr['sold']/tr['L'])); cands['hgb25']=np.abs(pred(m,te,True)-te['sold'])
for n,e in cands.items():
    s=slices(e); worst=max(s,key=lambda k:s[k]/sp[k]); print(n,'overall',round(e.mean(),2),'worst slice',worst,round(s[worst],2),'vs prod',round(sp[worst],2),'ratio',round(s[worst]/sp[worst],2))
# repro hash
import numpy as np
def h(m): 
    return hashlib.sha256(np.round(m.predict(X(te,True)),12).tobytes()).hexdigest()[:8]
m1=fit_hgb(tr,True,seed=0); m2=fit_hgb(tr,True,seed=0); m3=fit_hgb(tr,True,seed=1)
print('hash same seed',h(m1),h(m2),'other seed',h(m3))
from sklearn.neural_network import MLPRegressor
Xa=X(tr,True)
def mh(seed): 
    m=MLPRegressor(hidden_layer_sizes=(16,),max_iter=100,random_state=seed).fit(Xa,np.log(tr['sold']/tr['L'])); return hashlib.sha256(np.round(m.predict(X(te,True)),12).tobytes()).hexdigest()[:8]
print('mlp',mh(0),mh(0),mh(1))
