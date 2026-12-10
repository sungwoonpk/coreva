from ts import *
y=series(0)
for name,v,mult in [('raw',y,False),('log',np.log(y),True)]:
    res=STL(v,period=12,robust=True).fit(); rem=res.resid; s=res.seasonal
    amp=[ (s[i*12:(i+1)*12].max()-s[i*12:(i+1)*12].min()) for i in range(8)]
    print(name,'remainder sd first 48',round(float(rem[:48].std()),3),'last 48',round(float(rem[48:].std()),3),'| seasonal swing year1',round(float(amp[0]),3),'year8',round(float(amp[-1]),3))
    adj = np.exp(v-s) if mult else v-s
    print('  seasonally adjusted last 4 months',np.round(adj[-4:]).astype(int).tolist(),'raw',np.round(y[-4:]).astype(int).tolist())
print('raw yearly swing max-min year1',int(y[:12].max()-y[:12].min()),'year8',int(y[-12:].max()-y[-12:].min()))
# spike detection: spike at month 65
y2=series(0,spike=65)
res=STL(np.log(y2),period=12,robust=True).fit(); rem=res.resid; mad=np.median(np.abs(rem-np.median(rem)))*1.4826
flag=np.where(np.abs(rem-np.median(rem))>4*mad)[0]; print('flagged months (robust 4 sd)',flag.tolist(),'z of month 65',round(float(abs(rem[65])/mad),1))
print('raw value at month 65',int(y2[65]),'same month year before',int(y2[53]),'max of series',int(y2.max()))
res0=STL(np.log(y2),period=12,robust=False).fit(); print('non-robust remainder at spike (pct)',round(float((np.exp(res0.resid[65])-1)*100),1),'robust',round(float((np.exp(rem[65])-1)*100),1))
