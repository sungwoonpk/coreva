from imp import *
models={'Popularity':popularity(),'Item co-occurrence':itemcos(50),'Weighted ALS':ials(k=16,lam=20,alpha=1),'BPR':bpr(k=4,lam=0.02,epochs=10)}
T=w['true']
print('model | offline recall@20 | mean TRUE rating of its top-20 | mean popularity percentile of top-20')
popn=Y.sum(0); pct=popn.argsort().argsort()/NI
for n_,S in models.items():
    tops=[np.argsort(-np.where(M[u]|Mt[u]*False,-1e18,S[u]))[:20] for u in range(NU)]
    print(n_,round(metrics(S)[0],3),round(np.mean([np.clip(T[u,tops[u]],1,5).mean() for u in range(NU)]),3),round(np.mean([pct[tops[u]].mean() for u in range(NU)]),3))
# oracle best possible
tops=[np.argsort(-np.where(M[u],-1e18,T[u]))[:20] for u in range(NU)]
print('oracle',round(np.mean([np.clip(T[u,tops[u]],1,5).mean() for u in range(NU)]),3),'random',round(np.mean(np.clip(T,1,5)),3))
# feedback loop
def loop(eps,rounds=15,k=5,seed=0):
    r=np.random.default_rng(seed)
    Yb=M.copy()
    cov=[];top10=[];qual=[]
    for it in range(rounds):
        Yf=Yb.astype(float); C=Yf.T@Yf; n=np.diag(C).copy(); Sm=C/(np.sqrt(np.outer(n,n))+50); np.fill_diagonal(Sm,0)
        S=Yf@Sm + 1e-3*Yf.sum(0)[None,:]/Yf.sum(0).max()
        shown=np.zeros(NI); chosen_true=[]
        for u in range(NU):
            s=np.where(Yb[u],-1e18,S[u]); rec=np.argpartition(-s,k)[:k]
            ex=r.random(k)<eps
            if ex.any():
                free=np.where(~Yb[u])[0]; rec[ex]=r.choice(free,ex.sum(),replace=False)
            shown[rec]+=1
            p=1/(1+np.exp(-(T[u,rec]-4.2)*2))
            clicked=rec[r.random(k)<p*0.5]
            Yb[u,clicked]=True; chosen_true+=list(T[u,rec])
        cov.append((shown>0).sum()); s_=np.sort(shown)[::-1]; top10.append(s_[:NI//10].sum()/s_.sum()); qual.append(np.mean(np.clip(chosen_true,1,5)))
    return cov,top10,qual
for eps in [0.0,0.1,0.3]:
    c,t,q=loop(eps)
    print(f'explore {eps}: distinct books shown per round first {c[0]} last {c[-1]} | share of impressions on top 10% books first {t[0]:.2f} last {t[-1]:.2f} | true rating of shown first {q[0]:.2f} last {q[-1]:.2f}')
