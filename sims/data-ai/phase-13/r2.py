from world import *
obs,w=make(); tr,te=split(obs); R,M=matrix(tr); mu,bu,bi=biases(R,M)
def sgd(k,lam,epochs,lr=0.01,seed=0,log=False):
    r=np.random.default_rng(seed)
    P=r.normal(0,0.1,(NU,k)); Q=r.normal(0,0.1,(NI,k)); a=bu.copy(); b=bi.copy()
    U=tr[:,0].astype(int); I=tr[:,1].astype(int); y=tr[:,2]; hist=[]
    for ep in range(epochs):
        for j in r.permutation(len(y)):
            u,i=U[j],I[j]; e=y[j]-(mu+a[u]+b[i]+P[u]@Q[i])
            a[u]+=lr*(e-lam*a[u]*0.5); b[i]+=lr*(e-lam*b[i]*0.5)
            pu=P[u].copy(); P[u]+=lr*(e*Q[i]-lam*P[u]); Q[i]+=lr*(e*pu-lam*Q[i])
        if log and (ep+1) in (1,5,10,20,40,80):
            pred=mu+a[:,None]+b[None,:]+P@Q.T; hist.append((ep+1,rmse(pred,tr),rmse(pred,te)))
    pred=mu+a[:,None]+b[None,:]+P@Q.T
    return pred,P,Q,hist
import time
print('--- k sweep, lam 0.1, 30 epochs')
for k in [0,2,4,8,16,32]:
    pred,P,Q,_=sgd(max(k,1) if k else 1,0.1 if k else 100.0,30) if True else None
    print('k',k,'train',round(rmse(pred,tr),3),'test',round(rmse(pred,te),3))
print('--- lambda sweep k=16')
for lam in [0.0,0.02,0.1,0.3]:
    pred,*_=sgd(16,lam,30); print(lam,'train',round(rmse(pred,tr),3),'test',round(rmse(pred,te),3))
pred,P,Q,hist=sgd(16,0.02,80,log=True); print('epochs, lam .02 k16 (epoch, train, test)',[(a,round(b,3),round(c,3)) for a,b,c in hist])
# do learned item factors recover the true taste structure? correlation between learned and true affinity
pred,P,Q,_=sgd(4,0.1,40)
aff_true=w['P']@w['Q'].T; aff=P@Q.T
print('corr of learned interaction with true interaction (k=4)',np.corrcoef(aff.ravel(),aff_true.ravel())[0,1])
