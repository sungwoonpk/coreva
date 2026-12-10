# best-of-n with an imperfect verifier
import numpy as np
r=np.random.default_rng(0)
def bo(p,n,fp,fn,T=200000):
    correct=r.random((T,n))<p
    accept=np.where(correct,r.random((T,n))>=fn,r.random((T,n))<fp)
    # take first accepted; else the first sample
    first=np.where(accept.any(1),accept.argmax(1),0)
    return float(correct[np.arange(T),first].mean())
print('== best of n with a verifier; single-attempt success 0.3')
for fp,fn in ((0.0,0.0),(0.05,0.05),(0.2,0.1),(0.5,0.1)):
    print(' false accept',fp,'false reject',fn,{n:round(bo(0.3,n,fp,fn),3) for n in (1,4,16,64)}, 'limit',round(0.3*(1-fn)/(0.3*(1-fn)+0.7*fp+1e-12),3))
