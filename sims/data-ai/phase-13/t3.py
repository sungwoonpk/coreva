from ts import *
from sklearn.ensemble import HistGradientBoostingRegressor as H, RandomForestRegressor as RF
def snaive(tr,h): return np.array([tr[len(tr)-12+(i%12)] for i in range(h)])
def hw(tr,h): return ExponentialSmoothing(tr,trend='add',seasonal='mul',seasonal_periods=12,initialization_method='estimated').fit().forecast(h)
# spread of single-split results across origins
y=series(0)
vals={'sn':[], 'hw':[]}
for o in range(48,85):
    tr=y[:o];te=y[o:o+12]; sc=np.mean(np.abs(tr[12:]-tr[:-12]))
    vals['sn'].append(np.mean(np.abs(te-snaive(tr,12)))/sc); vals['hw'].append(np.mean(np.abs(te-hw(tr,12)))/sc)
a=np.array(vals['hw']);b=np.array(vals['sn'])
print('HW MASE over 37 origins: min',a.min().round(2),'median',np.median(a).round(2),'max',a.max().round(2))
print('SNaive: min',b.min().round(2),'median',np.median(b).round(2),'max',b.max().round(2))
print('share of single origins where seasonal naive beats HW',round(float((b<a).mean()),2))
# leakage: ML with lags, random k-fold vs time-ordered evaluation
res={'random 5-fold':[],'rolling origin':[],'true next 12':[]}
for seed in range(10):
    y=series(seed,n=108)
    past=y[:96]; fut=y[96:]
    def feats(y,t): return [t,t%12,y[t-1],y[t-2],y[t-12]]
    def feats_leaky(t): return [t,t%12]
    X=np.array([feats_leaky(t) for t in range(96)]); Y=past
    rng=np.random.default_rng(seed); idx=rng.permutation(96); errs=[]
    for k in range(5):
        te=idx[k::5]; trn=np.setdiff1d(idx,te)
        m=RF(200,random_state=0).fit(X[trn],Y[trn]); errs+=list(np.abs(Y[te]-m.predict(X[te])))
    res['random 5-fold'].append(np.mean(errs))
    errs=[]
    for o in range(48,96,12):
        m=RF(200,random_state=0).fit(X[:o],Y[:o]); errs+=list(np.abs(Y[o:o+12]-m.predict(X[o:o+12])))
    res['rolling origin'].append(np.mean(errs))
    m=RF(200,random_state=0).fit(X,Y); Xf=np.array([feats_leaky(t) for t in range(96,108)]); res['true next 12'].append(np.mean(np.abs(fut-m.predict(Xf))))
print({k:round(float(np.mean(v)),1) for k,v in res.items()})
# seasonal naive on same future
print('seasonal naive on the true future',round(float(np.mean([np.mean(np.abs(series(s,n=108)[96:]-series(s,n=108)[84:96])) for s in range(10)])),1))
