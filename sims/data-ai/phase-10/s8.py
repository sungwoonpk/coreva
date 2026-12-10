from lib10 import *
al = gen(0, 36, seed=11)
def sub(d,mask): return {k:v[mask] for k,v in d.items()}
def Xm(d,usemonth):
    x=X(d,True)
    return np.column_stack([x,d['month']]) if usemonth else x
def fitpred(tr,te,usemonth,seed=0):
    m=HGB(max_iter=200,learning_rate=.08,max_leaf_nodes=15,random_state=seed).fit(Xm(tr,usemonth),np.log(tr['sold']/tr['L']))
    return te['L']*np.exp(m.predict(Xm(te,usemonth)))
rng=np.random.default_rng(0)
past=sub(al,al['month']<30); fut=sub(al,al['month']>=30)
for um in [False,True]:
    # random split on months 0-29
    maes_r=[];maes_t=[];maes_f=[]
    for s in range(5):
        idx=np.random.default_rng(s).permutation(len(past['sold'])); k=int(.8*len(idx))
        tr=sub(past,np.isin(np.arange(len(idx)),idx[:k])); te=sub(past,np.isin(np.arange(len(idx)),idx[k:]))
        maes_r.append(mae(fitpred(tr,te,um,s),te['sold']))
    tr=sub(past,past['month']<24); te=sub(past,past['month']>=24)
    t=mae(fitpred(tr,te,um),te['sold'])
    f=mae(fitpred(past,fut,um),fut['sold'])
    print('usemonth',um,'random split',round(np.mean(maes_r),2),'time split (train 0-23 test 24-29)',round(t,2),'real future (train 0-29, test 30-35)',round(f,2))
# walk-forward
print('walk-forward, no month feature, 6-month steps')
for a in range(12,36,6):
    tr=sub(al,al['month']<a); te=sub(al,(al['month']>=a)&(al['month']<a+6))
    print(a, round(mae(fitpred(tr,te,False),te['sold']),2), 'mean sold', round(te['sold'].mean(),1))
# error by month of the last model
tr=sub(al,al['month']<24)
m=HGB(max_iter=200,learning_rate=.08,max_leaf_nodes=15,random_state=0).fit(X(tr,True),np.log(tr['sold']/tr['L']))
for mo in [20,23,24,26,29,32,35]:
    te=sub(al,al['month']==mo); print('month',mo,round(mae(te['L']*np.exp(m.predict(X(te,True))),te['sold']),2))
