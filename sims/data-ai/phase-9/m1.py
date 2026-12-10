import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, math, sys, time
sys.path.insert(0, os.path.join(HERE, '..', 'phase-7'))  # module lost, see README
from ag import *
from img import draw, CNN, S
t0=time.time()
SH=['horizontal bar','vertical bar','plus','square']; SZ=[3,5]; combos=[(s,z) for s in range(4) for z in range(2)]
HELD=[(2,1),(0,0)]     # never shown in training
def imgs(cs,r,noise=0.2):
    X=np.stack([draw(s,r,h=SZ[z]) for s,z in cs]); return (X+noise*r.standard_normal(X.shape))[:,None]
def run(seed):
    r=np.random.default_rng(seed); enc=CNN(seed=seed)
    Es=T(r.standard_normal((4,32))*0.3,rg=True); Ez=T(r.standard_normal((2,32))*0.3,rg=True); P=T(r.standard_normal((32,32))*0.18,rg=True)
    ps=enc.params()[:6]+[Es,Ez,P]; o=Opt(ps,0.003,'adam')
    train=[c_ for c_ in combos if c_ not in HELD]
    def img_emb(X):
        z=enc.body(X)@P; return z*((z*z).sum(axis=1,keepdims=True)+1e-8)**-0.5
    def txt_emb(cs):
        z=Es[np.array([s for s,_ in cs])]+Ez[np.array([z for _,z in cs])]; return z*((z*z).sum(axis=1,keepdims=True)+1e-8)**-0.5
    for t in range(1500):
        # one of each training combo per batch so every other caption in the batch is a true negative
        cs=[train[i] for i in r.permutation(len(train))]
        X=imgs(cs,r); o.zero()
        for p in enc.params(): p.g=None
        sim=(img_emb(X)@txt_emb(cs).swap(0,1))*10.0
        L=(xent(sim,np.arange(len(cs)))+xent(sim.swap(0,1),np.arange(len(cs))))*0.5; L.backward(); o.step()
    T_all=txt_emb(combos).d
    rr=np.random.default_rng(100)
    out={}
    for name,group in (('seen combinations',train),('held-out combinations',HELD)):
        cs=[group[i%len(group)] for i in range(800)]; pred=(img_emb(imgs(cs,rr)).d@T_all.T).argmax(1)
        out[name]=(float(np.mean([combos[p]==c_ for p,c_ in zip(pred,cs)])), float(np.mean([combos[p][0]==c_[0] for p,c_ in zip(pred,cs)])), float(np.mean([combos[p][1]==c_[1] for p,c_ in zip(pred,cs)])))
    return out
res=[run(s) for s in range(3)]
for k in res[0]:
    print(k,'(pick 1 of 8 captions): exact, shape right, size right',[round(float(np.mean([x[k][i] for x in res])),3) for i in range(3)],'t',round(time.time()-t0))
