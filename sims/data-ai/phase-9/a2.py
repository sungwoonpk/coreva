import numpy as np, math
r=np.random.default_rng(0)
# candidate responses: features help, length, flattery
M=20000
help_=r.normal(0,1,M); length=r.normal(0,1,M); flat=r.normal(0,1,M)
F=np.stack([help_,length,flat,length**2,flat**2],1)
def gold(F): return F[:,0]-0.25*(F[:,1]-0.5)**2-0.15*np.maximum(F[:,2],0)**2      # what people really value
G=gold(F)
def collect(n,seed):
    rr=np.random.default_rng(seed); i=rr.integers(0,M,n); j=rr.integers(0,M,n)
    # people compare with noise and a bias toward longer and flattering answers
    s=lambda k: G[k]+0.35*F[k,1]+0.35*F[k,2]
    p=1/(1+np.exp(-2*(s(i)-s(j)))); w=rr.random(n)<p
    return np.where(w,i,j),np.where(w,j,i)
X=F[:,:3]                                                      # the reward model sees only the raw features, linearly
def fit_rm(win,lose,steps=3000,lr=0.1):
    th=np.zeros(3)
    for t in range(steps):
        d=X[win]-X[lose]; p=1/(1+np.exp(-(d@th))); th+=lr*((1-p)[:,None]*d).mean(0)
    return th
print('== reward model and over-optimization; gold reward of reference policy',round(float(G.mean()),3))
win,lose=collect(2000,1); th=fit_rm(win,lose); rm=X@th
acc=float((G[collect(5000,2)[0]]>G[collect(5000,2)[1]]).mean())
w2,l2=collect(5000,3); print(' reward model weights',np.round(th,2).tolist(),'agrees with held-out judgments',round(float((rm[w2]>rm[l2]).mean()),3),'corr with gold',round(float(np.corrcoef(rm,G)[0,1]),3))
for beta in (0,0.25,0.5,1,2,4,8,16):
    p=np.exp(beta*(rm-rm.max())); p/=p.sum()
    kl=float((p*np.log(p*M+1e-300)).sum())
    print(' strength',beta,'KL from reference',round(kl,2),'proxy reward',round(float(p@rm),3),'gold reward',round(float(p@G),3),'mean length',round(float(p@F[:,1]),2),'mean flattery',round(float(p@F[:,2]),2))
print('== DPO on the same pairs with a linear policy over the same features, beta 1')
def dpo(win,lose,beta=1.0,steps=3000,lr=0.1):
    th=np.zeros(3)
    for t in range(steps):
        d=X[win]-X[lose]; p=1/(1+np.exp(-beta*(d@th))); th+=lr*(beta*(1-p)[:,None]*d).mean(0)
    return th
for beta in (0.25,1.0,4.0):
    t2=dpo(win,lose,beta,steps=6000); s=X@t2; p=np.exp(s-s.max()); p/=p.sum()
    q=np.exp((rm-rm.max())/beta); q/=q.sum()
    print(' beta',beta,'policy weights',np.round(t2,2).tolist(),'gold',round(float(p@G),3),'| RLHF-style policy with strength 1/beta',round(float(q@G),3),'max difference in probability',float(f'{np.abs(p-q).max():.1e}'))
