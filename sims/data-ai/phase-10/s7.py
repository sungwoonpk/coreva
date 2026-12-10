import numpy as np
from sklearn.datasets import load_digits
from sklearn.neural_network import MLPClassifier
from sklearn.linear_model import LogisticRegression
d=load_digits(); X=d.images/16.0; y=d.target
def shift(imgs,dx,dy):
    out=np.zeros_like(imgs)
    H=8
    for i,im in enumerate(imgs):
        a=np.zeros((H,H)); 
        ys=slice(max(dy,0),H+min(dy,0)); yd=slice(max(-dy,0),H+min(-dy,0))
        xs=slice(max(dx,0),H+min(dx,0)); xd=slice(max(-dx,0),H+min(-dx,0))
        a[ys,xs]=im[yd,xd]; out[i]=a
    return out
rng=np.random.default_rng(0)
res={k:[] for k in ['plain_test','plain_shift','aug_test','aug_shift']}
for s in range(8):
    r=np.random.default_rng(s); idx=r.permutation(len(X)); tr=idx[:100]; te=idx[500:]
    Xt,yt=X[tr],y[tr]; Xe,ye=X[te],y[te]
    Xs=np.stack([shift(Xe[i:i+1],r.integers(-1,2),r.integers(-1,2))[0] for i in range(len(Xe))])
    shifts=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
    Xa=np.concatenate([shift(Xt,dx,dy) for dx,dy in shifts]); ya=np.tile(yt,5)
    def mk(): return MLPClassifier((64,),max_iter=800,random_state=s)
    m=mk().fit(Xt.reshape(len(Xt),-1),yt)
    res['plain_test'].append(m.score(Xe.reshape(len(Xe),-1),ye)); res['plain_shift'].append(m.score(Xs.reshape(len(Xs),-1),ye))
    m=mk().fit(Xa.reshape(len(Xa),-1),ya)
    res['aug_test'].append(m.score(Xe.reshape(len(Xe),-1),ye)); res['aug_shift'].append(m.score(Xs.reshape(len(Xs),-1),ye))
for k,v in res.items(): print(k,round(np.mean(v),4))
# model collapse
def collapse(gens,N,runs,rng):
    sds=np.zeros((runs,gens+1)); tails=np.zeros((runs,gens+1))
    for r in range(runs):
        x=rng.standard_t(4,N); 
        for g in range(gens+1):
            sds[r,g]=x.std(); tails[r,g]=np.mean(np.abs(x)>3)
            mu,sd=x.mean(),x.std(); x=rng.normal(mu,sd,N)
    return sds,tails
sds,tails=collapse(100,100,500,np.random.default_rng(1))
for g in [0,1,5,10,25,50,100]:
    print(g,'median sd',round(np.median(sds[:,g]),3),'mean tail',round(tails[:,g].mean(),4))
# true t4 sd, tail
x=np.random.default_rng(2).standard_t(4,2000000); print('t4 sd',x.std(),'tail',np.mean(np.abs(x)>3))
