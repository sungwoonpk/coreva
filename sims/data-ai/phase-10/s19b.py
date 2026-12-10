from lib10 import *
import warnings, copy; warnings.filterwarnings('ignore')
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
al=gen(0,24,seed=31,drift=False,per_month=400); te=gen(24,30,seed=32,drift=False,per_month=400)
def sub(d,mask): return {k:v[mask] for k,v in d.items()}
A=sub(al,al['subj']<3); B=sub(al,al['subj']>=3); tA=sub(te,te['subj']<3); tB=sub(te,te['subj']>=3)
sc=StandardScaler().fit(X(al,True))
f=lambda d: sc.transform(X(d,True)); t=lambda d: np.log(d['sold']/d['L'])
ev=lambda m,d: mae(d['L']*np.exp(m.predict(f(d))),d['sold'])
def mk(): return MLPRegressor(hidden_layer_sizes=(64,64),alpha=1e-3,learning_rate_init=0.003,max_iter=1,warm_start=True,random_state=0)
def train(m,d,epochs):
    m.best_loss_=1e9; m.loss_curve_=[1e9]
    for _ in range(epochs): m.partial_fit(f(d),t(d))
    return m
m=train(mk(),A,200); print('after task A: err on A',round(ev(m,tA),2),'on B',round(ev(m,tB),2))
mB=train(copy.deepcopy(m),B,200); print('fine-tune on B only: err A',round(ev(mB,tA),2),'B',round(ev(mB,tB),2))
# replay 10% of A
rep=sub(A,np.random.default_rng(0).random(len(A['sold']))<0.1)
Bmix={k:np.concatenate([B[k],rep[k]]) for k in B}
mR=train(copy.deepcopy(m),Bmix,200); print('fine-tune on B + 10% replay of A: err A',round(ev(mR,tA),2),'B',round(ev(mR,tB),2))
mJ=train(mk(),{k:np.concatenate([A[k],B[k]]) for k in A},200); print('joint training: A',round(ev(mJ,tA),2),'B',round(ev(mJ,tB),2))
# fine tune with fewer epochs
for ep in [10,50]:
    mm=train(copy.deepcopy(m),B,ep); print('fine-tune B',ep,'epochs: A',round(ev(mm,tA),2),'B',round(ev(mm,tB),2))
print('untrained on B err on B was',round(ev(m,tB),2))
