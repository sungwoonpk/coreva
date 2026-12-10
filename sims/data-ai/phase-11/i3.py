import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, os.path.join(HERE, '..', 'phase-10'))
from lib10 import *
import itertools, time
trp=gen(0,24,seed=1); tep=gen(24,30,seed=2); y=np.log(trp['sold']/trp['L'])
names=['log list','age','cond','s0','s1','s2','s3','s4','s5','newed','season']
Xa=X(trp,True); Xb=X(tep,True)
f=HGB(max_iter=200,learning_rate=.08,random_state=0).fit(Xa,y)
# subject one-hot as 1 group feature for readability: features: logL, age, cond, subject(6 cols), newed, season  -> 6 groups
groups=[[0],[1],[2],[3,4,5,6,7,8],[9],[10]]; gn=['list price','age','condition','subject','new edition','season']
bg=Xa[np.random.default_rng(0).choice(len(Xa),100,replace=False)]
def value(x,S):
    Z=bg.copy()
    for g in S: Z[:,groups[g]]=x[groups[g]]
    return f.predict(Z).mean()
def shapley(x):
    n=len(groups); phi=np.zeros(n); cache={}
    def v(S):
        k=tuple(sorted(S))
        if k not in cache: cache[k]=value(x,k)
        return cache[k]
    from math import factorial
    for i in range(n):
        others=[j for j in range(n) if j!=i]
        for r in range(n):
            for S in itertools.combinations(others,r):
                w=factorial(r)*factorial(n-r-1)/factorial(n)
                phi[i]+=w*(v(S+(i,))-v(S))
    return phi,v(()),v(tuple(range(n)))
# example listing: newed=1, old book
i=np.where((tep['newed']==1)&(tep['age']>5)&(tep['cond']==3))[0][0]
x=Xb[i]; phi,base,full=shapley(x)
print('listing',dict(L=round(tep['L'][i],0),age=round(tep['age'][i],1),cond=tep['cond'][i],subj=tep['subj'][i],newed=tep['newed'][i]))
print('base (avg log ratio)',round(base,3),'pred',round(full,3),'sum phi',round(phi.sum(),3),'check',round(base+phi.sum()-full,6))
print('suggested price',round(tep['L'][i]*np.exp(full),1),'baseline price at avg',round(tep['L'][i]*np.exp(base),1))
print({n:round(p,3) for n,p in zip(gn,phi)}, 'in $ approx at this list price:',{n:round(tep['L'][i]*np.exp(base)*(np.exp(p)-1),1) for n,p in zip(gn,phi)})
# LIME-like: perturb around x with gaussian noise on continuous + random flips, weighted by distance kernel, ridge on groups (use continuous features only for simplicity)
def lime(x,seed,n=500,width=0.75):
    r=np.random.default_rng(seed)
    # sample from background rows mixed with x: each group kept as x with prob .5 else replaced from random bg row
    mask=r.random((n,len(groups)))<0.5
    Z=bg[r.integers(0,len(bg),n)].copy()
    for gi,g in enumerate(groups):
        keep=mask[:,gi]; Z[np.ix_(keep,g)]=x[g]
    yv=f.predict(Z); d=1-mask.mean(1); w=np.exp(-(d**2)/(width**2))
    A=np.column_stack([mask.astype(float)]); m=Ridge(1.0).fit(A,yv,sample_weight=w); return m.coef_
for n_samp in [50,200,1000]:
    co=np.array([lime(x,s,n=n_samp) for s in range(30)])
    top=co.argmax(0) if False else np.abs(co).argmax(1)
    print('LIME-like samples',n_samp,'top feature counts',{gn[k]:int((top==k).sum()) for k in range(6)},'sd of newed coef',round(co[:,4].std(),3),'mean',round(co[:,4].mean(),3))
# 3 listings: do shapley top feature
print('--- agreement over 40 random listings')
rng=np.random.default_rng(5); ids=rng.choice(len(Xb),40,replace=False)
agree_top={50:[],200:[],1000:[]}; runs_agree={50:[],200:[],1000:[]}; close=[]
for i in ids:
    x=Xb[i]; phi,_,_=shapley(x); st=np.argsort(-np.abs(phi))
    close.append(abs(phi[st[0]])/max(abs(phi[st[1]]),1e-9))
    for n_samp in [50,200,1000]:
        c1=lime(x,1,n=n_samp); c2=lime(x,2,n=n_samp)
        agree_top[n_samp].append(np.abs(c1).argmax()==st[0]); runs_agree[n_samp].append(np.abs(c1).argmax()==np.abs(c2).argmax())
for n_samp in [50,200,1000]: print(n_samp,'LIME top = Shapley top',np.mean(agree_top[n_samp]),'two LIME runs same top',np.mean(runs_agree[n_samp]))
print('listings where top feature is < 1.5x the second',np.mean(np.array(close)<1.5))
