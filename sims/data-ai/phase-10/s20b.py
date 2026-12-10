from lib10 import *
tr=gen(0,24,seed=1,drift=False); te=gen(24,30,seed=2,drift=False)
rng=np.random.default_rng(3)
# upstream condition estimator v1: compressed and noisy; v2: accurate
def v1(d,r): return np.clip(np.round(0.55*d['cond']+1.3+r.normal(0,0.35,len(d['cond']))),1,3.5)
def v2(d,r): return np.clip(d['cond']+r.normal(0,0.2,len(d['cond'])),1,4)
def feats(d,c):
    d2=dict(d); d2['cond']=c; return X(d2,True)
c1tr=v1(tr,np.random.default_rng(1)); c1te=v1(te,np.random.default_rng(2)); c2te=v2(te,np.random.default_rng(2))
c2tr=v2(tr,np.random.default_rng(1))
y=np.log(tr['sold']/tr['L'])
for name,mk in [('ridge',lambda: Ridge(1)),('trees',lambda: HGB(max_iter=200,learning_rate=.08,random_state=0))]:
    m=mk().fit(feats(tr,c1tr),y)
    e1=mae(te['L']*np.exp(m.predict(feats(te,c1te))),te['sold']); e2=mae(te['L']*np.exp(m.predict(feats(te,c2te))),te['sold'])
    mr=mk().fit(feats(tr,c2tr),y); e3=mae(te['L']*np.exp(mr.predict(feats(te,c2te))),te['sold'])
    print(name,'trained on v1, served v1',round(e1,2),'| served v2 (upstream "improved")',round(e2,2),'| retrained on v2',round(e3,2))
print('mean cond v1',c1te.mean(),'v2',c2te.mean(),'true',te['cond'].mean())
