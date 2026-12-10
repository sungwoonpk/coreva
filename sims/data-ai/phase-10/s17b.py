from lib10 import *
import time
tr=gen(0,24,seed=1); V=gen(24,30,per_month=2000,seed=7); T=gen(24,30,per_month=2000,seed=8)
Xtr=X(tr,True); ytr=np.log(tr['sold']/tr['L']); XV=X(V,True); XT=X(T,True)
r0=np.random.default_rng(999); i0=r0.choice(len(ytr),len(ytr),replace=True); prod=HGB(max_iter=200,learning_rate=.08,max_leaf_nodes=15,random_state=0).fit(Xtr[i0],ytr[i0])
eV_p=np.abs(V['L']*np.exp(prod.predict(XV))-V['sold']); eT_p=np.abs(T['L']*np.exp(prod.predict(XT))-T['sold'])
print('prod true mae',eT_p.mean())
rng=np.random.default_rng(0)
cands=[]
t=time.time()
for i in range(120):
    idx=rng.choice(len(ytr),len(ytr),replace=True)
    m=HGB(max_iter=int(rng.integers(120,260)),learning_rate=10**rng.uniform(-1.3,-0.9),max_leaf_nodes=int(rng.integers(8,31)),random_state=i).fit(Xtr[idx],ytr[idx])
    eV=np.abs(V['L']*np.exp(m.predict(XV))-V['sold']); eT=np.abs(T['L']*np.exp(m.predict(XT))-T['sold'])
    cands.append((eV-eV_p, (eT-eT_p).mean()))
print('time',time.time()-t)
true=np.array([c[1] for c in cands]); print('true diff (cand-prod) mean',true.mean(),'sd',true.std(),'share truly better',np.mean(true<0))
for n in [100,300,1000,4000]:
    res={'always':[], 'better':[], 'ci':[]}
    for rep in range(20):
        sel=np.random.default_rng(rep).choice(len(V['sold']),n,replace=False)
        for ci_,(d,tr_) in enumerate(cands):
            x=d[sel]; mu=x.mean(); se=x.std()/np.sqrt(n)
            res['always'].append((True,tr_)); res['better'].append((mu<0,tr_)); res['ci'].append((mu+1.96*se<0,tr_))
    out=[]
    for k,v in res.items():
        prom=[t for p,t in v if p]; 
        out.append((k,len(prom)/len(v), np.mean(np.array(prom)>0) if prom else 0, np.mean(prom) if prom else 0))
    print(n,[(k,round(a,2),round(b,2),round(c,3)) for k,a,b,c in out])
