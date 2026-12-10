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
for N in [20,50,100,200]: print(N,'blend recall',round(recall_of(blend(N)),3))
# latency: scoring all items by dot product vs a heavier ranker
import time
r=np.random.default_rng(0)
for n_items in [10_000,1_000_000]:
    Q=r.normal(size=(n_items,32)).astype(np.float32); p=r.normal(size=32).astype(np.float32)
    t=time.perf_counter()
    for _ in range(20): s=Q@p; np.argpartition(-s,200)[:200]
    dot=(time.perf_counter()-t)/20*1000
    W1=r.normal(size=(64,256)).astype(np.float32); W2=r.normal(size=(256,128)).astype(np.float32); W3=r.normal(size=(128,1)).astype(np.float32)
    def heavy(m):
        X=np.concatenate([Q[:m],np.tile(p,(m,1))],1); h=np.maximum(X@W1,0); h=np.maximum(h@W2,0); return h@W3
    t=time.perf_counter(); heavy(n_items); h_all=(time.perf_counter()-t)*1000
    t=time.perf_counter()
    for _ in range(50): heavy(200)
    h200=(time.perf_counter()-t)/50*1000
    print(f'items {n_items}: dot-product retrieval {dot:.1f} ms | small neural ranker on all items {h_all:.0f} ms | ranker on 200 candidates {h200:.2f} ms')
# --- evaluation: random vs time split
order=np.argsort(obs[:,3]); k=int(.8*len(obs)); trT=obs[order[:k]]; teT=obs[order[k:]]
