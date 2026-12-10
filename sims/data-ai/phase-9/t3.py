import numpy as np, math, re
from collections import Counter
from corpus import *
D=docs()
S=[re.findall(r"[a-z]+",t.lower()) for _,_,t in D]
c=Counter(w for s in S for w in s); vocab=[w for w,n in c.most_common() if n>=10]; V={w:i for i,w in enumerate(vocab)}; n=len(vocab); print('vocab (count>=10)',n)
M=np.zeros((n,n))
for s in S:
    ids=[V[w] for w in s if w in V]
    for i,a in enumerate(ids):
        for d in range(1,5):
            if i+d<len(ids): M[a,ids[i+d]]+=1/d; M[ids[i+d],a]+=1/d
tot=M.sum(); p=M.sum(1)/tot; pc=p**0.75; pc/=pc.sum()
with np.errstate(divide='ignore',invalid='ignore'):
    P=np.maximum(np.nan_to_num(np.log((M/tot)/(np.outer(p,pc))),neginf=0),0)
U,s,_=np.linalg.svd(P,full_matrices=False)
def vec(k): E=U[:,:k]*np.sqrt(s[:k]); return E/(np.linalg.norm(E,axis=1,keepdims=True)+1e-9)
E=vec(100)
def near(w,E=E,k=6):
    sim=E@E[V[w]]; o=np.argsort(-sim); return [(vocab[i],round(float(sim[i]),2)) for i in o if vocab[i]!=w][:k]
for w in ('cache','tree','gradient','database','queue','encryption','sorting','seller','neuron','latency','bayes'):
    if w in V: print(' ',w,c[w],near(w))
def analogy(a,b,cc):
    v=E[V[b]]-E[V[a]]+E[V[cc]]; sim=E@(v/np.linalg.norm(v)); return [vocab[i] for i in np.argsort(-sim) if vocab[i] not in (a,b,cc)][:4]
for q in (('queue','fifo','stack'),('encoder','encoding','decoder'),('train','training','test'),('row','rows','column'),('read','reads','write'),('tree','trees','graph')):
    if all(x in V for x in q): print(' analogy',q,'->',analogy(*q))
print(' cos(cache,latency)',round(float(E[V['cache']]@E[V['latency']]),3),'cos(cache,tree)',round(float(E[V['cache']]@E[V['tree']]),3))
for k in (2,20,100,300):
    print(' dim',k,'near cache',[w for w,_ in near('cache',vec(k),5)])
