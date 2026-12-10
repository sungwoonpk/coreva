import numpy as np
from sklearn.linear_model import LogisticRegression
rng=np.random.default_rng(5)
n=3000
z=np.clip(rng.normal(2.7,0.85,n),0.5,4.5)
true=np.clip(np.round(z),1,4).astype(int)
def annot(sd, k, rng):
    return np.clip(np.round(z[:,None]+rng.normal(0,sd,(n,k))),1,4).astype(int)
def kappa(a,b):
    po=np.mean(a==b); pe=sum(np.mean(a==c)*np.mean(b==c) for c in range(1,5)); return (po-pe)/(1-pe)
for sd in [0.7,0.35]:
    L=annot(sd,5,rng)
    print('sd',sd,'single acc',np.mean(L[:,0]==true), 'kappa pair',kappa(L[:,0],L[:,1]))
    # majority of 3 (median)
    for k in [1,3,5]:
        maj=np.median(L[:,:k],axis=1).round().astype(int) if k>1 else L[:,0]
        # mode
        mode=np.array([np.bincount(r,minlength=5).argmax() for r in L[:,:k]])
        print('  k',k,'acc mode',np.mean(mode==true),'exact agree share (all k same)',np.mean((L[:,:k]==L[:,[0]]).all(axis=1)))
    # within one grade
    print('  within1 single', np.mean(np.abs(L[:,0]-true)<=1))
# active learning
def run(strategy,budget,seed):
    r=np.random.default_rng(seed)
    N=4000; Xp=r.normal(0,1,(N,2)); w=np.array([1.5,-1.0]); p=1/(1+np.exp(-(Xp@w+0.3)*2.0)); y=(r.random(N)<p).astype(int)
    Xt=r.normal(0,1,(4000,2)); pt=1/(1+np.exp(-(Xt@w+0.3)*2.0)); yt=(r.random(4000)<pt).astype(int)
    idx=list(r.choice(N,10,replace=False))
    while len(set(y[idx]))<2: idx=list(r.choice(N,10,replace=False))
    while len(idx)<budget:
        m=LogisticRegression().fit(Xp[idx],y[idx])
        if strategy=='random': c=r.integers(N)
        else:
            pr=m.predict_proba(Xp)[:,1]; u=np.abs(pr-0.5); u[idx]=9; c=int(np.argmin(u))
        if c not in idx: idx.append(c)
    m=LogisticRegression().fit(Xp[idx],y[idx]); return m.score(Xt,yt)
for b in [20,40,80,160,320]:
    a=np.mean([run('random',b,s) for s in range(30)]); u=np.mean([run('unc',b,s) for s in range(30)])
    print(b,'random',round(a,4),'uncertainty',round(u,4))
# best possible accuracy
r=np.random.default_rng(1); Xt=r.normal(0,1,(200000,2)); pt=1/(1+np.exp(-(Xt@np.array([1.5,-1.0])+0.3)*2)); print('bayes',np.mean(np.maximum(pt,1-pt)))
