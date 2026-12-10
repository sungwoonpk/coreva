import numpy as np, warnings; warnings.filterwarnings('ignore')
exec(open('f1.py').read().split("x,g,y,l=world(40000,1)")[0])
from fairlearn.postprocessing import ThresholdOptimizer
from fairlearn.reductions import ExponentiatedGradient, EqualizedOdds, DemographicParity
x,g,y,l=world(40000,1); xt,gt,yt,lt=world(40000,2)
def rep(tag,p):
    o=metrics(p.astype(int),yt,gt)
    gapT=abs(o['A']['tpr']-o['B']['tpr']); gapF=abs(o['A']['fpr']-o['B']['fpr']); gapS=abs(o['A']['flag']-o['B']['flag'])
    # cost: missed scams + 0.2*false flags (weighted error)
    p=p.astype(int); fn=np.mean((p==0)&(yt==1)); fp=np.mean((p==1)&(yt==0)); cost=fn*5+fp*1
    print(f"{tag:42s} flag A {o['A']['flag']:.3f} B {o['B']['flag']:.3f} | TPR A {o['A']['tpr']:.3f} B {o['B']['tpr']:.3f} | FPR A {o['A']['fpr']:.3f} B {o['B']['fpr']:.3f} | gaps TPR {gapT:.3f} FPR {gapF:.3f} flag {gapS:.3f} | cost {cost:.4f}")
base=LogisticRegression().fit(x,y); sc=base.predict_proba(xt)[:,1]
# choose threshold minimizing cost (5:1)
ts=np.linspace(0.02,0.9,200); costs=[(np.mean(((sc>t)==0)&(yt==1))*5+np.mean(((sc>t)==1)&(yt==0)),t) for t in ts]; cb,tb=min(costs); print('best single threshold',tb)
rep('Baseline, one cost-optimal threshold',sc>tb)
# reweighing (Kamiran-Calders): w(g,y)=P(g)P(y)/P(g,y)
w=np.ones(len(y))
for gg in [0,1]:
    for yy in [0,1]:
        m=(g==gg)&(y==yy); w[m]=np.mean(g==gg)*np.mean(y==yy)/m.mean()
rw=LogisticRegression().fit(x,y,sample_weight=w); s2=rw.predict_proba(xt)[:,1]
costs=[(np.mean(((s2>t)==0)&(yt==1))*5+np.mean(((s2>t)==1)&(yt==0)),t) for t in ts]; c2,t2=min(costs)
rep('Reweighing + one threshold',s2>t2)
# group-aware without sensitive attr? add group as feature (not allowed) skip
# postprocessing: Hardt equalized odds
to=ThresholdOptimizer(estimator=base,constraints='equalized_odds',objective='balanced_accuracy_score',predict_method='predict_proba',prefit=True)
to.fit(x,y,sensitive_features=g); p=to.predict(xt,sensitive_features=gt,random_state=0); rep('Post-processing: equalized odds',p)
to=ThresholdOptimizer(estimator=base,constraints='demographic_parity',objective='balanced_accuracy_score',predict_method='predict_proba',prefit=True)
to.fit(x,y,sensitive_features=g); p=to.predict(xt,sensitive_features=gt,random_state=0); rep('Post-processing: demographic parity',p)
# in-processing: Agarwal reductions
eg=ExponentiatedGradient(LogisticRegression(),constraints=EqualizedOdds(),eps=0.02); eg.fit(x,y,sensitive_features=g); rep('In-processing: reductions, equalized odds',eg.predict(xt))
# overall accuracy for each
