import numpy as np
from sklearn.linear_model import LogisticRegression
def graph(seed,n=900,C=3,pin=0.03,pout=0.004,sig=0.25,d=16):
    r=np.random.default_rng(seed)
    y=r.integers(0,C,n)
    mu=r.normal(0,1,(C,d))
    X=mu[y]*sig+r.normal(0,1,(n,d))
    P=np.where(y[:,None]==y[None,:],pin,pout)
    A=(np.triu(r.random((n,n)),1)<P*np.triu(np.ones((n,n)),1)).astype(float); A=np.triu(A,1); A=A+A.T
    return A,X,y
def norm(A):
    Ah=A+np.eye(len(A)); d=Ah.sum(1); D=1/np.sqrt(d); return D[:,None]*Ah*D[None,:]
def softmax(z): z=z-z.max(1,keepdims=True); p=np.exp(z); return p/p.sum(1,keepdims=True)
def train(S,X,y,tr,layers,h=16,epochs=200,lr=0.02,wd=5e-4,seed=0,residual=False):
    r=np.random.default_rng(seed); C=y.max()+1
    dims=[X.shape[1]]+[h]*(layers-1)+[C]
    W=[r.normal(0,np.sqrt(2/(a+b)),(a,b)) for a,b in zip(dims[:-1],dims[1:])]
    m=[0*w for w in W];v=[0*w for w in W]
    Y=np.eye(C)[y]
    for t in range(1,epochs+1):
        H=[X];Z=[]
        for i,w in enumerate(W):
            z=S@H[-1]@w; Z.append(z)
            if i<len(W)-1: H.append(np.maximum(z,0))
        P=softmax(Z[-1]); G=(P-Y); mask=np.zeros(len(y)); mask[tr]=1; G*=mask[:,None]/len(tr)
        grads=[None]*len(W)
        for i in range(len(W)-1,-1,-1):
            SG=S.T@G
            grads[i]=H[i].T@SG+wd*W[i]
            if i>0: G=(SG@W[i].T)*(Z[i-1]>0)
        for i in range(len(W)):
            m[i]=.9*m[i]+.1*grads[i]; v[i]=.999*v[i]+.001*grads[i]**2
            W[i]-=lr*(m[i]/(1-.9**t))/(np.sqrt(v[i]/(1-.999**t))+1e-8)
    H=X
    for i,w in enumerate(W):
        z=S@H@w; H=np.maximum(z,0) if i<len(W)-1 else z
    return z
def labelprop(A,y,tr,iters=50,alpha=0.9):
    S=norm(A); C=y.max()+1; Y=np.zeros((len(y),C)); Y[tr,y[tr]]=1; F=Y.copy()
    for _ in range(iters): F=alpha*S@F+(1-alpha)*Y
    return F.argmax(1)
def run(per_class=10,seeds=5,**kw):
    res={}
    for s in range(seeds):
        A,X,y=graph(s,**kw); r=np.random.default_rng(100+s)
        tr=np.concatenate([r.choice(np.where(y==c)[0],per_class,replace=False) for c in range(3)]); te=np.setdiff1d(np.arange(len(y)),tr)
        S=norm(A); I=np.eye(len(y))
        acc=lambda p: (p[te]==y[te]).mean()
        res.setdefault('features only (logistic regression)',[]).append(acc(LogisticRegression(max_iter=1000).fit(X[tr],y[tr]).predict(X)))
        res.setdefault('graph only (label propagation)',[]).append(acc(labelprop(A,y,tr)))
        res.setdefault('network without edges, 2 layers',[]).append(acc(train(I,X,y,tr,2,seed=s).argmax(1)))
        for L in [1,2,3,4,6,8]:
            res.setdefault(f'GCN {L} layers',[]).append(acc(train(S,X,y,tr,L,seed=s).argmax(1)))
    return {k:round(float(np.mean(v)),3) for k,v in res.items()}
print('avg degree',graph(0)[0].sum(1).mean())
for k,v in run().items(): print(k,v)
