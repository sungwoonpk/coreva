from ts import *
y=series(0)
print('first year', np.round(y[:12]).astype(int).tolist())
print('yearly totals', [int(y[i*12:(i+1)*12].sum()) for i in range(8)])
# --- baselines, horizon 12, train first 84 test last 12
tr,te=y[:84],y[84:]
def snaive(tr,h): return np.array([tr[len(tr)-12+(i%12)] for i in range(h)])
f={'Mean of history':np.full(12,tr.mean()),'Naive (last value)':np.full(12,tr[-1]),'Drift':tr[-1]+np.arange(1,13)*(tr[-1]-tr[0])/(len(tr)-1),'Seasonal naive':snaive(tr,12)}
def mase_scale(tr): return np.mean(np.abs(tr[12:]-tr[:-12]))
def metrics(fc,te,tr):
    e=te-fc; return (np.mean(np.abs(e)),np.sqrt(np.mean(e**2)),np.mean(np.abs(e)/te)*100,np.mean(np.abs(e))/mase_scale(tr))
for k,v in f.items(): print(f'{k:20s} MAE %.1f RMSE %.1f MAPE %.1f MASE %.2f'%metrics(v,te,tr))
print('MASE scale (in-sample seasonal naive MAE)',mase_scale(tr))
# MAPE asymmetry demo
print('MAPE of forecasting 150 when truth 100:',50.0,' vs forecasting 100 when truth 150:',round(50/150*100,1))
# naive intervals widen with horizon: residual sd of 1-step naive vs h-step
for h in [1,3,6,12]:
    d=tr[h:]-tr[:-h]; sd=np.std(tr[1:]-tr[:-1]); print('h',h,'actual sd of h-step naive error',round(np.std(d),1),'sqrt(h) rule',round(sd*np.sqrt(h),1))
# --- decomposition
y2=series(0,spike=65)
for model,vals in [('additive on raw',y2),('additive on log (multiplicative)',np.log(y2))]:
    res=STL(vals,period=12,robust=True).fit()
    rem=res.resid
    if 'log' in model: pct=(np.exp(rem)-1)*100
    else: pct=rem
    k=np.argmax(np.abs(rem)); print(model,'| largest remainder at month',k,MONTH[k%12],'size',round(float(pct[k]),1),'| remainder sd early(0-47)',round(float(np.std(rem[:48])),3),'late(48-95)',round(float(np.std(rem[48:])),3))
    if 'log' in model:
        s=np.exp(res.seasonal[84:96]); print('  seasonal factors (last year)',dict(zip(MONTH,np.round(s,2).tolist())))
        tr_=np.exp(res.trend); print('  trend at months 0, 48, 95',[int(tr_[i]) for i in [0,48,95]])
