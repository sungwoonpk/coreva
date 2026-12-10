import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, math, time, sys
sys.path.insert(0, os.path.join(HERE, '..', 'phase-7'))  # module lost, see README
from ag import *
from tf import TF
from rnn import clip
t0=time.time()
K=8; PAIRS=12
def batch(n,r,noise=0.0):
    maps=r.integers(0,2,(n,K))
    syms=r.integers(0,K,(n,PAIRS)); labs=maps[np.arange(n)[:,None],syms]
    shown=np.where(r.random((n,PAIRS))<noise,1-labs,labs)
    seq=np.zeros((n,2*PAIRS),int); seq[:,0::2]=syms; seq[:,1::2]=8+shown
    return seq,syms,labs
def train_icl(steps=3000,seed=0):
    r=np.random.default_rng(seed); m=TF(10,2,d=48,heads=4,layers=2,pos='learned',L=2*PAIRS,causal=True,seed=seed); o=Opt(m.params(),0.003,'adam')
    for t in range(steps):
        seq,syms,labs=batch(64,r); o.zero(); out=m(seq); L=xent(out[:,0::2],labs); L.backward(); clip(m.params()); o.step()
    return m
def evaluate(m,noise=0.0,seed=9):
    r=np.random.default_rng(seed); seq,syms,labs=batch(4000,r,noise); pred=m(seq).d[:,0::2].argmax(2)
    seen=np.array([[syms[i,j] in syms[i,:j] for j in range(PAIRS)] for i in range(len(seq))])
    return pred,labs,seen
m=train_icl(); pred,labs,seen=evaluate(m)
print('== in-context learning: accuracy on the label of the next symbol, by number of previous examples; t',round(time.time()-t0))
for j in (0,1,2,4,8,11):
    a=(pred[:,j]==labs[:,j]); s=seen[:,j]
    print(' examples',j,'all',round(float(a.mean()),3),'symbol seen before',round(float(a[s].mean()),3) if s.any() else None,'unseen',round(float(a[~s].mean()),3) if (~s).any() else None,'share seen',round(float(s.mean()),3))
for noise in (0.1,0.5):
    pred,labs,seen=evaluate(m,noise); a=(pred[:,11]==labs[:,11]); print(' demonstration labels flipped with prob',noise,'accuracy at 11 examples',round(float(a.mean()),3),'seen',round(float(a[seen[:,11]].mean()),3))
print('== chain of thought: sum of N digits mod 10')
def cot_data(n,N,r,scratch):
    d=r.integers(0,10,(n,N))
    ps=np.cumsum(d,axis=1)%10
    if scratch:  # d1 .. dN '=' p1 .. pN
        seq=np.concatenate([d,np.full((n,1),10),ps],axis=1); inp=seq[:,:-1]; tgt=seq[:,1:]; mask=np.zeros_like(tgt,dtype=bool); mask[:,N:]=True
    else:        # d1 .. dN '=' answer
        seq=np.concatenate([d,np.full((n,1),10),ps[:,-1:]],axis=1); inp=seq[:,:-1]; tgt=seq[:,1:]; mask=np.zeros_like(tgt,dtype=bool); mask[:,N:]=True
    return d,inp,tgt,mask,ps[:,-1]
def train_cot(N,scratch,steps,seed=0):
    r=np.random.default_rng(seed); m=TF(11,10,d=48,heads=4,layers=2,pos='learned',L=2*N+2,causal=True,seed=seed); o=Opt(m.params(),0.003,'adam')
    for t in range(steps):
        d,inp,tgt,mask,ans=cot_data(64,N,r,scratch); o.zero(); out=m(inp)
        rows,cols=np.nonzero(mask); L=xent(out[(rows,cols)],tgt[rows,cols]); L.backward(); clip(m.params()); o.step()
    rr=np.random.default_rng(99); d,inp,tgt,mask,ans=cot_data(1000,N,rr,scratch)
    if not scratch:
        pred=m(inp).d[:,N].argmax(1)
    else:
        cur=inp[:,:N+1]
        for i in range(N):
            nxt=m(cur).d[:,-1].argmax(1); cur=np.concatenate([cur,nxt[:,None]],axis=1)
        pred=cur[:,-1]
    return float((pred==ans).mean())
for N in (3,6,10):
    for scratch in (False,True):
        a=[train_cot(N,scratch,2500,s) for s in range(2)]
        print(' N',N,'with steps' if scratch else 'answer only','final-answer accuracy',[round(x,3) for x in a],'t',round(time.time()-t0),flush=True)
