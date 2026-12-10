import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, math, time, sys
sys.path.insert(0, os.path.join(HERE, '..', 'phase-7'))  # module lost, see README
from ag import *
from tf import TF
from rnn import clip
t0=time.time()
# vocab: digits 0-9, 10 '+', 11 '=', 12 'blank' (an unanswered worksheet)
def ex(a,b,answer): return [a,10,b,11,(a+b)%10 if answer else 12]
pairs=[(a,b) for a in range(10) for b in range(10)]
rng=np.random.default_rng(0); perm=rng.permutation(100); sft_idx=perm[:30]; test_idx=perm[30:]
def lm_step(m,o,seqs):
    s=np.array(seqs); o.zero(); out=m(s[:,:-1]); xent(out,s[:,1:]).backward(); clip(m.params()); o.step()
def evaluate(m,idx):
    s=np.array([ex(*pairs[i],True) for i in idx]); out=m(s[:,:-1]).d[:,-1]; p=np.exp(out-out.max(1,keepdims=True)); p/=p.sum(1,keepdims=True)
    answered=1-p[:,12]; right=p[np.arange(len(idx)),s[:,-1]]
    return round(float(answered.mean()),3), round(float((out.argmax(1)==s[:,-1]).mean()),3), round(float((out[:,:10].argmax(1)==s[:,-1]).mean()),3)
def make(seed): return TF(13,13,d=48,heads=4,layers=2,pos='learned',L=4,causal=True,seed=seed)
base=make(0); o=Opt(base.params(),0.003,'adam')
for t in range(4000):
    lm_step(base,o,[ex(*pairs[i],rng.random()<0.5) for i in rng.integers(0,100,64)])
print('== SFT on addition mod 10; (probability of answering at all, top-1 correct, correct if forced to pick a digit) on 70 pairs not in SFT data; t',round(time.time()-t0))
print(' base model (pretrained, worksheets half unanswered)',evaluate(base,test_idx))
import copy
def sft(m,steps,lr=0.001,seed=1):
    r=np.random.default_rng(seed); o=Opt(m.params(),lr,'adam')
    for t in range(steps): lm_step(m,o,[ex(*pairs[i],True) for i in r.choice(sft_idx,16)])
    return m
for steps in (20,60,200):
    m=make(0)
    for a,b in zip(m.params(),base.params()): a.d=b.d.copy()
    print(' pretrained + SFT',steps,'steps on 30 pairs',evaluate(sft(m,steps),test_idx))
print(' from scratch + the same SFT 200 steps',evaluate(sft(make(5),200,0.003),test_idx))
