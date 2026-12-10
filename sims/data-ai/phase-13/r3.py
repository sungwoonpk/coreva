from world import *
obs,w=make(); tr,te=split(obs); R,M=matrix(tr); mu,bu,bi=biases(R,M)
B=mu+bu[:,None]+bi[None,:]; Res=(R-B)*M
def als(k,lam,iters=25,seed=0):
    r=np.random.default_rng(seed)
    P=r.normal(0,0.1,(NU,k)); Q=r.normal(0,0.1,(NI,k)); I=np.eye(k)
    for it in range(iters):
        for u in range(NU):
            idx=np.where(M[u])[0]
            if len(idx): A=Q[idx]; P[u]=np.linalg.solve(A.T@A+lam*I,A.T@Res[u,idx])
        for i in range(NI):
            idx=np.where(M[:,i])[0]
            if len(idx): A=P[idx]; Q[i]=np.linalg.solve(A.T@A+lam*I,A.T@Res[idx,i])
    return B+P@Q.T,P,Q
print('bias only test',round(rmse(B,te),3))
print('--- k sweep (lam=5)')
for k in [1,2,4,8,16,32]:
    pred,*_=als(k,5.0); print(k,'train',round(rmse(pred,tr),3),'test',round(rmse(pred,te),3))
print('--- lambda sweep (k=8)')
for lam in [0.1,1,3,5,10,30]:
    pred,*_=als(8,lam); print(lam,'train',round(rmse(pred,tr),3),'test',round(rmse(pred,te),3))
pred,P,Q=als(4,5.0)
aff_true=w['P']@w['Q'].T*0.45; aff=P@Q.T
print('k=4 corr learned vs true interaction',round(np.corrcoef(aff.ravel(),aff_true.ravel())[0,1],3))
# oracle: error using true affinities
print('oracle true values rmse',round(rmse(w['true'],te),3))
