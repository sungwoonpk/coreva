import numpy as np, math
r=np.random.default_rng(0)
print('== facts seen once: facts with Zipf popularity, training mentions drawn from them')
N=20000; p=1/np.arange(1,N+1)**1.0; p/=p.sum()
for M in (5000,50000,500000):
    c=np.bincount(r.choice(N,M,p=p),minlength=N)
    seen=(c>0).mean(); once=(c==1).sum(); 
    # a learner that recalls a fact with certainty only if seen at least twice, and guesses among 1000 otherwise
    test=r.choice(N,100000,p=p); uni=r.integers(0,N,100000)
    for name,t in (('asked in proportion to popularity',test),('asked uniformly',uni)):
        k=c[t]; correct=np.where(k>=2,1.0,np.where(k==1,0.5,0.001))
        print(' mentions',M,name,'| share of facts seen',round(float(seen),3),'seen exactly once',int(once),'singletons/mentions',round(float(once/M),3),'| accuracy if always answering',round(float(correct.mean()),3))
print('== grading: expected score for answering vs saying "I do not know"')
for penalty in (0,1,3,9):
    print(' wrong answer costs',penalty,': answer when confidence >',round(penalty/(1+penalty),3), '| guess at confidence 0.2 worth',round(0.2*1-0.8*penalty,2))
