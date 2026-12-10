from lib10 import *
import warnings, copy; warnings.filterwarnings('ignore')
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
tr=gen(0,24,seed=1); te=gen(24,30,seed=2); y=np.log(tr['sold']/tr['L'])
Xa=X(tr,True); Xb=X(te,True); sc=StandardScaler().fit(Xa); A=sc.transform(Xa); B=sc.transform(Xb)
m=MLPRegressor(hidden_layer_sizes=(128,128),alpha=1e-3,max_iter=600,early_stopping=True,random_state=0).fit(A,y)
ev=lambda m: mae(te['L']*np.exp(m.predict(B)),te['sold'])
print('dense',ev(m),'params',sum(w.size for w in m.coefs_))
def prune_ft(m,frac,epochs=150):
    m2=copy.deepcopy(m); m2.set_params(early_stopping=False,learning_rate_init=3e-4,warm_start=True,max_iter=1)
    m2.best_loss_=1e9; m2.loss_curve_=[1e9]
    masks=[np.abs(w)>=np.quantile(np.abs(w),frac) for w in m2.coefs_]
    for w,mk in zip(m2.coefs_,masks): w*=mk
    print(' immediately after prune',round(ev(m2),3),end=' ')
    for ep in range(epochs):
        m2.partial_fit(A,y)
        for w,mk in zip(m2.coefs_,masks): w*=mk
    return m2
for fr in [0.5,0.8,0.9,0.95]:
    m2=prune_ft(m,fr); nz=sum((w!=0).sum() for w in m2.coefs_); print('prune',fr,'after fine-tune',round(ev(m2),3),'nonzero weights',nz)
