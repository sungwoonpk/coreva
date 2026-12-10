from lib10 import *
tr=gen(0,24,seed=1,drift=False); te=gen(24,30,seed=2,drift=False)
y=np.log(tr['sold']/tr['L']); Xf=X(tr,True); names=['logL','age','cond','s0','s1','s2','s3','s4','s5','newed','season']
print('corr age,newed',np.corrcoef(tr['age'],tr['newed'])[0,1])
full=Ridge(0.1).fit(Xf,y); print('full coef age',full.coef_[1],'cond',full.coef_[2],'logL',full.coef_[0],'newed',full.coef_[9])
keep=[i for i in range(11) if i!=9]; nn=Ridge(0.1).fit(Xf[:,keep],y)
print('without newed: age',nn.coef_[keep.index(1)],'cond',nn.coef_[keep.index(2)])
pf=te['L']*np.exp(full.predict(X(te,True))); pn=te['L']*np.exp(nn.predict(X(te,True)[:,keep]))
print('mean |change| in suggestion when newed dropped',np.mean(np.abs(pf-pn)),'share changed by > $2',np.mean(np.abs(pf-pn)>2))
# drop each feature one at a time for trees: how many other features' importance...
import itertools
base=pf
for j,nm in enumerate(names):
    keep=[i for i in range(11) if i!=j]; m=Ridge(0.1).fit(Xf[:,keep],y); p=te['L']*np.exp(m.predict(X(te,True)[:,keep]))
    print('drop',nm,'mean abs change',round(np.mean(np.abs(p-base)),2),'mae',round(mae(p,te['sold']),2))
