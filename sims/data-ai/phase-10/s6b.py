import numpy as np
from sklearn.linear_model import LogisticRegression
def world(n,seed,d=8):
    r=np.random.default_rng(seed); X=r.normal(0,1,(n,d)); w=np.array([1.2,-0.8,0.6,0.5,-0.4,0.3,0,0])
    p=1/(1+np.exp(-(X@w)*1.8)); y=(r.random(n)<p).astype(int); return X,y
Xte,yte=world(20000,99)
cov=np.array([0.5,0.4,0.3,0.6,0.2]); acc=np.array([0.90,0.75,0.65,0.58,0.80])
def lfs(y,r):
    n=len(y); V=np.full((n,5),-1)
    for j in range(5):
        fire=r.random(n)<cov[j]; right=r.random(n)<acc[j]
        V[:,j]=np.where(fire,np.where(right,y,1-y),-1)
    return V
def majority(V):
    s1=(V==1).sum(1); s0=(V==0).sum(1); return np.where(s1>s0,1,np.where(s0>s1,0,-1))
def label_model(V,iters=50):
    a=np.full(5,0.7); 
    for _ in range(iters):
        ll1=np.zeros(len(V)); ll0=np.zeros(len(V))
        for j in range(5):
            f=V[:,j]!=-1
            ll1+=np.where(f,np.where(V[:,j]==1,np.log(a[j]),np.log(1-a[j])),0)
            ll0+=np.where(f,np.where(V[:,j]==0,np.log(a[j]),np.log(1-a[j])),0)
        p1=1/(1+np.exp(ll0-ll1))
        for j in range(5):
            f=V[:,j]!=-1
            a[j]=np.clip((p1[f]*(V[f,j]==1)+(1-p1[f])*(V[f,j]==0)).sum()/f.sum(),0.51,0.99)
    return p1,a
out={k:[] for k in ['mv_acc','mv_cov','lm_acc','end_mv','end_lm','hand200','hand1000','hand5000','oracle']}
for s in range(10):
    X,y=world(5000,s); r=np.random.default_rng(500+s); V=lfs(y,r)
    mv=majority(V); c=mv!=-1
    out['mv_cov'].append(c.mean()); out['mv_acc'].append((mv[c]==y[c]).mean())
    p1,a=label_model(V); lm=(p1>.5).astype(int); out['lm_acc'].append((lm==y).mean())
    out['end_mv'].append(LogisticRegression(max_iter=500).fit(X[c],mv[c]).score(Xte,yte))
    # weighted: train on soft labels via duplicated rows with weights
    Xd=np.vstack([X,X]); yd=np.r_[np.ones(len(X)),np.zeros(len(X))]; wd=np.r_[p1,1-p1]
    out['end_lm'].append(LogisticRegression(max_iter=500).fit(Xd,yd,sample_weight=wd).score(Xte,yte))
    for k,nn in [('hand200',200),('hand1000',1000),('hand5000',5000)]:
        out[k].append(LogisticRegression(max_iter=500).fit(X[:nn],y[:nn]).score(Xte,yte))
    out['oracle'].append(LogisticRegression(max_iter=500).fit(X,y).score(Xte,yte))
for k,v in out.items(): print(k,round(np.mean(v),4))
print('lm accs est last', np.round(a,2), 'true', acc)
