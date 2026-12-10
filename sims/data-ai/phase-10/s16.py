from lib10 import *
import warnings, pickle, time; warnings.filterwarnings('ignore')
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
tr=gen(0,24,seed=1); te=gen(24,30,seed=2); y=np.log(tr['sold']/tr['L'])
Xa=X(tr,True); Xb=X(te,True); sc=StandardScaler().fit(Xa); A=sc.transform(Xa); B=sc.transform(Xb)
best=None
for H in [(64,64),(128,128)]:
    m=MLPRegressor(hidden_layer_sizes=H,alpha=1e-3,max_iter=600,early_stopping=True,random_state=0).fit(A,y)
    e=mae(te['L']*np.exp(m.predict(B)),te['sold']); print(H,'mae',round(e,3),'params',sum(w.size for w in m.coefs_)+sum(b.size for b in m.intercepts_))
    if H==(64,64): best=m
m=best
W=[w.copy() for w in m.coefs_]; Bs=[b.copy() for b in m.intercepts_]
def fwd(W,Bs,Z):
    h=Z
    for i,(w,b) in enumerate(zip(W,Bs)):
        h=h@w+b
        if i<len(W)-1: h=np.maximum(h,0)
    return h.ravel()
base=mae(te['L']*np.exp(fwd(W,Bs,B)),te['sold']); print('fp32 numpy',base)
def quant(w,bits):
    qmax=2**(bits-1)-1; s=np.abs(w).max()/qmax; return np.round(w/s).clip(-qmax-1,qmax)*s
for bits in [16,8,6,4,3,2]:
    if bits==16: Wq=[w.astype(np.float16).astype(np.float32) for w in W]
    else: Wq=[quant(w,bits) for w in W]
    print('bits',bits,'mae',round(mae(te['L']*np.exp(fwd(Wq,Bs,B)),te['sold']),3))
def prune(w,frac):
    t=np.quantile(np.abs(w),frac); return np.where(np.abs(w)>=t,w,0)
for fr in [0.5,0.8,0.9,0.95]:
    Wp=[prune(w,fr) for w in W]; print('prune',fr,'mae',round(mae(te['L']*np.exp(fwd(Wp,Bs,B)),te['sold']),3))
# prune + int8
Wp=[quant(prune(w,0.8),8) for w in W]; print('prune80+int8',round(mae(te['L']*np.exp(fwd(Wp,Bs,B)),te['sold']),3))
# sizes
print('params',sum(w.size for w in W)+sum(b.size for b in Bs))
from sklearn.ensemble import HistGradientBoostingRegressor as HG
hg=HGB(max_iter=200,learning_rate=.08,random_state=0).fit(Xa,y); print('hgb pickle bytes',len(pickle.dumps(hg)))
r=Ridge(1).fit(Xa,y); print('ridge pickle',len(pickle.dumps(r)), 'coef count',r.coef_.size)
# latency numpy fwd one row
one=B[:1]; t=time.perf_counter()
for _ in range(2000): fwd(W,Bs,one)
print('numpy fwd ms',(time.perf_counter()-t)/2000*1000)
