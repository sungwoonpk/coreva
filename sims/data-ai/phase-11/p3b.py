import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, os.path.join(HERE, '..', 'phase-10'))
import numpy as np, warnings; warnings.filterwarnings('ignore')
rng=np.random.default_rng(0)
K=20; d=20; w_true=rng.normal(0,1,d)/np.sqrt(d)*4
def client_data(j,n,shift,r):
    X=r.normal(0,1,(n,d))+ (shift*rng2[j])  # feature shift per client
    z=X@(w_true+wj[j])+off[j]
    y=(r.random(n)<1/(1+np.exp(-z))).astype(int); return X,y
def make(noniid):
    global rng2,off
    r=np.random.default_rng(1)
    rng2=r.normal(0,1,(K,d)); off=r.normal(0,1.0 if noniid else 0.0,K); global wj; wj=r.normal(0,0.6 if noniid else 0.0,(K,d))/np.sqrt(d)*4
    data=[client_data(j,40,1.0 if noniid else 0.0,r) for j in range(K)]; test=[client_data(j,500,1.0 if noniid else 0.0,np.random.default_rng(100+j)) for j in range(K)]
    return data,test
def sig(z): return 1/(1+np.exp(-z))
def grad_steps(w,X,y,epochs,lr,l2=1e-3):
    A=np.column_stack([X,np.ones(len(y))])
    for _ in range(epochs):
        for b in np.array_split(np.random.permutation(len(y)),3):
            p=sig(A[b]@w); w=w-lr*(A[b].T@(p-y[b])/len(b)+l2*w)
    return w
def acc(w,test): return np.mean([np.mean(((np.column_stack([X,np.ones(len(y))])@w)>0)==y) for X,y in test])
def fedavg(data,rounds,E,frac=1.0,lr=0.3,seed=0):
    np.random.seed(seed); w=np.zeros(d+1); hist=[]
    for r_ in range(rounds):
        sel=np.random.choice(K,max(1,int(frac*K)),replace=False); ws=[];ns=[]
        for j in sel:
            wj=grad_steps(w.copy(),data[j][0],data[j][1],E,lr); ws.append(wj); ns.append(len(data[j][1]))
        w=np.average(ws,axis=0,weights=ns); hist.append(w.copy())
    return w,hist
for noniid in [False,True]:
    data,test=make(noniid)
    allX=np.vstack([x for x,_ in data]); ally=np.concatenate([y for _,y in data])
    wc=grad_steps(np.zeros(d+1),allX,ally,300,0.1)  # centralized
    loc=np.mean([acc_j for acc_j in [np.mean(((np.column_stack([test[j][0],np.ones(len(test[j][1]))])@grad_steps(np.zeros(d+1),data[j][0],data[j][1],200,0.1))>0)==test[j][1]) for j in range(K)]])
    w1,h1=fedavg(data,30,1,lr=0.1); w5,h5=fedavg(data,30,5,lr=0.1); w5p,_=fedavg(data,30,5,frac=0.25,lr=0.1)
    # personalization: fine-tune global w5 locally for 5 epochs
    pers=np.mean([np.mean(((np.column_stack([test[j][0],np.ones(len(test[j][1]))])@grad_steps(w5.copy(),data[j][0],data[j][1],5,0.1))>0)==test[j][1]) for j in range(K)])
    print('non-IID' if noniid else 'IID',f'| local only {loc:.3f} | centralized {acc(wc,test):.3f} | FedAvg E=1 30 rounds {acc(w1,test):.3f} | E=5 {acc(w5,test):.3f} | E=5 25% clients {acc(w5p,test):.3f} | FedAvg+local fine-tune {pers:.3f}')
    print('   FedAvg E=5 accuracy by round',[round(acc(h5[k],test),3) for k in [0,1,2,4,9,19,29]])
