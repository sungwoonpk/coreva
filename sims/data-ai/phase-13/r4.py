from imp import *
import time
res={}
print('users with test items',(Mt.sum(1)>0).sum())
for name,f in [('Popularity',popularity),('Item co-occurrence',itemcos),('Weighted ALS',ials),('BPR',bpr)]:
    t=time.time(); S=f(); res[name]=S
    r,n,a=metrics(S)
    cov=len(set(int(x) for u in range(NU) for x in np.argsort(-np.where(M[u],-1e18,S[u]))[:20]))
    print(f'{name:20s} recall@20 {r:.3f} ndcg@20 {n:.3f} auc {a:.3f} catalog items ever in a top20 {cov}/{NI}  sec {time.time()-t:.1f}')
print('--- iALS alpha sweep')
for al in [0,1,10,40]:
    r,n,a=metrics(ials(alpha=al)); print('alpha',al,round(r,3),round(n,3),round(a,3))
print('--- BPR epochs')
for ep in [5,30,100]:
    r,n,a=metrics(bpr(epochs=ep)); print('epochs',ep,round(r,3),round(n,3),round(a,3))
print('--- full vs sampled metrics (100 negatives per positive), recall@10 and ndcg@10')
for name,S in res.items():
    full=metrics(S,k=10); sm=metrics(S,k=10,sampled=100)
    print(f'{name:20s} full recall {full[0]:.3f} ndcg {full[1]:.3f} | sampled recall {sm[0]:.3f} ndcg {sm[1]:.3f}')
np.save('res.npy',np.stack([res[k] for k in res]))
