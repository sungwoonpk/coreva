import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, os.path.join(HERE, '..', 'phase-10'))
from lib10 import *
trp=gen(0,24,seed=1); tep=gen(24,30,seed=2); y=np.log(trp['sold']/trp['L'])
Xa=X(trp,True); Xb=X(tep,True)
def score(m,Xt,d): return mae(d['L']*np.exp(m.predict(Xt)),d['sold'])
def perm(m,Xt,d,cols,reps=3):
    r=np.random.default_rng(0); b=score(m,Xt,d); o=[]
    for _ in range(reps):
        Z=Xt.copy(); i=r.permutation(len(Z)); Z[:,cols]=Z[i][:,cols]; o.append(score(m,Z,d)-b)
    return np.mean(o)
r=np.random.default_rng(2)
# proxy for age: year of edition (age + noise) available in test too
proxy_a=Xa[:,1]+r.normal(0,0.3,len(Xa)); proxy_b=Xb[:,1]+np.random.default_rng(3).normal(0,0.3,len(Xb))
XA=np.column_stack([Xa,proxy_a]); XB=np.column_stack([Xb,proxy_b])
cols_no_age=[i for i in range(12) if i!=1]; cols_no_proxy=list(range(11))
mA=HGB(max_iter=200,learning_rate=.08,random_state=0).fit(XA[:,cols_no_proxy],y)   # uses age
mB=HGB(max_iter=200,learning_rate=.08,random_state=0).fit(XA[:,cols_no_age],y)     # uses proxy instead
print('model A (age)  mae',round(score(mA,XB[:,cols_no_proxy],tep),3),'importance age',round(perm(mA,XB[:,cols_no_proxy],tep,[1]),2))
ia=cols_no_age.index(11); print('model B (proxy) mae',round(score(mB,XB[:,cols_no_age],tep),3),'importance proxy',round(perm(mB,XB[:,cols_no_age],tep,[ia]),2),'importance of age column? n/a')
# random labels model: importance on train vs test
ys=np.random.default_rng(5).permutation(y)
mR=HGB(max_iter=200,learning_rate=.08,random_state=0).fit(Xa,ys)
print('random-label model: train mae',round(score(mR,Xa,trp),2),'test mae',round(score(mR,Xb,tep),2))
for j,n in [(1,'age'),(2,'cond'),(9,'newed')]:
    print(n,'importance on train',round(perm(mR,Xa,trp,[j]),2),'on test',round(perm(mR,Xb,tep,[j]),2))
print('normal model for comparison: age importance train',round(perm(HGB(max_iter=200,learning_rate=.08,random_state=0).fit(Xa,y),Xa,trp,[1]),2))
