import random
from collections import Counter, defaultdict
from corpus import *
D=docs(); r=random.Random(0); idx=list(range(len(D))); r.shuffle(idx); cut=int(0.9*len(D))
train=[words(D[i][2]) for i in idx[:cut]]; test=[words(D[i][2]) for i in idx[cut:]]
uni=Counter(w for s in train for w in s); L=defaultdict(Counter); R=defaultdict(Counter); B=defaultdict(Counter)
for s in train:
    for i in range(1,len(s)-1):
        L[s[i-1]][s[i]]+=1; R[s[i+1]][s[i]]+=1; B[(s[i-1],s[i+1])][s[i]]+=1
top=uni.most_common(1)[0][0]
n=0; hit=Counter()
for s in test:
    for i in range(1,len(s)-1):
        n+=1; w=s[i]
        l=L[s[i-1]].most_common(1); lp=l[0][0] if l else top
        hit['left only']+= lp==w
        b=B.get((s[i-1],s[i+1]))
        if b: bp=b.most_common(1)[0][0]
        else:
            c=L[s[i-1]]; d=R[s[i+1]]
            cand=set([x for x,_ in c.most_common(50)]+[x for x,_ in d.most_common(50)])
            bp=max(cand,key=lambda x:(c[x]+0.1)*(d[x]+0.1)/(uni[x]+1)) if cand else top
        hit['both sides']+= bp==w
print('test positions',n,{k:round(v/n,3) for k,v in hit.items()},'always the most common word',round(sum(w==top for s in test for w in s)/sum(len(s) for s in test),3))
