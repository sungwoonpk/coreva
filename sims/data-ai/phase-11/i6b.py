import numpy as np, warnings; warnings.filterwarnings('ignore')
from sklearn.ensemble import HistGradientBoostingClassifier as HC
from sklearn.linear_model import LogisticRegression
rng=np.random.default_rng(0)
n=20000
g=(rng.random(n)<0.4).astype(int)
x0=rng.normal(0,1,n)+1.5*g          # strongly tied to campus
x1=rng.normal(0,1,n)-1.0*g
x2=rng.normal(0,1,n)                # unrelated "innocuous" signal
y=(rng.random(n)<1/(1+np.exp(-(0.9*x2-1.6)))).astype(int)   # true flag outcome depends on x2 only
F=np.column_stack([g,x0,x1,x2]); names=['campus','x0','x1','x2']
# biased deployed model: flags campus B more, strongly dependent on campus
def biased(F): return 1/(1+np.exp(-(2.5*F[:,0]+0.5*F[:,3]-2.2)))
def innocuous(F): return 1/(1+np.exp(-(1.2*F[:,3]-1.6)))
# detector: real rows vs rows with each column independently resampled (what perturbation explainers create)
Fps=[np.column_stack([F[rng.permutation(n),j] for j in range(4)]) for _ in range(3)]
det=HC(max_iter=300,max_leaf_nodes=31,random_state=0).fit(np.vstack([F]+Fps),np.r_[np.zeros(n),np.ones(3*n)])
from sklearn.metrics import roc_auc_score
Ft=np.column_stack([ (rng.random(5000)<0.4).astype(int)]); gt=Ft[:,0]
t0=rng.normal(0,1,5000)+1.5*gt; t1=rng.normal(0,1,5000)-1.0*gt; t2=rng.normal(0,1,5000); Ftest=np.column_stack([gt,t0,t1,t2])
Ftp=np.column_stack([Ftest[rng.permutation(5000),j] for j in range(4)])
print('detector AUC real vs perturbed',roc_auc_score(np.r_[np.zeros(5000),np.ones(5000)],det.predict_proba(np.vstack([Ftest,Ftp]))[:,1]))
def scaffold(F):
    isp=det.predict_proba(F)[:,1]>0.75
    return np.where(isp,innocuous(F),biased(F))
# real-data behavior
for name,f in [('biased model',biased),('scaffolded model',scaffold)]:
    p=f(Ftest); print(name,'mean score campus A',round(p[gt==0].mean(),3),'B',round(p[gt==1].mean(),3))
# permutation importance (independent shuffle) in terms of mean abs change of the score
def pimp(f):
    base=f(Ftest); out=[]
    for j in range(4):
        Z=Ftest.copy(); Z[:,j]=Z[rng.permutation(len(Z)),j]; out.append(np.mean(np.abs(f(Z)-base)))
    return np.round(out,3)
print('importance (mean |change| in score when shuffled)',dict(zip(names,pimp(biased))),'<- biased')
print('                                                  ',dict(zip(names,pimp(scaffold))),'<- scaffolded')
# permutation importance computed by shuffling jointly campus with correlated x0,x1 (respect structure)? skip
# SHAP-like: background replacement of one feature: same as pimp essentially
# how often is a real row treated as perturbed
print('share of real test rows routed to the innocuous model',np.mean(det.predict_proba(Ftest)[:,1]>0.75))
