import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, os.path.join(HERE, '..', 'phase-10'))
from lib10 import *
from sklearn.inspection import permutation_importance, partial_dependence
import itertools
trp=gen(0,24,seed=1); tep=gen(24,30,seed=2); y=np.log(trp['sold']/trp['L'])
names=['log list','age','cond','s0','s1','s2','s3','s4','s5','newed','season']
Xa=X(trp,True); Xb=X(tep,True)
f=HGB(max_iter=200,learning_rate=.08,random_state=0).fit(Xa,y)
def score(m,Xt): return -mae(tep['L']*np.exp(m.predict(Xt)),tep['sold'])
# permutation importance in dollars of added error
def perm(m,Xt,cols,reps=5,seed=0):
    r=np.random.default_rng(seed); base=-score(m,Xt); out=[]
    for _ in range(reps):
        Z=Xt.copy(); idx=r.permutation(len(Z)); Z[:,cols]=Z[idx][:,cols]; out.append(-score(m,Z)-base)
    return np.mean(out)
print('baseline mae',-score(f,Xb))
imp={n:perm(f,Xb,[i]) for i,n in enumerate(names)}
print('permutation importance (added $ error):',{k:round(v,2) for k,v in sorted(imp.items(),key=lambda kv:-kv[1])})
# subject as a group
print('subject group',round(perm(f,Xb,[3,4,5,6,7,8]),2))
# correlated copy of age
r=np.random.default_rng(2)
Xa2=np.column_stack([Xa,Xa[:,1]+r.normal(0,0.3,len(Xa))]); Xb2=np.column_stack([Xb,Xb[:,1]+np.random.default_rng(3).normal(0,0.3,len(Xb))])
f2=HGB(max_iter=200,learning_rate=.08,random_state=0).fit(Xa2,y)
print('with copy of age: mae',-score(f2,Xb2),'age',round(perm(f2,Xb2,[1]),2),'age copy',round(perm(f2,Xb2,[11]),2),'both together',round(perm(f2,Xb2,[1,11]),2))
# PDP age
ages=np.arange(0,9,1.0); pdp=[]
for a in ages:
    Z=Xb.copy(); Z[:,1]=a; pdp.append(np.mean(tep['L']*np.exp(f.predict(Z))))
print('PDP age -> mean suggested price',np.round(pdp,1))
# ICE spread at age 6 for newed vs not
Z=Xb.copy(); Z[:,1]=6; p6=tep['L']*np.exp(f.predict(Z)); print('mean at age 6',p6.mean(), 'newed=0',p6[tep['newed']==0].mean(),'newed=1',p6[tep['newed']==1].mean())
# PDP in correlated region: real avg price at age 6 vs PDP
mk=(tep['age']>=5.5)&(tep['age']<6.5); print('actual mean sold age~6',tep['sold'][mk].mean(),'n',mk.sum(),'PDP',pdp[6])
# Rashomon: 30 bootstrap models
rng=np.random.default_rng(0); imps=[];maes=[]
for i in range(30):
    idx=rng.choice(len(y),len(y)); m=HGB(max_iter=200,learning_rate=.08,random_state=i).fit(Xa[idx],y[idx])
    maes.append(-score(m,Xb)); imps.append([perm(m,Xb,[j],reps=2) for j in range(11)])
imps=np.array(imps); print('rashomon mae range',min(maes),max(maes))
from scipy.stats import spearmanr
rho=[spearmanr(imps[a],imps[b])[0] for a,b in itertools.combinations(range(30),2)]
print('mean rank corr of importances between model pairs',np.mean(rho),'min',np.min(rho))
for j,n in enumerate(names): print(n,'importance range',round(imps[:,j].min(),2),round(imps[:,j].max(),2),'rank range',int(np.min((-imps).argsort(1).argsort(1)[:,j])+1),int(np.max((-imps).argsort(1).argsort(1)[:,j])+1))
