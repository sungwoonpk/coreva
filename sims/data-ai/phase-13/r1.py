from world import *
obs,w=make(); tr,te=split(obs); R,M=matrix(tr)
print('ratings',len(obs),'density',len(obs)/(NU*NI),'mean per user',len(obs)/NU)
mu,bu,bi=biases(R,M)
B=mu+bu[:,None]+bi[None,:]
print('global mean rmse',rmse(np.full((NU,NI),mu),te))
print('bias baseline rmse',rmse(B,te))
def knn_pred(Res,M,k,shrink,axis):
    # axis 'item' : item-item similarity on residuals
    X=Res if axis=='item' else Res.T
    Mk=M if axis=='item' else M.T
    A=X*Mk
    num=A.T@A
    n=(Mk.astype(float)).T@(Mk.astype(float))
    sq=(A**2).T@Mk.astype(float)
    den=np.sqrt(sq*sq.T)+1e-9
    S=num/den
    S=S*n/np.maximum(n+shrink,1e-9)
    np.fill_diagonal(S,0)
    P=np.zeros_like(A)
    for row in range(A.shape[0]):
        rated=np.where(Mk[row])[0]
        if len(rated)==0: continue
        sims=S[:,rated]   # targets x rated
        if len(rated)>k:
            idx=np.argpartition(-sims,k-1,axis=1)[:,:k]
        else: idx=np.tile(np.arange(len(rated)),(A.shape[1],1))
        s=np.take_along_axis(sims,idx,1); s=np.maximum(s,0)
        vals=A[row,rated][idx]
        P[row]=(s*vals).sum(1)/(s.sum(1)+1e-9)
    return P if axis=='item' else P.T
Res=(R-B)*M
for axis in ['item','user']:
    for k,sh in [(10,0),(30,0),(30,50),(80,50)]:
        P=knn_pred(Res,M,k,sh,axis); print(axis,'k',k,'shrink',sh,'rmse',round(rmse(B+P,te),4))
# cold start: users with few training ratings
cnt=M.sum(1)
P=knn_pred(Res,M,30,50,'item')
def rm(pred,mask):
    t=te[mask]; return rmse(pred,t)
u=te[:,0].astype(int)
for lo,hi in [(0,10),(10,20),(20,40),(40,1000)]:
    mk=(cnt[u]>=lo)&(cnt[u]<hi); print('train ratings',lo,hi,'n',mk.sum(),'bias',round(rm(B,mk),3),'item knn',round(rm(B+P,mk),3))
# popularity: share of ratings on top 10% items
ic=np.sort(M.sum(0))[::-1]; print('top10% items share of ratings',ic[:50].sum()/ic.sum())
# mnar: mean observed rating vs mean of all pairs
print('mean observed',obs[:,2].mean(),'mean true over all pairs',np.clip(w['true'],1,5).mean())
