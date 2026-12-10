from ts import *
import time
def snaive(tr,h): return np.array([tr[len(tr)-12+(i%12)] for i in range(h)])
def ets(tr,h,seasonal='mul',trend='add'):
    m=ExponentialSmoothing(tr,trend=trend,seasonal=seasonal,seasonal_periods=12,initialization_method='estimated').fit()
    return m.forecast(h),m
def sarima(tr,h,order=(1,0,0),so=(0,1,1,12),trend='c',interval=False):
    m=SARIMAX(np.log(tr),order=order,seasonal_order=so,trend=trend,enforce_stationarity=False,enforce_invertibility=False).fit(disp=False)
    f=m.get_forecast(h)
    if interval:
        ci=np.exp(f.conf_int(alpha=0.2)); return np.exp(f.predicted_mean),ci
    return np.exp(f.predicted_mean)
y=series(0)
tr=y[:84]
_,m=ets(tr,12); print('ETS params alpha',round(m.params['smoothing_level'],3),'beta',round(m.params['smoothing_trend'],3),'gamma',round(m.params['smoothing_seasonal'],3))
ses=SimpleExpSmoothing(tr,initialization_method='estimated').fit(); print('SES alpha',round(ses.params['smoothing_level'],3))
for a in [0.1,0.5,0.9]:
    w=[a*(1-a)**k for k in range(5)]; print('weights alpha',a,np.round(w,3).tolist(),'sum first5',round(sum(w),3))
# rolling origin, horizon 12, 5 series
errs={k:[[] for _ in range(12)] for k in ['Seasonal naive','Holt-Winters (additive season)','Holt-Winters (multiplicative)','Seasonal ARIMA on log']}
cover=[];t0=time.time()
for seed in range(5):
    y=series(seed)
    for o in range(48,85,3):
        tr=y[:o]; te=y[o:o+12]
        fc={'Seasonal naive':snaive(tr,12),'Holt-Winters (additive season)':ets(tr,12,'add')[0],'Holt-Winters (multiplicative)':ets(tr,12,'mul')[0]}
        f,ci=sarima(tr,12,interval=True); fc['Seasonal ARIMA on log']=f
        scale=np.mean(np.abs(tr[12:]-tr[:-12]))
        cover.append((te>=ci[:,0])&(te<=ci[:,1]))
        for k,v in fc.items():
            for h in range(len(te)): errs[k][h].append(abs(te[h]-v[h])/scale)
print('time',time.time()-t0)
for k,v in errs.items():
    print(f'{k:32s} MASE h=1 {np.mean(v[0]):.2f} h=3 {np.mean(v[2]):.2f} h=6 {np.mean(v[5]):.2f} h=12 {np.mean(v[11]):.2f} | all horizons {np.mean([x for h in v for x in h]):.2f}')
cv=np.array(cover); print('SARIMA 80% interval coverage overall',round(cv.mean(),3),'h=1',round(cv[:,0].mean(),3),'h=12',round(cv[:,11].mean(),3))
