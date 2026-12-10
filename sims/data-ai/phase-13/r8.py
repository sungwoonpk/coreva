from imp import *
models={'Popularity':popularity(),'Item co-occurrence':itemcos(50),'Weighted ALS':ials(k=16,lam=20,alpha=1),'BPR':bpr(k=4,lam=0.02,epochs=10)}
def top(src,N): return [np.argsort(-np.where(M[u],-1e18,models[src][u]))[:N] for u in range(NU)]
def recall_of(c):
    v=[]
    for u in range(NU):
        pos=set(np.where(Mt[u])[0])
        if pos: v.append(len(pos&set(int(x) for x in c[u]))/len(pos))
    return np.mean(v)
def blend(N,srcs=('Popularity','Item co-occurrence','BPR')):
    tops=[top(s,N) for s in srcs]; out=[]
    for u in range(NU):
        seen=[];S_=set()
        for k in range(N):
            for t in tops:
                x=int(t[u][k])
                if x not in S_ and len(seen)<N: S_.add(x); seen.append(x)
            if len(seen)>=N: break
        out.append(seen)
    return out

# ranker: logistic regression on features from the four models, trained on a validation split
from sklearn.linear_model import LogisticRegression
tr2,val=split(tr,seed=2); R2,M2=matrix(tr2); _,Mv=matrix(val)
import imp as m2
m2.Y=M2.astype(float); m2.M=M2
S2={'Popularity':np.tile(m2.Y.sum(0),(NU,1)),'Item co-occurrence':m2.itemcos(50),'Weighted ALS':m2.ials(k=16,lam=20,alpha=1),'BPR':m2.bpr(k=4,lam=0.02,epochs=10)}
def z(A): return (A-A.mean(1,keepdims=True))/(A.std(1,keepdims=True)+1e-9)
F2=np.stack([z(np.log1p(S2['Popularity'])),z(S2['Item co-occurrence']),z(S2['Weighted ALS']),z(S2['BPR'])],-1)
F=np.stack([z(np.log1p(models['Popularity'])),z(models['Item co-occurrence']),z(models['Weighted ALS']),z(models['BPR'])],-1)
r=np.random.default_rng(0); X=[];y=[]
for u in range(NU):
    pos=np.where(Mv[u])[0]
    if len(pos)==0: continue
    neg=r.choice(np.where(~Mv[u]&~M2[u])[0],min(len(pos)*8,200),replace=False)
    X.append(F2[u,pos]); y+= [1]*len(pos); X.append(F2[u,neg]); y+=[0]*len(neg)
X=np.vstack(X); lr=LogisticRegression().fit(X,y)
rank=F@lr.coef_[0]
a=metrics(rank,k=20); print('learned ranker over all items: recall@20',round(a[0],3),'ndcg@20',round(a[1],3),'weights',np.round(lr.coef_[0],2))
# two stage: rank only candidates from blend of N=100
for N in [50,100,200]:
    c3=[np.array(x) for x in blend(N)]
    T=np.full((NU,NI),-1e18)
    for u in range(NU): T[u,c3[u]]=rank[u,c3[u]]
    a=metrics(T,k=20); print('two stage with candidates',N,'avg scored',round(np.mean([len(c) for c in c3])),'recall@20',round(a[0],3),'ndcg@20',round(a[1],3))
