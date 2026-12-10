from lib10 import *
from sklearn.ensemble import HistGradientBoostingClassifier as HC
def mk(d,seed):
    r=np.random.default_rng(seed); ask=d['fair']*np.exp(r.normal(0.03,0.15,len(d['fair'])))
    p=1/(1+np.exp(14*(ask/d['fair']-1.08))); y=(r.random(len(p))<p).astype(int)
    F=np.column_stack([np.log(ask/d['L']),X(d,True)]); return F,y
tr=gen(0,24,seed=1,drift=False,per_month=400); Ft,yt=mk(tr,5)
te=gen(0,24,seed=2,drift=False,per_month=400); Fe,ye=mk(te,6)
print('train prior',yt.mean(),'test natural prior',ye.mean())
# split train into fit and holdout (for confusion matrix)
n=len(yt); idx=np.random.default_rng(0).permutation(n); a,b=idx[:n//2],idx[n//2:]
clf=HC(max_iter=150,random_state=0).fit(Ft[a],yt[a])
# confusion on holdout b
pb=clf.predict(Ft[b]); C=np.zeros((2,2))
for yh in [0,1]:
    for yy in [0,1]: C[yh,yy]=np.mean((pb==yh)&(yt[b]==yy))  # joint P(yhat,y)
Cc=C/C.sum(0,keepdims=True)  # P(yhat|y)
print('train-prior',yt[a].mean())
rng=np.random.default_rng(1)
for target in [0.2,0.4,0.58,0.75,0.9]:
    pos=np.where(ye==1)[0]; neg=np.where(ye==0)[0]
    N=1500; npos=int(N*target); 
    sel=np.r_[rng.choice(pos,npos,replace=True),rng.choice(neg,N-npos,replace=True)]
    F,y=Fe[sel],ye[sel]
    p=clf.predict_proba(F)[:,1]; pred=(p>.5).astype(int)
    mu=np.array([np.mean(pred==0),np.mean(pred==1)])
    q=np.linalg.solve(Cc,mu); q=np.clip(q,0,None); q/=q.sum()
    # prior correction of probabilities
    pi_tr=yt[a].mean(); pi_te=q[1]
    odds=p/(1-p)*(pi_te/(1-pi_te))/(pi_tr/(1-pi_tr)); pc=odds/(1+odds)
    brier=lambda pp: np.mean((pp-y)**2)
    print(f'true prior {y.mean():.2f} | mean predicted {p.mean():.2f} | BBSE estimate {q[1]:.2f} | accuracy {np.mean(pred==y):.3f} | brier raw {brier(p):.3f} corrected {brier(pc):.3f} | mean corrected {pc.mean():.2f}')
