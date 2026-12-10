import numpy as np
r=np.random.default_rng(0)
def vote(p,spread,n,common=0.0,T=100000):
    # answer 0 correct; wrong answers 1..spread; 'common' fraction of wrong answers go to answer 1
    u=r.random((T,n)); wrong=np.where(r.random((T,n))<common,1,r.integers(1,spread+1,(T,n))); ans=np.where(u<p,0,wrong)
    counts=np.stack([(ans==a).sum(1) for a in range(spread+1)],1)+r.random((T,spread+1))*0.01
    return float((counts.argmax(1)==0).mean())
for p,common in ((0.6,0.0),(0.4,0.0),(0.4,0.8),(0.3,0.0)):
    print('single-path accuracy',p,'common mistake share',common,{n:round(vote(p,9,n,common),3) for n in (1,5,11,41)})
