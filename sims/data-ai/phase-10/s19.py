from lib10 import *
import warnings; warnings.filterwarnings('ignore')
al=gen(0,36,seed=21,drift=True,extra_event=(30,4,0.70))
def sub(mask): return {k:v[mask] for k,v in al.items()}
def fitw(mask,w=None):
    d=sub(mask); m=HGB(max_iter=120,learning_rate=.1,max_leaf_nodes=15,random_state=0)
    m.fit(X(d,True),np.log(d['sold']/d['L']),sample_weight=w if w is None else w); return m
def month_err(m,mo):
    d=sub(al['month']==mo); return mae(d['L']*np.exp(m.predict(X(d,True))),d['sold'])
months=range(12,36)
res={}
# 1 never
m0=fitw(al['month']<12); res['Never retrain']=[month_err(m0,mo) for mo in months]; nret={'Never retrain':0}
# 2 monthly all history
r=[];
for mo in months: r.append(month_err(fitw(al['month']<mo),mo))
res['Monthly, all history']=r; nret['Monthly, all history']=24
# 3 monthly last 6 months
r=[]
for mo in months: r.append(month_err(fitw((al['month']<mo)&(al['month']>=mo-6)),mo))
res['Monthly, last 6 months']=r; nret['Monthly, last 6 months']=24
# 4 monthly recency weights
r=[]
for mo in months:
    mk=al['month']<mo; w=0.5**((mo-al['month'][mk])/4.0); r.append(month_err(fitw(mk,w),mo))
res['Monthly, recency weighted']=r; nret['Monthly, recency weighted']=24
# 5 every 6 months all history
r=[]; cur=None
for i,mo in enumerate(months):
    if cur is None or (mo-12)%6==0: cur=fitw(al['month']<mo)
    r.append(month_err(cur,mo))
res['Every 6 months, all history']=r; nret['Every 6 months, all history']=4
# 6 error-triggered (retrain on last 12 months when previous month's error > 1.25 x first-month baseline)
r=[]; cur=fitw(al['month']<12); base=month_err(cur,11) if False else None
# baseline error: validation on month 11 holdout using model trained <11
mb=fitw(al['month']<11); base=month_err(mb,11); n=0; prev=None
for mo in months:
    if prev is not None and prev>1.25*base:
        cur=fitw((al['month']<mo)&(al['month']>=mo-12)); n+=1
    e=month_err(cur,mo); r.append(e); prev=e
res['Retrain when last month error > 1.25x baseline']=r; nret['Retrain when last month error > 1.25x baseline']=n
print('baseline error',base)
for k,v in res.items():
    v=np.array(v); print(f'{k:48s} retrains {nret[k]:2d} avg12-17 {v[:6].mean():.2f} avg18-29 {v[6:18].mean():.2f} avg30-35 {v[18:].mean():.2f} all {v.mean():.2f}')
print('month-by-month never:',np.round(res['Never retrain'],1))
print('monthly all:',np.round(res['Monthly, all history'],1))
print('monthly last6:',np.round(res['Monthly, last 6 months'],1))
