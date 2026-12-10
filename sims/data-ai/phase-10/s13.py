from lib10 import *
tr=gen(0,24,seed=1); te=gen(24,30,seed=2); te2=gen(24,36,seed=2)
m=fit_hgb(tr,True); p=pred(m,te,True); e=np.abs(p-te['sold']); print('overall',e.mean())
ab=np.minimum(te['age']//2,3).astype(int)
sl=te['subj']*16+(te['cond']-1)*4+ab
ids=np.unique(sl); print('slices',len(ids),'median size',np.median([np.sum(sl==i) for i in ids]))
rng=np.random.default_rng(0)
def flagged(slices,e,B=300):
    ov=e.mean(); c=0; sizes=[]
    for i in np.unique(slices):
        x=e[slices==i]
        if len(x)<5: continue
        bs=np.array([rng.choice(x,len(x)).mean() for _ in range(B)]); 
        if np.quantile(bs,.025)>ov: c+=1
        sizes.append(len(x))
    return c,len(sizes)
print('real slices: slices whose 95% CI lower bound is above overall',flagged(sl,e))
# null: random slice assignment w/ same sizes
res=[]
for s in range(10):
    perm=np.random.default_rng(100+s).permutation(len(sl)); res.append(flagged(sl[perm],e)[0])
print('null (random slice labels): flagged',res,np.mean(res))
# same with 2x data
p2=pred(m,te2,True); e2=np.abs(p2-te2['sold']); ab2=np.minimum(te2['age']//2,3).astype(int); sl2=te2['subj']*16+(te2['cond']-1)*4+ab2
print('12 months test: real flagged',flagged(sl2,e2),'median size',np.median([np.sum(sl2==i) for i in np.unique(sl2)]))
# which real slices flagged: print the top by mean error w/ n
rows=[]
for i in np.unique(sl2):
    x=e2[sl2==i]; rows.append((x.mean(),len(x),i//16,(i%16)//4+1,i%4))
rows.sort(reverse=True); print(rows[:6])
# Simpson-like: compare two models per subject
tr12={k:v[tr['month']>=12] for k,v in tr.items()}
mB=fit_hgb(tr12,True); pB=pred(mB,te,True); eB=np.abs(pB-te['sold'])
print('A all-history',e.mean(),'B last12',eB.mean())
for s in range(6): print('subj',s,'A',round(e[te['subj']==s].mean(),2),'B',round(eB[te['subj']==s].mean(),2))
for c in [1,2,3,4]: print('cond',c,'A',round(e[te['cond']==c].mean(),2),'B',round(eB[te['cond']==c].mean(),2))
for a in range(4): print('ageband',a,'A',round(e[ab==a].mean(),2),'B',round(eB[ab==a].mean(),2))
# ridge vs hgb
from sklearn.linear_model import Ridge
lr=Ridge(1).fit(X(tr,True),np.log(tr['sold']/tr['L'])); pr=te['L']*np.exp(lr.predict(X(te,True))); er=np.abs(pr-te['sold'])
print('ridge',er.mean())
for s in range(6): print('subj',s,'hgb',round(e[te['subj']==s].mean(),2),'ridge',round(er[te['subj']==s].mean(),2))
for lo,hi in [(0,50),(50,100),(100,260)]:
    mk=(te['L']>=lo)&(te['L']<hi); print('price',lo,hi,'hgb',round(e[mk].mean(),2),'ridge',round(er[mk].mean(),2))
for c in [1,2,3,4]: print('cond',c,'hgb',round(e[te['cond']==c].mean(),2),'ridge',round(er[te['cond']==c].mean(),2))
