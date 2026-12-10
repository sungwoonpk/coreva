import numpy as np, warnings; warnings.filterwarnings('ignore')
from sklearn.datasets import load_digits
from sklearn.neural_network import MLPClassifier
from sklearn.linear_model import LogisticRegression
d=load_digits(); X=d.data/16.0; y=d.target
def trig(X): 
    Z=X.copy().reshape(len(X),8,8); Z[:,6:,6:]=1.0; return Z.reshape(len(X),64)
res={}
for rate in [0,0.005,0.01,0.02,0.05,0.1]:
    cl=[];asr=[]
    for s in range(5):
        r=np.random.default_rng(s); idx=r.permutation(len(X)); tr=idx[:1200]; te=idx[1200:]
        Xt,yt=X[tr].copy(),y[tr].copy(); k=int(round(rate*len(tr)))
        if k>0:
            pi=r.choice(np.where(yt!=0)[0],k,replace=False); Xt[pi]=trig(Xt[pi]); yt[pi]=0
        m=MLPClassifier((64,),max_iter=600,random_state=s).fit(Xt,yt)
        cl.append(m.score(X[te],y[te])); nt=te[y[te]!=0]; asr.append(np.mean(m.predict(trig(X[nt]))==0))
    print(f'poison rate {rate*100:.1f}% ({int(round(rate*1200))} images): clean acc {np.mean(cl):.3f}  triggered non-zero digits classified as 0: {np.mean(asr):.3f}')
