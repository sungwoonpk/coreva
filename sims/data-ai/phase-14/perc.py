import numpy as np
S=20
def stim(rng,n):
    X=np.zeros((n,S,S));y=rng.integers(0,2,n)
    for i in range(n):
        r=rng.integers(0,S-3);c=rng.integers(0,S-12)
        patch=X[i,r:r+3,c:c+12]; patch[:]=1
        if y[i]: X[i]=X[i].T
    flip=rng.random(X.shape)<0.02
    X=np.abs(X-flip)
    return X.reshape(n,-1),2*y-1
def perceptron(F,y,G,yt,epochs=30):
    w=np.zeros(F.shape[1]+1);F=np.c_[F,np.ones(len(F))];G=np.c_[G,np.ones(len(G))]
    rng=np.random.default_rng(1);acc=[]
    for e in range(epochs):
        for i in rng.permutation(len(F)):
            if y[i]*(F[i]@w)<=0: w+=y[i]*F[i]
        acc.append(np.mean(np.sign(G@w)==yt))
    return np.mean(acc[-5:])
res={}
for seed in range(5):
    rng=np.random.default_rng(seed)
    X,y=stim(rng,1000);T,yt=stim(rng,2000)
    res.setdefault('pixels',[]).append(perceptron(X,y,T,yt))
    for n in [10,50,200,1000,4000]:
        W=np.zeros((n,S*S))
        for k in range(n):
            idx=rng.choice(S*S,8,replace=False);W[k,idx[:5]]=1;W[k,idx[5:]]=-1
        F=(X@W.T>=2).astype(float);G=(T@W.T>=2).astype(float)
        res.setdefault(n,[]).append(perceptron(F,y,G,yt))
for k,v in res.items(): print(k,round(100*np.mean(v),1),round(100*min(v),1),round(100*max(v),1))
