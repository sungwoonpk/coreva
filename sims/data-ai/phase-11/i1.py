import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, os.path.join(HERE, '..', 'phase-10'))
from lib10 import *
from sklearn.ensemble import HistGradientBoostingClassifier as HC
from sklearn.inspection import permutation_importance
from sklearn.tree import DecisionTreeRegressor
from sklearn.linear_model import LogisticRegression
# --- A shortcut
def mk(d,seed):
    r=np.random.default_rng(seed); ask=d['fair']*np.exp(r.normal(0.03,0.15,len(d['fair'])))
    p=1/(1+np.exp(14*(ask/d['fair']-1.08))); y=(r.random(len(p))<p).astype(int)
    F=np.column_stack([np.log(ask/d['L']),X(d,True)]); return F,y
tr=gen(0,24,seed=1,drift=False,per_month=300); te=gen(0,24,seed=2,drift=False,per_month=300)
Ft,yt=mk(tr,5); Fe,ye=mk(te,6)
r=np.random.default_rng(9)
stamp_tr=np.where(r.random(len(yt))<0.9,yt,1-yt); stamp_te=r.integers(0,2,len(ye))
for name,(A,B) in {'without stamp':(Ft,Fe),'with stamp':(np.column_stack([Ft,stamp_tr]),np.column_stack([Fe,stamp_te]))}.items():
    m=HC(max_iter=150,random_state=0).fit(A,yt)
    print(name,'train-like acc (stamp still 90% aligned)', round(m.score(np.column_stack([Fe,np.where(r.random(len(ye))<0.9,ye,1-ye)]) if name=='with stamp' else Fe,ye),3),'| test acc', round(m.score(B,ye),3))
m=HC(max_iter=150,random_state=0).fit(np.column_stack([Ft,stamp_tr]),yt)
pi=permutation_importance(m,np.column_stack([Fe,np.where(np.random.default_rng(1).random(len(ye))<0.9,ye,1-ye)]),ye,n_repeats=5,random_state=0)
names=['log ask/list','log list','age','cond','s0','s1','s2','s3','s4','s5','newed','season','stamp']
order=np.argsort(-pi.importances_mean)[:4]; print([(names[i],round(pi.importances_mean[i],3)) for i in order])
# --- B interpretable models
trp=gen(0,24,seed=1); tep=gen(24,30,seed=2); y=np.log(trp['sold']/trp['L']); Xa=X(trp,True); Xb=X(tep,True)
ev=lambda p: mae(tep['L']*np.exp(p),tep['sold'])
rows=[]
rows.append(('Ridge, 11 weights',ev(Ridge(1).fit(Xa,y).predict(Xb))))
for d in [2,3,4,6]:
    t=DecisionTreeRegressor(max_depth=d,random_state=0).fit(Xa,y); rows.append((f'Decision tree depth {d}, {t.get_n_leaves()} leaves',ev(t.predict(Xb))))
cst=[[i] for i in range(Xa.shape[1])]
g=HGB(max_iter=200,learning_rate=.08,interaction_cst=cst,random_state=0).fit(Xa,y); rows.append(('Additive boosted model (no interactions)',ev(g.predict(Xb))))
f=HGB(max_iter=200,learning_rate=.08,random_state=0).fit(Xa,y); rows.append(('Boosted trees, full',ev(f.predict(Xb))))
for n,e in rows: print(f'{n:50s} {e:.2f}')
