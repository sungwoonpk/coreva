import numpy as np, math, re, random
from collections import Counter, defaultdict
from corpus import *
D=docs(); subj=[s for s,_,_ in D]; W=[words(t) for _,_,t in D]
print('docs',len(D),Counter(subj),'words',sum(len(w) for w in W),'vocabulary',len(set(x for w in W for x in w)))
# TF-IDF
df=Counter(x for w in W for x in set(w)); N=len(D)
def idf(x): return math.log(N/df[x])
for x in ('the','data','model','cache','heap','gradient','paxos'):
    print(' ',x,'df',df[x],'idf',round(idf(x),3) if df[x] else None)
d=[i for i,(s,n,_) in enumerate(D) if s=='data-ai' and n=='attention'][0]
tf=Counter(W[d]); print('attention article: top by count',tf.most_common(6))
sc=sorted(((c*idf(x),x) for x,c in tf.items()),reverse=True)[:8]; print(' top by tf-idf',[(x,round(v,1),tf[x]) for v,x in sc])
# retrieval / classification by subject: nearest centroid, count vs tfidf
V={x:i for i,x in enumerate(sorted(set(x for w in W for x in w)))}
def mat(use_idf,binary=False):
    M=np.zeros((N,len(V)))
    for i,w in enumerate(W):
        for x,c in Counter(w).items(): M[i,V[x]]=(1 if binary else c)*(idf(x) if use_idf else 1)
    return M/np.linalg.norm(M,axis=1,keepdims=True)
r=random.Random(0); idx=list(range(N)); r.shuffle(idx); cut=int(0.2*N); tr,te=idx[:cut],idx[cut:]
labs=sorted(set(subj))
for name,M in (('raw counts',mat(False)),('tf-idf',mat(True)),('presence only',mat(False,True))):
    C=np.stack([M[[i for i in tr if subj[i]==l]].mean(0) for l in labs]); C/=np.linalg.norm(C,axis=1,keepdims=True)
    acc=np.mean([labs[int(np.argmax(C@M[i]))]==subj[i] for i in te])
    S=M@M.T; np.fill_diagonal(S,-1); nn=np.mean([subj[int(S[i].argmax())]==subj[i] for i in range(N)])
    print(' ',name,'subject classification (train 20%)',round(float(acc),3),'nearest article same subject',round(float(nn),3))
    j=int(S[d].argmax()); print('   nearest to attention article:',D[j][0],D[j][1],round(float(S[d,j]),3), [D[k][1] for k in np.argsort(-S[d])[:4]])
print(' word order lost:', Counter(words('the buyer cheated the seller'))==Counter(words('the seller cheated the buyer')))
