import numpy as np
X=np.array([[(i>>b)&1 for b in range(5,-1,-1)] for i in range(64)],float)
t=np.array([[float(all(r==r[::-1]))] for r in X])
sig=lambda z:1/(1+np.exp(-z))
def run(seed,sweeps=1425,eps=0.1,alpha=0.9,H=2):
    rng=np.random.default_rng(seed)
    W1=rng.uniform(-.3,.3,(6,H));b1=rng.uniform(-.3,.3,H);W2=rng.uniform(-.3,.3,(H,1));b2=rng.uniform(-.3,.3,1)
    P=[W1,b1,W2,b2];V=[np.zeros_like(p) for p in P];first=None
    for s in range(sweeps):
        h=sig(X@P[0]+P[1]);o=sig(h@P[2]+P[3])
        do=(o-t)*o*(1-o);dh=(do@P[2].T)*h*(1-h)
        G=[X.T@dh,dh.sum(0),h.T@do,do.sum(0)]
        for k in range(4):
            V[k]=-eps*G[k]+alpha*V[k];P[k]=P[k]+V[k]
        if first is None:
            o2=sig(sig(X@P[0]+P[1])@P[2]+P[3])
            if np.all((o2>0.5)==(t>0.5)): first=s+1
    o=sig(sig(X@P[0]+P[1])@P[2]+P[3])
    return int(((o>0.5)!=(t>0.5)).sum()),first,P
print('symmetric cases',int(t.sum()))
for sw in [1425,5000]:
    r=[run(s,sw) for s in range(200)]
    ok=[x for x in r if x[0]==0]
    print(sw,'solved',len(ok),'of 200','median first',np.median([x[1] for x in ok]),'unsolved errors counts',np.bincount([x[0] for x in r])[:10])
for H in [1,3,6]:
    r=[run(s,5000,H=H) for s in range(100)]
    print('H',H,'solved',sum(x[0]==0 for x in r))
r=[run(s,1425,alpha=0.0) for s in range(100)];print('no momentum 1425',sum(x[0]==0 for x in r))
r=[run(s,20000,alpha=0.0) for s in range(100)];print('no momentum 20000',sum(x[0]==0 for x in r))
for s in range(200):
    e,f,P=run(s,1425)
    if e==0:
        print('seed',s,'W1',np.round(P[0].T,1).tolist(),'b1',np.round(P[1],1),'W2',np.round(P[2].ravel(),1),'b2',np.round(P[3],1));break
