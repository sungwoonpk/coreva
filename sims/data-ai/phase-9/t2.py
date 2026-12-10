import re, random, math
from collections import Counter
from corpus import *
D=docs(); r=random.Random(0); idx=list(range(len(D))); r.shuffle(idx); cut=int(0.8*len(D))
def ws(i): return re.findall(r"[A-Za-z]+",D[i][2])
train=Counter(w.lower() for i in idx[:cut] for w in ws(i)); test=[w.lower() for i in idx[cut:] for w in ws(i)]
print('train words',sum(train.values()),'distinct',len(train),'test words',len(test))
oov=sum(1 for w in test if w not in train); print('word-level: test words never seen in training',oov,f'{oov/len(test):.2%}','distinct unseen',len(set(w for w in test if w not in train)))
def bpe(num):
    vocab={tuple(w)+('</w>',):c for w,c in train.items()}; merges=[]; snaps={}
    for m in range(1,num+1):
        pairs=Counter()
        for sym,c in vocab.items():
            for a,b in zip(sym,sym[1:]): pairs[(a,b)]+=c
        (a,b),cnt=pairs.most_common(1)[0]; merges.append((a,b))
        if m<=8: snaps[m]=(a,b,cnt)
        new={}
        for sym,c in vocab.items():
            out=[];i=0
            while i<len(sym):
                if i<len(sym)-1 and sym[i]==a and sym[i+1]==b: out.append(a+b); i+=2
                else: out.append(sym[i]); i+=1
            new[tuple(out)]=c
        vocab=new
    return merges,snaps
merges,snaps=bpe(3000)
print('first merges',snaps)
def encode(w,k):
    rank={p:i for i,p in enumerate(merges[:k])}; sym=list(w)+['</w>']
    while len(sym)>1:
        best=min(((rank.get((a,b),1e9),i) for i,(a,b) in enumerate(zip(sym,sym[1:]))))
        if best[0]>=1e9: break
        i=best[1]; sym[i:i+2]=[sym[i]+sym[i+1]]
    return sym
base=len(set(ch for w in train for ch in w))+1
for k in (0,100,500,1000,3000):
    cache={}
    tot=0
    for w in test:
        if w not in cache: cache[w]=len(encode(w,k))
        tot+=cache[w]
    print(' merges',k,'vocab size',base+k,'tokens per word on test',round(tot/len(test),3))
for w in ('the','model','tokenization','backpropagation','overfitting','memorizing','paxos','zyzzyva','unbelievably'):
    print(' ',w,'in training' if w in train else 'UNSEEN',encode(w,1000))
text='The model costs $40.'
print('utf-8 bytes of an emoji, korean:',list('😀'.encode()),len('책'.encode()))
