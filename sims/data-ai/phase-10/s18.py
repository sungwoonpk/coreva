from lib10 import *
from sklearn.model_selection import cross_val_predict, StratifiedKFold
from sklearn.metrics import roc_auc_score
from sklearn.ensemble import HistGradientBoostingClassifier as HC
from scipy.stats import ks_2samp
tr=gen(0,18,seed=1,drift=False)
def mape(p,y): return float(np.mean(np.abs(p-y)/y)*100)
def raw(d): return np.column_stack([d['L'],d['age'],d['cond']]+[(d['subj']==s).astype(float) for s in range(NS)]+[d['newed']])
hg=HGB(max_iter=200,learning_rate=.08,random_state=0).fit(X(tr,True),np.log(tr['sold']/tr['L']))
lr=Ridge(1).fit(raw(tr),tr['sold'])
def psi(a,b,bins=10):
    q=np.quantile(a,np.linspace(0,1,bins+1)); q[0]=-np.inf;q[-1]=np.inf
    pa=np.histogram(a,q)[0]/len(a); pb=np.histogram(b,q)[0]/len(b); pa=np.clip(pa,1e-4,None); pb=np.clip(pb,1e-4,None)
    return np.sum((pb-pa)*np.log(pb/pa))
def report(name,te):
    e_h=mape(te['L']*np.exp(hg.predict(X(te,True))),te['sold']); e_l=mape(lr.predict(raw(te)),te['sold'])
    # domain classifier
    F=np.vstack([X(tr,True),X(te,True)]); lab=np.r_[np.zeros(len(tr['sold'])),np.ones(len(te['sold']))]
    p=cross_val_predict(HC(max_iter=100,random_state=0),F,lab,cv=StratifiedKFold(4,shuffle=True,random_state=0),method='predict_proba')[:,1]; auc=roc_auc_score(lab,p)
    ph=te['L']*np.exp(hg.predict(X(te,True))); ph0=tr['L']*np.exp(hg.predict(X(tr,True)))
    print(f"{name:12s} psi_age {psi(tr['age'],te['age']):.3f} ks_age_p {ks_2samp(tr['age'],te['age']).pvalue:.1e} domain_auc {auc:.3f} pred_psi {psi(ph0,ph):.3f} | trees mae {e_h:.2f} linear mae {e_l:.2f}")
report('no shift',gen(18,24,seed=2,drift=False))
report('covariate',gen(18,24,seed=2,drift=False,age_shift=2.0))
report('concept',gen(18,24,seed=2,drift=False,concept_from=18))
print('train in-sample mape trees',mape(tr['L']*np.exp(hg.predict(X(tr,True))),tr['sold']),'linear',mape(lr.predict(raw(tr)),tr['sold']))
# per-segment effect for covariate shift: error by age band
te=gen(18,24,seed=2,drift=False,age_shift=2.0)
for lo,hi in [(0,2),(2,4),(4,6),(6,9.1)]:
    mk=(te['age']>=lo)&(te['age']<hi); print('cov age',lo,hi,'share',round(mk.mean(),2),'trees',round(mape(te['L'][mk]*np.exp(hg.predict(X(te,True)[mk])),te['sold'][mk]),1),'linear',round(mape(lr.predict(raw(te))[mk],te['sold'][mk]),1))
# concept: by subject
te=gen(18,24,seed=2,drift=False,concept_from=18)
for s in range(6):
    mk=te['subj']==s; print('concept subj',s,round(mape(te['L'][mk]*np.exp(hg.predict(X(te,True)[mk])),te['sold'][mk]),1))
