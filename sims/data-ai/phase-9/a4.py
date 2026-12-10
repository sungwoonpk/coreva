import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, math, sys
sys.path.insert(0, os.path.join(HERE, '..', 'phase-7'))  # module lost, see README
from ag import *
from nn import MLP, spirals, train, acc
W_=128
def f_src(X): return np.sin(X@A1).sum(1,keepdims=True)/2
r=np.random.default_rng(0); A1=r.standard_normal((8,4)); B1=r.standard_normal((8,1))*1.0; B2=r.standard_normal((8,1))
def f_tgt(X): return f_src(X)+ (X@B1)*np.tanh(X@B2)*0.6
def data(f,n,seed):
    X=np.random.default_rng(seed).standard_normal((n,8)); return X,f(X)
def mse(pred,y): return float(((pred-y)**2).mean())
class Net:
    def __init__(s,seed=0):
        rr=np.random.default_rng(seed); sz=[8,W_,W_,W_,1]
        s.W=[T(rr.standard_normal((a,b))*math.sqrt(2/a),rg=True) for a,b in zip(sz,sz[1:])]; s.b=[T(np.zeros(b),rg=True) for b in sz[1:]]; s.lora=None
    def add_lora(s,rank,seed=1):
        rr=np.random.default_rng(seed); s.lora=[(T(rr.standard_normal((w.shape[0],rank))*0.1,rg=True),T(np.zeros((rank,w.shape[1])),rg=True)) for w in s.W]
    def __call__(s,x):
        h=T(x)
        for i,(w,b) in enumerate(zip(s.W,s.b)):
            z=h@w+b
            if s.lora: z=z+(h@s.lora[i][0])@s.lora[i][1]
            h=relu(z) if i<len(s.W)-1 else z
        return h
    def copy(s):
        n=Net(); 
        for a,b in zip(n.W+n.b,s.W+s.b): a.d=b.d.copy()
        return n
def fit(net,params,X,y,steps,lr=0.003,seed=0):
    rr=np.random.default_rng(seed); o=Opt(params,lr,'adam')
    for t in range(steps):
        i=rr.integers(0,len(X),min(64,len(X))); 
        for p in net.W+net.b: p.g=None
        o.zero(); ((net(X[i])-T(y[i]))**2).mean().backward(); o.step()
base=Net(); X,y=data(f_src,20000,1); fit(base,base.W+base.b,X,y,4000)
Xs,ys=data(f_src,4000,8); Xt,yt=data(f_tgt,4000,9)
total=sum(p.d.size for p in base.W+base.b)
print('== LoRA: base source error',round(mse(base(Xs).d,ys),4),'; on target task',round(mse(base(Xt).d,yt),4),'; variance of target',round(float(yt.var()),3),'; params',total)
for n in (100,1000):
    Xa,ya=data(f_tgt,n,5)
    full=base.copy(); fit(full,full.W+full.b,Xa,ya,1500,0.001); print(' n',n,'full fine-tune',total,'test mse',round(mse(full(Xt).d,yt),4),'source mse after',round(mse(full(Xs).d,ys),4))
    head=base.copy(); fit(head,[head.W[-1],head.b[-1]],Xa,ya,1500,0.01); print(' n',n,'last layer only',W_+1,'test mse',round(mse(head(Xt).d,yt),4))
    for rank in (1,4,16):
        m=base.copy(); m.add_lora(rank); ps=[p for pair in m.lora for p in pair]; fit(m,ps,Xa,ya,1500,0.003)
        print(' n',n,'LoRA rank',rank,sum(p.d.size for p in ps),'test mse',round(mse(m(Xt).d,yt),4))
    sc=Net(7); fit(sc,sc.W+sc.b,Xa,ya,1500); print(' n',n,'from scratch',total,'test mse',round(mse(sc(Xt).d,yt),4))
print('== quantization of a trained classifier')
Xc,yc=spirals(4000,1,noise=0.15); Xe,ye=spirals(4000,2,noise=0.15)
tea=MLP([2,128,128,128,3],seed=0); train(tea,Xc,yc,3000,lr=0.003); print(' float accuracy',round(acc(tea,Xe,ye),4))
orig=[w.d.copy() for w in tea.W]
def quant(w,bits,axis=None):
    q=2**(bits-1)-1; m=np.abs(w).max() if axis is None else np.abs(w).max(axis=axis,keepdims=True); s=m/q; return np.round(w/s)*s
for bits in (8,6,4,3,2):
    row=[]
    for axis in (None,0):
        for w,o in zip(tea.W,orig): w.d=quant(o,bits,axis)
        row.append(round(acc(tea,Xe,ye),4))
    print(' ',bits,'bits: one scale per matrix',row[0],'one scale per output unit',row[1])
for w,o in zip(tea.W,orig): w.d=o.copy()
tea.W[1].d[0,0]=40*np.abs(orig[1]).max(); 
base_acc=acc(tea,Xe,ye); outl=[w.d.copy() for w in tea.W]
for w,o in zip(tea.W,outl): w.d=quant(o,8)
a=acc(tea,Xe,ye)
for w,o in zip(tea.W,outl): w.d=quant(o,8,0)
print(' with one weight 40x larger: float',round(base_acc,4),'int8 per matrix',round(a,4),'int8 per output unit',round(acc(tea,Xe,ye),4))
for w,o in zip(tea.W,orig): w.d=o.copy()
print('== distillation: teacher [2,128,128,128,3] trained on 4000; student [2,16,16,3]')
def softp(logits,T_=2.0):
    z=logits/T_; z=z-z.max(1,keepdims=True); p=np.exp(z); return p/p.sum(1,keepdims=True)
def train_soft(net,X,P,steps,lr=0.01,T_=2.0,seed=0):
    rr=np.random.default_rng(seed); o=Opt(net.params(),lr,'adam')
    for t in range(steps):
        i=rr.integers(0,len(X),64); o.zero(); out=net(X[i])*(1/T_); L=-(log(softmax(out))*T(P[i])).sum(axis=1).mean()*(T_*T_); L.backward(); o.step()
def nparam(n): return sum(p.d.size for p in n.params())
res={'hard labels, 150 labeled':[],'soft teacher labels, same 150 inputs':[],'soft teacher labels, 4000 unlabeled inputs':[],'hard labels, 4000 labeled':[]}
Xu,_=spirals(4000,3,noise=0.15)
for s in range(5):
    Xl,yl=spirals(150,100+s,noise=0.15)
    st=MLP([2,16,16,3],seed=s); train(st,Xl,yl,2000,lr=0.01,seed=s); res['hard labels, 150 labeled'].append(acc(st,Xe,ye))
    st=MLP([2,16,16,3],seed=s); train_soft(st,Xl,softp(tea(Xl,train=False).d),2000,seed=s); res['soft teacher labels, same 150 inputs'].append(acc(st,Xe,ye))
    st=MLP([2,16,16,3],seed=s); train_soft(st,Xu,softp(tea(Xu,train=False).d),2000,seed=s); res['soft teacher labels, 4000 unlabeled inputs'].append(acc(st,Xe,ye))
    st=MLP([2,16,16,3],seed=s); train(st,Xc,yc,2000,lr=0.01,seed=s); res['hard labels, 4000 labeled'].append(acc(st,Xe,ye))
print(' teacher params',nparam(tea),'student params',nparam(st))
for k,v in res.items(): print(' ',k,round(float(np.mean(v)),4),'min',round(min(v),4))
