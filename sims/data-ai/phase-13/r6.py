from imp import *
models={'Popularity':popularity(),'Item co-occurrence':itemcos(50),'Weighted ALS':ials(k=16,lam=20,alpha=1),'BPR':bpr(k=4,lam=0.02,epochs=10)}
cov=lambda S,k=20: len(set(int(x) for u in range(NU) for x in np.argsort(-np.where(M[u],-1e18,S[u]))[:k]))
for n_,S in models.items():
    a=metrics(S,k=20); b=metrics(S,k=10); s=metrics(S,k=10,sampled=100)
    print(f'{n_:20s} recall@20 {a[0]:.3f} ndcg@20 {a[1]:.3f} auc {a[2]:.3f} coverage {cov(S)}/500 | @10 full recall {b[0]:.3f} ndcg {b[1]:.3f} | sampled100 recall {s[0]:.3f} ndcg {s[1]:.3f}')
np.save('res.npy',np.stack(list(models.values())))
# --- candidate generation and ranking
S=models
def candidates(src,N):
    out=[]
    for u in range(NU):
        s=np.where(M[u],-1e18,S[src][u]); out.append(np.argsort(-s)[:N])
    return out
def recall_of(c):
    v=[]
    for u in range(NU):
        pos=set(np.where(Mt[u])[0])
        if pos: v.append(len(pos&set(int(x) for x in c[u]))/len(pos))
    return np.mean(v)
print('--- candidate recall (share of held-out books inside the candidate set)')
for N in [20,50,100,200]:
    one={n_:recall_of(candidates(n_,N)) for n_ in S}
    # union of three sources, each N/3
    u3=[np.unique(np.concatenate([a[:N//3+1],b[:N//3+1],c[:N//3+1]]))[:N] for a,b,c in zip(candidates('Popularity',N),candidates('Item co-occurrence',N),candidates('Weighted ALS',N))]
    print(N,{k:round(v,3) for k,v in one.items()},'blend',round(recall_of(u3),3))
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
    c3=[np.unique(np.concatenate([a_[:N//3+1],b_[:N//3+1],c_[:N//3+1]])) for a_,b_,c_ in zip(candidates('Popularity',N),candidates('Item co-occurrence',N),candidates('Weighted ALS',N))]
    T=np.full((NU,NI),-1e18)
    for u in range(NU): T[u,c3[u]]=rank[u,c3[u]]
    a=metrics(T,k=20); print('two stage with candidates',N,'avg scored',round(np.mean([len(c) for c in c3])),'recall@20',round(a[0],3),'ndcg@20',round(a[1],3))
