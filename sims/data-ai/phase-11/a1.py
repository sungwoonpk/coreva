import numpy as np, warnings; warnings.filterwarnings('ignore')
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
d=load_digits(); X=d.data/16.0; y=d.target
r=np.random.default_rng(0); idx=r.permutation(len(X)); tr=idx[:1200]; te=idx[1200:]
Xt,yt,Xe,ye=X[tr],y[tr],X[te],y[te]
def grad_lr(m,X,y):
    p=m.predict_proba(X); p[np.arange(len(y)),y]-=1; return p@m.coef_
def grad_mlp(m,X,y):
    h=np.maximum(X@m.coefs_[0]+m.intercepts_[0],0); z=h@m.coefs_[1]+m.intercepts_[1]; z-=z.max(1,keepdims=True); p=np.exp(z); p/=p.sum(1,keepdims=True)
    p[np.arange(len(y)),y]-=1; return (p@m.coefs_[1].T*(h>0))@m.coefs_[0].T
def fgsm(m,g,X,y,eps): return np.clip(X+eps*np.sign(g(m,X,y)),0,1)
lr=LogisticRegression(max_iter=3000).fit(Xt,yt); mlp=MLPClassifier((64,),max_iter=800,random_state=0).fit(Xt,yt)
print('clean acc LR',lr.score(Xe,ye),'MLP',mlp.score(Xe,ye))
print('eps  LR-vs-own  MLP-vs-own  MLP-vs-LR-examples(transfer)  random-noise-MLP')
for eps in [0.05,0.1,0.15,0.2,0.3]:
    a1=lr.score(fgsm(lr,grad_lr,Xe,ye,eps),ye); a2=mlp.score(fgsm(mlp,grad_mlp,Xe,ye,eps),ye); a3=mlp.score(fgsm(lr,grad_lr,Xe,ye,eps),ye)
    rn=mlp.score(np.clip(Xe+eps*np.sign(np.random.default_rng(1).normal(size=Xe.shape)),0,1),ye)
    print(eps,round(a1,3),round(a2,3),round(a3,3),round(rn,3))
# L1 norm of weights & logit change
print('mean |w|_1 per class',np.abs(lr.coef_).sum(1).mean(),'so eps=0.1 can move a logit by up to',0.1*np.abs(lr.coef_).sum(1).mean())
# adversarial training for MLP: one round of FGSM augmentation at eps 0.15, repeated 3 times
m=MLPClassifier((64,),max_iter=800,random_state=0).fit(Xt,yt)
for rnd in range(3):
    Xa=fgsm(m,grad_mlp,Xt,yt,0.15); m=MLPClassifier((64,),max_iter=800,random_state=rnd+1).fit(np.vstack([Xt,Xa]),np.r_[yt,yt])
print('adv-trained MLP clean',m.score(Xe,ye),'under FGSM',[ (e,round(m.score(fgsm(m,grad_mlp,Xe,ye,e),ye),3)) for e in [0.1,0.15,0.2,0.3]])
