import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, math, sys
sys.path.insert(0, os.path.join(HERE, '..', 'phase-7'))  # module lost, see README
from ag import *
print('== float16')
x=np.float16(6e-8); print(' smallest subnormal',np.finfo(np.float16).smallest_subnormal,'smallest normal',np.finfo(np.float16).tiny,'max',np.finfo(np.float16).max)
r=np.random.default_rng(0)
g=10**r.uniform(-10,-3,100000)    # gradient magnitudes
print(' share of gradients that round to zero in fp16',round(float((g.astype(np.float16)==0).mean()),3))
for s in (2**10,2**16,2**24):
    sg=(g*s).astype(np.float32); h=sg.astype(np.float16); back=h.astype(np.float64)/s
    print('  loss scale',s,'zero share',round(float((back==0).mean()),3),'overflow to inf share',round(float(np.isinf(h).mean()),3))
a=np.float16(1.0); u=np.float16(1e-4)
acc=np.float16(1.0)
for i in range(10000): acc=acc+np.float16(1e-4)
print(' add 1e-4 ten thousand times to 1.0 in fp16:',float(acc),'in fp32:',float(np.float32(1.0)+sum([np.float32(1e-4)]*10000)))
print('== data parallel: gradient average equals big batch gradient')
X=r.standard_normal((64,10)); y=r.standard_normal(64); w=r.standard_normal(10)
grad=lambda Xb,yb: 2*Xb.T@(Xb@w-yb)/len(yb)
full=grad(X,y); avg=np.mean([grad(X[i*16:(i+1)*16],y[i*16:(i+1)*16]) for i in range(4)],axis=0)
print(' max difference',float(np.abs(full-avg).max()))
print('== mixture of experts: 8 experts, top-1 routing, 8 clusters of linear tasks')
def make(seed):
    rr=np.random.default_rng(seed); C=rr.standard_normal((8,8))*2.5; A=rr.standard_normal((8,8,1))
    def data(n,rs):
        k=rs.integers(0,8,n); x=C[k]+rs.standard_normal((n,8))*0.5; y=np.einsum('ni,nio->no',x-C[k],A[k]); return x,y,k
    return data
data=make(1)
def train(kind,balance=0.0,steps=3000,seed=0,E=8,h=8):
    rr=np.random.default_rng(seed)
    def W(a,b): return T(rr.standard_normal((a,b))/math.sqrt(a),rg=True)
    if kind=='dense':
        H=h  # same ACTIVE parameters as one expert path
        w1=W(8,H); b1=T(np.zeros(H),rg=True); w2=W(H,1); ps=[w1,b1,w2]
        f=lambda x:(relu(T(x)@w1+b1)@w2, None)
    elif kind=='densebig':
        H=h*E; w1=W(8,H); b1=T(np.zeros(H),rg=True); w2=W(H,1); ps=[w1,b1,w2]
        f=lambda x:(relu(T(x)@w1+b1)@w2, None)
    else:
        gate=W(8,E); ex=[(W(8,h),T(np.zeros(h),rg=True),W(h,1)) for _ in range(E)]; ps=[gate]+[p for e in ex for p in e]
        def f(x):
            probs=softmax(T(x)@gate); top=probs.d.argmax(1)
            outs=stack([relu(T(x)@a+b)@c for a,b,c in ex],axis=1)          # n,E,1
            mask=np.eye(E)[top]
            sel=probs*T(mask); sel=sel/(sel.sum(axis=1,keepdims=True)+1e-9)
            # straight-through: weight of chosen expert is 1, gradient reaches the gate via its probability
            wgt=T(mask-0)+ (probs*T(mask))- T((probs.d*mask))
            return (outs*wgt.reshape(len(x),E,1)).sum(axis=1),(probs,top)
    o=Opt(ps,0.01,'adam')
    for t in range(steps):
        x,y,_=data(128,rr); o.zero(); pred,aux=f(x); L=((pred-T(y))**2).mean()
        if aux and balance:
            probs=aux[0]; share=np.bincount(aux[1],minlength=E)/len(x); L=L+(probs.mean(axis=0)*T(share)).sum()*(E*balance)
        L.backward(); o.step()
    x,y,k=data(4000,np.random.default_rng(99)); pred,aux=f(x); mse=float(((pred.d-y)**2).mean())
    use=None if aux is None else np.round(np.sort(np.bincount(aux[1],minlength=E)/4000)[::-1],2).tolist()
    return mse,use,int(sum(p.d.size for p in ps)),float((y**2).mean())
for name,kind,b in (('dense, active size','dense',0),('dense, all parameters','densebig',0),('MoE no balancing','moe',0),('MoE with balancing','moe',0.1)):
    res=[train(kind,b,seed=s) for s in range(3)]
    print(' ',name,'params',res[0][2],'test mse',[round(x[0],3) for x in res],'expert shares (seed 0)',res[0][1])
print('  variance of targets',round(train('dense',steps=1)[3],3))
