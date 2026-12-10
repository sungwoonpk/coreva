import numpy as np
from sklearn.linear_model import LinearRegression
rng=np.random.default_rng(14)
S=500; per=40
theta=rng.normal(0,0.15,S)
rows=[]
for s in range(S):
    days=np.sort(rng.integers(0,360,per))
    y=theta[s]+0.04*np.sin(days/30*2*np.pi/6)+rng.normal(0,0.08,per)
    for d,v in zip(days,y): rows.append((s,d,v))
rows=np.array(rows); sid=rows[:,0].astype(int); day=rows[:,1]; y=rows[:,2]
order=np.lexsort((day,sid)); sid,day,y=sid[order],day[order],y[order]
n=len(y)
def feat(kind,refresh=1,fill=0.0):
    f=np.full(n,np.nan)
    for s in range(S):
        idx=np.where(sid==s)[0]; ds=day[idx]; ys=y[idx]
        for k,i in enumerate(idx):
            t=ds[k]
            if kind=='stale': t=(t//refresh)*refresh
            if kind=='last5':
                prev=[ys[j] for j in range(k) if ds[j]<=ds[k]][-5:]
            elif kind=='future':
                prev=list(ys[(ds>=t-30)&(ds<=t+30)])  # window includes the future and own row
            else:
                prev=list(ys[(ds<t)&(ds>=t-30)])
            if prev: f[i]=np.mean(prev)
    return f
def fillf(f,v): return np.where(np.isnan(f),v,f)
train=day<240; test=day>=240
def mae_pct(model,X,mask): return np.mean(np.abs(model.predict(X[mask])-y[mask]))*100
good=feat('pit')
def design(f,fillv=0.0): return np.column_stack([fillf(f,fillv),np.isnan(f).astype(float)])
Xg=design(good); m=LinearRegression().fit(Xg[train],y[train])
print('share missing',np.isnan(good).mean(),'no-feature mae',np.mean(np.abs(y[test]-y[train].mean()))*100)
print('A consistent: mae%',mae_pct(m,Xg,test))
# B wrong default at serve
Xb=design(good,-0.1); print('B online fills -0.10 instead of 0',mae_pct(m,Xb,test))
# C different definition
Xc=design(feat('last5')); print('C online uses last-5 sales',mae_pct(m,Xc,test))
# D staleness
for r in [1,7,30]:
    Xd=design(feat('stale',r)); print('D refresh every',r,'days',mae_pct(m,Xd,test))
# E leaky training
Xl=design(feat('future')); ml=LinearRegression().fit(Xl[train],y[train]); print('E trained on leaky, offline test (leaky)',mae_pct(ml,Xl,test),'| served honest',mae_pct(ml,Xg,test))
print('coefs good',m.coef_,'leaky',ml.coef_)
