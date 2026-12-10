import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier as HC
from sklearn.model_selection import cross_val_predict
def world(n,seed,d=8):
    r=np.random.default_rng(seed); X=r.normal(0,1,(n,d)); w=np.array([1.2,-0.8,0.6,0.5,-0.4,0.3,0,0])
    p=1/(1+np.exp(-(X@w)*1.8)); y=(r.random(n)<p).astype(int); return X,y
Xte,yte=world(20000,99)
def flip(y,rate,r): f=r.random(len(y))<rate; return np.where(f,1-y,y)
print('--- noise')
for n in [300,3000]:
    for rate in [0,.1,.2,.3,.4]:
        accs=[]; 
        for s in range(10):
            X,y=world(n,s); yn=flip(y,rate,np.random.default_rng(1000+s))
            accs.append(LogisticRegression(max_iter=500).fit(X,yn).score(Xte,yte))
        print(n,rate,round(np.mean(accs),4))
# HGB with noisy labels (overfits noise)
for rate in [0,.2,.4]:
    accs=[]
    for s in range(5):
        X,y=world(3000,s); yn=flip(y,rate,np.random.default_rng(1000+s))
        accs.append(HC(max_iter=300,random_state=0).fit(X,yn).score(Xte,yte))
    print('hgb 3000',rate,round(np.mean(accs),4))
# confident learning style filter at 20% noise, n=3000, HGB
print('--- filter')
res=[]
for s in range(8):
    X,y=world(3000,s); yn=flip(y,.2,np.random.default_rng(1000+s))
    proba=cross_val_predict(HC(max_iter=100,random_state=0),X,yn,cv=5,method='predict_proba')
    thr=[proba[yn==c,c].mean() for c in [0,1]]
    given=proba[np.arange(len(yn)),yn]
    flagged=np.array([given[i]<thr[yn[i]] and proba[i,1-yn[i]]>=thr[1-yn[i]] for i in range(len(yn))])
    isbad=yn!=y
    prec=isbad[flagged].mean(); rec=flagged[isbad].mean()
    keep=~flagged
    a0=HC(max_iter=300,random_state=0).fit(X,yn).score(Xte,yte)
    a1=HC(max_iter=300,random_state=0).fit(X[keep],yn[keep]).score(Xte,yte)
    a2=HC(max_iter=300,random_state=0).fit(X,y).score(Xte,yte)
    res.append((flagged.mean(),prec,rec,a0,a1,a2))
print(np.round(np.mean(res,axis=0),3))
