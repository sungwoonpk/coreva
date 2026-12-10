from lib10 import *
import warnings; warnings.filterwarnings('ignore')
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
import time
tr=gen(0,24,seed=1); te=gen(24,30,seed=2); y=np.log(tr['sold']/tr['L'])
def go(extra):
    r=np.random.default_rng(3)
    Xa=X(tr,True); Xb=X(te,True)
    if extra: Xa=np.column_stack([Xa,r.normal(0,1,(len(Xa),extra))]); Xb=np.column_stack([Xb,r.normal(0,1,(len(Xb),extra))])
    out={}
    t=HGB(max_iter=200,learning_rate=.08,random_state=0).fit(Xa,y); out['hgb']=mae(te['L']*np.exp(t.predict(Xb)),te['sold'])
    out['ridge']=mae(te['L']*np.exp(Ridge(1).fit(Xa,y).predict(Xb)),te['sold'])
    sc=StandardScaler().fit(Xa); t0=time.time()
    ms=[]
    for s in range(3):
        m=MLPRegressor(hidden_layer_sizes=(64,64),alpha=1e-3,max_iter=500,early_stopping=True,random_state=s).fit(sc.transform(Xa),y); ms.append(mae(te['L']*np.exp(m.predict(sc.transform(Xb))),te['sold']))
    out['mlp']=np.mean(ms); return out
for e in [0,20,60]: print(e,{k:round(v,2) for k,v in go(e).items()})
