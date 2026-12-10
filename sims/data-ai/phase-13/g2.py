exec(open('g1.py').read().split("print('avg degree'")[0])
res={L:[] for L in [8,12,16]}
for s in range(5):
    A,X,y=graph(s); r=np.random.default_rng(100+s)
    tr=np.concatenate([r.choice(np.where(y==c)[0],10,replace=False) for c in range(3)]); te=np.setdiff1d(np.arange(len(y)),tr); S=norm(A)
    for L in res: res[L].append((train(S,X,y,tr,L,seed=s).argmax(1)[te]==y[te]).mean())
print({L:round(float(np.mean(v)),3) for L,v in res.items()})
print('--- propagate features k times, then logistic regression (no weights between)')
for k in [0,1,2,3,5,10,20,40,80]:
    acc=[];sim=[]
    for s in range(5):
        A,X,y=graph(s); r=np.random.default_rng(100+s)
        tr=np.concatenate([r.choice(np.where(y==c)[0],10,replace=False) for c in range(3)]); te=np.setdiff1d(np.arange(len(y)),tr); S=norm(A)
        H=X.copy()
        for _ in range(k): H=S@H
        m=LogisticRegression(max_iter=2000,C=1e3).fit(H[tr],y[tr]); acc.append((m.predict(H[te])==y[te]).mean())
        Hn=H/np.linalg.norm(H,axis=1,keepdims=True); C_=Hn@Hn.T; sim.append(np.abs(C_).mean())
    print(k,'acc',round(float(np.mean(acc)),3),'mean |cosine similarity| between nodes',round(float(np.mean(sim)),3))
print('--- labels per class',[ (n,run(per_class=n,seeds=5)['GCN 2 layers'],run(per_class=n,seeds=5)['features only (logistic regression)']) for n in [2,10,50]])
print('--- no community structure (pin=pout)',{k:v for k,v in run(pin=0.0127,pout=0.0127,seeds=3).items() if k in ('GCN 2 layers','features only (logistic regression)','network without edges, 2 layers')})
