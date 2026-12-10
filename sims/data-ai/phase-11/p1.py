import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, os.path.join(HERE, '..', 'phase-10'))
import numpy as np, warnings; warnings.filterwarnings('ignore')
from sklearn.datasets import load_digits
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import roc_auc_score
d=load_digits(); X=d.data/16.0; y=d.target
def loss(m,X,y):
    p=m.predict_proba(X); return -np.log(np.clip(p[np.arange(len(y)),y],1e-6,1))
print('--- membership inference by loss threshold (digits)')
for name,mk in [('Random forest, unlimited depth',lambda: RandomForestClassifier(100,random_state=0)),('MLP 256 units, little regularization',lambda: MLPClassifier((256,),alpha=1e-6,max_iter=2000,random_state=0)),('Logistic regression, strong penalty',lambda: LogisticRegression(C=0.05,max_iter=2000))]:
    for n in [100,600]:
        aucs=[];gaps=[]
        for s in range(5):
            r=np.random.default_rng(s); idx=r.permutation(len(X)); tr=idx[:n]; te=idx[n:n+n if n<=600 else n]; te=idx[900:900+n] if n==600 else idx[500:500+n]
            m=mk().fit(X[tr],y[tr]); lm=loss(m,X[tr],y[tr]); ln=loss(m,X[te],y[te])
            aucs.append(roc_auc_score(np.r_[np.ones(len(lm)),np.zeros(len(ln))],-np.r_[lm,ln])); gaps.append(m.score(X[tr],y[tr])-m.score(X[te],y[te]))
        print(f'{name:40s} n={n:4d} train-test acc gap {np.mean(gaps):.3f}  attack AUC {np.mean(aucs):.3f}')
print('--- Laplace mechanism: mean of capped prices')
rng=np.random.default_rng(0)
for n in [50,500,5000]:
    row=[]
    for eps in [0.1,1,10]:
        errs=[]
        for _ in range(2000):
            x=np.clip(rng.lognormal(3.4,0.6,n),0,100); true=x.mean(); noisy=true+rng.laplace(0,100/n/eps); errs.append(abs(noisy-true))
        row.append(round(np.median(errs),2))
    print('n',n,'median abs error $ at eps 0.1,1,10:',row,'| sampling error of the mean itself ~',round(np.std(np.clip(rng.lognormal(3.4,0.6,n),0,100))/np.sqrt(n),2))
