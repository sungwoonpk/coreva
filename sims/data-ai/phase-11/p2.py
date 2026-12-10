import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, os.path.join(HERE, '..', 'phase-10'))
from lib10 import *
import numpy as np, warnings; warnings.filterwarnings('ignore')
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import dp_accounting
from dp_accounting import rdp
d=gen(0,60,seed=1,drift=False,per_month=400); n=len(d['L']); r=np.random.default_rng(3)
ask=d['fair']*np.exp(r.normal(0.03,0.15,n)); y=(r.random(n)<1/(1+np.exp(14*(ask/d['fair']-1.08)))).astype(int)
F=np.column_stack([np.log(ask/d['L']),X(d,True)]); F=StandardScaler().fit_transform(F)
perm=np.random.default_rng(1).permutation(n); F=F[perm]; y=y[perm]
tr=np.arange(n)<20000; te=np.arange(n)>=n-4000
Xt,yt=F[tr],y[tr]; Xe,ye=F[te],y[te]
print('non-private LR acc',LogisticRegression(max_iter=500).fit(Xt,yt).score(Xe,ye),'N',len(yt),'dim',F.shape[1])
def dpsgd(sigma,C=1.0,steps=500,q=0.01,lr=0.5,seed=0):
    rng=np.random.default_rng(seed); w=np.zeros(F.shape[1]+1); N=len(yt); A=np.column_stack([Xt,np.ones(N)])
    for t in range(steps):
        idx=np.where(rng.random(N)<q)[0]
        if len(idx)==0: continue
        a=A[idx]; p=1/(1+np.exp(-a@w)); g=(p-yt[idx])[:,None]*a
        nrm=np.linalg.norm(g,axis=1,keepdims=True); g=g/np.maximum(1,nrm/C)
        gs=g.sum(0)+rng.normal(0,sigma*C,len(w)); w-=lr*gs/(q*N)
    return w
def acc(w): return np.mean(((np.column_stack([Xe,np.ones(len(ye))])@w)>0)==ye)
for sigma in [0.0,0.5,1.0,2.0,4.0,8.0]:
    a=np.mean([acc(dpsgd(sigma,seed=s)) for s in range(4)])
    if sigma>0:
        acct=rdp.RdpAccountant(); acct.compose(dp_accounting.PoissonSampledDpEvent(0.01,dp_accounting.GaussianDpEvent(sigma)),500); eps=acct.get_epsilon(1e-5)
    else: eps=float('inf')
    print(f'sigma {sigma}: eps {eps:.2f} acc {a:.3f}')
# smaller data: N=2000
print('--- N=2000')
Xt,yt=F[:2000],y[:2000]
print('non-private',LogisticRegression(max_iter=500).fit(Xt,yt).score(Xe,ye))
for sigma in [1.0,2.0]:
    q=0.05; a=np.mean([acc(dpsgd(sigma,q=q,steps=200,seed=s)) for s in range(4)])
    acct=rdp.RdpAccountant(); acct.compose(dp_accounting.PoissonSampledDpEvent(q,dp_accounting.GaussianDpEvent(sigma)),200); print('sigma',sigma,'eps',round(acct.get_epsilon(1e-5),2),'acc',round(a,3))
