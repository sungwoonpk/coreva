from world import *
obs,w=make(); tr,te=split(obs)
R,M=matrix(tr); Rt,Mt=matrix(te)
Y=M.astype(float)
pop=Y.sum(0)
def metrics(S,k=20,Mt=Mt,M=M,sampled=None,seed=0):
    r=np.random.default_rng(seed); rec=[];nd=[];auc=[]
    for u in range(NU):
        pos=np.where(Mt[u])[0]
        if len(pos)==0: continue
        s=S[u].copy(); s[M[u]]=-1e18
        if sampled is None:
            order=np.argsort(-s)[:k]
            hits=Mt[u][order]
            rec.append(hits.sum()/min(len(pos),k)); nd.append((hits/np.log2(np.arange(2,len(order)+2))).sum()/(1/np.log2(np.arange(2,min(len(pos),k)+2))).sum())
            neg=np.where(~Mt[u]&~M[u])[0]
            ranks=(s[pos][:,None]>s[neg][None,:]).mean(1); auc.append(ranks.mean())
        else:
            neg=np.where(~Mt[u]&~M[u])[0]
            h=[];n_=[]
            for p in pos:
                c=r.choice(neg,sampled,replace=False); rank=(s[c]>s[p]).sum()
                h.append(rank<k); n_.append(1/np.log2(rank+2) if rank<k else 0)
            rec.append(np.mean(h)); nd.append(np.mean(n_))
    return (np.mean(rec),np.mean(nd),np.mean(auc) if auc else None)
def popularity(): return np.tile(pop,(NU,1))
def itemcos(shrink=10):
    C=Y.T@Y; n=np.diag(C).copy(); S=C/(np.sqrt(np.outer(n,n))+shrink); np.fill_diagonal(S,0)
    return Y@S
def ials(k=16,lam=0.1,alpha=10,iters=10,seed=0):
    r=np.random.default_rng(seed); P=r.normal(0,0.01,(NU,k)); Q=r.normal(0,0.01,(NI,k)); I=np.eye(k)
    for _ in range(iters):
        for (A,B_,mat) in ((P,Q,Y),(Q,P,Y.T)):
            G=B_.T@B_
            for u in range(len(A)):
                idx=np.where(mat[u])[0]; X=B_[idx]
                A[u]=np.linalg.solve(G+alpha*X.T@X+lam*I,(1+alpha)*X.sum(0))
    return P@Q.T
def bpr(k=16,lam=0.01,lr=0.05,epochs=30,seed=0,B=256):
    r=np.random.default_rng(seed); P=r.normal(0,0.1,(NU,k)); Q=r.normal(0,0.1,(NI,k)); bi=np.zeros(NI)
    U,I=np.nonzero(Y); n=len(U)
    for ep in range(epochs):
        perm=r.permutation(n)
        for s in range(0,n,B):
            b=perm[s:s+B]; u=U[b]; i=I[b]; j=r.integers(0,NI,len(b))
            bad=M[u,j]
            x=bi[i]-bi[j]+np.sum(P[u]*(Q[i]-Q[j]),1); g=1/(1+np.exp(x)); g[bad]=0
            dP=g[:,None]*(Q[i]-Q[j])-lam*P[u]; dQi=g[:,None]*P[u]-lam*Q[i]; dQj=-g[:,None]*P[u]-lam*Q[j]
            np.add.at(P,u,lr*dP); np.add.at(Q,i,lr*dQi); np.add.at(Q,j,lr*dQj)
            np.add.at(bi,i,lr*(g-lam*bi[i])); np.add.at(bi,j,lr*(-g-lam*bi[j]))
    return bi[None,:]+P@Q.T
