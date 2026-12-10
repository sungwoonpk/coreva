import numpy as np, warnings; warnings.filterwarnings('ignore')
from sklearn.ensemble import HistGradientBoostingRegressor as HGB
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score
def make(n,seed,kind,noise_feats=0,rotate=False):
    r=np.random.default_rng(seed); d=6
    Xi=r.uniform(-2,2,(n,d))
    if kind=='smooth':
        y=Xi[:,0]+0.8*Xi[:,1]**2-0.6*Xi[:,2]+np.sin(Xi[:,3]*1.2)+0.5*Xi[:,4]*Xi[:,5]*0.5
    else:
        y=(Xi[:,0]>0.3)*2.0+(Xi[:,1]>-0.8)*1.5-(Xi[:,2]>1.0)*2.0+(np.abs(Xi[:,3])>1.2)*1.5+(Xi[:,4]>0)*(Xi[:,5]>0)*2.0
    y=y+r.normal(0,0.3,n)
    return Xi,y
def prep(Xi,noise_feats,rot,seed):
    r=np.random.default_rng(777+seed); n=Xi.shape[0]
    X=Xi
    if noise_feats: X=np.column_stack([X,r.uniform(-2,2,(n,noise_feats))])
    return X
def run(kind,nf,rot,seeds=4):
    out={'trees':[],'mlp':[]}
    for s in range(seeds):
        Xa,ya=make(3000,s,kind); Xb,yb=make(3000,100+s,kind)
        Xa=prep(Xa,nf,rot,s); Xb=prep(Xb,nf,rot,100+s)
        if rot:
            Q,_=np.linalg.qr(np.random.default_rng(55+s).normal(size=(Xa.shape[1],Xa.shape[1]))); Xa=Xa@Q; Xb=Xb@Q
        t=HGB(max_iter=300,learning_rate=.08,random_state=s).fit(Xa,ya); out['trees'].append(r2_score(yb,t.predict(Xb)))
        sc=StandardScaler().fit(Xa)
        m=MLPRegressor(hidden_layer_sizes=(64,64),alpha=1e-3,max_iter=400,early_stopping=True,random_state=s).fit(sc.transform(Xa),ya)
        out['mlp'].append(r2_score(yb,m.predict(sc.transform(Xb))))
    return np.mean(out['trees']),np.mean(out['mlp'])
for kind in ['smooth','irregular']:
    for nf,rot in [(0,False),(20,False),(0,True),(20,True)]:
        t,m=run(kind,nf,rot); print(kind,'noise feats',nf,'rotated',rot,'trees R2',round(t,3),'mlp R2',round(m,3),flush=True)
