import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, os.path.join(HERE, '..', 'phase-10'))
from lib10 import *
from sklearn.ensemble import HistGradientBoostingClassifier as HC
import itertools
d=gen(0,24,seed=1,drift=False,per_month=300); n=len(d['L'])
r=np.random.default_rng(3)
ask=d['fair']*np.exp(r.normal(0.04,0.15,n)); photos=r.integers(0,6,n); ship=r.integers(0,2,n)
z=-14*(ask/d['fair']-1.08)+0.35*photos+0.8*ship-1.2
y=(r.random(n)<1/(1+np.exp(-z))).astype(int)
F=np.column_stack([ask,photos,ship,X(d,True)])  # ask in dollars (mutable), photos, ship mutable
tr=np.arange(n)<int(.8*n); m=HC(max_iter=150,random_state=0).fit(F[tr],y[tr]); print('test acc',m.score(F[~tr],y[~tr]))
Fe=F[~tr]; p=m.predict_proba(Fe)[:,1]; low=np.where(p<0.4)[0]; print('listings with p<0.4:',len(low),'of',len(p))
def cf(x,allow):
    best=None
    pc=[1.0]+[1-k*0.02 for k in range(1,26)]   # ask multipliers down to -50%
    for pm in (pc if 'ask' in allow else [1.0]):
        for ph in (range(int(x[1]),6) if 'photos' in allow else [int(x[1])]):
            for sh in ([x[2],1] if 'ship' in allow else [x[2]]):
                z=x.copy(); z[0]=x[0]*pm; z[1]=ph; z[2]=sh
                if m.predict_proba(z.reshape(1,-1))[0,1]>=0.5:
                    cost=(1-pm)/0.5+(ph-x[1])/5+(sh-x[2])*0.5   # normalized change
                    if best is None or cost<best[0]: best=(cost,pm,ph,sh)
    return best
sample=low[:60]
for allow in [('ask',),('photos','ship'),('ask','photos','ship')]:
    res=[cf(Fe[i],allow) for i in sample]; ok=[x for x in res if x]
    print(allow,'found for',len(ok),'of',len(res),'| median ask cut',np.median([1-x[1] for x in ok]) if ok else None,'| share needing photos',np.mean([x[2]>Fe[sample[k]][1] for k,x in enumerate(res) if x]) if ok else None)
# example
i=sample[0]; x=Fe[i]; print('example ask',round(x[0],1),'photos',x[1],'ship',x[2],'p',round(p[i],2))
for allow in [('ask',),('photos','ship'),('ask','photos')]:
    b=cf(x,allow); print(allow,b and dict(new_ask=round(x[0]*b[1],1),photos=b[2],ship=b[3]))
# what the 'closest' ignoring mutability would be: change age
