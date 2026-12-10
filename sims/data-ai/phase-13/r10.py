from world import *
obs,w=make(); T=np.clip(w['true'],1,5); pop=w['pop']
r=np.random.default_rng(0)
aff=(w['P']@w['Q'].T)*0.45
U=obs[:,0].astype(int); I=obs[:,1].astype(int); y=obs[:,2]
n=np.bincount(U,minlength=NU)
# propensity by Monte Carlo of the logging rule
W=pop[None,:]*np.exp(0.8*aff); W/=W.sum(1,keepdims=True)
prop=np.zeros((NU,NI))
for u in range(NU):
    c=np.zeros(NI)
    for t in range(400): c[r.choice(NI,n[u],replace=False,p=W[u])]+=1
    prop[u]=(c+0.5)/401
p=prop[U,I]
print('true mean over all pairs',T.mean().round(3),'| naive mean of logged',y.mean().round(3))
print('IPS (Horvitz-Thompson)',(y/p).sum()/(NU*NI),'| self-normalised IPS',(y/p).sum()/(1/p).sum(),'| smallest propensity',p.min())
for clip in [0.02,0.05,0.1]:
    q=np.maximum(p,clip); print('clip',clip,'SNIPS',(y/q).sum()/(1/q).sum())
