import numpy as np
NU,NI,K=1200,500,4
def make(seed=0):
    r=np.random.default_rng(seed)
    P=r.normal(0,1,(NU,K)); Q=r.normal(0,1,(NI,K))
    bu=r.normal(0,0.35,NU); bi=r.normal(0,0.45,NI)
    pop=r.lognormal(0,1.0,NI); pop/=pop.sum()
    aff=P@Q.T*0.45
    true=3.4+bu[:,None]+bi[None,:]+aff
    # which pairs get rated: popularity and liking (not at random)
    obs=[]
    for u in range(NU):
        n=int(np.clip(r.lognormal(3.0,0.6),8,150))
        w=pop*np.exp(0.8*aff[u]); w/=w.sum()
        items=r.choice(NI,n,replace=False,p=w)
        for t,i in enumerate(items):
            rating=float(np.clip(np.round(true[u,i]+r.normal(0,0.6)),1,5))
            obs.append((u,i,rating,r.random()))
    obs=np.array(obs)
    return obs,dict(P=P,Q=Q,true=true,pop=pop)
def split(obs,seed=1,frac=0.2):
    r=np.random.default_rng(seed); m=r.random(len(obs))<frac
    tr=obs[~m]; te=obs[m]
    return tr,te
def matrix(tr):
    R=np.zeros((NU,NI)); M=np.zeros((NU,NI),bool)
    u=tr[:,0].astype(int); i=tr[:,1].astype(int); R[u,i]=tr[:,2]; M[u,i]=True
    return R,M
def rmse(pred,te):
    u=te[:,0].astype(int); i=te[:,1].astype(int); return float(np.sqrt(np.mean((np.clip(pred[u,i],1,5)-te[:,2])**2)))
def biases(R,M,lam_i=10,lam_u=15):
    mu=R[M].mean()
    bi=((R-mu)*M).sum(0)/(lam_i+M.sum(0))
    bu=((R-mu-bi[None,:])*M).sum(1)/(lam_u+M.sum(1))
    return mu,bu,bi
