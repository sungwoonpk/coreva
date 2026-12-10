exec(open('imp.py').read())
# validation split carved from training interactions
tr2,val=split(tr,seed=2,frac=0.2); R2,M2=matrix(tr2); _,Mv=matrix(val)
Yfull=Y
Y=M2.astype(float); Mfull=M; M=M2
best={}
for k in [4,8,16]:
    for lam in [1,5,20,80]:
        for al in [1,5,20]:
            r=metrics(ials(k=k,lam=lam,alpha=al),Mt=Mv,M=M2)[1]
            if r>best.get('ials',(0,))[0]: best['ials']=(r,k,lam,al)
print('ials best on validation',best['ials'])
for k in [4,8,16]:
    for lam in [0.02,0.1,0.3]:
        for ep in [10,30]:
            r=metrics(bpr(k=k,lam=lam,epochs=ep),Mt=Mv,M=M2)[1]
            if r>best.get('bpr',(0,))[0]: best['bpr']=(r,k,lam,ep)
print('bpr best',best['bpr'])
for sh in [0,10,50,200]:
    r=metrics(itemcos(sh),Mt=Mv,M=M2)[1]
    if r>best.get('cos',(0,))[0]: best['cos']=(r,sh)
print('cos best',best['cos'])
