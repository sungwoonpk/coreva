import numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
from lifelines import KaplanMeierFitter, CoxPHFitter
from lifelines.utils import restricted_mean_survival_time as rmst
def gen(n,seed=0,window=60,beta=(2.5,-0.25)):
    r=np.random.default_rng(seed)
    ratio=np.exp(r.normal(0,0.18,n)); good=r.integers(0,2,n)
    # weibull hazard, shape 1.3; higher price -> lower hazard
    lin=-beta[0]*(ratio-1)+0.4*good
    scale=40*np.exp(-lin/1.3)
    T=scale*r.weibull(1.3,n)
    listed=r.uniform(0,90,n); C=90-listed    # observation ends on day 90 of the study
    C=np.minimum(C,window)
    return pd.DataFrame(dict(T=T,C=C,time=np.minimum(T,C),sold=(T<=C).astype(int),ratio=ratio,good=good))
d=gen(2000)
print('share censored',1-d.sold.mean(),'true median',np.median(d['T']),'true mean',d['T'].mean())
print('mean time of sold only',d.time[d.sold==1].mean(),'median sold only',d.time[d.sold==1].median())
print('censored treated as sold: median',d.time.median())
km=KaplanMeierFitter().fit(d.time,d.sold); print('KM median',km.median_survival_time_)
for t in [7,14,30]:
    print('day',t,'KM share unsold',round(float(km.predict(t)),3),'truth',round(float((d['T']>t).mean()),3),'| naive share (sold-only)',round(float((d.time[d.sold==1]>t).mean()),3))
c=CoxPHFitter().fit(d[['time','sold','ratio','good']],'time','sold')
print(c.summary[['coef','exp(coef)','coef lower 95%','coef upper 95%']])
print('concordance',c.concordance_index_)
# median days by price ratio from cox
for rt in [0.8,1.0,1.2]:
    sf=c.predict_survival_function(pd.DataFrame(dict(ratio=[rt],good=[1])))
    col=sf.iloc[:,0]; med=col[col<=0.5].index[0] if (col<=0.5).any() else None; print('ratio',rt,'cox median days',med,'S(14)',round(float(col[col.index<=14].iloc[-1]),3))
# sample size effect on KM at day 30
for n in [50,200,2000]:
    est=[float(KaplanMeierFitter().fit(g.time,g.sold).predict(30)) for g in (gen(n,s) for s in range(200))]
    print('n',n,'KM S(30) mean',round(np.mean(est),3),'sd',round(np.std(est),3))
# informative censoring: sellers remove slow listings
r=np.random.default_rng(5); d2=gen(5000,3)
quit=(d2['T']>20)&(r.random(len(d2))<0.5)   # sellers give up on slow books
d2.loc[quit,'time']=np.minimum(d2.loc[quit,'time'],20+r.uniform(0,5,quit.sum()))
d2.loc[quit,'sold']=(d2.loc[quit,'T']<=d2.loc[quit,'time']).astype(int)
km2=KaplanMeierFitter().fit(d2.time,d2.sold)
print('informative removal: KM S(40)',round(float(km2.predict(40)),3),'truth',round(float((d2['T']>40).mean()),3))
d3=gen(5000,3); u=r.random(len(d3))
quit=(d3['T']>20)&(u<np.where(d3['T']>45,0.8,0.2))
d3.loc[quit,'time']=np.minimum(d3.loc[quit,'time'],20+r.uniform(0,5,quit.sum()))
d3.loc[quit,'sold']=(d3.loc[quit,'T']<=d3.loc[quit,'time']).astype(int)
km3=KaplanMeierFitter().fit(d3.time,d3.sold)
print('removal depends on how slow: KM S(40)',round(float(km3.predict(40)),3),'truth',round(float((d3['T']>40).mean()),3),'share removed',round(float(quit.mean()),3))
